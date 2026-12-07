"""Assemble an outward enclosure for the matched 25-mode nodal Schur, using only stored signed elements."""
from pathlib import Path
import hashlib
import json
import os
import subprocess
import sys
import tempfile

notes = Path(__file__).resolve().parent
area = Path(sys.argv[1]).resolve()
prefix = '2026-12-07-e68bc6c3-'

def original(name, blob):
    b = (notes / name).read_bytes()
    if hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()!=blob:
        raise ValueError('changed input '+name)
    return b.decode()

def execute(text):
    with tempfile.NamedTemporaryFile(suffix='.mjs',dir=notes,mode='w') as tmp:
        tmp.write(text);tmp.flush()
        subprocess.run(['node','--max-old-space-size=3350',tmp.name,area],check=True)

def once(src,a,b):
    if src.count(a)!=1: raise ValueError('changed source branch: '+a[:60])
    return src.replace(a,b)

def local_boxes():
    src=original(prefix+'R571-twenty-five-mode-complement.mjs','8cab040060fae8fad95af8fdb481b99a70a5eea5')
    src = "import {writeFileSync} from 'node:fs';\n"+src
    src=once(src, "source=source.split('if(process.argv')", """globalThis.localR571=[];
replaceOne('for(const k of Object.keys(whole))whole[k]=hi(whole[k],v[k]);', 'globalThis.localR571.push([interval,inside,...Object.values(v).map(top)]);for(const k of Object.keys(whole))whole[k]=hi(whole[k],v[k]);');
source=source.split('if(process.argv')""")
    src += """
const root=process.argv[2],head=JSON.parse(readFileSync(root+'/directional-head.json')),grid=head.grid,end=grid.at(-1);
const groups=globalThis.localR571;
if(groups.length!==577 || grid.length!==19602)throw Error('unexpected extent');
for(let i=0;i<480;i++){
 const n=i>=240,k=i%240,h=(n?3.06:2.40)/240;
 groups[i][0]=n?[end-(k+1)*h,end-k*h]:[k*h,(k+1)*h];
}
const capE=1/32768,local=[];
for(let i=0;i+1<grid.length;i++){
 const l=grid[i],r=grid[i+1],cells=groups.filter(a=>a[0][0]<=r+1e-8 && a[0][1]>=l-1e-8);
 if(!cells.length)throw Error('uncovered cell');
 let [D,S,G,V]=[2,3,4,5].map(k=>Math.max(...cells.map(a=>a[k])));
 if(l<=capE+1e-8||r>=end-capE-1e-8){
  D=Math.max(D,.000026861); S=Math.max(S,.000020637); G=Math.max(G,.002006184);
 }
 // 0.864e-6 bounds the residual potential as a full H1 form.
 // Include the old primitive and cutoff switches on both copies.
 const m=I('.000002055'), sd=I(S);
 local.push([I(D),I(G),I(V)].map((x,k)=>toFloat(add(add(x,k<2?sd:Z),m))[1]));
}
writeFileSync(root+'/r571-local.json',JSON.stringify(local));
"""
    execute(src)

