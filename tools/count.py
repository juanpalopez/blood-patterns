"""Count which cloned projects use each pattern: python3 count.py FOLDER_OF_CLONES"""
import re,os,subprocess,sys
root=sys.argv[1]
M=r'^\s*(pub |priv )?(shareable )?'
P={
'own service':M+r'service \w+',
'own layer':M+r'layer \w[\w.]*[(:]',
'layer in tests':('T',M+r'layer \w[\w.]*[(:]'),
'provide in tests':('T',r'\bprovide \{'),
'caps [] pkg':('P',r'^    caps: \[\]|^Package \{[^D\n]*caps: \[\]'),
'any caps decl':('P',r'^    (caps|test_caps): \[|^Package \{[^D\n]*caps: \['),
'catch named':r'catch \{\s*(\n\s*)?[A-Za-z_.]*[A-Z]\w*',
'main->u8':r'pub fn main\(\) -> u8',
'catch-all':r'catch \{ *_ =>',
'defer':r'^\s*defer ','errdefer':r'^\s*errdefer ',
'let-else':r'^\s*let \.\w+.* else \{',
'if-is':r'\bif [^{]* is \.',
'max const':r'^\s*(pub |priv )?const MAX_\w+',
'Limits struct':r'struct \w*Limits\b',
'enum decl':M.replace('(shareable )?','')+r'enum \w',
'Copy id struct':r'struct \w*(Id|Ref|Handle|Ticket) \{',
'take/replace':r'std\.mem\.(take|replace)\(',
'scope/par':r'\bscope(\([^)]*\))? \{|\bpar_(map|for)',
'seeded or property':('T',r'^\s*test "[^"]*" \(\w*\s*seed|verify\.(property|check|spec|compare)'),
'alloc budget':r'max_heap_allocs: ',
'mem fakes':('T',r'MemFs|SimFs|Clock\.(Fixed|Test)|SimClock|Stdio\.Capture|TempDir|Random\.Fixed'),
}
names=[d for d in sorted(os.listdir(root)) if d!='blood']
R={k:[] for k in P}
for d in names:
    fs=subprocess.run(['git','-C',f'{root}/{d}','ls-files','*.blood'],capture_output=True,text=True).stdout.split('\n')
    fs=[f for f in fs if f and not re.search(r'(^|/)(vendor|third_party|vendored|deps|upstream|testdata|blood-ref)/',f)]
    c=dict.fromkeys(P,0)
    for f in fs:
        try:s=open(f'{root}/{d}/{f}',errors='replace').read()
        except OSError:continue
        t='tests' in f; p=f.endswith('package.blood')
        for k,v in P.items():
            if isinstance(v,tuple):
                if v[0]=='T' and not t: continue
                if v[0]=='P' and not p: continue
                v=v[1]
            c[k]+=len(re.findall(v,s,re.M))
    for k in P:R[k].append(c[k])
for k,v in R.items(): print('%-20s %2d/%d '%(k,sum(x>0 for x in v),len(names)),v)
