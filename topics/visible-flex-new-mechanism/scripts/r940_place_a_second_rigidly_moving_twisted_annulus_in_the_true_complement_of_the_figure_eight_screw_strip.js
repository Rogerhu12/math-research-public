'use strict';
const geometry=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
const params={"radius":[110712,50000],"requiredRoll":[357,500],"anchor":[197,256],"poseColumns":["dx","dy","dz","ax","ay"],"poseDenominator":100000,"poses":[[-42929,-8872,-53897,-39567,-47963],[-22991,-9583,-25046,-21353,-59968],[-9590,-19808,-23372,-11923,-65152],[-547,-19700,-13326,458,-63136],[4934,-10753,-43465,-1693,-43051],[173,-32017,-44917,-7189,-51373],[-1620,-29204,-46784,-9946,-45866],[-2548,-9631,-6734,3645,-41567],[-2548,12045,30317,7594,-34404],[-3999,15043,39951,-1299,-16359],[-4669,13911,67366,16613,-17974],[-3550,18347,86574,13409,-27258],[-1910,28588,70813,260,-40759]],"frameDenominator":100000,"frame":[[199540,0],[19195,-41385],[-11182,-35600],[-9457,-10713],[-6742,-2219],[-836,-2103]]};
function priceInitialIndependentCircle(g,params){
 const {I,Q,one,zero,pi,neg,add,sub,mul,div,root,sq,scale}=g,pi2=div(pi,I(2)),twopi=scale(pi,2),fourpi=scale(pi,4);
 function trig(x,cosine){
  const k=Math.round((x[0]+x[1])/Math.PI),u=sub(x,scale(pi2,k));
  const j=(k%4+4)%4,sign=cosine?(j===1||j===2?-1:1):(j===2||j===3?-1:1),co=cosine?(j%2===0):(j%2!==0);
  const m=I((u[0]+u[1])/2),dr=Math.max(sub(m,I(u[0]))[1],sub(I(u[1]),m)[1]),z=sq(m);
  let y=co?one:m,a=y;for(let i=1;i<=8;i++){const l=2*i+(co?0:1);a=div(mul(a,z),I((l-1)*l));y=(i%2?sub:add)(y,a);}
  const l=18+(co?0:1),dn=div(mul(a,z),I(l*(l-1))),err=add(I(dr),I(Math.max(-dn[0],dn[1])));const v=[Math.max(-1,sub(y,err)[0]),Math.min(1,add(y,err)[1])];return sign>0?v:neg(v);
 }
 const a=Q(...params.radius),R=Q(...params.requiredRoll),strong=Q(718,1000),L=Q(7,20),B=Q(8,5),p=Q(7,20),r0=Q(12,5);
 const dot=(a,b)=>add(add(mul(a[0],b[0]),mul(a[1],b[1])),mul(a[2],b[2]));
 const plus=(a,b,k=one)=>a.map((x,i)=>add(x,mul(k,b[i]))),minus=(a,b)=>a.map((x,i)=>sub(x,b[i]));
 const norm=v=>root(v.map(sq).reduce(add)),unit=v=>{const z=norm(v);return v.map(x=>div(x,z));};
 const cross=(a,b)=>[0,1,2].map(i=>sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3])));
 const cacheW=new Map(),cacheWorld=new Map(),cacheC=new Map();
 function mer(v){if(cacheW.has(v))return cacheW.get(v);const w=scale(fourpi,v),c=trig(w,true),s=trig(w,false),sh=trig(div(w,I(2)),false),ch=trig(div(w,I(2)),true),r=add(r0,s),vel=mul(B,sh),u=mul(p,ch),U=mul(scale(p,2),sh),Z=mul(scale(B,2),sub(one,ch)),K=add(sq(c),sq(vel)),norm=root(K);const m={c,s,r,vel,u,U,Z,nr:neg(div(vel,norm)),nz:div(c,norm)};cacheW.set(v,m);return m;}
 function world(v,s){const key=v+','+s;if(cacheWorld.has(key))return cacheWorld.get(key);const m=mer(v),ph=add(scale(L,s),m.U),c=trig(ph,true),si=trig(ph,false),d=mul(m.r,m.u),P=[mul(m.r,c),mul(m.r,si),m.Z],N=[mul(m.nr,c),mul(m.nr,si),m.nz],T=unit([sub(mul(m.c,c),mul(d,si)),add(mul(m.c,si),mul(d,c)),m.vel]);const w={P,N,T};cacheWorld.set(key,w);return w;}
 const foot=world(params.anchor[0]/params.anchor[1],0),y=unit(cross(foot.N,foot.T)),z=foot.N,v=params.poses[0].map(q=>Q(q,params.poseDenominator));
 const t=unit(plus(plus(foot.T,y,v[3]),z,v[4])),e1=unit(plus(y,t,neg(dot(t,y)))),e2=cross(t,e1),O=plus(plus(plus(foot.P,e1,v[0]),e2,v[1]),t,v[2]);
 function circle(v){if(cacheC.has(v))return cacheC.get(v);const w=scale(twopi,v);let beta=w;for(let k=0;k<params.frame.length;k++){const [c,s]=params.frame[k],kw=scale(w,k);beta=add(beta,add(mul(Q(c,params.frameDenominator),trig(kw,true)),mul(Q(s,params.frameDenominator),trig(kw,false))));}
 const e=plus(e1.map(x=>mul(x,trig(w,true))),e2,trig(w,false)),P=plus(O,e,a),N=plus(e.map(x=>mul(x,trig(beta,true))),t,trig(beta,false)),b={P,N};cacheC.set(v,b);return b;}
 function radial(cp,r){const d=minus(cp,O),u=dot(d,t),x=dot(d,e1),y=dot(d,e2),rho=root(add(sq(x),sq(y))),near=root(add(sq(sub(rho,r)),sq(u))),far=root(add(sq(add(rho,r)),sq(u)));return{near,far};}
 let maxB=1;for(let i=1;i<params.frame.length;i++)maxB=add(I(maxB),mul(I(i),root(add(sq(Q(params.frame[i][0],1e5)),sq(Q(params.frame[i][1],1e5))))))[1];
 const rw=2.25,rs=3.4,rnw=3.12,rns=1,rtheta=add(add(a,strong),mul(strong,I(maxB)))[1],D=Q(7115,1000)[0];
 let oldCover=0,newCover=0,both=0,fail=0,worstFrame=0,minScene=Infinity;
 for(let j=0;j<1024;j++){const center=(j+.5)/1024,w=scale(twopi,center),width=div(twopi,I(2048));let beta=w,bd=one,dd=0;
   for(let k=0;k<params.frame.length;k++){const c=Q(params.frame[k][0],1e5),s=Q(params.frame[k][1],1e5),cw=trig(scale(w,k),true),sw=trig(scale(w,k),false);beta=add(beta,add(mul(c,cw),mul(s,sw)));bd=add(bd,scale(sub(mul(s,cw),mul(c,sw)),k));dd=add(I(dd),scale(root(add(sq(c),sq(s))),k*k))[1];}
   const bc=trig(beta,true),u=Math.min(1,add(I(Math.max(-bc[0],bc[1])),mul(I(maxB),width))[1]),v=add(I(Math.max(-bd[0],bd[1])),mul(I(dd),width))[1],focus=div(mul(R,add(I(u),root(add(sq(I(u)),sq(I(2*v)))))),scale(a,2));worstFrame=Math.max(worstFrame,focus[1]);}
 function oldCheck(w0,w1,s0,s1,depth){const wi=(w0+w1)/2,si=(s0+s1)/2,A=world(wi,si),dw=mul(fourpi,I((w1-w0)/2)),ds=mul(L,I((s1-s0)/2)),er=add(scale(dw,rw),scale(ds,rs)),dn=add(er,mul(strong,add(scale(dw,rnw),scale(ds,rns)))),plusBall=radial(plus(A.P,A.N,strong),a).near[0],minusBall=radial(plus(A.P,A.N,neg(strong)),a).near[0],upper=add(radial(A.P,a).far,er)[1];
   if(sub(I(Math.min(plusBall,minusBall)),dn)[0]>strong[1]&&upper<D){oldCover++;return;}if(depth>33){fail++;return;}
   if(dw[1]*(rw+rnw)>ds[1]*(rs+rns)){oldCheck(w0,wi,s0,s1,depth+1);oldCheck(wi,w1,s0,s1,depth+1);}else{oldCheck(w0,w1,s0,si,depth+1);oldCheck(w0,w1,si,s1,depth+1);}}
 function newCheck(w0,w1,s0,s1,q0,q1,depth){const wi=(w0+w1)/2,si=(s0+s1)/2,qi=(q0+q1)/2,ds=mul(L,I((s1-s0)/2)),dw=mul(fourpi,I((w1-w0)/2)),dt=mul(twopi,I((q1-q0)/2)),A=world(wi,si),C=circle(qi),d=minus(A.P,C.P),e1=scale(dw,rw),e2=scale(ds,rs),e3=scale(dt,rtheta),er=add(add(e1,e2),e3);
   if(norm(d)[0]>add(add(scale(strong,2),add(e1,e2)),mul(a,dt))[1]){newCover++;return;}
   const ar=norm(plus(d,C.N,strong)),br=norm(plus(d,C.N,neg(strong)));if(sub(I(Math.min(ar[0],br[0])),er)[0]>strong[1]){newCover++;return;}if(depth>43){fail++;return;}
   const top=Math.max(e1[1],e2[1],e3[1]);if(top===e3[1]){newCheck(w0,w1,s0,s1,q0,qi,depth+1);newCheck(w0,w1,s0,s1,qi,q1,depth+1);}else if(top===e1[1]){newCheck(w0,wi,s0,s1,q0,q1,depth+1);newCheck(wi,w1,s0,s1,q0,q1,depth+1);}else{newCheck(w0,w1,s0,si,q0,q1,depth+1);newCheck(w0,w1,si,s1,q0,q1,depth+1);}}
 for(let i=0;i<16;i++){oldCheck(i/16,(i+1)/16,-1,1,0);for(let j=0;j<8;j++)newCheck(i/16,(i+1)/16,-1,1,j/8,(j+1)/8,0);}