def assemble():
    src=original(prefix+'R562-signed-schur-moments.mjs','9937084d213230d779891ec61f21492bbc2ba40b')
    src=src.split('const scales=')[0].replace('m!==15','m!==24')
    src=once(src,'for(let c=0;c+1<grid.length;c++){',"""const local=JSON.parse(readFileSync(join(area,'r571-local.json')));
if(local.length!==19601)throw Error('local majorant length');

for(let c=0;c+1<grid.length;c++){""")
    src=once(src,'for(let i=0;i<e;i++){\n  const ui',"""const [kr,ka,kv]=local[c].map(as),q=div(h,I('3.14')),pmax=add(mul(ka,I(5184)),kv);
 const D0=I('.0919088'),Dnew=sub(D0,add(kr,mul(mul(q,q),pmax)));
 if(upper(one-Dnew[0])>2 || Dnew[0]<I('.0917')[1])throw Error('local zero coercivity');
 const tau=I(c===0||c+2===grid.length?'.001':'.00010'),boost=div(mul(add(one,tau),D0),Dnew),extra=div(add(one,div(one,tau)),Dnew);
 for(let i=0;i<e;i++){
  const ui""".replace("upper(one-Dnew[0])>2 || ",""))
    src=once(src,'const dir=mul(di,bound?add(direct[i],bubble[i]):direct[i]),val=quarter(mul(vi,bound?add(direct[e+i],bubble[e+i]):direct[e+i]));',"""const val0=add(mul(ka,I(9*i*i)),kv), aq=mul(q,val0), aq2=mul(aq,aq),hh12=div(mul(h,h),I(12));
     const dd0=add(add(kr,mul(hh12,val0)),direct[i]),vv0=add(div(val0,wi?omega[i]:one),direct[e+i]);
     const lowD=add(mul(boost,bubble[i]),mul(mul(hh12,extra),aq2)),lowV=add(mul(boost,bubble[e+i]),div(mul(extra,aq2),omega[i]));
     const dir=mul(di,bound?add(dd0,lowD):dd0),val=quarter(mul(vi,bound?add(vv0,lowV):vv0));""".replace('wi?omega[i]:one','omega[i]'))
    src=once(src,'const forces={num,price:',"""for(const offset of [0,n-e])for(let j=0;j<e;j++){
 const fee=mul(I('.000027687'),mul(unit[j],as(Math.sqrt(1+9*j*j)*(1+1e-14))));
 lo.put(offset+j,offset+j,neg(fee));hi.put(offset+j,offset+j,fee);
}
const forces={num,price:""")
    src+="""
const output=(name,v)=>writeFileSync(join(area,name),Buffer.from(v.buffer,v.byteOffset,v.byteLength));
for(const [name,b] of [['lo',lo],['hi',hi],['mass',mass]]){output(name,b.a);output(name+'e',b.error);}
for(let k=0;k<4;k++)output('col'+k,[...gauges,...num][k]);
output('massfloor',Float64Array.from([m0]));
// Full new amplitude column: original direct+cap, exact physical change,
// and the new zero-node lift. The frozen auxiliary source has no direct change.
const diag=forces.price.map((r,k)=>(meta.direct[k]+(k===0?.000011165:0))*(k===0?1/16:1)+r.round*(k===0?1/16:1)+.34*meta.zero[k]*(k===0?1/16:1));
diag[0]+=1.342*.00008435;
const rounded=[.000193,.000087];
if(diag.some((x,k)=>x>=rounded[k]))throw Error('border pricing '+diag);
output('columnprice',Float64Array.from(diag));
console.log('MATCHED25_COLUMNS',diag);
"""
    execute(src)

local_boxes()
assemble()

cpp=original('r508_physical_material_integral/material25_extended_arrow.cpp','ca53ec0b0a94b0a6cef0922b08d7bdba63e55310')
cpp=once(cpp,'if(argc!=3)','if(argc!=4)').replace('young=std::ldexp(1.L,-19)','young=std::ldexp(1.L,-std::stoi(argv[3]))')
cpp=cpp.replace('.000074050L','.000193L').replace('.000085160L','.000087L')
with tempfile.NamedTemporaryFile(suffix='.cpp',mode='w') as p:
    p.write(cpp);p.flush()
    binary=area/'matched-arrow'
    subprocess.run(['g++','-std=c++17','-O2','-fno-fast-math','-ffp-contract=off',p.name,'-o',binary],check=True)
results=[]
for units,young in [(160,19),(125,20),(100,20),(147,20),(85,20),(182,19),(65,21),(110,21),(200,19)]:
    r=subprocess.run([binary,area,str(units),str(young)],text=True,capture_output=True,check=True)
    line=r.stdout.strip()
    print('MATCHED25',young,line,flush=True)
    fields=line.split()
    results.append(dict(units=units,youngExponent=young,negative=int(fields[2]),shift=float(fields[5]),posterior=float(fields[6]),gap=float(fields[7])))
    if results[-1]['gap']>.000016:break
(area/'r571-inertia.json').write_text(json.dumps(results,indent=2)+'\n')
