import subprocess,collections
G=lambda *a:subprocess.check_output(['git',*a])
MAG={b'MZ':'PE',b'\x7fELF':'ELF',b'!<arch>\n':'archive/lib',b'PK\x03\x04':'zip',b'\x1f\x8b':'gzip',b'\xcf\xfa\xed\xfe':'macho',b'\xca\xfe\xba\xbe':'class',b'%PDF':'pdf',b'\x89PNG':'png'}
def scan(ref):
    out=collections.defaultdict(list)
    ent=[l.split(b'\t',1) for l in G('ls-tree','-r',ref).splitlines()]
    ent=[(m.split()[2],m.split()[0],f.decode()) for m,f in ent if m.split()[1]==b'blob']
    p=subprocess.run(['git','cat-file','--batch'],input=b'\n'.join(e[0] for e in ent)+b'\n',stdout=subprocess.PIPE).stdout
    i=0;x=0
    for sha,mode,f in ent:
        j=p.index(b'\n',i);n=int(p[i:j].split()[2]);d=p[j+1:j+1+n];i=j+2+n
        if mode==b'100755':x+=1
        for k,v in MAG.items():
            if d.startswith(k): out[v].append(f)
        if b'\0' in d[:8000]: out['nul'].append((f,n))
    return len(ent),x,out
for r in['main']+['releases/'+v for v in'1.0 1.1 1.2 1.3 1.4 1.5 2.0 2.10 2.19 2.20'.split()]+['releases_2.6_patch']:
    n,x,o=scan(r);print(r,n,'exec-bit',x,{k:(len(v),v[:4] if r=='main' else v[:1]) for k,v in o.items()})
