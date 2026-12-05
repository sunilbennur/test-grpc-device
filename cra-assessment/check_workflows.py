import yaml,glob,re
L=lambda p:yaml.safe_load(open(p,encoding='utf-8'))
R={'none':0,'read':1,'write':2}; bad=[]
for p in sorted(glob.glob('.github/workflows/*.yml')):
    d=L(p); assert d['permissions']=={'contents':'read'},p
    for m in re.findall(r'uses: *(\S+)',open(p,encoding='utf-8').read()):
        if not m.startswith('./') and not re.search('@[0-9a-f]{40}$',m): bad.append((p,m))
    for n,j in d['jobs'].items():
        x=j.get('needs',[])
        for y in ([x] if isinstance(x,str) else x): assert y in d['jobs']
def chk(p,allow,path):
    d=L(p)
    for n,j in d['jobs'].items():
        eff=j.get('permissions',d['permissions'])
        if allow is not None:
            for k,v in eff.items():
                if R[v]>R[allow.get(k,'none')]: bad.append((path+[n],eff,allow))
        if 'uses' in j: chk(j['uses'][2:],eff,path+[n])
for e in('pr','ci','trigger_azdo_ci','sync_github_issues_to_azdo','validate_linux_rt'): chk(f'.github/workflows/{e}.yml',None,[e])
print(len(glob.glob('.github/workflows/*.yml')),'workflows; violations',bad)
print([(u['package-ecosystem'],u['directory']) for u in L('.github/dependabot.yml')['updates']])
