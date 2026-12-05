import subprocess,re,sys
sys.stdout.reconfigure(encoding='utf-8')
P={'gh':rb'gh[pousr]_[A-Za-z0-9]{36}|github_pat_\w{40,}','aws':rb'AKIA[0-9A-Z]{16}','slack':rb'xox[baprs]-[\w-]{10,}','google':rb'AIza[\w-]{35}','pem':rb'BEGIN [A-Z ]*PRIVATE KEY','jwt':rb'eyJ[\w-]{20,}\.eyJ[\w-]{20,}','urlcred':rb'https?://[\w.-]+:[^@/\s"]{4,}@','azure':rb'AccountKey=[\w+/=]{40,}','npm':rb'npm_[A-Za-z0-9]{36}','pypi':rb'pypi-[\w-]{50,}','generic':rb'(?i)(passw(or)?d|api[_-]?key|client_secret|auth_?token|access_?token)["\']?\s*[:=]\s*["\'][^"\'${\s]{6,}["\']','CONTROL':rb'BEGIN CERTIFICATE'}
C={k:re.compile(v) for k,v in P.items()}
hits={k:{} for k in P}
p=subprocess.Popen(['git','log','--all','-p','--no-color','--format=@@C %h'],stdout=subprocess.PIPE)
c=b'';f=b'';n=0
for l in p.stdout:
    if l.startswith(b'@@C '): c=l[4:].strip();continue
    if l.startswith(b'+++ '): f=l[4:].strip();continue
    if l[:1]!=b'+': continue
    n+=1
    for k,r in C.items():
        m=r.search(l[:4000])
        if m: hits[k].setdefault((f.decode(errors='replace'),m[0][:14].decode(errors='replace')),c.decode())
print('added lines',n)
for k,h in hits.items(): print(k,len(h),list(h.items())[:8])
