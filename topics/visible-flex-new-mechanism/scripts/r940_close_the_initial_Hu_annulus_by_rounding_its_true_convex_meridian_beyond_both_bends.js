'use strict';
const geometry=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
const profile=require('./r940_compare_the_two_open_mouths_of_the_Hu_screw_patch_with_a_short_material_path.js');
const parent=require('./r940_certify_two_exact_Hu_collars_on_the_clipped_initial_surface_and_roll_the_far_one_as_a_spatial_developable.js');
function certifyHuClosedInitialCaps(g,profile,old){
 const {I,Q,one,pi,k,sub,add,mul,div,sq,root,scale}=g,r=Q(270259,1e6),radius=Q(2704,10000),ramp=Q(2,10000),tail=Q(8,1000),half=Q(2,5),m=profile(g,4000,4,10,97,true);
 const upperK=Math.max(old.mixed.actualMixedUpper,old.mixed.remainingOriginalCurvatureUpper,old.near.worstNearTransitionCurvature,old.far.farTransitionCurvature);
 const reachOldMeridian=div(one,I(upperK)),roundingLoss=add(radius,ramp);
 const innerHorizontalRadius=div(one,k),maxTurn=mul(k,add(half,tail));
 const endStart=mul(k,half),xx=sq(endStart),cosUpper=add(sub(one,div(xx,I(2))),div(sq(xx),I(24)));
 const horizontalDistance=div(sub(m.J[m.J.length-1],one),k);
 const xHalf=add(add(innerHorizontalRadius,tail),add(horizontalDistance,mul(roundingLoss,cosUpper)));
 const yWidth=add(add(innerHorizontalRadius,tail),add(horizontalDistance,roundingLoss));
 const zWidth=add(m.B,Q(64,1000)),diameter=root(add(add(sq(scale(xHalf,2)),sq(yWidth)),sq(zWidth)));
 if(!(upperK>0&&roundingLoss[1]<reachOldMeridian[0]&&r[1]<radius[0]&&maxTurn[1]<div(pi,I(2))[0]&&cosUpper[1]<.29&&diameter[1]<scale(r,10)[0]))throw Error('closed initial cap geometry failed');
 return {workingRadiusLower:r[0],centerlineHalfTurnUpper:maxTurn[1],meridianCurvatureUpper:upperK,meridianRadiusLower:reachOldMeridian[0],maximumInwardRoundingDistance:roundingLoss[1],normalTubeMinimumJacobianFactor:sub(one,mul(k,r))[0],horizontalHalfWidth:xHalf[1],horizontalOtherWidth:yWidth[1],verticalWidth:zWidth[1],ownDiameterUpper:diameter[1],diameterRelativeReachLower:div(r,diameter)[0]};
}
function makeClosedHuReference(base,initial,N=1536,leg=0){
 const P=base.period,k=base.elbow,r=.2704,h=.0002,ext=.008,L=r*Math.PI/2+h,end=ext+leg+L,C0=2*Math.PI;
 const mul=(a,s)=>a.map(q=>q*s),add=(a,b)=>a.map((q,i)=>q+b[i]),z3=[0,0,0],nodes=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],weights=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 function integral(f,a,b){let z=0;const d=(b-a)/2,m=(b+a)/2;if(!d)return 0;for(let j=0;j<4;j++)z+=weights[j]*(f(m-d*nodes[j])+f(m+d*nodes[j]));return d*z;}
 const ps=Array.from({length:N+1},(_,i)=>initial(i*P/N)),ls=[0],angs=[0];
 for(let i=0;i<N;i++){ls.push(ls[i]+integral(v=>initial(v).H,P*i/N,P*(i+1)/N));const a=ps[i],b=ps[i+1];angs.push(angs[i]+Math.atan2(a.x1*b.z1-a.z1*b.x1,a.x1*b.x1+a.z1*b.z1));}
 const g=2*Math.PI/ls[N],cache=new Map();function mer(v){if(v>=P)return {...ps[N],arc:ls[N],alpha:C0};if(v<=0)return {...ps[0],arc:0,alpha:0};const i=Math.min(N-1,Math.floor(v*N/P)),v0=i*P/N,a=ps[i],b=initial(v),arc=ls[i]+integral(x=>initial(x).H,v0,v),alpha=angs[i]+Math.atan2(a.x1*b.z1-a.z1*b.x1,a.x1*b.x1+a.z1*b.z1);
 return {...b,alpha,arc};}
 function slope(q){if(q<=0)return [0,0];if(q>=L)return [Math.PI/2,0];if(q<h)return [q*q/(2*h*r),q/(h*r)];if(q>L-h){const x=L-q;return [Math.PI/2-x*x/(2*h*r),x/(h*r)];}return [(q-h/2)/r,1/r];}
 function rounded(q){if(cache.has(q))return cache.get(q);const q0=Math.min(L,Math.max(0,q)),cut=[0,Math.min(h,q0),Math.min(L-h,q0),q0];let A=0,B=0;for(let j=1;j<cut.length;j++){A+=integral(x=>Math.sin(slope(x)[0]),cut[j-1],cut[j]);B+=integral(x=>Math.cos(slope(x)[0]),cut[j-1],cut[j]);}const [theta,kap]=slope(q0),a=Math.sin(theta),b=Math.cos(theta);const data={A,B,a,b,ap:b*kap,bp:-a*kap};cache.set(q,data);return data;}
 function profile(v,A){const p=mer(v),tar=(1-g*A)*p.arc;let lo=0,hi=P,w=v;
  for(let j=0;j<55;j++){const z=mer(w),a=z.arc-A*z.alpha-tar;if(Math.abs(a)<2e-14)break;if(a>0)hi=w;else lo=w;const curv=(z.x1*z.z2-z.z1*z.x2)/z.H**3,n=w-a/(z.H*(1-A*curv));w=(n>lo&&n<hi)?n:(lo+hi)/2;}
  const z=mer(w);if(Math.abs(z.arc-A*z.alpha-tar)>4.e-11)throw Error("parallel arclength inversion did not converge");const kap=(z.x1*z.z2-z.z1*z.x2)/z.H**3,kp=kap/(1-A*kap),T=[z.x1/z.H,z.z1/z.H],n=[T[1],-T[0]],d=z.alpha-g*p.arc,e=(1-g*A)*p.H;
  return {w,x:add([z.x,z.z],mul(n,-A)),v:mul(T,e),A:add(mul(n,-1),mul(T,d)),vv:add(mul(T,(1-g*A)*p.H1),mul(n,-kp*e*e)),Av:add(mul(T,-g*p.H),mul(n,-kp*e*d)),AA:mul(n,-kp*d*d)};}
 function frame(side,q){
  const u=Math.min(1,Math.max(0,q/ext)),turn=x=>k*(.4+ext*(x-x**3+x**4/2)),a=turn(u),T=[Math.cos(a),side*Math.sin(a),0],n=[-side*Math.sin(a),Math.cos(a),0];
  const X=[side*(Math.sin(.4*k)/k+ext*integral(x=>Math.cos(turn(x)),0,u)),(1-Math.cos(.4*k))/k+ext*integral(x=>Math.sin(turn(x)),0,u),0];return {X,T,n,k:k*(1-3*u*u+2*u**3),kp:side*k*(-6*u+6*u*u)/ext};}
 function cap(side,q,v){v=((v%P)+P)%P;const f=frame(side,q),n=f.n,T=f.T,hv=(x)=>[n[0]*x[0],n[1]*x[0],x[1]];
  if(q<=ext){const p=initial(v),J=1-f.k*p.x;return [add(f.X,hv([p.x,p.z])),mul(T,side*J),hv([p.x1,p.z1]),add(mul(T,-f.kp*p.x),mul(n,f.k*J)),mul(T,-side*f.k*p.x1),hv([p.x2,p.z2])];}
  if(q<=ext+leg){const p=initial(v);return [add(add(f.X,mul(T,side*(q-ext))),hv([p.x,p.z])),mul(T,side),hv([p.x1,p.z1]),z3,z3,hv([p.x2,p.z2])];}
  const u=rounded(q-ext-leg),b=profile(v,u.A),x=add(add(f.X,mul(T,side*(leg+u.B))),hv(b.x));
  return [x,add(mul(T,side*u.b),hv(mul(b.A,u.a))),hv(b.v),add(mul(T,side*u.bp),hv(add(mul(b.AA,u.a*u.a),mul(b.A,u.ap)))),hv(mul(b.Av,u.a)),hv(b.vv)];}
 function disk(side,z,v){const b=cap(side,end,v),o=cap(side,end,0),f=frame(side,ext);const ctr=add(o[0],mul(f.n,-(.27105-rounded(L).A))),rel=b[0].map((x,i)=>x-ctr[i]);return add(ctr,mul(rel,z));}
 return {end,ext,L,r,h,leg,cap,disk,mer,profile,frame,rounded};}
