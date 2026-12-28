#!/usr/bin/env python3
"""Checks signed Kupo Forge files, then makes a DRAFT app release or swaps the trial pack.

  release.py check app|pack DIR     checks only, changes nothing
  release.py run   app|pack DIR     app: hidden draft (never published here)
                                    pack: LIVE swap on the kupo-trials release

DIR holds text.md (first line = title) and the 3 signed files.
KUPO_TEST=1: only touches zz-cloud-test-* drafts and trusts DIR/../test_pub.pem.
"""
import base64, hashlib, json, os, re, shutil, subprocess, sys, tempfile, time, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
TEST = os.environ.get('KUPO_TEST') == '1'
REPO = os.environ.get('GH_REPO', 'Kuruchiii/FFBE-Forever---Kupo-Forge')
PKG = 'com.ffbeforever.saveedit'
PACK_TAG = 'zz-cloud-test-pack' if TEST else 'kupo-trials'
INDEX = ['trials_index.json', 'trials_index.sig']
BAD = re.compile(r'(\.(pk8|pem|p12|jks|keystore|crt)$)|((^|/)(keys|private|loader/private)/)|release_exp', re.I)


def need(ok, msg):
    if not ok:
        sys.exit('REFUSED: ' + msg)


def gh(*a):
    r = subprocess.run(['gh', *a], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError('gh %s: %s' % (' '.join(a[:3]), r.stderr.strip()))
    return r.stdout


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def releases():
    out, page = [], 1
    while True:
        got = json.loads(gh('api', 'repos/%s/releases?per_page=100&page=%d' % (REPO, page)))
        out += got
        if len(got) < 100:
            return out
        page += 1


def live_app_code():
    """Build code of the app players can get now."""
    if TEST:
        return 100
    with tempfile.TemporaryDirectory() as t:
        gh('release', 'download', '-R', REPO, '-p', 'update.json', '-D', t)
        return json.load(open(t + '/update.json'))['code']


def signed(data, sig, d):
    with tempfile.TemporaryDirectory() as t:
        pem = t + '/pub.pem'
        if TEST:
            shutil.copyfile(os.path.join(d, '..', 'test_pub.pem'), pem)
        else:
            b = ''.join(open(HERE + '/../docs/loader/kupo_public_key.b64').read().split())
            base64.b64decode(b, validate=True)
            open(pem, 'w').write('-----BEGIN PUBLIC KEY-----\n%s\n-----END PUBLIC KEY-----\n' % '\n'.join(
                b[i:i + 64] for i in range(0, len(b), 64)))
        return subprocess.run(['openssl', 'dgst', '-sha256', '-verify', pem, '-signature', sig, data],
                              capture_output=True).returncode == 0


def check(kind, d):
    names = {n for n in os.listdir(d)}
    text = open(d + '/text.md', encoding='utf-8').read().strip() if 'text.md' in names else ''
    need(text, 'text.md is missing or empty')
    title = text.split('\n')[0].strip('*# ').strip()
    main = 'update.json' if kind == 'app' else INDEX[0]
    sig = 'update.sig' if kind == 'app' else INDEX[1]
    need({main, sig} <= names, '%s or %s is missing' % (main, sig))
    need(signed(d + '/' + main, d + '/' + sig, d), main + ' signature is wrong')
    j = json.load(open(d + '/' + main, encoding='utf-8'))
    need(j.get('pkg') == PKG, 'wrong package name')
    if kind == 'app':
        need(re.fullmatch(r'1\.\d+\.\d+', str(j.get('v'))), 'bad version %r' % j.get('v'))
        big, want, tag = 'FFBE-Kupo-Forge-v%s.apk' % j['v'], j['sha256'], 'v' + j['v']
        need(j['v'] in title, 'title %r does not name version %s' % (title, j['v']))
        need(j['code'] > live_app_code(), 'build code %s is not newer than the live app' % j['code'])
        if TEST:
            tag = 'zz-cloud-test-app'
    else:
        big, want, tag = 'kupo_trials_v%d.zip' % j['v'], j['sha'], PACK_TAG
        need(j.get('zip') == big, 'index names %r, expected %s' % (j.get('zip'), big))
        need(j['expiry'] > time.time() + 30 * 86400, 'pack signature date runs out within 30 days')
        need(j['min'] <= live_app_code(), 'pack needs app %s, not live yet. Publish the app first' % j['min'])
    need(names == {'text.md', main, sig, big}, 'files must be exactly text.md, %s, %s, %s. Found %s' % (
        main, sig, big, sorted(names)))
    need(os.path.getsize(d + '/' + big) == j['size'] and sha(d + '/' + big) == want, big + ' does not match ' + main)
    bad = [n for n in zipfile.ZipFile(d + '/' + big).namelist() if BAD.search(n)]
    need(not bad, 'secret files inside %s: %s' % (big, bad))
    rel = [r for r in releases() if r['tag_name'] == tag]
    if kind == 'app':
        need(all(r['draft'] for r in rel), tag + ' is already published')
    else:
        need(len(rel) == 1, 'release %s not found' % tag)
        need(TEST or not rel[0]['draft'], tag + ' is a draft')
        need(big not in [a['name'] for a in rel[0]['assets']], big + ' is already uploaded')
    print('CHECK OK: %s %s, title %r' % (kind, big, title))
    return dict(tag=tag, title=title, files=[big, main, sig], old=rel, v=j['v'])


def same(tag, d, files):
    with tempfile.TemporaryDirectory() as t:
        gh('release', 'download', tag, '-R', REPO, '-D', t, *[x for f in files for x in ('-p', f)])
        return all(sha(t + '/' + f) == sha(d + '/' + f) for f in files)


def app(d):
    c = check('app', d)
    for r in c['old']:  # drafts only, check() refused anything published
        gh('api', '-X', 'DELETE', 'repos/%s/releases/%d' % (REPO, r['id']))
    gh('release', 'create', c['tag'], '-R', REPO, '--draft', '--title', c['title'], '--notes-file', d + '/text.md',
       *[d + '/' + f for f in c['files']])
    need(same(c['tag'], d, c['files']), 'draft files do not match after upload')
    print('DRAFT READY, not published: ' + c['tag'])


def pack(d):
    c = check('pack', d)
    tag, old = c['tag'], tempfile.mkdtemp()
    gh('release', 'download', tag, '-R', REPO, '-D', old, '-p', INDEX[0], '-p', INDEX[1])
    need(c['v'] > json.load(open(old + '/' + INDEX[0]))['v'], 'pack is not newer than the live one')
    gh('release', 'upload', tag, '-R', REPO, d + '/' + c['files'][0])
    try:
        gh('release', 'upload', tag, '-R', REPO, '--clobber', *[d + '/' + f for f in INDEX])
        if os.environ.get('KUPO_TEST_FAIL') == '1' and TEST:
            raise RuntimeError('made-up fault for the test')
        if not same(tag, d, c['files']):
            raise RuntimeError('live files do not match after upload')
    except Exception as e:
        gh('release', 'upload', tag, '-R', REPO, '--clobber', *[old + '/' + f for f in INDEX])
        sys.exit('FAILED, old index put back: %s' % e)
    gh('release', 'edit', tag, '-R', REPO, '--title', c['title'], '--notes-file', d + '/text.md')
    print('PACK SWAPPED: %s v%s' % (tag, c['v']))


if __name__ == '__main__':
    need(len(sys.argv) == 4 and sys.argv[1] in ('check', 'run') and sys.argv[2] in ('app', 'pack'), __doc__)
    mode, kind, folder = sys.argv[1:]
    check(kind, folder) if mode == 'check' else {'app': app, 'pack': pack}[kind](folder)
