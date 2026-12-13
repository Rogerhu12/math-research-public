'use strict';
const w=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {deflatedCenterJet}=require('./r940_certify_two_disjoint_complete_material_meridians_and_two_compression_disks_on_the_same_rolling_screw.js');
const physical={"J":2674,"B":1483,"width":0,"h0":-245,"h1":1557,"C":-50,"C3":3,"D":117,"D2":30,"tilt":0,"L1":655,"L7":874,"LC":123,"LS":353};
function checkMother(){const {cfg}=w.certifiedBase();for(const [key,value] of Object.entries(physical))if(cfg[key]!==value)throw Error('unexpected physical coefficient '+key);}

function checkSecond(b,t,subdiv=8){
 const {I,Q,one,zero,add,sub,mul,neg,div,sq,scale,root,trig,pi}=b.g,{anchor,world,H,dt}=t,F=world.length,j=F/768,R=Q(87,100),a=Q(88,100),ell=Q(9,100),r2=sq(scale(R,2));
 if(!Number.isSafeInteger(j))throw Error('anchor off mesh');
 const plus=(x,y)=>x.map((v,i)=>add(v,y[i])),minus=(x,y)=>x.map((v,i)=>sub(v,y[i])),mulv=(c,x)=>x.map(v=>mul(c,v)),dot=(x,y)=>x.reduce((s,v,i)=>add(s,mul(v,y[i])),zero),n2=x=>x.reduce((s,v)=>add(s,sq(v)),zero),unit=x=>mulv(div(one,root(n2(x))),x),cross=(a,b)=>[sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))],hull=(a,b)=>a.map((x,i)=>[Math.min(x[0],b[i][0]),Math.max(x[1],b[i][1])]);
 const w0=scale(dt,j),d=b.analytic.evaluate(w0),gj=root(sub(sq(d.j),H.h2)),T=[zero,div(gj,d.j),div(H.h,d.j)],jet=deflatedCenterJet(b,w0,H,zero,-1);
 if(!jet)throw Error('deflation');
 const N=jet.normal,V=cross(N,T),dx=trig(mul(pi,Q(9,20)),true),dy=neg(trig(mul(pi,Q(9,20)),false)),D=plus(mulv(dx,T),mulv(dy,V)),E=cross(N,D),O=minus(anchor.v[0],mulv(a,N));
 function tangent(l){
  const {j,K}=b.analytic.evaluate(l),sa=trig(l,false),ca=trig(l,true),sh=trig(scale(l,.5),false),ch=trig(scale(l,.5),true),c2=trig(scale(l,2),true),Lp=add(add(mul(Q(655,2000),ch),mul(Q(6118,2000),mul(ch,mul(sq(sh),sq(sq(sh)))))),add(mul(Q(123,1000),sub(mul(ch,ca),scale(mul(sh,sa),.5))),mul(Q(706,1000),c2)));
  return [mul(j,Lp),root(K)];
 }
 const e=unit(tangent(w0)),D2=[dx,dy],W=[one,zero],q=neg(div(mul(H.om,mul(gj,N[0])),sq(d.j))),m=div(mul(H.om,H.h),sq(d.j)),lam=add(q,div(sq(m),q)),K=neg(div(sub(d.jpp,div(mul(d.jp,d.Kp),scale(d.K,2))),mul(d.j,d.K)));
 let minDet=Infinity,cone=Infinity;
 if(q[1]>=0)throw Error('q');
 for(const f of [false,true]){
  const l=div(add(f?zero:K,sq(m)),q),S=[dot([q,m],e),dot([m,l],e)],aa=sub(one,mul(sq(R),n2(S)));
  for(const sig of [-1,1]){
   for(const U of (f?[W,D2]:[D2]))for(const C of ([zero])){
    const beta=dot(e,U),kx=dot(S,U),cc=sub(one,mul(sq(R),sq(C))),bb=add(add(neg(beta),mul(mul(sq(R),C),kx)),mul(scale(R,sig),sub(kx,mul(C,beta))));
    minDet=Math.min(minDet,sub(mul(aa,cc),sq(bb))[0]);
   }
   if(f){const u=plus(e,mulv(scale(R,sig),S));cone=Math.min(cone,sub(mul(aa,dx),mul(u[0],dot(u,D2)))[0]);}
  }
 }
 const rem=x=>[Math.max(0,sub(I(Math.max(0,x[0],-x[1])),ell)[0]),Math.max(0,sub(I(Math.max(-x[0],x[1])),ell)[1])],bad=[],near=[Infinity,Infinity],far=[Infinity,Infinity],count=[0,0],nst=Math.ceil(.038*F);let maxD=0;
 const hh=div(dt,I(subdiv));
 function remDistance(y,h,k){const L=div(ell,mul(h,[k,k+1]));return [Math.max(0,sub(I(Math.max(0,y[0],-y[1])),L)[0]),Math.max(0,sub(I(Math.max(-y[0],y[1])),L)[1])]}
 for(const side of [-1,1]){
  const mem=[0,1].map(()=>({A:[zero,zero,zero],B:zero,C:[zero,zero,zero]}));
  let angle=zero;
  for(let k=0;k<nst*subdiv;k++){
   const l=j*subdiv+(side>0?k:-k-1),w1=[scale(hh,l)[0],scale(hh,l+1)[1]],v=deflatedCenterJet(b,w1,H,zero,1);
   if(!v)throw Error('jet '+w1);
   const p=b.analytic.evaluate(w1),g1=root(sub(sq(p.j),H.h2)),e1=tangent(w1),dPhi=mul(H.om,div(sub(e1[0],mul(div(H.h,g1),mul(v.normal[0],e1[1]))),p.j)),deltaPhi=mul(dPhi,scale(hh,side)),phi=add(angle,mul([0,1],deltaPhi)),tt=div(g1,p.j),T1=[neg(mul(tt,trig(phi,false))),mul(tt,trig(phi,true)),div(H.h,p.j)],rot=u=>[sub(mul(trig(phi,true),u[0]),mul(trig(phi,false),u[1])),add(mul(trig(phi,false),u[0]),mul(trig(phi,true),u[1])),u[2]],V1=cross(rot(v.normal),T1),Xv=plus(mulv(e1[0],T1),mulv(e1[1],V1));
   angle=add(angle,deltaPhi);v.firstNormal=rot(v.firstNormal);
   for(const sig of [-1,1]){
    const it=sig===-1?1:0,z=mem[it],Y=plus(Xv,mulv(scale(R,sig),v.firstNormal)),newA=plus(z.A,Y),U2=mulv(Q(1,k+1),newA),U=k===0?U2:hull(U2,mulv(Q(1,k),z.A));
    const nacc=neg(dot(v.firstNormal,Y)),mean=neg(dot(z.C,Y)),newB=add(z.B,add(scale(mean,2),nacc)),P2=mul(newB,Q(1,2*(k+1)*(k+1)));
    const P=k===0?P2:hull([P2],[mul(z.B,Q(1,2*k*k))]).map(v=>{const u=mul(add(z.B,mean),Q(1,2*k*(k+1)));return[Math.min(v[0],u[0]),Math.max(v[1],u[1])]})[0];
    z.B=newB;z.C=plus(z.C,v.firstNormal);z.A=newA;
    const xu=dot(U,E),yv=dot(U,D),yu=k===0?(mul(hh,yv)[1]<ell[0]&&mul(hh,yv)[0]>-ell[0]?zero:[0,Math.max(-yv[0],yv[1])]):remDistance(yv,hh,k),rad=sub(a,scale(R,sig)),c=add(a,scale(R,sig)),u2=mul(sq(hh),[k*k,(k+1)**2]),h=add(c,mul(u2,P)),amp=root(add(sq(h),mul(u2,sq(yu)))),den=add(h,amp);
    let gap=-Infinity;if(den[0]>0)gap=add(sq(xu),mul(sub(add(amp,c),scale(rad,2)),add(P,div(sq(yu),den))))[0];
    if(k>0)gap=Math.max(gap,add(sq(xu),div(sub(sq(sub(amp,rad)),r2),u2))[0]);
    if(gap>0)near[it]=Math.min(near[it],gap);
    else bad.push(['near',side,sig,k,gap]);
   }
  }
  for(let k=nst;k<F/2;k++){
   const i=(j+(side>0?k:-k-1)+F)%F,x=world[i];
   for(let sig of [-1,1]){
    const it=sig===-1?1:0,rad=sub(a,scale(R,sig)),Z=minus(x.v[it+1],O);
    if(sig<0&&H.h[0]<-.24499)maxD=Math.max(maxD,add(root(n2(Z)),add(sub(a,R),ell))[1]);
    const axial=dot(Z,E),n=dot(Z,N),d0=dot(Z,D),d1=rem(d0),pr=add(sq(n),sq(d1)),amp=root([Math.max(0,pr[0]),pr[1]]),L=sub(add(sq(axial),sq(sub(amp,rad))),r2)[0];
    if(L>0){far[it]=Math.min(far[it],L);continue;}
    if(amp[0]>0){
     const vel=plus(x.T,mulv(scale(R,sig),x.Np));
     const slope=add(mul(axial,dot(vel,E)),mul(sub(one,div(rad,amp)),add(mul(n,dot(vel,N)),mul(d0[0]>=0?d1:d0[1]<=0?neg(d1):[-d1[1],d1[1]],dot(vel,D)))));
     if(slope[0]*slope[1]>0){count[it]++;continue}
     const zm=minus(t.midpoints[i].v[it+1],O),um=dot(zm,E),nm=dot(zm,N),dm=rem(dot(zm,D)),am=root(add(sq(nm),sq(dm))),mc=sub(add(sq(um),sq(sub(am,rad))),r2),cost=mul(dt,I(Math.max(-slope[0],slope[1]))),margin=sub(mc,cost)[0];
     if(margin>0){far[it]=Math.min(far[it],margin);continue}
    }
    bad.push(['far',side,sig,i,L]);
   }
  }
 }
 return {bad:bad.length,nearBad:bad.filter(x=>x[0]==='near').length,cells:bad.slice(0,3).concat(bad.slice(-2)),minDet,cone,near,far,lam,count,maxD};
}

