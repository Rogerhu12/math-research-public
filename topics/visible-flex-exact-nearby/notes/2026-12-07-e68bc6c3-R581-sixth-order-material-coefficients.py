"""Price new sixth-order material coefficients on the fixed R497 clock."""
import os
from pathlib import Path
import sys,subprocess,tempfile
here=Path(__file__).resolve().parent
p='2026-12-07-e68bc6c3-'
area=Path(sys.argv[1]).resolve()
shard=sys.argv[2]
def change(s,a,b):
    if s.count(a)!=1:raise ValueError(a[:72])
    return s.replace(a,b)
common=(here/(p+'R570-packed-signed-forcing.mjs')).read_text()
a=common.index(' const F=linear(linear(product(ss,tt)');b=common.index('\n}',a)
common=common[:a]+' return {v,p,va,ss,st,tt,W};'+common[b:]
common=change(common,'function output(a,order=8)','function output(a,order=8,odd=false)')
common=change(common,'coeff(a,k,j)+(j?coeff(a,k,-j):0n)','coeff(a,k,j)+(j?(odd?-1n:1n)*coeff(a,k,-j):0n)')
common=change(common,'degree:m,parity:0,l:lo','degree:m,parity:odd?1:0,l:lo')
raw=(here/(p+'R570-packed-force-stream.mjs')).read_text()
with tempfile.NamedTemporaryFile(suffix='.mjs',dir=here,mode='w') as algebra:
    algebra.write(common);algebra.flush()
    raw=change(raw,p+'R570-packed-signed-forcing.mjs',Path(algebra.name).name)
    raw=change(raw,'O=8,half=512,E=high?22:25','O=6,half=512,E=93')
    a=raw.index('const basis={...geo');b=raw.index(',a=fromFloat(state.warp)',a)
    aux="""const basis={...geo,size:N,C:cut(geo.C),S:cut(geo.S)};
const pr=physicalGalerkinWeights(E-1,half,'.045'),qt=1n<<128n;
const weights=[],widths=[];
for(let v=0;v<N;v++){
 const delta=Array.from({length:N},(_,k)=>k===v?[qt,qt]:[0n,0n]);
 for(let a=0;a<2;a++){const ws=pr.project(delta,0n,!!a);const t=new Float64Array(E),e=new Float64Array(E);
 for(let j=0;j<E;j++){const l=Number(ws[j][0])/2**128,h=Number(ws[j][1])/2**128,m=(l+h)/2;
 t[j]=m;e[j]=upper(Math.max(m-l,h-m)+3e-16*(Math.abs(m)+Math.abs(l)+Math.abs(h))+1e-36);}
 weights[2*v+a]=t;widths[2*v+a]=e;}}
const alias=pr.tailQ128.map(v=>upper(Number(v)/2**128*(1+1e-15)+1e-35))"""
    raw=raw[:a]+aux+raw[b:]
    raw=change(raw,"tag+shard+'.bin'","'operator6-'+shard+'.bin'")
    raw=change(raw,"tag+shard+'.json'","'operator6-'+shard+'.json'")
    anchor=raw.index('let ordinal=0')
    imports="import {Z,abs,neg,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';\n"
    amp="""const M0=directedR487Metric(packet.metricData,{eta:0,lambda:state.lambda_metric,order:9}),M1=directedR487Metric(packet.metricData,{eta:1,lambda:state.lambda_metric,order:9}),gc=new Map();
let g0=Z;
for(const hh of [...mt.pieces].sort((a,b)=>a.a-b.a)){const m=hh.model;
 let c=[Z],er=Z;if(m.r[1]>I(1/64)[0]&&m.l[0]<I(17/8)[1]){
 const x=M0.model(m.l,m.r),y=M1.model(m.l,m.r);c=y.u.map((t,j)=>sub(t,x.u[j]));er=add(x.uRemainder,y.uRemainder);}
 const prim=Array.from({length:c.length+1},()=>Z);
 for(let j=1;j<prim.length;j++)prim[j]=scale(mul(m.h,c[j-1]),1,j);
 let left=Z;for(let j=1;j<prim.length;j++)left=add(left,j%2?neg(prim[j]):prim[j]);prim[0]=sub(g0,left);
 const ge=mul(scale(m.h,2),er);let diff=Z;
 for(let j=0;j<c.length;j+=2)diff=add(diff,scale(mul(m.h,c[j]),2,j+1));
 g0=add(g0,add(diff,[ -abs(ge),abs(ge)]));
 const pack=(d,e)=>{const z=B.fromIntervals(d.map(toFloat),toFloat(e)[1]);return [...z.c,z.e];};
 gc.set(hh.a+'|'+hh.b,[...pack(c,er),...pack(prim,ge)]);}
"""
    raw=imports+raw[:anchor]+amp+raw[anchor:]
    a=raw.index('  const WF=output(M.F');b=raw.index(' });}finally',a)
    raw=raw[:a]+"""  const fs=[M.v,M.p,M.va,M.ss,M.st,M.tt,M.W].map((z,k)=>sampleAngularTimeModel(output(z,O,k===2||k===4),basis,O));
  const bs=q=>B.fromIntervals(q.l.map((x,k)=>[x[0],q.h[k][0]]),q.error[0]);
  const ki=bs(output(kk,O)),wi2=bs(output(wi,O)),w2=B.inverse(wi2),K=B.multiply(ki,wi2);
  const total=7*E*(O+2),out=new Float64Array(total),absolute=new Float64Array(total);
  const addFee=(z,e)=>{z.e=upper(z.e+e);return z;},analytic=[18,3,20,45,1.33,850,210];
  for(let v=0;v<N;v++){const [vv,pp,aa,X,Y,C,W]=fs.map(z=>pt(z,v)),root=B.sqrtInverse(W),Jt=B.multiply(root,B.multiply(root,root));
   const rows=[B.multiply(C,Jt),B.scale(B.multiply(Y,Jt),-1),addFee(B.multiply(X,Jt),2e-8),addFee(B.scale(B.multiply(ki,Jt),2),7e-8),B.scale(root,-1),
    addFee(B.scale(B.multiply(B.multiply(w2,Jt),B.add(B.add(X,C),B.scale(B.multiply(K,vv),2))),-2),7e-7),
    B.scale(B.multiply(Jt,B.subtract(B.multiply(pp,C),B.multiply(aa,Y))),-1)];
   for(let k=0;k<7;k++){const z=rows[k],t=weights[2*v+(k===1)],e=widths[2*v+(k===1)],mag=B.norm(z);
    for(let j=0;j<E;j++){const off=(k*E+j)*(O+2),g=t[j];
      for(let n=0;n<=O;n++){const u=g*z.c[n];out[off+n]+=u;absolute[off+n]+=Math.abs(u);}
      out[off+O+1]+=upper(Math.abs(g)*z.e+e[j]*mag);}}}
  for(let k=0;k<7;k++)for(let j=0;j<E;j++){const off=(k*E+j)*(O+2);
    let e=upper(out[off+O+1]*(1+4e-13)+analytic[k]*alias[j]+1e-285);
    for(let n=0;n<=O;n++)e=upper(e+4e-13*absolute[off+n]);out[off+O+1]=e;}
  const idx=head.length;head.push([l,r,idx,...gc.get(l+'|'+r)]);emit(out);
  if(idx%500===0)console.log('NEW_SIXTH_ORDER_OPERATOR',shard,idx,l,out[O+1]);
"""+raw[b:]
    raw=change(raw,"{state:packet.stateSha256,clock:packet.timesSha256,firstMode:start,lastMode:start+E-1,shard,lo,hi,pre,peak,accepted,computed,meanL2:Math.sqrt(low),worst}","{state:packet.stateSha256,clock:packet.timesSha256,modes:E,rows:7,order:O,shard,lo,hi,computed}")
    with tempfile.NamedTemporaryFile(suffix='.mjs',dir=here,mode='w') as f:
        f.write(raw);f.flush()
        subprocess.run(['node','--max-old-space-size=5500',f.name,str(area),str(area),shard,'4'],check=True)