let oldSelfLeaves=0,oldNearLeaves=0,oldFail=0,sourceFocus=0;
 for(let j=0;j<16384;j++){const w=scale(fourpi,(j+.5)/16384),er=div(fourpi,I(32768)),s=trig(w,false),c=trig(w,true),sh=trig(div(w,I(2)),false),ch=trig(div(w,I(2)),true);const expand=(q,e)=>[Math.max(-1,sub(q,e)[0]),Math.min(1,add(q,e)[1])],C=expand(c,er),S=expand(s,er),Sh=expand(sh,div(er,I(2))),Ch=expand(ch,div(er,I(2))),v=mul(B,Sh),D=add(sq(C),sq(v)),q=add(mul(mul(div(B,I(2)),Ch),C),mul(v,S)),cur=div(I(Math.max(-q[0],q[1])),mul(D,root(D)));
 sourceFocus=Math.max(sourceFocus,mul(strong,cur)[1]);}
 function samePair(x0,x1,y0,y1,depth){const p=(x0+x1)/2,q=(y0+y1)/2,rem=(x1-x0+y1-y0)/2,dd=Math.abs(p-q),cycle=Math.min(dd,1-dd);
 if(scale(fourpi,cycle+rem)[1]<.54){oldNearLeaves++;return;}const u=mer(p),v=mer(q),uz=sub(u.U,v.U),dist=I(Math.max(0,sub(I(Math.max(0,uz[0],-uz[1])),scale(L,2))[0])),co=trig(dist,true),er=add(mul(scale(fourpi,(x1-x0)/2),add(I(rw),scale(strong,rnw))),scale(scale(fourpi,(y1-y0)/2),rw));let ok=true;
 for(let sig of [-1,1]){const sr=scale(strong,sig),rc=add(u.r,mul(sr,u.nr)),zc=add(u.Z,mul(sr,u.nz)),D=add(add(sq(sub(rc,v.r)),sq(sub(zc,v.Z))),scale(mul(mul(rc,v.r),sub(one,co)),2));if(sub(root(D),er)[0]<=strong[1])ok=false;}
 if(ok){oldSelfLeaves++;return;}if(depth>34){oldFail++;return;}if(x1-x0>=y1-y0){samePair(x0,p,y0,y1,depth+1);samePair(p,x1,y0,y1,depth+1);}else{samePair(x0,x1,y0,q,depth+1);samePair(x0,x1,q,y1,depth+1);}}
 for(let i=0;i<16;i++)for(let j=0;j<16;j++)samePair(i/16,(i+1)/16,j/16,(j+1)/16,0);
 if(oldFail||sourceFocus>=1)throw Error('source roll '+oldFail+' '+sourceFocus);
 let diskRoots=[],outsideDisk=0,awayPlane=0;for(let i=0;i<2048;i++){
 const u0=i/2048,u1=(i+1)/2048,mid=(u0+u1)/2,w=mer(mid),el=world(mid,0),v=minus(el.P,O),plane=dot(v,t),du=scale(fourpi,(u1-u0)/2),err=scale(du,2.25);if(plane[0]>err[1]||plane[1]<-err[1]){awayPlane++;continue;}
 const rr=root(add(sq(dot(v,e1)),sq(dot(v,e2))));if(sub(rr,err)[0]>a[1]){outsideDisk++;continue;}if(add(rr,err)[1]>=a[0])throw Error('circle edge crossing could not separate');
 const left=dot(minus(world(u0,0).P,O),t),right=dot(minus(world(u1,0).P,O),t),U=mer(mid),c=trig(U.U,true),ss=trig(U.U,false),d=mul(U.r,U.u),vel=[sub(mul(U.c,c),mul(d,ss)),add(mul(U.c,ss),mul(d,c)),U.vel],pr=dot(vel,t);
 if(pr[0]<=scale(du,2.2)[1]&&pr[1]>=-scale(du,2.2)[1])throw Error('unseparated disk tangency');if((left[1]<0&&right[0]>0)||(left[0]>0&&right[1]<0))diskRoots.push({cell:i,positive:pr[0]>0,normalizedBounds:[u0,u1]});else if(!((left[0]>0&&right[0]>0)||(left[1]<0&&right[1]<0)))throw Error('endpoint intersection unresolved');}
 if(diskRoots.length!==1)throw Error('disk intersections '+diskRoots.length);
 if(fail||worstFrame>=1)throw Error('unresolved initial circle '+fail+' '+worstFrame);
 return{diskRoots,outsideDisk,awayPlane,oldSelfLeaves,oldNearLeaves,oldFail,sourceFocus,oldToRigidCircleLeaves:oldCover,rigidCircleToOldLeaves:newCover,unresolved:fail,totalTurnDerivativeBound:maxB,newCoreFractionOfFocalLimit:worstFrame,allMixedInitialDiameterBelow:D,checkedPairRoll:strong,nominalRoll:R};
}
function certifyLastRigidReturnChord(g,params,N=73728){
 const {I,Q,one,zero,pi,neg,add,sub,mul,div,root,sq,scale}=g,pi2=div(pi,I(2)),dt=div(scale(pi,4),I(N)),B=Q(8,5),P=Q(7,20),r0=Q(12,5),h=Q(5,4);
 function trig(x,cosine){
  const k=Math.round((x[0]+x[1])/Math.PI),u=sub(x,scale(pi2,k));
  const j=(k%4+4)%4,sign=cosine?(j===1||j===2?-1:1):(j===2||j===3?-1:1),co=cosine?(j%2===0):(j%2!==0);
  const m=I((u[0]+u[1])/2),dr=Math.max(sub(m,I(u[0]))[1],sub(I(u[1]),m)[1]),z=sq(m);
  let y=co?one:m,a=y;for(let i=1;i<=8;i++){const l=2*i+(co?0:1);a=div(mul(a,z),I((l-1)*l));y=(i%2?sub:add)(y,a);}
  const l=18+(co?0:1),dn=div(mul(a,z),I(l*(l-1))),err=add(I(dr),I(Math.max(-dn[0],dn[1])));const v=[Math.max(-1,sub(y,err)[0]),Math.min(1,add(y,err)[1])];return sign>0?v:neg(v);
 }
  const dn=2n**43n;
 function signD(q){const zz=dn*dn-q*q,zd=-2n*q*dn,B=dn*dn+q*q,Bd=2n*q*dn,P=12n*B-10n*q*dn,Pd=12n*Bd-10n*dn*dn,M=25n*zz*zz+64n*q*q*B,Md=50n*zz*zd+64n*(2n*q*dn*B+q*q*Bd),D=16n*P*P-625n*B*B,Dd=32n*P*Pd-1250n*B*Bd;return (2n*Pd*zz+2n*zd*P)*D*M-P*zz*(Dd*M+D*Md);}
 let lo=0n,hi=dn*2n/5n+1n;while(hi-lo>1n){const m=(lo+hi)>>1n;if(signD(m)>0n)lo=m;else hi=m;}const peak=[Q(Number(lo),Number(dn))[0],Q(Number(hi),Number(dn))[1]],bb=add(one,sq(peak)),cp=div(sub(one,sq(peak)),bb),rp=sub(r0,div(scale(peak,2),bb)),gm=add(sq(cp),div(mul(sq(B),sq(peak)),bb)),om=root(div(mul(sq(rp),sq(cp)),mul(sub(sq(rp),sq(h)),gm)));

 const stations=[{i:197*N/256,s:zero},{i:90*N/256,s:Q(7,20)}],dots=[];
 let U=zero,Z=zero;function mer(w){const c=trig(w,true),s=trig(w,false),sh=trig(div(w,I(2)),false),ch=trig(div(w,I(2)),true),rr=add(r0,s),E=sq(rr),gap=sub(E,sq(h)),rad=div(root(gap),om),rp=div(mul(rr,c),mul(om,root(gap))),K=add(sq(c),mul(sq(B),sq(sh))),bo=sub(K,sq(rp)),flag=add(sh,mul(peak,ch)),raw=root(mul(div(E,gap),I(Math.max(0,bo[0]),Math.max(0,bo[1])))),v=flag[0]>=0?raw:flag[1]<=0?neg(raw):[-raw[1],raw[1]],u=sub(mul(P,ch),div(mul(h,v),E));return{c,rr,rad,rp,v,u};}
 const dot=(a,b)=>a.map((x,i)=>mul(x,b[i])).reduce(add),norm=a=>root(a.map(sq).reduce(add)),unit=a=>{const n=norm(a);return a.map(x=>div(x,n));},plus=(a,b,c=one)=>a.map((x,i)=>add(x,mul(c,b[i]))),minus=(a,b)=>a.map((x,i)=>sub(x,b[i])),cross=(a,b)=>[0,1,2].map(i=>sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3])));
 for(let k=0;k<=stations[0].i;k++){const t=scale(dt,k);for(let j=0;j<stations.length;j++)if(k===stations[j].i){const m=mer(t),s=stations[j].s,c=trig(mul(om,add(U,s)),true),sn=trig(mul(om,add(U,s)),false),q=mul(om,m.rad),d=mul(q,m.u),n0=neg(mul(q,m.v)),n1=neg(mul(h,m.rp)),X=[mul(m.rad,c),mul(m.rad,sn),add(Z,mul(h,add(s,U)))],T=unit([sub(mul(m.rp,c),mul(d,sn)),add(mul(m.rp,sn),mul(d,c)),add(m.v,mul(h,m.u))]),N0=unit([sub(mul(n0,c),mul(n1,sn)),add(mul(n0,sn),mul(n1,c)),mul(q,m.rp)]);dots[j]={X,T,N:N0,m,phi:mul(om,add(s,U)),height:add(Z,mul(h,add(s,U))),station:t};}
 if(k===stations[0].i)break;const m=mer([t[0],scale(dt,k+1)[1]]);U=add(U,mul(m.u,dt));Z=add(Z,mul(m.v,dt));}
 const F=dots[0],A=dots[1],Dphi=sub(A.phi,F.phi),D=[sub(mul(A.m.rad,trig(Dphi,true)),F.m.rad),mul(A.m.rad,trig(Dphi,false)),sub(A.height,F.height)],w=F.station,m=F.m,K=add(sq(trig(w,true)),mul(sq(B),sq(trig(div(w,I(2)),false)))),lp=mul(P,trig(div(w,I(2)),true)),E=sq(m.rr),nw=root(add(K,mul(E,sq(lp)))),na=root(mul(E,K)),q=mul(om,m.rad),T=[m.rp,mul(q,m.u),add(m.v,mul(h,m.u))].map(x=>div(x,nw)),N0=[neg(mul(q,m.v)),neg(mul(h,m.rp)),mul(q,m.rp)].map(x=>div(x,na)),W=cross(N0,T),delta=[dot(T,D),dot(W,D),dot(N0,D)],v=params.poses[12].map(q=>Q(q,params.poseDenominator)),tz=root(add(one,add(sq(v[3]),sq(v[4])))),t=[one,v[3],v[4]].map(k=>div(k,tz)),e1=unit(plus([zero,one,zero],t,neg(t[1]))),e2=cross(t,e1),rel=[sub(dot(delta,e1),v[0]),sub(dot(delta,e2),v[1]),sub(dot(delta,t),v[2])],rho=root(add(sq(rel[0]),sq(rel[1]))),far=root(add(sq(add(rho,Q(...params.radius))),sq(rel[2])));
 if(far[0]<7.65)throw Error('weak far chord '+far);return{witnessPitch:h,angularCells:N,farStation:[90,256],arcCoordinate:[7,20],terminalMixedChord:far};}
