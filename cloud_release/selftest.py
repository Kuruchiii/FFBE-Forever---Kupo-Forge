#!/usr/bin/env python3
"""Self test on hidden zz-cloud-test-* drafts with dummy files and a throwaway key. Never touches real releases."""
import hashlib, json, os, shutil, subprocess, sys, tempfile, time, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.environ['GH_REPO']
W = tempfile.mkdtemp()
fails = 0


def sh(*a):
    return subprocess.run(a, check=True, capture_output=True, text=True).stdout


def write(p, s):
    open(p, 'w').write(s)


def make(name, kind, v, size=1000, **over):
    d = '%s/%s' % (W, name)
    os.mkdir(d)
    big = 'FFBE-Kupo-Forge-v%s.apk' % v if kind == 'app' else 'kupo_trials_v%d.zip' % v
    with zipfile.ZipFile(d + '/' + big, 'w') as z:
        z.writestr(over.pop('inner', 'dummy.bin'), os.urandom(size))
    b = open(d + '/' + big, 'rb').read()
    h = hashlib.sha256(b).hexdigest()
    j = {'pkg': 'com.ffbeforever.saveedit', 'v': v, 'size': len(b)}
    j.update({'code': 200, 'sha256': h} if kind == 'app' else
             {'zip': big, 'sha': h, 'min': 50, 'expiry': int(time.time()) + 90 * 86400})
    j.update(over)
    m = 'update' if kind == 'app' else 'trials_index'
    write(d + '/%s.json' % m, json.dumps(j))
    sh('openssl', 'dgst', '-sha256', '-sign', W + '/k.pem', '-out', d + '/%s.sig' % m, d + '/%s.json' % m)
    write(d + '/text.md', '**Hidden test %s, ignore**\ndummy' % v)
    return d


def run(mode, kind, d, want, **env):
    global fails
    r = subprocess.run([sys.executable, HERE + '/release.py', mode, kind, d], capture_output=True, text=True,
                       env={**os.environ, 'KUPO_TEST': '1', **env})
    out = (r.stdout + r.stderr).strip()
    ok = want in out and (r.returncode == 0) == want.isupper()
    fails += not ok
    print('PASS' if ok else 'FAIL', os.path.basename(d), '|', out.split('\n')[-1], flush=True)


def drafts():
    return [r for r in json.loads(sh('gh', 'api', 'repos/%s/releases?per_page=100' % REPO))
            if r['draft'] and r['tag_name'].startswith('zz-cloud-test-')]


def clean():
    for r in drafts():
        sh('gh', 'api', '-X', 'DELETE', 'repos/%s/releases/%d' % (REPO, r['id']))


def live():
    return sorted((r['tag_name'], r['name'], r['body'], r['published_at'], a['id'], a['name'], a['updated_at'])
                  for r in json.loads(sh('gh', 'api', 'repos/%s/releases?per_page=100' % REPO)) if not r['draft']
                  for a in r['assets'])


before = live()
sh('openssl', 'genrsa', '-out', W + '/k.pem', '2048')
write(W + '/test_pub.pem', sh('openssl', 'rsa', '-in', W + '/k.pem', '-pubout'))
clean()
try:
    a = make('app_good', 'app', '1.99.0', 15000000)
    run('run', 'app', a, 'DRAFT READY')
    run('run', 'app', a, 'DRAFT READY')  # second time replaces the draft
    n = [r for r in drafts() if r['tag_name'].endswith('app')]
    if len(n) != 1 or len(n[0]['assets']) != 3:
        fails += 1; print('FAIL one draft with 3 files expected')
    old = make('pack_old', 'pack', 10)
    sh('gh', 'release', 'create', 'zz-cloud-test-pack', '-R', REPO, '--draft', '--title', 'Hidden test, ignore',
       '--notes', 'dummy', *[old + '/' + f for f in os.listdir(old) if f != 'text.md'])
    for _ in range(15):  # GitHub's list can lag a few seconds behind a new draft
        if any(r['tag_name'].endswith('pack') for r in drafts()):
            break
        time.sleep(2)
    run('run', 'pack', make('pack_fault', 'pack', 11), 'old index put back', KUPO_TEST_FAIL='1')
    sh('gh', 'release', 'download', 'zz-cloud-test-pack', '-R', REPO, '-D', W + '/back', '-p', 'trials_index.*')
    for f in ('trials_index.json', 'trials_index.sig'):
        if open(W + '/back/' + f, 'rb').read() != open(old + '/' + f, 'rb').read():
            fails += 1; print('FAIL %s not put back' % f)
    run('run', 'pack', make('pack_good', 'pack', 12), 'PACK SWAPPED')
    run('run', 'pack', make('pack_older', 'pack', 9), 'not newer than the live one')
    b = make('bad_sig', 'app', '1.99.1'); open(b + '/update.json', 'a').write(' ')
    run('check', 'app', b, 'signature is wrong')
    b = make('bad_apk', 'app', '1.99.2'); open(b + '/FFBE-Kupo-Forge-v1.99.2.apk', 'ab').write(b'x')
    run('check', 'app', b, 'does not match')
    b = make('extra_file', 'app', '1.99.3'); write(b + '/kupo_trials.ver', 'x')
    run('check', 'app', b, 'files must be exactly')
    run('check', 'app', make('old_code', 'app', '1.99.4', code=100), 'not newer than the live app')
    run('check', 'app', make('key_inside', 'app', '1.99.5', inner='assets/keys/a.txt'), 'secret files inside')
    run('check', 'pack', make('needs_new_app', 'pack', 13, min=101), 'Publish the app first')
    run('check', 'pack', make('expiring', 'pack', 14, expiry=int(time.time()) + 86400), 'runs out')
finally:
    clean()
    shutil.rmtree(W)
if live() != before:
    fails += 1; print('FAIL a real release changed')
print('ALL PASS' if not fails else '%d FAILED' % fails)
sys.exit(bool(fails))
