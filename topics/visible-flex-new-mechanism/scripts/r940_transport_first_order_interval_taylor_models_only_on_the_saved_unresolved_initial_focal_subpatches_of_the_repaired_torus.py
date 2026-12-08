"""Fuse the pinned directed world transport with a different, correlation-preserving scalar algebra."""
from pathlib import Path
import gzip
import hashlib
import json
import os
import re
import subprocess
import sys

old=Path('scripts','r940_enclose_material_subpatches_of_the_repaired_torus_under_all_three_world_derivatives_using_interval_bernstein_nets.cpp').read_bytes();sha=hashlib.sha1(b'blob '+str(len(old)).encode()+b'\0'+old).hexdigest()
if sha!='6f08813736251c18467eaf7e818df85d9dfb4ce9':raise ArithmeticError('physical transport changed')
s=old.decode();parts=Path('scripts','r940_transport_first_order_interval_taylor_models_only_on_the_saved_unresolved_initial_focal_subpatches_of_the_repaired_torus.cpp').read_text()
def pick(a,b):return s[s.index(a):s.index(b)]
def trans(z):return re.sub(r'\bI\b','T',z)
vec=trans(pick('using V=','inline I readI(')).replace('a[0].m,a[1].m,a[2].m','a[0].a.m,a[1].a.m,a[2].a.m')
coords=trans(pick('inline double mid(', 'inline bool test(')).replace('.m','.a.m')
test=trans(pick('inline bool test(', 'uint64_t nodes=' )).replace('const Cell&','const ::Cell&').replace('coords(hull(m))','coords(second::hull(m))')
parts=parts.replace('@VECTOR@',vec).replace('@TRANSPORT@',trans(pick('struct G {','struct Net {'))).replace('@COORDS@',coords).replace('@TEST@',test)
s=s.replace('uint64_t nodes=0,',parts+'\nuint64_t nodes=0,')
s=s.replace('#include <vector>','#include <vector>\n#include <unordered_set>')
s=s.replace('void visit(const Cell&c,',r'''
std::array<std::unordered_set<uint64_t>,3072> livekeys,parents;
uint64_t covers=0,skipped=0;
void visit(const Cell&c,''').replace('uint64_t path){nodes++;','''uint64_t path,bool active=false){
 int reg=32*basei+basej;auto key=(1ULL<<depth)+path;
 if(!active){active=livekeys[reg].count(key);if(active)covers++;else if(!parents[reg].count(key)){skipped++;return;}}
 nodes++;''').replace('if(test(c)){pass++;return;}','''if(active){try{if(second::test(c)){pass++;return;}}catch(int){} }''').replace('depth+1,path*2);visit(R,depth+1,path*2+1);','depth+1,path*2,active);visit(R,depth+1,path*2+1,active);')
s=s.replace('if(!c||m!=60',r'''second::init();ifstream list("unresolved-prefixes.txt");int a,b,level;uint64_t path;
 while(list>>a>>b>>level>>path){
    if(a<start||a>=end||b<0||b>=32||level<0||level>12||path>=(1ULL<<level))return 12;
    auto key=(1ULL<<level)+path;livekeys[a*32+b].insert(key);
    for(key>>=1;key;key>>=1)parents[a*32+b].insert(key);
 }
 if(!c||m!=60''')
s=s.replace('if(!p)return 7;',r'''uint64_t expected=0;for(const auto&s:livekeys)expected+=s.size();
 if(covers!=expected)return 15;if(!p)return 7;''')
Path('taylor-real-focal.cpp').write_text(s)
subprocess.run(['g++','-std=c++17','-O3','-ffp-contract=off','-fno-fast-math','taylor-real-focal.cpp','-o','taylor-real-focal'],check=True)
part=int(sys.argv[1]);raw=next(Path('old-focal').rglob('remaining-true-initial-focal-cells.txt.gz'))
info=json.loads(next(Path('old-focal').rglob('initial-focal-interval-status.json')).read_text());sets={}
with gzip.open(raw,'rt') as f:
 for row in f:
    i,j,d,p=map(int,row.split())
    if d!=12:raise ArithmeticError('unexpected parent depth')
    sets.setdefault((i,j),set()).add((1<<d)+p)
total=sum(len(s) for s in sets.values())
if total!=info['unresolved'] or info['start']!=part*12:raise ArithmeticError('wrong saved boxes')
with open('unresolved-prefixes.txt','w') as f:
 for (i,j),q in sets.items():
    for L in range(12,0,-1):
        for x in sorted(v for v in q if (1<<L)<=v<(2<<L) and v%2==0):
            if x+1 in q:q.remove(x);q.remove(x+1);q.add(x//2)
    for k in sorted(q):
        d=k.bit_length()-1
        print(i,j,d,k-(1<<d),file=f)
subprocess.run(['./taylor-real-focal',str(part*12),str((part+1)*12),'16'],check=True)
z=json.loads(Path('initial-focal-interval-status.json').read_text());z.update(original_unresolved=total,source_blob=sha,
    prefixes=sum(len(q) for q in sets.values()),method='correlated first-order Taylor model with full Bernstein affine residual')
Path('initial-focal-interval-status.json').write_text(json.dumps(z))
print('TAYLOR_RESULT '+json.dumps(z),flush=True)
