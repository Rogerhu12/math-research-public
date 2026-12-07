import {readFileSync,writeFileSync} from 'node:fs';
import {ONE,I,U,Z,min,max,fromFloat,add,sub,neg,mul,div,sq,sqrt,exp,scale,abs,hull,jets,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
import {physicalRadiusOracle} from './2026-12-06-e68bc6c3-R487-low-schur-physical-radius-oracle.mjs';
const sym=x=>[-abs(x),abs(x)];
function curvatureCells(data){
 const amp=directedR487Metric(data,{eta:0,lambda:0,order:3}),cn=amp.charts, L=I(1/64),R=I(1/16),w2=sub(R,L);
 const J=jets(3),half=I(.5),H=(a,b)=>a.map((w,i)=>hull(w,b[i])),ZJ=J.c(Z),
   ip=(a,b)=>[a[0]>b[0]?a[0]:b[0],a[1]<b[1]?a[1]:b[1]];
 function st(x,l,r){
  const len=sub(r,l), y=div(sub(x,l),len);if(y[1]<=0n)return ZJ;if(y[0]>=ONE)return J.c(U);
  const dl=I(1/64),dr=I(63/64),candidates=[];
  if(y[0]<=dl[1])candidates.push([sym(I('1e-27')),sym(I('1e-23')),sym(I('1e-19')),sym(I('1e-13'))]);
  if(y[1]>=dr[0])candidates.push([add(U,sym(I('1e-27'))),sym(I('1e-23')),sym(I('1e-19')),sym(I('1e-13'))]);
  if(y[1]>=dl[0]&&y[0]<=dr[1]){
   const t=ip(y,[dl[0],dr[1]]), iy=div(U,t),ck=div(U,sub(U,t)),e=sub(ck,iy);
   const logistic=t=>t<=0n?div(exp([t,t]),add(U,exp([t,t]))):div(U,add(U,exp([-t,-t])));const p=[logistic(e[0])[0],logistic(e[1])[1]];
   const p1=add(sq(iy),sq(ck)),p2=scale(sub(mul(sq(ck),ck),mul(sq(iy),iy)),2);
   const pp=ip(mul(p,sub(U,p)),[0n,I('.25')[1]]),w=sub(U,scale(p,2)),p3=scale(add(sq(sq(iy)),sq(sq(ck))),6);
   const third=mul(pp,add(p3,add(scale(mul(w,mul(p1,p2)),3),mul(add(sub(U,scale(p,6)),scale(sq(p),6)),mul(sq(p1),p1)))));
   candidates.push([p,mul(pp,p1),scale(mul(pp,add(p2,mul(w,sq(p1)))),1,2),scale(third,1,6)]);
  }
  const a=candidates.reduce(H);return [a[0],div(a[1],len),div(a[2],sq(len)),div(a[3],mul(len,sq(len)))];
 }
 function chi(x,c,r){ const edge=I('.995'),y=div(sub(x,c),r),candidates=[];
  if(y[1]<=-ONE||y[0]>=ONE)return ZJ;
  if(y[0]<-edge[0]||y[1]>edge[0])candidates.push([sym(I('1e-35')),sym(I('1e-29')),sym(I('1e-23')),div(sym(I('1e-21')),sq(sq(r)))]);
  if(y[1]>=-edge[1]&&y[0]<=edge[1]){
   const t=ip(y,[-edge[1],edge[1]]),h=div(U,sub(U,sq(t))),ee=exp(sub(U,h)),
    l1=scale(mul(t,sq(h)),-2),l2=scale(mul(add(U,scale(sq(t),3)),mul(sq(h),h)),-2),
    l3=scale(mul(mul(t,add(U,sq(t))),sq(sq(h))),-24);
   const l4=scale(mul(add(U,add(scale(sq(t),10),scale(sq(sq(t)),5))),mul(sq(sq(h)),h)),-24);
   const fourth=mul(ee,add(l4,add(scale(mul(l1,l3),4),add(scale(sq(l2),3),add(scale(mul(sq(l1),l2),6),sq(sq(l1)))))));
   candidates.push([div(mul(ee,l1),r),div(mul(ee,add(l2,sq(l1))),sq(r)),div(mul(ee,add(l3,add(scale(mul(l1,l2),3),mul(sq(l1),l1)))),scale(mul(sq(r),r),2)),div(fourth,scale(sq(sq(r)),6))]);
  }return candidates.reduce(H);
 }
 function chart(x,ch){
  const vs=[];
  function poly(i,l){const p=ch.polys[i],q=J.variable(div(sub(l,p.t),p.h),div(U,p.h));let f=J.c(p.c[3]);for(let j=2;j>=0;j--)f=J.add(J.mul(q,f),J.c(p.c[j]));return f;}
  for(const pp of ch.pieces){
   if(pp.r&&x[0]>pp.r[1]||pp.l&&x[1]<pp.l[0])continue;
   const xx=ip(x,[pp.l?.[0]??x[0],pp.r?.[1]??x[1]]);
   if(pp.kind==='poly')vs.push(poly(pp.i,xx));
   else if(pp.kind==='blend'&&pp.i>0&&pp.i<ch.n){let a=poly(pp.i-1,xx),L=ch.polys[pp.i-1],R=ch.polys[pp.i],y=J.variable(sub(xx,R.t),U),second=sub(div(R.c[2],sq(R.h)),div(add(L.c[2],scale(L.c[3],3)),sq(L.h))),third=sub(div(R.c[3],mul(sq(R.h),R.h)),div(L.c[3],mul(sq(L.h),L.h)));const diff=J.mul(J.mul(y,y),J.add(J.c(second),J.scale(y,third)));vs.push(J.add(a,J.mul(st(xx,pp.l,pp.r),diff)));}
   else throw Error('outside physical negative bridge');
  }if(x[1]>=ch.B[0][0])throw Error('overlaps positive correction');return vs.reduce(H);
 }
 const gam=fromFloat(.000004061398403453756),lm=fromFloat(6.581255954053919e-7),pc=fromFloat(.8505963599276036),pr=fromFloat(.717374442700289);
 return function(left,right){
   const x=sub([fromFloat(left)[0],fromFloat(right)[1]],amp.southJoin);
   const col=J.scale(J.mul(st(x,L,R),J.sub(chart(x,cn[2]),chart(x,cn[1]))),I(16384));
   const u=J.add(J.add(chart(x,cn[0]),J.scale(col,gam)),J.scale(chi(x,pc,pr),lm));
   return {l:left,r:right,u:toFloat(u[0]),k:toFloat(scale(u[1],-1)),kp:toFloat(scale(u[2],-2)),kpp:toFloat(scale(u[3],-6)),eta:[toFloat(col[0]),toFloat(col[1]),toFloat(scale(col[2],2))]};
 };
}

function improved(data){
 const get=curvatureCells(data), inter=x=>[fromFloat(x[0])[0],fromFloat(x[1])[1]], prices=[[4.692,6.21],[4.7115,6.1909],[4.752,6.15],[4.8,6.1],[4.9,6.0]];
 const stops=Array.from(new Set(prices.flat())).sort((a,b)=>a-b), pieces=[],memo=new Map;
 function vals(l,r){let a=get(l,r),q=neg(inter(a.k)),p=neg(inter(a.kp)),pp=neg(inter(a.kpp));if(q[0]<=0n)return null;const z=sqrt(q),s=div(p,scale(mul(q,z),8)),sp=div(sub(pp,scale(div(sq(p),q),3,2)),scale(mul(q,z),8));return {q,p,s,sp};}
 function face(x){let a=memo.get(x);if(!a){a=vals(x,x);memo.set(x,a);}return a;}
 let maxDepth=0;
 for(let i=0;i+1<stops.length;i++){
 let l=stops[i],r=stops[i+1],su=Z,n=0,nmono=0,unresolved=Z,svmax=0n;
 function go(a,b,d){maxDepth=Math.max(d,maxDepth);const v=vals(a,b),dt=sub(fromFloat(b),fromFloat(a));
 if(!v){if(d>36)throw Error('nonnegative k');const mid=(a+b)/2;go(a,mid,d+1);go(mid,b,d+1);return;}
 if(v.sp[0]*v.sp[1]>0n){let diff=sub(face(b).s,face(a).s);su=add(su,[0n,abs(diff)]);n++;nmono++;svmax=max(svmax,max(abs(face(a).s),abs(face(b).s)));return;}
 const fee=mul([0n,abs(v.sp)],dt);
 if(d<34 && fee[1]>I('.00001')[0]){const mid=(a+b)/2;go(a,mid,d+1);go(mid,b,d+1);return;}
 n++;su=add(su,fee);unresolved=add(unresolved,fee);svmax=max(svmax,abs(v.s));
 }
 const n0=Math.ceil((r-l)*1000);for(let k=0;k<n0;k++)go(l+(r-l)*k/n0,k+1===n0?r:l+(r-l)*(k+1)/n0,0);
 pieces.push({l,r,su,n,nmono,unresolved,svmax});}
 const table=prices.map(([l,r])=>{const x=pieces.filter(p=>p.l>=l&&p.r<=r);return {l,r,variation:toFloat(x.map(p=>p.su).reduce(add,Z))[1],maximum:toFloat([0n,x.map(p=>p.svmax).reduce(max,0n)])[1],unresolved:toFloat(x.map(p=>p.unresolved).reduce(add,Z))[1],leaves:x.reduce((s,p)=>s+p.n,0),monotone:x.reduce((s,p)=>s+p.nmono,0)};});
 return{table,maxDepth};
}
export {curvatureCells,improved};
function writeCells(data,times,out){
 const left=4.692,right=6.210, get=curvatureCells(data);
 const rad=physicalRadiusOracle(data,4.061398403453756e-6,6.581255954053919e-7);

 const endpoint = new Map();
 function radial(l,r){const c=get(l,r),v=a=>[fromFloat(a[0])[0],fromFloat(a[1])[1]],q=neg(v(c.k)),p=neg(v(c.kp)),pp=neg(v(c.kpp)),z=sqrt(q);return{q,s:div(p,scale(mul(q,z),8)),sp:div(sub(pp,scale(div(sq(p),q),3,2)),scale(mul(q,z),8))};}
 function face(t){if(!endpoint.has(t))endpoint.set(t,radial(t,t).s);return endpoint.get(t);}
 function charge(l,r){const a=radial(l,r),dt=sub(fromFloat(r),fromFloat(l)),e=mul([0n,abs(a.sp)],dt),s0=face(l),s1=face(r);
  if(a.sp[0]*a.sp[1]>0n)return {v:[0n,abs(sub(s1,s0))],m:max(abs(s0),abs(s1))};
  if(e[1]<I('.00001')[0]||r-l<1e-12)return {v:e,m:abs(a.s)};
  const t=(l+r)/2,A=charge(l,t),B=charge(t,r);return {v:add(A.v,B.v),m:max(A.m,B.m)};}

 const cuts=[left,4.7115,4.752,4.8,4.9,5.05,6,6.1,6.15,6.1909,right];
 const rows=[];for(let i=0;i+1<times.length;i++){
   const a=Math.max(left,times[i]),b=Math.min(right,times[i+1]);if(!(a<b))continue;
   const ns=[a,...cuts.filter(t=>a<t&&t<b),b];
   for(let k=1;k<ns.length;k++){const l=ns[k-1],r=ns[k];let kp=null,kpp=null,integ=Z;
    const nn=Math.ceil((r-l)*22000),interval=q=>[fromFloat(q[0])[0],fromFloat(q[1])[1]];
    const w=rad.atMaterial(l,r).w,ex=q=>[Number(q[0])*2**(-128)*(1-2e-14),Number(q[1])*2**(-128)*(1+2e-14)];
    let ulo=null,cv=null,varSum=Z,radMax=0n;
    for(let j=0;j<nn;j++){const t=j?l+(r-l)*j/nn:l,v=j+1===nn?r:l+(r-l)*(j+1)/nn,K=get(t,v);
     const sv=charge(t,v);varSum=add(varSum,sv.v);radMax=max(radMax,sv.m);
     const kk=interval(K.k),pp=interval(K.kp),p2=interval(K.kpp);
     kp=kp?hull(kp,pp):pp;kpp=kpp?hull(kpp,p2):p2;
     ulo=ulo?hull(ulo,interval(K.u)):interval(K.u);cv=cv?hull(cv,kk):kk;
    }
    if(cv[1]>=0n)throw Error('sign mismatch');rows.push({i,l,r,w:ex(w),u:toFloat(ulo),q:toFloat(neg(cv)),qp:toFloat(neg(kp)),qpp:toFloat(neg(kpp)),radMax:toFloat([0n,radMax])[1],radVar:toFloat(varSum)[1],radLeft:toFloat([0n,abs(face(l))])[1],radRight:toFloat([0n,abs(face(r))])[1]});
   }
  }
 if(rows[0].l!==left||rows.at(-1).r!==right||rows.some((r,i)=>i&&r.l!==rows[i-1].r))throw Error('gapped central metric');
 writeFileSync(out,JSON.stringify(rows));
}
if(process.argv[1]?.endsWith('R540-three-speed-curvature.mjs')){
 const data=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url)));
 if(process.argv[2]==='--variation')console.log(JSON.stringify(improved(data)));
 else writeCells(data,JSON.parse(readFileSync(process.argv[2])).times,process.argv[3]);
}