function certifySeparatedMovingCircle(g,params,N=2048,H=192,i0=0,i1=H){
 const {I,one,zero,Q,pi,neg,add,sub,mul,div,root,sq,scale}=g,pi2=div(pi,I(2)),dt=div(scale(pi,4),I(N));
 function trig(x,cosine){
  const k=Math.round((x[0]+x[1])/Math.PI),u=sub(x,scale(pi2,k));
  const j=(k%4+4)%4,sign=cosine?(j===1||j===2?-1:1):(j===2||j===3?-1:1),co=cosine?(j%2===0):(j%2!==0);
  const m=I((u[0]+u[1])/2),dr=Math.max(sub(m,I(u[0]))[1],sub(I(u[1]),m)[1]),z=sq(m);
  let y=co?one:m,a=y;for(let i=1;i<=8;i++){const l=2*i+(co?0:1);a=div(mul(a,z),I((l-1)*l));y=(i%2?sub:add)(y,a);}
  const l=18+(co?0:1),dn=div(mul(a,z),I(l*(l-1))),err=add(I(dr),I(Math.max(-dn[0],dn[1])));const v=[Math.max(-1,sub(y,err)[0]),Math.min(1,add(y,err)[1])];return sign>0?v:neg(v);
 }
 const B=Q(8,5),P=Q(7,20),r0=Q(12,5),half=N/2,span=scale(P,2),grid=[];
 const hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])],abs=a=>Math.max(a[0],-a[1]),loabs=a=>Math.max(0,a[0],-a[1]);
 function rootAt(j){
   if(j===0)return {x:zero,om:one};
   const d=2n**40n,J=BigInt(j),H0=BigInt(H);
   function s(x){const B=d*d+x*x,Bd=2n*x*d,P=12n*B-10n*x*d,Pd=12n*Bd-10n*d*d,z=d*d-x*x,zd=-2n*x*d,M=25n*z*z+64n*x*x*B,Md=50n*z*zd+64n*(2n*x*d*B+x*x*Bd),D=16n*P*P*H0*H0-625n*J*J*B*B,Dd=32n*P*Pd*H0*H0-1250n*J*J*B*Bd;return (2n*Pd*z+2n*zd*P)*D*M-P*z*(Dd*M+D*Md);}
   let a=0n,b=d*2n/5n+1n;while(b-a>1n){const x=(a+b)/2n;if(s(x)>0n)a=x;else b=x;}
   const x=[Q(Number(a),Number(d))[0],Q(Number(b),Number(d))[1]],den=add(one,sq(x)),co=div(sub(one,sq(x)),den),rr=sub(r0,div(scale(x,2),den)),K=add(sq(co),div(mul(sq(B),sq(x)),den)),pitch=Q(5*j,4*H),om=root(div(mul(sq(rr),sq(co)),mul(sub(sq(rr),sq(pitch)),K)));return{x,om};
 }
 for(let j=0;j<half;j++){const w=[scale(dt,j)[0],scale(dt,j+1)[1]],c=trig(w,true),s=trig(w,false),sh=trig(div(w,I(2)),false),ch=trig(div(w,I(2)),true),rr=add(r0,s),E=sq(rr),K=add(sq(c),mul(sq(B),sq(sh)));grid.push({c,s,sh,ch,rr,E,K});}

 if(N%256||H%12)throw Error('anchor or pose not a grid station');
 const dot=(a,b)=>a.map((x,i)=>mul(x,b[i])).reduce(add),norm=a=>root(a.map(sq).reduce(add)),unit=a=>{const n=norm(a);return a.map(x=>div(x,n));},plus=(a,b,c=one)=>a.map((x,i)=>add(x,mul(c,b[i]))),cross=(a,b)=>[0,1,2].map(i=>sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3]))),a=Q(...params.radius),anchor=params.anchor[0]*N/params.anchor[1];
 const trigpoint=(w)=>{const c=trig(w,true),s=trig(w,false),sh=trig(div(w,I(2)),false),ch=trig(div(w,I(2)),true),rr=add(r0,s),E=sq(rr),K=add(sq(c),mul(sq(B),sq(sh)));return{c,s,sh,ch,rr,E,K};},aw=trigpoint(scale(dt,anchor));
 const budget={pitchRanges:[i0,i1,H],stations:N,proven:0,unresolved:0,first:[],separationFloor:100,bestCellLower:100};
 for(let jh=i0;jh<i1;jh++){
 const h=hull(Q(5*jh,4*H),Q(5*(jh+1),4*H)),ra=rootAt(jh),rb=rootAt(jh+1),om=hull(ra.om,rb.om),xx=hull(ra.x,rb.x),local=[];
 function mer(m){const {c,sh,ch,rr,E,K}=m,gap=sub(E,sq(h)),rad=div(root(gap),om),rp=div(mul(rr,c),mul(om,root(gap))),dd=sub(K,sq(rp)),slope=root(mul(div(E,gap),I(Math.max(0,dd[0]),Math.max(0,dd[1])))),flag=add(sh,mul(xx,ch)),v=flag[0]>=0?slope:flag[1]<=0?neg(slope):[-slope[1],slope[1]],u=sub(mul(P,ch),div(mul(h,v),E));return{rad,rp,v,u};}
 for(let j=0;j<half;j++){const m=mer(grid[j]);local[j]=m;local[j+half]={rad:m.rad,rp:m.rp,v:neg(m.v),u:neg(m.u)};}
 const values=[];
 for(let dir of [-1,1]){let U=zero,Z=zero;for(let k=0;k<half;k++){let j=(N+anchor+(dir<0?-1-k:k))%N,m=local[j],len=dir<0?neg(dt):dt,span=dir<0?[-dt[1],0]:[0,dt[1]];values[j]=[add(U,mul(span,m.u)),add(Z,mul(span,m.v))];U=add(U,mul(len,m.u));Z=add(Z,mul(len,m.v));}}
 const A=mer(aw),q=mul(om,A.rad),nw=root(add(aw.K,mul(aw.E,sq(mul(P,aw.ch))))),na=root(mul(aw.E,aw.K)),T=[A.rp,mul(q,A.u),add(A.v,mul(h,A.u))].map(k=>div(k,nw)),N0=[neg(mul(q,A.v)),neg(mul(h,A.rp)),mul(q,A.rp)].map(k=>div(k,na)),W=cross(N0,T);
 function row(j){let x=j*12,k=Math.min(11,Math.floor(x/H)),b=x-H*k;return params.poses[k].map((v,i)=>Q(v*(H-b)+b*params.poses[k+1][i],H*params.poseDenominator));}
 const l=row(jh),r=row(jh+1),v=l.map((n,i)=>hull(n,r[i])),tz=root(add(one,add(sq(v[3]),sq(v[4])))),t=[one,v[3],v[4]].map(k=>div(k,tz)),e1=unit(plus([zero,one,zero],t,neg(t[1]))),e2=cross(t,e1);
 // Rigorous sine/cosine propagation in angular direction. N and W need not be interval-unit.
 const flat=k=>[0,1,2].map(i=>add(add(mul(k[0],T[i]),mul(k[1],W[i])),mul(k[2],N0[i])));const ef=flat(e1),ff=flat(e2),tf=flat(t),tr=new Map();
 function arc(s0,s1){const k=s0+','+s1;if(tr.has(k))return tr.get(k);const s=scale(P,(s0+s1)/8-1),an=mul(om,s),z=[s,trig(an,true),trig(an,false)];tr.set(k,z);return z;}
 const roots=[[0,1],[1,2],[2,3],[3,4],[4,5],[5,6],[6,7],[7,8]];
 for(let j=0;j<N;j++){const m=local[j],uv=values[j],an=mul(om,uv[0]),ca=trig(an,true),sa=trig(an,false);
 function check(s0,s1,level){const [s,cc,ss]=arc(s0,s1),rs=scale(P,(s1-s0)/8),u=add(s,uv[0]),co=sub(mul(cc,ca),mul(ss,sa)),sn=add(mul(ss,ca),mul(cc,sa)),D=[sub(mul(m.rad,co),A.rad),mul(m.rad,sn),add(uv[1],mul(h,u))],ax=sub(dot(D,tf),v[2]),rr=root(add(sq(sub(dot(D,ef),v[0])),sq(sub(dot(D,ff),v[1])))),sep=root(add(sq(ax),sq(sub(a,rr)))),lb=sub(sep,mul(grid[j%half].rr,rs))[0];
 if(lb>.08){budget.proven++;budget.separationFloor=Math.min(budget.separationFloor,lb);return;}if(level>=4){budget.unresolved++;budget.bestCellLower=Math.min(budget.bestCellLower,lb);if(budget.first.length<5)budget.first.push([jh,j,s0,s1,lb]);return;}const sm=(s0+s1)/2;check(s0,sm,level+1);check(sm,s1,level+1);}
 for(const [c,d] of roots)check(c,d,0);}
 }return budget;
}
function setupCircle(h,opt={}){
 const rf=(function priceFigureEightScrew(h,o={}){
 const R=o.R??2.5,A=o.A??1,b=o.b??1.6,p=o.p??.57,L=o.L??.52,N=o.N??2048;
 const tau=2*Math.PI;
 const raw=w=>R+A*Math.sin(w),rawp=w=>A*Math.cos(w),gz=w=>b*Math.sin(w/2);
 const sym=w=>rawp(w)**2+gz(w)**2;
 const maxf=w=>{const ro=raw(w);return(ro*rawp(w))**2/((ro*ro-h*h)*sym(w));};
 let at=0;for(let j=0;j<512;j++){let w=(j-256)*tau/512;if(maxf(w)>maxf(at))at=w;}
 let lo=at-tau/512,hi=at+tau/512;for(let j=0;j<72;j++){let a=(2*lo+hi)/3,c=(lo+2*hi)/3;if(maxf(a)>maxf(c))hi=c;else lo=a;}at=(lo+hi)/2;let om=h?Math.sqrt(maxf(at)):1;if(!h)at=0;
 function calc(w){let ro=raw(w),E=ro*ro,z=Math.sqrt(E-h*h),rp=ro*rawp(w)/(om*z),m=sym(w),rest=Math.max(0,m-rp*rp),v=(h?Math.sign(Math.sin((w-at)/2))*Math.sqrt(E/(E-h*h)*rest):gz(w)),u=p*Math.cos(w/2)-h*v/E;return{rad:z/om,rp,u,v};}
 let W=[],Z=0,U=0,step=2*tau/N;
 for(let j=0;j<=N;j++){let w=j*step;const x=calc(w);W.push({w,...x,U,Z});if(j===N)break;
   let a1=calc(w+step/2),a2=calc(w+step);U+=step*(x.u+4*a1.u+a2.u)/6;Z+=step*(x.v+4*a1.v+a2.v)/6;
 } 
 function world(s,u){const {rad,rp,U,Z,v}=u,ph=om*(s+U),c=Math.cos(ph),z=Math.sin(ph),nr=-om*rad*v,na=-h*rp,nz=om*rad*rp,den=Math.hypot(nr,na,nz);return{X:[rad*c,rad*z,Z+h*(s+U)],N:[(nr*c-na*z)/den,(nr*z+na*c)/den,nz/den]};}
 if(o.profile)return {W,om,wStar:at};if(o.footList)return o.footList.map(([s,w])=>world(s,W[Math.round(N*w/(2*tau))%N]));let pts=[],maxK=0,mingap=Infinity,pair,diam=0; const dot=(a,b)=>a.reduce((x,z,i)=>x+z*b[i],0),nS=o.nS??7,nW=o.nW??80;
 for(let i=0;i<nS;i++)for(let j=0;j<nW;j++)pts.push(world(-L+2*L*i/(nS-1),W[Math.floor(N*j/nW)]));
 for(let j=0;j<pts.length;j++)for(let k=0;k<j;k++){const dx=pts[j].X.map((v,i)=>v-pts[k].X[i]),l2=dot(dx,dx),v=2*Math.max(Math.abs(dot(dx,pts[j].N)),Math.abs(dot(dx,pts[k].N)))/l2;if(v>maxK){maxK=v;pair=[j,k];}diam=Math.max(diam,Math.sqrt(l2));}
 let mer=W.filter((x,i)=>i%Math.ceil(N/300)===0);for(let i=0;i<mer.length;i++)for(let j=0;j<i;j++){let gap=Math.abs(mer[i].w-mer[j].w);if(gap<.5||2*tau-gap<.5)continue;let v=Math.hypot(mer[i].rad-mer[j].rad,mer[i].Z-mer[j].Z);if(v<mingap)mingap=v;}
 return {h,om,wStar:at,closureU:U,closureZ:Z,reachPrice:1/maxK,diameterSample:diam,effectiveRatio:1/(maxK*diam),worstPair:pair,quotientPairScreen:mingap,axialTranslation:2*h*L,turn:2*L*om};
}),R=opt.R??.706,dw=opt.dw??128,ds=opt.ds??5,na=opt.na??96,L=.35;
 const f=rf(h,{profile:true,N:8*dw,R:2.4,b:1.6,p:.35,L}),dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],minus=(a,b)=>a.map((x,i)=>x-b[i]),plus=(a,b,k)=>a.map((x,i)=>x+k*b[i]),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],unit=a=>{const c=Math.sqrt(dot(a,a));return a.map(v=>v/c);};
 function world(s,u){const {rad,U,Z,v,rp}=u,ph=f.om*(s+U),c=Math.cos(ph),a=Math.sin(ph),ww=f.om*rad;return {P:[rad*c,rad*a,Z+h*(s+U)],T:unit([rp*c-ww*u.u*a,rp*a+ww*u.u*c,v+h*u.u]),N:unit([-ww*v*c+h*rp*a,-ww*v*a-h*rp*c,ww*rp])};}
