import {readFileSync,writeFileSync} from 'node:fs';
import {I,U,Z,ONE,fromFloat,sub,add,scale,mul,div,neg,exp,log,sq,abs,hull,sym,jets,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
function generateAlignedCaps(data,old,opt={}){
 const et=I(opt.eta??'1.879e-10')[1],g=I('1.235'),
 ms=[old.eta,0,1].map(eta=>directedR487Metric(data,{eta,lambda:old.lambdaMetric,order:8}));
 return old.roots.map((rr,j)=>{
  const t=[BigInt(rr.lowerQ160),BigInt(rr.upperQ160)],orientation=j?-1:1,
   shift=[0n,I(j?(opt.northShift??'3.691727e-10'):(opt.southShift??'2.031946e-11'))[1]],
   logwBound=scale(I(j?'.40':'.05'),1),hull=(a,b)=>[a[0]<b[0]?a[0]:b[0],a[1]>b[1]?a[1]:b[1]],
   w0=j?[I('1.5927925183504474')[0],I('1.5927925183504532')[1]]:[I('1.0019709582258167')[0],I('1.0019709582258176')[1]];
  function val(box){
   const [m,l,r]=ms.map(model=>{const x=sub(box,model.southJoin);let m=model.evaluate(x,U,x);if(abs(m.kError)||abs(m.uError))throw Error('unresolved flat germ');return m;});
   const dk=m.k.map((v,k)=>sub(r.k[k],l.k[k])),du=m.u.map((v,k)=>sub(r.u[k],l.u[k]));
   return {m,dk,du,newK:m.k.map((v,k)=>add(v,mul([-et,et],dk[k]))),newU:m.u.map((v,k)=>add(v,mul([-et,et],du[k])))};
  }
  let kcache=null,dcache=null;
  const out=[],maxu=logwBound; // natural material-time derivatives below
  for(let n=0;n<=180;n++){
   const ta=mul(I('.000005'),I(n)),tb=mul(I('.000005'),I(n+1));
   const move=hull(t,add(t,scale(tb,orientation))),box=[move[0]-shift[1]-4n,move[1]+shift[1]+4n];
   const newsl=hull(add(t,scale(ta,orientation)),add(t,scale(tb,orientation)));const narrow=[newsl[0]-shift[1]-4n,newsl[1]+shift[1]+4n],v=val(narrow);
   const u=v.m.u; if(abs(v.newU[0])>abs(maxu))throw Error('log radius derivative bound');
   const kk=v.m.k,ek=kk.map((s,h)=>add(mul([-et,et],v.dk[h]),h+1<kk.length?scale(mul(sym(shift),v.m.k[h+1]),h+1):Z));
   const eu=u.map((s,h)=>add(mul([-et,et],v.du[h]),h+1<u.length?scale(mul(sym(shift),u[h+1]),h+1):Z));
   const kc=kk.slice(1,5).map((v,i)=>scale(v,-(orientation**(i+1))));
   const dc=ek.slice(1,5).map((v,i)=>scale(v,-(orientation**(i+1))));
   kcache=kcache?kcache.map((v,i)=>hull(v,kc[i])):kc;dcache=dcache?dcache.map((v,i)=>hull(v,dc[i])):dc;
   const us=u.slice(0,3),ks=kk.slice(0,3);
   out.push({t:[toFloat(ta)[0],toFloat(tb)[1]],kap:kcache.map(toFloat),deltaKap:dcache.map(toFloat),
    k:ks.map(toFloat),u:us.map(toFloat),deltaK:ek.slice(0,3).map(toFloat),deltaU:eu.slice(0,3).map(toFloat),
    w:toFloat(mul(w0,exp(sym(mul(maxu,tb))))),rootShift:toFloat(shift)[1],root:toFloat(t),
    dlogW:toFloat(add(mul(g,[0n,et]),mul(maxu,shift)))[1]});
  }return out;
 });
}
function amplitudeCells(data,order=2){
 if(order!==2&&order!==3&&order!==4)throw Error("radial derivative order");
 const amp=directedR487Metric(data,{eta:0,lambda:0,order:2}),cn=amp.charts, L=I(1/64),R=I(1/16),w2=sub(R,L);
 const J=jets(order),half=I(.5),H=(a,b)=>a.slice(0,Math.min(a.length,b.length)).map((w,i)=>hull(w,b[i])),ZJ=J.c(Z),
   ip=(a,b)=>[a[0]>b[0]?a[0]:b[0],a[1]<b[1]?a[1]:b[1]];
 function st(x,l,r){
  const len=sub(r,l), y=div(sub(x,l),len);if(y[1]<=0n)return ZJ;if(y[0]>=ONE)return J.c(U);
  const dl=I(1/64),dr=I(63/64),candidates=[];
  if(y[0]<=dl[1])candidates.push([sym(I('1e-27')),sym(I('1e-23')),sym(I('1e-19')),sym(I('1e-15')),sym(I('1e-6'))]);
  if(y[1]>=dr[0])candidates.push([add(U,sym(I('1e-27'))),sym(I('1e-23')),sym(I('1e-19')),sym(I('1e-15')),sym(I('1e-6'))]);
  if(y[1]>=dl[0]&&y[0]<=dr[1]){
   const t=ip(y,[dl[0],dr[1]]), iy=div(U,t),ck=div(U,sub(U,t)),e=sub(ck,iy);
   const logistic=t=>t<=0n?div(exp([t,t]),add(U,exp([t,t]))):div(U,add(U,exp([-t,-t])));const p=[logistic(e[0])[0],logistic(e[1])[1]];
   const p1=add(sq(iy),sq(ck)),p2=scale(sub(mul(sq(ck),ck),mul(sq(iy),iy)),2);
   const pp=ip(mul(p,sub(U,p)),[0n,I('.25')[1]]),b=sub(U,scale(p,2)),p3=scale(add(sq(sq(iy)),sq(sq(ck))),6),pu3=add(p3,add(scale(mul(b,mul(p1,p2)),3),mul(sub(sq(b),scale(pp,2)),mul(sq(p1),p1))));candidates.push([p,mul(pp,p1),scale(mul(pp,add(p2,mul(b,sq(p1)))),1,2),scale(mul(pp,pu3),1,6)]);
  }
  if(order===4 && y[1]>=dl[0] && y[0]<=dr[1]){
   const t=ip(y,[dl[0],dr[1]]),P=candidates.at(-1),r=J.variable(t,U);
   const ej=J.sub(J.inv(J.sub(J.c(U),r)),J.inv(r));
   const PJ=[...P,Z],pp=J.mul(PJ,J.sub(J.c(U),PJ));let last=Z;
   for(let a=0;a<4;a++)last=add(last,scale(mul(ej[a+1],pp[3-a]),a+1));
   P.push(scale(last,1,4));
  }
  const a=candidates.reduce(H);const out=[a[0],div(a[1],len),div(a[2],sq(len)),div(a[3],mul(sq(len),len))];
  if(order===4)out.push(div(a[4],sq(sq(len))));return out.slice(0,order+1);
 }
 function chi(x,c,r){ const edge=I('.995'),y=div(sub(x,c),r),candidates=[];
  if(y[1]<=-ONE||y[0]>=ONE)return ZJ;
  if(y[0]<-edge[0]||y[1]>edge[0])candidates.push([sym(I('1e-35')),sym(I('1e-29')),sym(I('1e-23')),sym(I('1e-17')),sym(I('1e-12'))]);
  if(y[1]>=-edge[1]&&y[0]<=edge[1]){
   const t=ip(y,[-edge[1],edge[1]]),h=div(U,sub(U,sq(t))),ee=exp(sub(U,h)),
    l1=scale(mul(t,sq(h)),-2),l2=scale(mul(add(U,scale(sq(t),3)),mul(sq(h),h)),-2),
    l3=scale(mul(mul(t,add(U,sq(t))),sq(sq(h))),-24), l4=scale(mul(add(U,add(scale(sq(t),10),scale(sq(sq(t)),5))),mul(sq(sq(h)),h)),-24),f4=add(l4,add(scale(mul(l1,l3),4),add(scale(sq(l2),3),add(scale(mul(sq(l1),l2),6),sq(sq(l1))))));
   candidates.push([div(mul(ee,l1),r),div(mul(ee,add(l2,sq(l1))),sq(r)),div(mul(ee,add(l3,add(scale(mul(l1,l2),3),mul(sq(l1),l1)))),scale(mul(sq(r),r),2)),div(mul(ee,f4),scale(sq(sq(r)),6))]);
   if(order===4){
    const F=jets(5),v=F.variable(t,U),a=F.exp(F.sub(F.c(U),F.inv(F.sub(F.c(U),F.mul(v,v)))));
    candidates.at(-1).push(div(scale(a[5],5),mul(sq(sq(r)),r)));
   }
  }return candidates.reduce(H).slice(0,order+1);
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
   const eta=[toFloat(col[0]),toFloat(col[1]),toFloat(scale(col[2],2))];
   const out={l:left,r:right,u:toFloat(u[0]),k:toFloat(scale(u[1],-1)),kp:toFloat(scale(u[2],-2)),eta};
   if(order>=3){out.kpp=toFloat(scale(u[3],-6));eta.push(toFloat(scale(col[3],6)));}
   if(order===4){out.kppp=toFloat(scale(u[4],-24));eta.push(toFloat(scale(col[4],24)));}
   return out;
 };
}

function makeExteriorGrid(data,start,end,groups,seedW){
 const get=amplitudeCells(data);const cuts=[start,end,...groups.filter(t=>t>start&&t<end)];
 const rows=[];let time=start,lw=log(seedW);
 const next=(l,r,depth)=>{
  if(depth>35)throw Error('excess split');if(r-l>.00025){let m=(l+r)/2;next(l,m,depth+1);next(m,r,depth+1);return;}
  let a;try{a=get(l,r);}catch(e){let m=(l+r)/2;next(l,m,depth+1);next(m,r,depth+1);return;}
  if(a.k[1]>=0){let m=(l+r)/2;next(l,m,depth+1);next(m,r,depth+1);return;}
  if(time!==l)throw Error('discontinuous arc');const dt=sub(fromFloat(r),fromFloat(l)),u=[fromFloat(a.u[0])[0],fromFloat(a.u[1])[1]];
  a.w=toFloat(exp(add(lw,mul([0n,dt[1]],u))));lw=add(lw,mul(dt,u));time=r;rows.push(a);
 };
 const ts=4.671418214845624,tn=6.230920331077978;
 for(let t=.0009;t<.04;t*=1.035){if(ts+t>start&&ts+t<end)cuts.push(ts+t);if(tn-t>start&&tn-t<end)cuts.push(tn-t);}
 const c=[...new Set(cuts)].sort((a,b)=>a-b);for(let i=0;i+1<c.length;i++)next(c[i],c[i+1],0);return rows;
}
function exteriorBound(rows,groups,data,nearCatalog){
 const abs=r=>Math.max(-r[0],r[1]);const amounts=Array(6).fill(0),byZone=[],extra=1.0000000005;
 let jg=0;
 for(const r of rows){const l=r.l,h=r.r,ts=4.671418214845624,tn=6.230920331077978;
  while(jg+1<groups.length && l>=groups[jg+1])jg++;if(h>groups[jg+1])throw Error('straddles field interval');
  const z=data[jg].map(q=>q*extra+1e-16),[v,vp,va,vX,vM,vC]=z; const wlo=r.w[0],whi=r.w[1],slope=abs(r.u);
  const active=h>tn-.018066407&&l<tn-.000976561,amp=5.435e-7,eta=1.879e-10,du=eta*abs(r.eta[0]),dk=eta*abs(r.eta[1]),dkp=eta*abs(r.eta[2]);
  const gg=active?amp/4096:0,gu=active?amp/64:0,gk=active?amp:0,gkp=active?amp*2*5.91*2048:0,sig=1.235*eta;
  const q=-r.k[1]-dk-gk-1e-12,qmax=-r.k[0]+dk+gk+1e-12,j=abs(r.kp)+dkp+gkp+1e-12;
  if(!(q>0))throw Error('metric sign');
  const w=whi*(1+2*(gg+sig)),wl=wlo*(1-2*(gg+sig)),u=slope+du+gu,f=1+5*sig;
  const local=nearCatalog?.(r)??{},C=local.C??7.56,X=local.X??8.17,M=local.M??1.16,cm=local.cm??.386,W=local.W??.629,Wt=local.Wt??7.03,pp=local.p??1.514,aa=local.a??.515,P=pp*w,A=aa*w;
  const DC=vC*f+du*(P+vp*w)/wl**2+2*sig*(C+1)+1e-16,DX=vX*f+du*(P+vp*w)/wl**2+2*sig*(X+1)+1e-16,DM=vM*f+du*(A+va*w)/wl**2+2*sig*M+1e-16;
  const DW=2*v+2*(pp*vp+aa*va)*f+2*sig*(pp*pp+aa*aa),Dde=C*DX+X*DC+2*M*DM,det=qmax*Wt/wl**2+.0004;
  const Q=w*C/Math.sqrt(W),Qlo=wl*cm/Math.sqrt(Wt),G=u+2*P*(qmax/wl**2+.0004/W)/cm,ell=2*(P*M+A*C)/W;
  const DQ=w/Math.sqrt(W)*(DC+C*(sig+DW/(2*W))),DG=du+2*(vp*w*det+P*Dde)/(W*cm)+(G+u)*(DW/W+DC/cm);
  const DL=2*(vp*w*M+P*DM+va*w*C+A*DC)/W+ell*DW/W;
  const qmean=Math.min(Q,1.008*Math.exp(8.51*(h-ts+4e-10)),.921*Math.exp(8.51*(tn-l+4e-10)))*1.0000000001;const ca=qmean/32,cb=qmean*G/8,cc=qmean*G**2/8+3*w**3*det/(2*W**1.5),cd=w/(2*Math.sqrt(W))+ell**2/(8*Qlo);
  const meanDQ=w*DC/Math.sqrt(W)+qmean*(sig+DW/(2*W)),Tmag=qmax/wl**2+.0004/W,deltaT=(Dde+Tmag*DW)/W;
  const pe=w*P*Tmag/Math.sqrt(W),dpe=w/Math.sqrt(W)*(vp*w*Tmag+P*deltaT+P*Tmag*(sig+.5*DW/W)),dca=meanDQ/32,dcb=(du*qmean+u*meanDQ+2*dpe)/8;
  const cubic=w*P**2*Tmag**2/(Math.sqrt(W)*cm),dcubic=w/(Math.sqrt(W)*cm)*(2*P*vp*w*Tmag**2+2*P**2*Tmag*deltaT)+cubic*(sig+.5*DW/W+DC/cm);
  const dcc=(2*u*du*qmean+u*u*meanDQ+4*du*pe+4*u*dpe+4*dcubic)/8+3*w**3/(2*Math.sqrt(W))*(deltaT+Tmag*(3*sig+.5*DW/W));
  const mot=P**2*M**2/cm+2*P*M*A+C*A*A;const dmot=2*P*M/cm*(M*vp*w+P*DM)+(P*M/cm)**2*DC+2*((vp*w*M+P*DM)*A+P*M*va*w)+DC*A*A+2*C*A*va*w;const dcd=w/(2*Math.sqrt(W))*(sig+DW/(2*W))+(dmot+mot*(sig+1.5*DW/W))/(2*wl*W**1.5);
  const qq=2.5*ca*j*j/q**3.5+1.5*cb*j/q**2.5+.5*cc/q**1.5+.5*cd/Math.sqrt(q),kk=2*ca*j/q**2.5+cb/q**1.5;
  const piece=[qq*dk,kk*dkp,dca*j*j/q**2.5,dcb*j/q**1.5,dcc/Math.sqrt(q),dcd*Math.sqrt(qmax)].map(x=>extra*(h-l)*x/9.42477796076937+1e-19);
  const g=l-ts<.015?0:tn-h<.015?2:1;if(!byZone[g])byZone[g]=Array(6).fill(0);
  for(let n=0;n<6;n++){byZone[g][n]+=piece[n];amounts[n]+=piece[n];}
 }return {amounts:amounts.map(x=>x*extra),byZone,upper:amounts.reduce((a,b)=>a+b,0)*extra};}
function main(){
 const dir=process.argv[2],read=n=>JSON.parse(readFileSync(new URL(n,import.meta.url),'utf8'));
 const data=read('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),old=read('2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json');
 const local=generateAlignedCaps(data,old);writeFileSync(dir+'/aligned-collars.json',JSON.stringify(local));
 if(process.argv[3]==='--collars-only')return;
 const z=JSON.parse(readFileSync(dir+'/actual-rows.json','utf8')),rootS=4.671418214845624,rootN=6.230920331077978;
 const rows=makeExteriorGrid(data,rootS+.0009,rootN-.0009,z.groups,[I('1.0019709')[0],I('1.00202')[1]]),get=amplitudeCells(data),fine=[];
 const processCell=(l,h,wr,level)=>{
  if(level>24)throw Error('excess subdivision');
  const r=get(l,h),mid=(l+h)/2,split= -r.k[1]<=0 || r.kp[1]-r.kp[0]>.8+Math.min(...r.kp.map(Math.abs)) || r.eta[2][1]-r.eta[2][0]>2000+2*Math.min(...r.eta[2].map(Math.abs)) || r.eta[1][1]-r.eta[1][0]>12+Math.min(...r.eta[1].map(Math.abs));
  if(split){processCell(l,mid,wr,level+1);processCell(mid,h,wr,level+1);}else{r.w=wr;fine.push(r);}
 };
 for(const row of rows)processCell(row.l,row.r,row.w,0);
 const report={closedPanels:fine.length,...exteriorBound(fine,z.groups,z.rows)};
 writeFileSync(dir+'/exterior-result.json',JSON.stringify(report));console.log('R549_EXTERIOR',JSON.stringify(report));
}
export {amplitudeCells,generateAlignedCaps};
if(process.argv[1]?.endsWith('R549-projected-finite-part.mjs'))main();