function solve(part){
 checkMother();
 const {cfg,base}=w.certifiedBase(),cache=new Map();
 const get=(F,r)=>{const name=F+'x'+r;if(!cache.has(name))cache.set(name,w.makeSharedLatitudeTable(base,F,r));return cache.get(name)};
 const segments=[[-245,-185,4,1536,24,4],[-185,0,13,1536,16,4],[0,420,21,768,16,7],[420,850,28,768,16,7],[850,1150,20,768,16,7],[1150,1320,13,1536,16,4],[1320,1440,7,1536,16,4],[1440,1510,3,1536,20,5],[1510,1540,1,1536,32,6],[1540,1557,1,2304,50,5]];
 let [a,b,step,F,n,r]=segments[part],visits=0,leaves=[],fail=[];
 function walk(x,y,d){
  const l=base.g.Q(x,1000*2**d)[0],u=base.g.Q(y,1000*2**d)[1],G=d<4?F:2*F,sub=d<4?n:Math.max(n,28),B=get(G,sub),t=relativeTongueTable(B,cfg,l,u,G,sub,1,768),z=checkSecond(B,t,r);
  visits++;
  if(!z.bad&&z.minDet>0&&z.cone>0&&z.lam[0]>-1.12&&z.lam[1]<0&&z.maxD<6.8){
   leaves.push([x,y,d,G,sub,r,z]);return;
  }
  if(d>=6){fail.push([x,y,d,z]);return}
  walk(2*x,x+y,d+1);walk(x+y,2*y,d+1);
 }
 if(part>=8){for(let x=b;x>a;x-=step)walk(Math.max(a,x-step),x,0);}
 else for(let x=a;x<b;x+=step)walk(x,Math.min(x+step,b),0);
 if(leaves.reduce((z,v)=>z+(v[1]-v[0])/(2**v[2]),0)!==b-a)throw Error('unresolved '+JSON.stringify(fail.slice(0,3)));
 const min=f=>Math.min(...leaves.map(x=>f(x[6]))),max=f=>Math.max(...leaves.map(x=>f(x[6])));
 return {part,a,b,visits,leaves:leaves.length,det:min(x=>x.minDet),cone:min(x=>x.cone),lam:[min(x=>x.lam[0]),max(x=>x.lam[1])],gap:[min(x=>x.near[0]),min(x=>x.near[1]),min(x=>x.far[0]),min(x=>x.far[1])],initial:max(x=>x.maxD)};
}
if(require.main===module)console.log(JSON.stringify(solve(Number(process.argv[2]))));
module.exports={checkSecond,solve};