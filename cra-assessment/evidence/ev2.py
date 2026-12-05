import json,urllib.request,urllib.parse,subprocess,re,os,sys
sys.stdout.reconfigure(encoding='utf-8')
def g(p,f):
    if os.path.exists(f): return json.load(open(f,encoding='utf-8'))
    try: d=json.load(urllib.request.urlopen('https://api.github.com/repos/ni/grpc-device'+p,timeout=40))
    except Exception as e: print('ERR',p,e); return None
    json.dump(d,open(f,'w')); return d
br=[b['name'] for b in json.load(open('protbr.json'))]
for b in br:
    d=g('/branches/'+urllib.parse.quote(b,safe=''),'prot_'+b.replace('/','_')+'.json')
    if d:
        r=d['protection'].get('required_status_checks',{}); print(b,d['protected'],r.get('enforcement_level'),len(r.get('contexts',[])),d['commit']['commit']['committer']['date'][:10],[c for c in r.get('contexts',[]) if 'run_' in c or 'Run Tests' in c])
R='../up.git'
log=subprocess.check_output(['git','-C',R,'log','main','--first-parent','--since=2025-11-25','--format=%h|%ad|%an|%cn|%s','--date=short'],text=True,encoding='utf-8').splitlines()
print(len(log),'main commits in 12mo; without (#N):',[l for l in log if not re.search(r'\(#\d+\)$',l)])
print('non-GitHub committer:',[l for l in log if '|GitHub|' not in l])
nums=[int(re.search(r'\(#(\d+)\)$',l)[1]) for l in log if re.search(r'\(#\d+\)$',l)]
no=0;n=0
for k in nums[:30]:
    d=g(f'/pulls/{k}/reviews',f'rev{k}.json')
    if d is None: break
    n+=1; ap={a['user']['login'] for a in d if a['state']=='APPROVED'}; bots=[a for a in ap if 'bot' in a.lower()or 'copilot' in a.lower()]
    if not (ap-set(bots)): no+=1; print('NO HUMAN APPROVAL',k,ap)
print('reviews sampled',n,'without approval',no)
for b in ('releases/2.17','releases/2.18','releases/2.19','releases/2.20'):
    base=subprocess.check_output(['git','-C',R,'merge-base','main',b],text=True).strip()
    print(b,subprocess.check_output(['git','-C',R,'log',base+'..'+b,'--first-parent','--format=%h|%cn|%s'],text=True,encoding='utf-8').splitlines())
