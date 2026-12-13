'use strict';
const w=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {controls}=require('./r940_keep_a_straight_exterior_channel_through_a_real_compact_inner_rolling_body_over_every_revised_screw_pitch.js');
const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {priceCircularAttachment,repricePhysicalArm}=require('./r940_certify_the_complete_circular_material_return_and_its_compression_disk_on_the_revised_screw.js');

// F(alpha)=F′(alpha)=0. Cache the certified Taylor series of F(alpha+u)/u².
function rootTaylorTable(b,H){
 if(H.radiusTaylor)return H.radiusTaylor;
 const {I,Q,zero,one,add,sub,mul,div,scale,neg,sq,trig}=b.g,constant=x=>new Map([[0,[x,zero]]]),z=[zero,zero],harmonic=(n,sine)=>new Map([[n,sine?[zero,Q(-1,2)]:[Q(1,2),zero]],[-n,sine?[zero,Q(1,2)]:[Q(1,2),zero]]]),scl=(p,v)=>new Map(Array.from(p,([n,[x,y]])=>[n,[mul(x,v),mul(y,v)]]));
 function plus(p,q){const o=new Map(p);for(const [n,[x,y]] of q){const [a,d]=o.get(n)||z;o.set(n,[add(a,x),add(d,y)]);}return o;}
 function times(p,q){const o=new Map();for(const [n,[a,d]] of p)for(const [m,[x,y]] of q){const [v,w]=o.get(n+m)||z;o.set(n+m,[add(v,sub(mul(a,x),mul(d,y))),add(w,add(mul(a,y),mul(d,x)))]);}return o;}
 const j=plus(plus(plus(constant(Q(2674,1000)),harmonic(2,true)),scl(harmonic(4,true),Q(-50,1000))),scl(harmonic(6,true),Q(3,1000))),jp=plus(plus(harmonic(2,false),scl(harmonic(4,false),Q(-100,1000))),scl(harmonic(6,false),Q(9,1000))),v=scl(times(harmonic(1,true),plus(plus(constant(one),scl(harmonic(2,false),Q(117,1000))),scl(harmonic(4,false),Q(30,1000)))),Q(1483,1000)),j2=times(j,j),om2=sq(H.om),f=plus(times(plus(scl(j2,sub(om2,one)),constant(neg(mul(om2,H.h2)))),times(jp,jp)),scl(times(plus(j2,constant(neg(H.h2))),times(v,v)),om2));
 const K=56,coef=Array.from({length:K+1},()=>zero);let tail=zero;for(const [index,[a,d]] of f){if(index<=0)continue;const n=index/2,p=scale(H.peak,n),C=trig(p,true),S=trig(p,false),r=scale(sub(mul(a,C),mul(d,S)),2),i=scale(add(mul(a,S),mul(d,C)),2),arr=[r,neg(i),neg(r),i],amp=scale(add([0,Math.max(-a[0],a[1])],[0,Math.max(-d[0],d[1])]),2);let v=one;for(let k=1;k<=K+3;k++){v=div(scale(v,n),I(k));if(k>=2&&k<=K+2)coef[k-2]=add(coef[k-2],mul(arr[k%4],v));if(k===K+3)tail=add(tail,mul(amp,v));}}
 return H.radiusTaylor={K,coef,tail};
}
function rootTaylorAt(b,H,u){
 const {I,zero,one,add,mul,scale}=b.g,{K,coef,tail}=rootTaylorTable(b,H),up=[0,Math.max(-u[0],u[1])],out=[zero,zero,zero,zero,zero];
 for(let m=0;m<=2;m++){let y=zero;for(let k=K;k>=m;k--){const bin=m===0?1:m===1?k:k*(k-1)/2;y=add(scale(coef[k],bin),mul(u,y));}let err=scale(tail,m===0?1:m===1?K+1:K*(K+1)/2);for(let k=0;k<K+1-m;k++)err=mul(err,up);out[m]=add(y,[-err[1],err[1]]);}return out;
}
function deflatedCenterJet(b,w,H,phase,sign){
 const {I,Q,zero,one,pi,add,sub,neg,mul,div,sq,scale,root,trig}=b.g;
 const maxOrder=4,fact=[1,1,2,6,24],c=x=>[x,zero,zero,zero,zero],sum=(a,b)=>a.map((v,i)=>add(v,b[i])),dif=(a,b)=>a.map((v,i)=>sub(v,b[i])),scl=(a,s)=>a.map(v=>mul(v,s)),product=(a,b)=>a.map((v,i)=>{let y=zero;for(let k=0;k<=i;k++)y=add(y,mul(a[k],b[i-k]));return y;});
 const square=a=>product(a,a),quot=(a,b)=>{const v=[];for(let i=0;i<=maxOrder;i++){let d=a[i];for(let j=0;j<i;j++)d=sub(d,mul(v[j],b[i-j]));v.push(div(d,b[0]));}return v;},squareRoot=a=>{if(a[0][0]<=0)return null;const v=[root(a[0])];for(let i=1;i<=maxOrder;i++){let d=a[i];for(let j=1;j<i;j++)d=sub(d,mul(v[j],v[i-j]));v.push(div(d,scale(v[0],2)));}return v;};
 function trigJet(w,f,isCos){const sc=[trig(scale(w,f),false),trig(scale(w,f),true)];return fact.map((z,i)=>{const j=i+(isCos?1:0),v=sc[j%2];return mul((j%4<2?v:neg(v)),div(I(f**i),I(z)));});}
 function jK(w){const s=trigJet(w,1,false),s2=trigJet(w,2,false),s3=trigJet(w,3,false),cw=trigJet(w,1,true),c2=trigJet(w,2,true),c3=trigJet(w,3,true),j=sum(sum(sum(c(Q(2674,1000)),s),scl(s2,Q(-50,1000))),scl(s3,Q(3,1000))),jp=sum(sum(cw,scl(c2,Q(-100,1000))),scl(c3,Q(9,1000))),half=trigJet(w,.5,false),v=scl(product(half,sum(sum(c(one),scl(cw,Q(117,1000))),scl(c2,Q(30,1000)))),Q(1483,1000)),K=sum(square(jp),square(v));return{j,jp,K,half,s,cw,s2};}
 let q=w;const lift=Math.round(((w[0]+w[1]-H.peak[0]-H.peak[1])/2)/(2*Math.PI));q=sub(w,scale(pi,2*lift));const u=sub(q,H.peak);if(Math.max(-u[0],u[1])>1)return null;
 const divjet=rootTaylorAt(b,H,u);
 const vRoot=squareRoot(divjet);if(!vRoot)return null;
 const {j,jp,K,half,s,cw,s2}=jK(w),g=dif(square(j),c(H.h2)),gg=squareRoot(g),rk=squareRoot(K),uJet=[u,one,zero,zero,zero],zp=scl(quot(product(product(j,uJet),vRoot),scl(g,H.om)),I(lift%2===0?1:-1)),up=quot(scl(zp,neg(H.h)),square(j)),r=quot(gg,c(H.om)),rp=quot(product(j,jp),scl(gg,H.om)),den=product(j,rk),nr=quot(product(gg,zp),den),nf=quot(scl(rp,H.h),den),nz=scl(quot(product(gg,rp),den),I(-1));
 const h2=square(half),h7=product(half,product(h2,square(h2))),L=sum(sum(scl(half,Q(655,1000)),scl(h7,Q(874,1000))),sum(scl(product(trigJet(w,.5,true),s),Q(123,1000)),scl(s2,Q(353,1000))));
 const lam=Q(sign*87,100),x=sum(r,scl(nr,lam)),y=scl(nf,lam),t1=add(L[1],up[0]),t2=add(scale(L[2],2),up[1]),ph1=mul(H.om,t1),ph2=mul(H.om,t2),phsq=sq(ph1),C=trig(phase,true),S=trig(phase,false),rot=(x,y,z)=>[sub(mul(C,x),mul(S,y)),add(mul(S,x),mul(C,y)),z];
 const x2=sub(sub(scale(x[2],2),mul(phsq,x[0])),add(scale(mul(ph1,y[1]),2),mul(ph2,y[0]))),y2=add(sub(scale(y[2],2),mul(phsq,y[0])),add(scale(mul(ph1,x[1]),2),mul(ph2,x[0])));
 return{normal:rot(nr[0],nf[0],nz[0]),firstNormal:rot(sub(nr[1],mul(ph1,nf[0])),add(nf[1],mul(ph1,nr[0])),nz[1]),second:rot(x2,y2,add(add(zp[1],mul(H.h,t2)),scale(mul(lam,nz[2]),2)))};
}