function transportClosedHuEnds(base,ref,initial,current,settings={}){
 const add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]),mul=(a,c)=>a.map(x=>x*c),zero=()=>[0,0,0],width=settings.reflectionWidth??.145,cut=settings.cut??.425,factors=[[1,6],[2,-8],[3,3]];
 if(!(width>0&&width<.8/3&&cut<ref.end&&cut>0))throw Error('transition must fit inside the genuine cylindrical and rounded domain');
 return [-1,1].map(side=>{const s0=.4*side,midFront=base.straight/2,midBack=base.bend+1.5*base.straight;
  const endpoints=field=>[field.at(midFront).at(s0)[0],field.at(midBack).at(s0)[0]],a=endpoints(initial),b=endpoints(current);
  const angle=z=>Math.atan2(z[1][1]-z[0][1],z[1][0]-z[0][0]),nearTheta=f=>{const T=f.at(midFront).at(s0)[1];return Math.atan2(T[1],T[0]);},d=settings.followNear?nearTheta(current)-nearTheta(initial)-(settings.opening??0)*side*base.elbow*ref.ext/2:angle(b)-angle(a),cs=Math.cos(d),sn=Math.sin(d),Rot=x=>[cs*x[0]-sn*x[1],sn*x[0]+cs*x[1],x[2]],m0=settings.followNear?a[0]:mul(add(a[0],a[1]),.5),m1=settings.followNear?b[0]:mul(add(b[0],b[1]),.5),tr=sub(m1,Rot(m0));
  const tf=x=>add(Rot(x),tr);
  return {side,rot:d,translation:tr,at(v){const old=initial.at(v),now=current.at(v);
   return {at(q){const j=ref.cap(side,q,v).map((v,i)=>i?Rot(v):tf(v));if(q>=cut)return j;
    const y=q/cut,chi=1-y**3*(10-15*y+6*y*y),cp=-30*y*y*(1-y)**2/cut,cpp=-60*y*(1-y)*(1-2*y)/(cut*cut),z=Math.tanh(q/width),w=width*z,wp=1-z*z,wpp=-2*z*wp/width,D=Array.from({length:6},zero);
    for(const [a,b] of factors){const s=s0-side*a*w,sq=-side*a*wp,sqq=-side*a*wpp,x=old.at(s),y=now.at(s),p=y.map((r,i)=>sub(r,i?Rot(x[i]):tf(x[i])));const u=[p[0],mul(p[1],sq),p[2],add(mul(p[3],sq*sq),mul(p[1],sqq)),mul(p[4],sq),p[5]];
     for(let i=0;i<6;i++)D[i]=add(D[i],mul(u[i],b));}
    for(let i=0;i<6;i++)j[i]=add(j[i],mul(D[i],chi));j[1]=add(j[1],mul(D[0],cp));j[3]=add(j[3],add(mul(D[1],2*cp),mul(D[0],cpp)));j[4]=add(j[4],mul(D[2],cp));return j;
   }};
  },disk(z,v){return tf(ref.disk(side,z,v));},rotate:Rot,axis:Rot(ref.frame(side,ref.ext).T).map(x=>side*x)};
 });
}
function priceHuCompleteClosedSkin(base,old,newer,p0,p1,settings={}){
 const P=base.period,R=settings.radius??.270259,nv=settings.radial??64,ns=settings.longitudinal??11,nq=settings.capRings??13,nth=settings.capAngles??48;
 const groups=['annulus','left','right'],feet=[],stats=Object.fromEntries(groups.map(g=>[g,{metric:[0],regular:[0],areaElement:[Infinity]}])),chords={},dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
 function foot(tag,label,a,b){const G=z=>[dot(z[1],z[1]),dot(z[1],z[2]),dot(z[2],z[2])],u=G(a),w=G(b),A=u[0]*u[2]-u[1]**2,B=w[0]*w[2]-w[1]**2;
 if(!(A>0&&B>0))throw Error('singular inspected foot '+tag+JSON.stringify(label));
 const tr=(u[2]*w[0]+u[0]*w[2]-2*u[1]*w[1])/A,disc=Math.sqrt(Math.max(0,tr*tr-4*B/A)),e=(Math.abs(tr-2)+disc)/2,N=cross(b[1],b[2]).map(x=>x/Math.sqrt(B));
 const H=b.slice(3).map(x=>dot(N,x)),trS=(w[0]*H[2]+w[2]*H[0]-2*w[1]*H[1])/B,reg=R*(Math.abs(trS)+Math.sqrt(Math.max(0,trS*trS-4*(H[0]*H[2]-H[1]**2)/B)))/2;
 const t=stats[tag];if(e>t.metric[0])t.metric=[e,...label];if(reg>t.regular[0])t.regular=[reg,...label];if(B/A<t.areaElement[0])t.areaElement=[B/A,...label];feet.push({tag,id:feet.length,label,X:b[0],N,initial:a[0]});}
 const rows=Array.from({length:nv},(_,i)=>P*(i+.29)/nv);
 rows.push(0,base.straight,base.straight+.072,P-.072,base.straight+.97*base.bend,P-.97*base.bend);
 for(const v of rows){const a=old.at(v),b=newer.at(v);for(let i=0;i<ns;i++){const s=-.4+.8*i/(ns-1);foot('annulus',[s,v],a.at(s),b.at(s));}}
 for(let side=0;side<2;side++){const a=p0[side],b=p1[side],tag=groups[side+1];for(let j=0;j<nth;j++){const v=P*(j+.13)/nth,z=a.at(v),y=b.at(v);
  for(let k=0;k<nq;k++){const q=settings.end*(k+.17)/nq;foot(tag,[q,v],z.at(q),y.at(q));}}
  for(const frac of [0,.35,.72,1])for(let iv=0;iv<(frac?24:1);iv++){const v=P*iv/24;function flat(o){const n=o.axis,t=[-n[1],n[0],0],e=[0,0,1],z=[0,0,0];return [o.disk(frac,v),t,e,z,z,z];}foot(tag,['disk',frac,v],flat(a),flat(b));}}
 let pairs=0,diameter=[0];
 for(let i=0;i<feet.length;i++){const a=feet[i];for(let j=0;j<i;j++){const b=feet[j],d0=a.initial[0]-b.initial[0],d1=a.initial[1]-b.initial[1],d2=a.initial[2]-b.initial[2],ds=d0*d0+d1*d1+d2*d2;if(ds>diameter[0])diameter=[ds,i,j];
 const x=a.X[0]-b.X[0],y=a.X[1]-b.X[1],z=a.X[2]-b.X[2],d=x*x+y*y+z*z;if(d<1.e-22)continue;
 const u=2*R*Math.abs(x*a.N[0]+y*a.N[1]+z*a.N[2])/d,v=2*R*Math.abs(x*b.N[0]+y*b.N[1]+z*b.N[2])/d,k=[a.tag,b.tag].sort().join('/'),m=Math.max(u,v);
 if(m>(chords[k]?.[0]??0))chords[k]=u>v?[u,i,j]:[v,j,i];pairs+=2;}}
 const decode=i=>[feet[i].tag,...feet[i].label];
 return {stats,pairs,materialSites:feet.length,initialDiameterLowerSample:[Math.sqrt(diameter[0]),decode(diameter[1]),decode(diameter[2])],ordinary:Object.fromEntries(Object.entries(chords).map(([k,a])=>[k,[a[0],decode(a[1]),decode(a[2])]]))};
}
function certifyLongHuLegs(g,profile,length,centerY,grid=4000){
 const {I,Q,one,zero,k,pi,add,sub,mul,div,sq,root,neg,scale}=g,p=profile(g,grid,4,10,97,true),B=p.B,R=Q(270259,1e6),ext=Q(8,1000),rh=Q(2704,1e4),h=Q(2,10000),roll=add(rh,h),half=Q(2,5),r0=div(one,k),t0=mul(half,k),t1=mul(add(half,div(ext,I(2))),k);
 const c0=p.trig(t0,true),s0=p.trig(t0,false),c1=p.trig(t1,true),s1=p.trig(t1,false),cy=Q(centerY,1000),a=Q(length,1000),l=add(a,roll);
 const cx=add(mul(s0,r0),mul(ext,[c1[0],c0[1]])),cz=add(mul(sub(one,c0),r0),mul(ext,[s0[0],s1[1]]));
 let z=Q(32,1000),dmax=0,ws=null;
 for(let i=0;i<grid;i++){const rx=div(sub(one,[p.J[i][0],p.J[i+1][1]]),k),zn=add(z,mul(p.du,p.cs[i])),zz=[Math.min(z[0],zn[0]),Math.max(z[1],zn[1])];
 // Every blended original meridian lies in the convex hull of the full curve. Its subsequent radial change has size at most .000062.
 const sph=root(add(sq(sub(rx,cy)),sq(zz))),dx=add(sub(cx,mul(s1,rx)),mul(c1,l)),dy=sub(add(add(cz,mul(c1,rx)),mul(s1,l)),cy),last=root(add(add(sq(dx),sq(dy)),sq(zz)));
 const extra=mul(ext,sub(one,mul(k,rx))),ma=Math.max(add(sph,extra)[1],last[1]);if(ma>dmax){dmax=ma;ws=i;}z=zn;}
 const diameter=scale(add(I(dmax),Q(62,1e6)),2);
 // Use q in the rounded leg where the turn equals half the final centerline angle; A and B differ from r_*(1-cosθ),r_*sinθ by terms between zero and h.
 const v=div(t1,I(2)),sn=p.trig(v,false),co=p.trig(v,true),support=mul(rh,sub(scale(sn,2),s1));
 const gain=sub(add(sub(half,cx),add(mul(a,sub(one,c1)),support)),mul(h,s1));
 // The final rigid image is aligned to the near terminal tangent at s=.4, using the exact position of that material point as pivot.
 const terminalChord=scale(add(add(half,a),mul(rh,sn)),2),haus=div(sub(terminalChord,diameter),I(2));
 return {terminalChordLower:terminalChord[0],unmarkedHausdorffLower:haus[0],unmarkedNormalizedLower:div(haus,diameter)[0],length:length/1000,centerY:centerY/1000,diameterUpper:diameter[1],maximumCell:ws,markedHalfChordIncreaseLower:gain[0],normalizedMarkedLower:div(gain,diameter)[0],reachRelativeLower:div(R,diameter)[0],thetaEnd:t1};
}
function makeFullyRollingHuMovie(base,initial,ref,u,options={}){
 const uniform=options.uniform??true,globalScale=options.similarity??false,M=2.827,c=1-u,k=base.elbow,e=ref.ext;
 if(!(u>=0&&u<=1)||globalScale&&!uniform)throw Error('unsupported centerline or scaling clock');
 const neutral=options.neutralOrigin??0;
 if(neutral&&(!uniform||c<=0||neutral>0))throw Error('the neutral section requires a positive uniform curvature fraction');
 const sigma=globalScale?Math.sqrt(M/(1+c*(M-1))):1;
 const nodes=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],wt=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 const integrate=(f,a,b)=>{let v=0;const m=(a+b)/2,h=(b-a)/2;for(let i=0;i<4;i++)v+=wt[i]*(f(m+h*nodes[i])+f(m-h*nodes[i]));return h*v;},sum=(x,y)=>x.map((a,i)=>a+y[i]),mul=(x,s)=>x.map(a=>a*s);
 const rawCurv=s=>uniform?k*c:k*c/(1+u*Math.expm1(6*s)),rawSlope=s=>uniform?0:-6*rawCurv(s)*(1-rawCurv(s)/k);
 const clock=s=>uniform?k*c*s:k*(s-Math.log1p(u*Math.expm1(6*s))/6);
 const cache=new Map();
 function curve(s){if(cache.has(s))return cache.get(s);const sg=Math.sign(s)||1,abs=Math.abs(s),d=Math.max(0,Math.min(1,(abs-.4)/e)),lo=Math.min(.4,abs)*sg,w=1-3*d*d+2*d*d*d,kw=x=>rawCurv(sg*(.4+x*e))*(1-3*x*x+2*x**3),ang=x=>clock(lo)+sg*e*integrate(kw,0,x);
 const a=ang(d),T=[Math.cos(a),Math.sin(a),0],n=[-Math.sin(a),Math.cos(a),0];let X=[0,0,0];for(let i=0;i<4;i++){X[0]+=integrate(x=>Math.cos(clock(x)),lo*i/4,lo*(i+1)/4);X[1]+=integrate(x=>Math.sin(clock(x)),lo*i/4,lo*(i+1)/4);}X[0]+=sg*e*integrate(x=>Math.cos(ang(x)),0,d);X[1]+=sg*e*integrate(x=>Math.sin(ang(x)),0,d);
 const s1=sg*Math.min(abs,.4+e),K=rawCurv(s1)*w,K1=rawSlope(s1)*w+rawCurv(s1)*sg*(-6*d+6*d*d)/e;
 if(neutral){const offset=-(1-c)*neutral/c; X[0]+=offset*Math.sin(a);X[1]+=offset*(1-Math.cos(a));}
 const speed=neutral?1+(c-1)*neutral*K/c:1,acceleration=neutral?(c-1)*neutral*K1/c:0;
 const data={X,T,n,K,K1,a,speed,acceleration};cache.set(s,data);return data;}
 function tube(s,p,sg){const o=curve(s),hv=(x,z)=>[o.n[0]*x,o.n[1]*x,z],J=o.speed-o.K*p.x;
 return [sum(o.X,hv(p.x,p.z)),mul(o.T,sg*J),hv(p.x1,p.z1),sum(mul(o.T,o.acceleration-o.K1*p.x),mul(o.n,o.K*J)),mul(o.T,-sg*o.K*p.x1),hv(p.x2,p.z2)].map(x=>mul(x,sigma));}
 const open={at(v){const m=initial(v);return {at(s){return tube(s,m,1);}};}};
 const caps=[-1,1].map(side=>{const end=curve(side*(.4+e)),old=ref.frame(side,e),angle=end.a-Math.atan2(old.T[1],old.T[0]),co=Math.cos(angle),si=Math.sin(angle),R=x=>[co*x[0]-si*x[1],si*x[0]+co*x[1],x[2]],point=x=>mul(sum(end.X,R(x.map((v,k)=>v-old.X[k]))),sigma);
 return {side,axis:end.T.map(x=>x*side),disk(f,v){return point(ref.disk(side,f,v));},
  at(v){const p=initial(v);return {at(q){if(q<=e)return tube(side*(.4+q),p,side);
    return ref.cap(side,q,v).map((j,i)=>i?mul(R(j),sigma):point(j));}};}};
 });
 return {open,caps,curve,sigma,ref};}