const oldPoints=[];for(let i=0;i<dw;i++)for(let k=0;k<ds;k++)oldPoints.push(world(-L+2*L*k/(ds-1),f.W[8*i]));return function test(x){const at=x.j??.375,radius=x.a??1.5;
 const m=world(x.s??0,f.W[Math.round(8*dw*at)%(8*dw)]),ori0=unit(cross(m.N,m.T)),N0=m.N,t=unit(plus(plus(m.T,ori0,x.ax??0),N0,x.ay??0)),a0=unit(plus(ori0,t,-dot(t,ori0))),b0=cross(t,a0),O=plus(plus(plus(m.P,a0,x.dx??0),b0,x.dy??0),t,x.dz??0),roll=x.roll??0;
 let C=[],worstRet=Infinity,gap=Infinity,worstOld=Infinity,achieve=[0,0],diam=0,maxOldRatio=0,nearest=Infinity;
 for(let j=0;j<na;j++){let z=2*Math.PI*j/na,e=plus(a0.map(k=>k*Math.cos(z)),b0,Math.sin(z)),P=plus(O,e,radius),beta=z+x.co.reduce((a,p,k)=>a+p[0]*Math.cos(k*z)+p[1]*Math.sin(k*z),0),N=plus(e.map(k=>k*Math.cos(beta)),t,Math.sin(beta));C.push({P,N});}
 for(let i=0;i<oldPoints.length;i++){
    const old=oldPoints[i],d=minus(O,old.P),d0=dot(d,d),pr=Math.sqrt(Math.max(0,d0-dot(d,t)**2));diam=Math.max(diam,Math.sqrt(d0+radius*radius+2*radius*pr));nearest=Math.min(nearest,Math.sqrt((radius-pr)**2+dot(d,t)**2));
    for(let sig of [-1,1]){let g=plus(d,old.N,sig*R),z=dot(g,t),r=Math.sqrt(Math.max(0,dot(g,g)-z*z)),val=Math.hypot(radius-r,z)-R;if(val<worstOld){worstOld=val;achieve[0]=i;}}
    if(opt.cheap)continue;
    for(let j=0;j<na;j++){let u=minus(old.P,C[j].P),d0=dot(u,u),k=2*Math.abs(dot(u,C[j].N));const v=d0-R*k;if(v<worstRet){worstRet=v;achieve[1]=[i,j];}}
 }
return {h,radius,old:worstOld,ret:worstRet,crossD:diam,nearest,achieve};};}
function priceSamples(){const out=[];for(let i=0;i<=48;i++){const t=i/48,v=12*t,j=Math.floor(v),fr=v-j,x={j:197/256,a:params.radius[0]/params.radius[1],co:params.frame.map(l=>l.map(v=>v/1e5))};for(let k=0;k<5;k++)x[params.poseColumns[k]]=j===12?params.poses[j][k]/1e5:((1-fr)*params.poses[j][k]+fr*params.poses[j+1][k])/1e5;const a=setupCircle(1.25*t,{dw:256,ds:9,na:192,R:.714})(x);out.push({h:a.h,oldRadialMargin:a.old,returnPowerMargin:a.ret,farthestMixed:a.crossD,distanceBetween:a.nearest});}return out;}
function proof(){const g=geometry(100,0,true),s=[];for(let i=0;i<12;i++){const a=i<11?certifySeparatedMovingCircle(g,params,1024,192,16*i,16*i+16):certifySeparatedMovingCircle(g,params,2048,384,32*i,32*i+32);if(a.unresolved)throw Error(JSON.stringify(a));s.push(a);}return {initial:priceInitialIndependentCircle(g,params),terminal:certifyLastRigidReturnChord(g,params,36864),separation:s};}
if(require.main===module)console.log(JSON.stringify(process.argv[2]==='--sample'?priceSamples():proof(),null,2));
module.exports={proof,priceSamples};