function secondCompleteCircle(b,t,F=t.world.length){
 const {I,Q,one,zero,pi,add,sub,mul,div,sq,scale,root}=b.g,R=Q(87,100),a=Q(90,100),rho=Q(1801,1000),j=F/192;
 const plus=(x,y)=>x.map((v,i)=>add(v,y[i])),minus=(x,y)=>x.map((v,i)=>sub(v,y[i])),mulv=(c,x)=>x.map(v=>mul(c,v)),dot=(x,y)=>x.reduce((s,v,i)=>add(s,mul(v,y[i])),zero),n2=x=>x.reduce((s,v)=>add(s,sq(v)),zero),unit=x=>mulv(div(one,root(n2(x))),x),cross=(a,b)=>[sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))],hull=(a,b)=>a.map((x,i)=>[Math.min(x[0],b[i][0]),Math.max(x[1],b[i][1])]),meet=(a,b)=>a.map((x,i)=>{const z=[Math.max(x[0],b[i][0]),Math.min(x[1],b[i][1])];if(z[0]>z[1])throw Error('inconsistent signed center '+JSON.stringify([x,b[i]]));return z;});
 const wa=scale(t.dt,j),g0=deflatedCenterJet(b,wa,t.H,zero,-1);if(!g0)return {fail:1,diag:['initial jet']};t.anchor.Np=meet(t.anchor.Np,g0.firstNormal);t.anchor.N=meet(t.anchor.N,g0.normal);const N=t.anchor.N,E=unit(minus(t.anchor.T,mulv(R,t.anchor.Np))),J=cross(E,N),O=minus(t.anchor.v[0],mulv(a,N)),thr=sq(scale(R,2))[1],fail=[],stats=[];
 for(let z=0;z<2;z++){
 const sig=z===0?-1:1,ci=sig===1?1:2,big=add(a,scale(R,sig)),rad=sub(a,scale(R,sig)),local=new Set(),lo=[Infinity,Infinity,0];
 for(let side of [-1,1]){let jets=[];for(let k=0;k<Math.ceil(F*.06);k++){
  const i=(j+(side===1?k:-k-1)+F)%F,x=t.world[i],w=[scale(t.dt,i)[0],scale(t.dt,i+1)[1]],d=deflatedCenterJet(b,w,t.H,x.phase,sig);if(!d)break;
  const np=meet(x.Np,d.firstNormal);jets.push({a:plus(x.T,mulv(scale(R,sig),np)),b:d.second});
  let av=[zero,zero,zero],half=[zero,zero,zero];for(let m=0;m<12;m++){const l=Math.floor(k*m/12),u=Math.min(k,Math.floor((k+1)*(m+1)/12));let A=jets[l].a,B=jets[l].b;for(let n=l+1;n<=u;n++){A=hull(A,jets[n].a);B=hull(B,jets[n].b);}av=plus(av,mulv(Q(1,12),A));half=plus(half,mulv(Q(23-2*m,288),B));}
  const p=dot(N,half),u2=mul(sq(t.dt),[k*k,(k+1)**2]),den=add(big,mul(u2,p));let v=-Infinity;if(den[0]>0)v=sub(add(n2(av),scale(mul(sub(big,rad),p),2)),div(mul(rad,sq(dot(J,av))),den))[0];if(sig===-1){const v2=add(sq(dot(N,half)),sq(dot(J,half)));v=Math.max(v,sub(n2(av),scale(mul(rho,root([0,v2[1]])),2))[0]);}
  if(v>0){local.add(i);lo[0]=Math.min(lo[0],v);}
 }}
 if(!local.has(j)||!local.has(j-1))fail.push([sig,'anchor']);
 for(let i=0;i<F;i++){if(local.has(i))continue;const x=t.world[i],wi=[scale(t.dt,i)[0],scale(t.dt,i+1)[1]],d=deflatedCenterJet(b,wi,t.H,x.phase,sig),nn=d?meet(x.N,d.normal):x.N,np=d?meet(x.Np,d.firstNormal):x.Np,Y=meet(x.v[ci],plus(x.v[0],mulv(scale(R,sig),nn))),v=minus(Y,O),p=dot(v,E),rr=add(sq(dot(v,N)),sq(dot(v,J))),amp=root([Math.max(0,rr[0]),rr[1]]),d2=add(sq(p),sq(sub(amp,rad))),val=d2[0]-thr;if(val>0){lo[1]=Math.min(lo[1],val);continue;}
 const d1=plus(x.T,mulv(scale(R,sig),np));if(amp[0]>0){const slope=add(mul(p,dot(d1,E)),mul(sub(one,div(rad,amp)),add(mul(dot(v,N),dot(d1,N)),mul(dot(v,J),dot(d1,J)))));if(slope[0]>0||slope[1]<0){lo[2]++;continue;}}fail.push([sig,i,val]);}
 stats.push({local:local.size,lo});}return{fail:fail.length,diag:fail.slice(0,5),stats};}