function certifyWholeRollingMotion(){
 const g=geometry(100,0,true),initial=parent.certify(),tube=certifyHuClosedInitialCaps(g,profile,initial),macros=certifyLongHuLegs(g,profile,940,690,4000),p=profile(g,4000,4,10,97,true),M=g.Q(2827,1000);
 if(p.J[p.J.length-1][1]>=M[0])throw Error('the initial longitudinal length exceeds the metric envelope');
 const error=g.div(g.sub(M,g.one),g.add(M,g.one)),factor=g.root(M),chord=g.mul(factor,g.I(macros.terminalChordLower)),haus=g.div(g.sub(chord,g.I(macros.diameterUpper)),g.I(2));
 return {tube,macros,maximumLongitudinalFactor:p.J[p.J.length-1][1],scaleSquaredAtTerminal:M,spectralUpper:error[1],scaledTerminalChordLower:chord[0],scaledHausdorffNormalizedLower:g.div(haus,g.I(macros.diameterUpper))[0],scaledMaterialNormalizedLower:g.div(g.add(g.I(macros.markedHalfChordIncreaseLower),g.div(g.mul(g.sub(factor,g.one),g.I(macros.terminalChordLower)),g.I(2))),g.I(macros.diameterUpper))[0]};
}
function certifyTruncatedRollingMovie(g,profile,cStar,theta,diameterUpper,grid=4000){
 const {I,Q,one,k,pi,add,sub,mul,div,root,scale}=g, p=profile(g,grid,4,10,97,true), M=Q(2827,1000),R=Q(270259,1000000),r=Q(2704,10000),h=Q(2,10000),a=Q(94,100),e=Q(8,1000),half=Q(2,5),D=I(diameterUpper);
 if(!(p.J[p.J.length-1][1]<M[0]&&cStar[0]>0&&cStar[1]<1&&theta[0]>0&&theta[1]<div(pi,I(2))[0]))throw Error('invalid meridian certificate or terminal parameters');
 const sin=x=>p.trig(x,false),cos=x=>p.trig(x,true);
 const A=mul(r,sub(one,cos(theta))),B=mul(r,sin(theta)),Awin=[A[0],add(A,h)[1]],Bwin=[B[0],add(B,h)[1]];
 function halfChord(c){
   const t0=mul(mul(k,c),half),phi=mul(mul(k,c),add(half,div(e,I(2)))),cx=add(div(sin(t0),mul(k,c)),mul(e,[cos(phi)[0],cos(t0)[1]]));
   return add(add(cx,mul(add(a,Bwin),cos(phi))),mul(Awin,sin(phi)));
 }
 const old=halfChord(one),ratio=div(M,add(one,mul(cStar,sub(M,one)))),scale1=root(ratio),end=mul(scale1,halfChord(cStar)),delta=div(sub(end,old),D),haus=div(sub(scale(end,2),D),scale(D,2)),error=div(sub(ratio,one),add(ratio,one));
 if(delta[0]<=.30||haus[0]<=0||D[1]>=scale(R,10)[0])throw Error('a whole-body inequality is undecided');
 return {terminalCurvatureFraction:cStar,capAngle:theta,initialMarkedHalfChord:old,terminalMarkedHalfChord:end,terminalSimilarity:scale1,commonMetricFactor:ratio,spectralUpper:error[1],signedMaterialNormalizedLower:delta[0],unmarkedNormalizedLower:haus[0],initialDiameterUpper:D[1],uniformReachLower:R[0]};
}
function proveClosedInitial(){return certifyHuClosedInitialCaps(geometry(100,0,true),profile,parent.certify());}
module.exports={certifyHuClosedInitialCaps,proveClosedInitial,makeClosedHuReference,transportClosedHuEnds,priceHuCompleteClosedSkin};
function actualClosed(t,data,capSettings){
 const P=parent.actual(0,data.parameters),Q=parent.actual(t,data.parameters),apply=require('./r940_attach_the_protected_Hu_terminal_shoulders_to_the_true_exterior_with_full_world_jet_controls.js').applyHuTransitionWorld;
 let old=P.film,now=Q.film;
 for(const l of [...data.physicalLayers,data.nextAnnulus].filter(Boolean)){
  const i=l.weights.findIndex(z=>z[0]>=t);if(i<0)throw Error('material clock exceeded');const a=l.weights[Math.max(0,i-1)],b=l.weights[i],w=i? a[1]+(b[1]-a[1])*(t-a[0])/(b[0]-a[0]):b[1];
  if(w)now=apply(Q.base,now,Q.gauge,Q.J.bernsteinJets,l.options,l.controls.map(x=>w*x));
 }
 const ref=makeClosedHuReference(P.base,P.clipped,capSettings.meridianNodes??768,capSettings.leg??0);
 const initialCaps=transportClosedHuEnds(P.base,ref,old,old,capSettings),movingCaps=transportClosedHuEnds(Q.base,ref,old,now,{...capSettings,opening:Math.min(1,t/.8)});
 return {ref,old,now,initialCaps,movingCaps,base:P.base};
}
module.exports.actualClosed=actualClosed;module.exports.makeFullyRollingHuMovie=makeFullyRollingHuMovie;module.exports.certifyWholeRollingMotion=certifyWholeRollingMotion;
if(require.main===module){
 if(process.argv[2]==='--truncated-proof'){const g=geometry(100,0,true),m=certifyLongHuLegs(g,profile,940,690);console.log(JSON.stringify(certifyTruncatedRollingMovie(g,profile,g.Q(584,1000),g.Q(13,10),m.diameterUpper)));}
 else if(process.argv[2]==='--complete-proof')console.log(JSON.stringify(certifyWholeRollingMotion()));
 else if(process.argv[2]==='--complete-world'){
 const base=parent.actual(0),ref=makeClosedHuReference(base.base,base.clipped,768,.94),u=Number(process.argv[3]??1)*(process.argv[4]==='truncated'?.416:1),a=makeFullyRollingHuMovie(base.base,base.clipped,ref,0),b=makeFullyRollingHuMovie(base.base,base.clipped,ref,u,{uniform:true,similarity:process.argv[4]!=='unscaled'});console.log(JSON.stringify(priceHuCompleteClosedSkin(base.base,a.open,b.open,a.caps,b.caps,{end:ref.end,radial:71,longitudinal:11,capRings:26,capAngles:43})));
 }else if(process.argv[2]==='--long-legs'){const g=geometry(100,0,true);console.log(JSON.stringify(certifyLongHuLegs(g,profile,940,690,4000)));}
 else if(process.argv[2]==='--world'||process.argv[2]==='--long-world'){
  const data=require('../computations/20261212-the-repositioned-Hu-shoulders-and-both-rounded-polar-disks.json'),t=Number(process.argv[3]??.8),settings=process.argv[2]==='--long-world'?{reflectionWidth:Number(process.argv[4]??.039),cut:.42,leg:.94,followNear:true}:{reflectionWidth:Number(process.argv[4]??.145),cut:.42};
  const s=actualClosed(t,data,settings);console.log(JSON.stringify(priceHuCompleteClosedSkin(s.base,s.old,s.now,s.initialCaps,s.movingCaps,{end:s.ref.end,radial:71,longitudinal:11,capRings:settings.leg?26:14,capAngles:43})));
 }else console.log(JSON.stringify(proveClosedInitial()));
}