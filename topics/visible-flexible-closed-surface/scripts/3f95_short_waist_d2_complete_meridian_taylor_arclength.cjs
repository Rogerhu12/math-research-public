'use strict';
// Fourth-order Taylor remainder for the common physical meridian arclength.
// Each coefficient is for the scaled unit panel, hence integration divides
// the kth coefficient by k+1 before multiplying by the physical panel width.
function algebra(a,n){
 const {rational:F,add,sub,mul,div,sqrt,z}=a;
 const c=v=>[v,...Array(n).fill(z)],q=(p,d=1)=>c(F(p,d)),sc=(p,v)=>p.map(x=>mul(x,v)),
   plus=(p,q)=>p.map((z,i)=>add(z,q[i])),minus=(p,q)=>p.map((z,i)=>sub(z,q[i])),
   prod=(p,q)=>Array.from({length:n+1},(_,i)=>{let v=z;for(let j=0;j<=i;j++)v=add(v,mul(p[j],q[i-j]));return v;});
 const pow=(p,k)=>{let v=q(1);for(let j=0;j<k;j++)v=prod(v,p);return v;};
 const root=p=>{const v=[sqrt(p[0])];for(let i=1;i<=n;i++){let r=p[i];for(let j=1;j<i;j++)r=sub(r,mul(v[j],v[i-j]));v.push(div(r,add(v[0],v[0])));}return v;};
 return {c,q,sc,plus,minus,prod,pow,root};
}
function speed(a,j,x,h,early,n,P){
 const {rational:F,add,sub,mul,div,z,one}=a,{c,q,sc,plus,minus,prod,pow,root}=algebra(a,n);
 const amp=mul(mul(F(28,25),F(28,25)),mul(F(28,25),F(28,25))),ep=F(1,320000);
 if(j===4){
   if(early)return q(3,25);
   const X=c(x);if(n)X[1]=h;const y=minus(sc(X,F(6,5)),q(1,5));
   const aa=mul(amp,F(28,75)),bb=mul(F(3),amp),cc=mul(F(120,7),amp);
   const k3=add(sub(mul(F(10),aa),mul(F(2,5),bb)),mul(F(1,200),cc)),
     k4=sub(add(mul(F(-15),aa),mul(F(7,10),bb)),mul(F(1,100),cc)),
     k5=add(sub(mul(F(6),aa),mul(F(3,10),bb)),mul(F(1,200),cc));
   const tail=plus(c(mul(F(4),k4)),sc(y,mul(F(5),k5)));
   const Cr=sc(prod(pow(y,2),plus(c(mul(F(3),k3)),prod(y,tail))),F(10));
   return sc(root(plus(q(1),sc(pow(Cr,2),ep))),F(3,25));
 }
 const v=j===3?sub(one,x):x,dv=j===3?sub(z,h):h,J=a.jets(v,dv,early,n);
 let rv=J.rv;
 if(j===3){
  // The outer and inner radii share y(v). Recover its derivative directly
  // to avoid division by a radius derivative that vanishes near the equator.
  const V=c(v);if(n)V[1]=dv;
  const den=root(minus(q(2),pow(V,2))),y=prod(V,den);
  const numer=sc(minus(q(1),pow(V,2)),F(2)),yp=[];
  for(let i=0;i<=n;i++){let s=numer[i];for(let k=1;k<=i;k++)s=sub(s,mul(den[k],yp[i-k]));yp.push(div(s,den[0]));}
  rv=prod(plus(q(-3,4),sc(pow(y,5),F(6,5))),yp);
 }
 let E=plus(pow(rv,2),sc(pow(J.Fv,2),F(25,16)));
 if(j===5){
   const Bt=sc(prod(J.Fv,P),mul(F(-5,4),amp)),Ct=sc(prod(rv,P),mul(F(3),amp));
   E=plus(E,sc(plus(sc(pow(Bt,2),F(10)),pow(Ct,2)),ep));
 }
 return root(E);
}
function integratedCoefficients(a,j,left,right,early,P,S,n=4,keep=null){
 const {rational:F,add,sub,mul,div,max,mag,z,one}=a,h=sub(right,left),cell=[left[0],right[1]];
 let at,all;
 if(j===5){
   const J=a.jets(left,h,early,n-1),W=a.jets(cell,h,early,n),B=div(S,J.F[0]);
   const weight=mul(h,[0n,mag(W.A[0])]),cap=div([0n,max(mag(P),mag(B))],sub(one,weight))[1],err=mul(weight,[cap,cap])[1];
   const ph=[P[0]-err,P[1]+err],bh=[a.min(B[0],ph[0]),max(B[1],ph[1])];
   const low=a.derivatives(J,P,S,h,n-1),whole=a.derivatives(W,ph,mul(W.F[0],bh),h,n);
   at=low[0];all=whole[0];
   if(keep)for(let i=0;i<2;i++)keep.push([...low[i],whole[i][n]].map(to112));
 }
 const w=speed(a,j,left,h,early,n-1,at),rem=speed(a,j,cell,h,early,n,all)[n];
 return [...w,rem].map((q,k)=>mul(h,div(q,F(k+1))));
}
function integrate(a,j,l,r,early,P,S,n=4){return integratedCoefficients(a,j,l,r,early,P,S,n).reduce(a.add,a.z);}
const to112=x=>[x[0]>>288n,-((-x[1])>>288n)],to400=x=>x.map(v=>v<<288n);
function integrator(a,advance,transport,order=7){
 const {rational:F,add,sub,mul,div,z,one,mag,SCALE}=a;
 const end=F(1,1n<<45n),J=a.jets([0n,end[1]],z,true,0),
  le=mul(end,[0n,mag(J.A[0])]),er=div(le,sub(one,le))[1];
 const start=mul(end,speed(a,5,[0n,end[1]],z,true,0,[[SCALE-er,SCALE+er]])[0]);
 let sum=start,recent=null,parts=[{left:to112(z),right:to112(end),prefix:to112(z),coeff:[to112(start)]}],stored=[];
 const next=transport(a,(aa,l,r,P,S,early,nn)=>{
   const state=l[0]>=SCALE/1024n?[]:null,coeff=integratedCoefficients(a,5,l,r,early,P,S,4,state);
   parts.push({left:to112(l),right:to112(r),prefix:to112(sum),coeff:coeff.map(to112),state});
   sum=add(sum,coeff.reduce(add,z));return advance(aa,l,r,P,S,early,nn);
 },order);
 function endpoint(...args){const s=next(...args);recent=to112(sum);stored=parts;parts=[];sum=z;return s;}
 endpoint.integral=(j,left,right,early)=>{
   if(j===5){if(!recent)throw Error('missing outer arclength increment');const q=recent;recent=null;return q;}
   const cs=integratedCoefficients(a,j,to400(left),to400(right),early);
   stored=[{left,right,prefix:to112(z),coeff:cs.map(to112)}];return to112(cs.reduce(add,z));
 };
 endpoint.parts=()=>stored;return endpoint;
}
function augmented(base,raw){
 const where='const qn=add(q,increment);';
 const old=base.augmented(raw);if(old.split(where).length!==2)throw Error('invalid common meridian source');
 const lookup='qr=[low>qr[0]?low:qr[0],high<qr[1]?high:qr[1]];';
 const head='result[j-3].push({x,h,a,q,qn,...m,';
 const evaluate=`function clippedFraction(p,t){
   const v=div(sub(t,p.left),sub(p.right,p.left)),clamp=x=>x<0n?0n:x>S?S:x;return [clamp(v[0]),clamp(v[1])];
 }
 function tighterState(cell,j,t){
   const old=[cell.PS,cell.BS];if(j!==5||!cell.arc)return old;
   let both=null;
   for(const p of cell.arc){
     const x=[p.left[0]>t[0]?p.left[0]:t[0],p.right[1]<t[1]?p.right[1]:t[1]];
     if(x[0]>x[1])continue;if(!p.state)return old;
     const theta=clippedFraction(p,x),v=p.state.map(c=>c.reduceRight((s,k)=>add(k,mul(theta,s)),zero));
     const f=parts(x,cell.first).F;if(f[0]<=0n)return old;v[1]=div(v[1],f);
     both=both?both.map((z,i)=>trim(z,v[i])):v;
   }
   if(!both)return old;
   return both.map((z,i)=>{const lo=z[0]>old[i][0]?z[0]:old[i][0],hi=z[1]<old[i][1]?z[1]:old[i][1];
     if(lo>hi)throw Error('disjoint Volterra state polynomials');return [lo,hi];});
 }
 function partial(cell,t){
   let result=null;
   for(const p of cell.arc){
     if(p.right[1]<t[0]||p.left[0]>t[1])continue;
     const theta=clippedFraction(p,t);
     const distance=add(p.prefix,mul(theta,p.coeff.reduceRight((n,k)=>add(k,mul(theta,n)),zero)));
     result=result?trim(result,distance):distance;
   }
   return result&&add(cell.q,result);
 }`;
 if(old.split(head).length!==2||old.split(lookup).length!==2)throw Error('different reference lookup layout');
 return old.replace(head,'result[j-3].push({x,h,a,q,qn,arc:endpoint?.parts?.(),...m,')
 .replace('function lookup(tab,j,t0,t1)',evaluate+'\nfunction lookup(tab,j,t0,t1)')
 .replace("if(tab.pointwise==='whole-cell'){","if(tab.pointwise==='whole-cell'||(tab.pointwise&&leftHasArc())){")
 .replace("const a=edge(l);let f=cells[a];","const a=edge(l);const leftHasArc=()=>!!cells[a].arc;let f=cells[a];")
 .replace("const z=metric(j,piece,cell.first,cell.PS,cell.BS);","const z=metric(j,piece,cell.first,...tighterState(cell,j,piece));")
 .replace(lookup,lookup+`if(left.arc && right.arc){
    const vl=partial(left,l),vr=partial(right,r);
    if(vl&&vl[0]>qr[0])qr[0]=vl[0];if(vr&&vr[1]<qr[1])qr[1]=vr[1];
   }`)
 .replace(where,`if(endpoint && endpoint.integral){
       const ix=endpoint.integral(j,a,b,first);increment=[ix[0]>increment[0]?ix[0]:increment[0],ix[1]<increment[1]?ix[1]:increment[1]];
       if(increment[0]>increment[1])throw Error("disjoint arclength quadratures");
     }\n     `+where);
}
module.exports={algebra,speed,integratedCoefficients,integrate,integrator,augmented};
function install(steps){
 if(!Number.isSafeInteger(steps)||steps<64||steps>8192)throw Error('invalid arclength resolution');
 const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),vm=require('node:vm');
 const name='3f95_short_waist_d2_complete_meridian_reference.cjs',raw=fs.readFileSync(path.join(__dirname,name));
 const blob=crypto.createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex');
 if(blob!=='210b0154e9ac4661572d6ecd664c45aa828730c7')throw Error('different 112-bit source');
 const base=require('./3f95_short_waist_d2_meridian_taylor_reference.cjs'),t=base.load(),m={exports:{}};
 new vm.Script('(function(require,module){'+augmented(base,raw.toString('utf8'))+'\n})').runInThisContext()(require,m);
 const ref=require('./'+name),ordinary=ref.table,cache=new Map();
 ref.table=(end,n,correlated,pointwise,...args)=>{
   if(end!==1||n!==steps||!correlated||!pointwise)return ordinary(end,n,correlated,pointwise,...args);
   const k=String(pointwise);
   if(!cache.has(k))cache.set(k,m.exports.table(1,n,true,pointwise,integrator(t.a,t.advance,base.transport)));
   return cache.get(k);
 };
 ref.lookup=(tab,...args)=>m.exports.lookup(tab,...args);
 return ref;
}
module.exports.install=install;
if(require.main!==module&&Number(process.env.R395_TAYLOR_ARC)>0)install(Number(process.env.R395_TAYLOR_ARC));
if(require.main===module){
 const n=Number(process.argv[2]??256),ref=install(n),out=ref.table(1,n,true,true);
 console.log(JSON.stringify({n,Q:ref.asNumber(out.Q),chartEnds:out.cells.map(r=>ref.asNumber(r.at(-1).qn))}));
}