function priceMeridianPair(b,t,ca,cb,lo,hi,initial=false){
const corner=priceCircularAttachment(b,t,ca,cb,lo,hi,initial),{I,Q,zero,one,add,sub,mul,div,sq,scale,root}=b.g,R=Q(87,100),a=Q(9,10),small=sub(a,R),large=add(a,R),F=t.world.length,u=121*F/192;
const plus=(x,y)=>x.map((v,i)=>add(v,y[i])),minus=(x,y)=>x.map((v,i)=>sub(v,y[i])),sv=(s,x)=>x.map(v=>mul(s,v)),dot=(x,y)=>x.reduce((s,v,i)=>add(s,mul(v,y[i])),zero),norm=x=>root(x.reduce((s,v)=>add(s,sq(v)),zero)),unit=x=>sv(div(one,norm(x)),x),meet=(x,y)=>x.map((a,i)=>{const b=y[i],q=[Math.max(a[0],b[0]),Math.min(a[1],b[1])];if(q[0]>q[1])throw Error('disjoint common foot');return q;}),cross=(a,b)=>[sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))];
const x=t.world[u-1],y=t.world[u],N1=meet(x.N,y.N),T1=meet(x.T,y.T),np=meet(x.Np,y.Np),O1=minus(meet(x.v[0],y.v[0]),sv(a,N1)),E1=unit(minus(T1,sv(R,np))),Ny=t.anchor.N,Oy=minus(t.anchor.v[0],sv(a,Ny)),Ey=unit(minus(t.anchor.T,sv(R,t.anchor.Np))),d=minus(Oy,O1);
function lower(E,N){const J=cross(E,N),proj=add(sq(dot(d,N)),sq(dot(d,J))),p=root([Math.max(0,proj[0]),proj[1]]);return sub(root(add(sq(dot(d,E)),sq(sub(p,large)))),small)[0];}
return{joint:Math.min(...corner.corners.filter(c=>c[0]===c[1]).map(c=>c[3])),spin:corner.edgeProjection,diag:corner.diagonal,cross:Math.min(lower(E1,N1),lower(Ey,Ny)),centerSeparation:norm(d)[0],bore:corner.bore,oldDiam:corner.maxD,mutualInnerDiam:add(norm(d),scale(small,2))[1]};
}

function coverMeridianPair(start,end){
const {base,cfg}=w.certifiedBase(),cache=new Map(),out=[],get=(F,s)=>{const id=F+'x'+s;if(!cache.has(id))cache.set(id,w.makeSharedLatitudeTable(base,F,s));return cache.get(id);};
for(let ix=start;ix<=end;ix++){const ca=controls[ix],cb=controls[ix+1],leaves=[],fail=[];let visits=0;function walk(k,d){const n=2**d,l=base.g.Q(ca.h*n+k*(cb.h-ca.h),1000*n)[0],u=base.g.Q(ca.h*n+(k+1)*(cb.h-ca.h),1000*n)[1];if(u-l>(u<1.1?.025:u<1.4?.008:u<1.52?.0025:.0012)){walk(2*k,d+1);walk(2*k+1,d+1);return;}
const F=u<1.45?1536:2304,s=u<1.45?20:32,B=get(F,s),t=relativeTongueTable(B,cfg,l,u,F,s,1,192),v=secondCompleteCircle(B,t),g=priceMeridianPair(B,t,ca,cb,k/n,(k+1)/n);visits++;
if(v.fail===0&&g.joint>0&&g.spin>0&&g.diag>0&&g.cross>1.75&&g.centerSeparation>1.85&&g.bore>1.75){leaves.push([k,d,F,s,v.stats,g.joint,g.spin,g.diag,g.cross,g.centerSeparation,g.bore]);return;}
if(d>=10){fail.push([k,d,v.fail,v.diag,g]);return;}walk(k*2,d+1);walk(k*2+1,d+1);}
walk(0,0);const mass=[...leaves,...fail].reduce((y,v)=>y+2**(-v[1]),0);if(mass!==1)throw Error('incomplete phase');out.push({ix,visits,leaves,fail});}return out;}

function priceAllAttachedArms(start,end){
const {base,cfg}=w.certifiedBase(),cache=new Map(),out=[],get=(F,s)=>{const id=F+'x'+s;if(!cache.has(id))cache.set(id,w.makeSharedLatitudeTable(base,F,s));return cache.get(id);};
for(let ix=start;ix<=end;ix++){let leaves=[],fail=[];const ca=controls[ix],cb=controls[ix+1];function walk(k,d){const n=2**d,h=cb.h-ca.h,lo=base.g.Q(ca.h*n+k*h,1000*n)[0],hi=base.g.Q(ca.h*n+(k+1)*h,1000*n)[1];if(hi-lo>.03){walk(2*k,d+1);walk(2*k+1,d+1);return;}const F=768,s=16,B=get(F,s),t=relativeTongueTable(B,cfg,lo,hi,F,s,1,192),v=repricePhysicalArm(B,t).least;if(v>1.77){leaves.push([k,d,v]);return;}if(d>=4){fail.push([k,d,v]);return;}walk(2*k,d+1);walk(2*k+1,d+1);}walk(0,0);out.push({ix,leaves,fail});}return out;}

function referenceArcLengths(){const {base}=w.certifiedBase(),g=base.g,{Q,I,zero,pi,sub,add,div,mul,sq,scale,root,trig}=g,F=192*256,dt=div(scale(pi,4),I(F)),bounds=[zero,zero];for(let i=0;i<F;i++){const t=[scale(dt,i)[0],scale(dt,i+1)[1]],{j,K}=base.analytic.evaluate(t),s=trig(t,false),c=trig(t,true),h=trig(scale(t,.5),false),hc=trig(scale(t,.5),true),c2=trig(scale(t,2),true),L=add(add(mul(Q(655,2000),hc),mul(Q(6118,2000),mul(hc,mul(sq(h),sq(sq(h)))))),add(mul(Q(123,1000),sub(mul(hc,c),scale(mul(h,s),.5))),mul(Q(706,1000),c2))),k=(i>=F/192&&i<121*F/192)?0:1;bounds[k]=add(bounds[k],mul(dt,root(add(K,sq(mul(j,L))))));}return bounds;}

function initial(){const {base,cfg}=w.certifiedBase(),F=1536,s=24,B=w.makeSharedLatitudeTable(base,F,s),c=controls[0],h=B.g.Q(c.h,1000),t=relativeTongueTable(B,cfg,h[0],h[1],F,s,1,192);const oldArm=repricePhysicalArm(B,t);return {oldArm,arcLengths:referenceArcLengths(),oldAndNew:[secondCompleteCircle(B,t),priceMeridianPair(B,t,c,c,0,0,true)]};}
if(require.main===module){const mode=process.argv[2]||'cover';if(mode==='initial')console.log(JSON.stringify(initial()));else if(mode==='cover'||mode==='arm')console.log(JSON.stringify((mode==='cover'?coverMeridianPair:priceAllAttachedArms)(Number(process.argv[3]||0),Number(process.argv[4]||11))));else throw Error('expected initial, arm or cover');}
module.exports={coverMeridianPair,initial,deflatedCenterJet,secondCompleteCircle,priceMeridianPair};
