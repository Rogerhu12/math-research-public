'use strict';
const geometry=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
const profile=require('./r940_compare_the_two_open_mouths_of_the_Hu_screw_patch_with_a_short_material_path.js');
const neutral=require('./r940_bend_the_complete_Hu_sphere_about_the_neutral_line_of_its_centrally_symmetric_meridian_and_keep_both_integrals.js');
const closed=require('./r940_close_the_initial_Hu_annulus_by_rounding_its_true_convex_meridian_beyond_both_bends.js');
function makeRearrangedWorld(seed,c){
 if(!(c>0&&c<1))throw Error('all curvature packets require positive widths');
 const {base,ref,section}=seed,b=seed.neutral,k=base.elbow,e=ref.ext,S=.4+e,phi=k*(.4+e/2),Lb=S-b*phi,N=8,H=(1-c)*Lb/(2*N),roll=2*N;
 const pos=(s)=>{if(s<=.4)return [k*s,k,0];if(s>=S)return [phi,0,0];const u=(s-.4)/e;return [k*(.4+e*(u-u**3+u**4/2)),k*(1-3*u*u+2*u**3),k*(-6*u+6*u*u)/e];};
 const ls=s=>s-b*pos(s)[0],cn=ls(.4);
 function template(q){
  const u=Math.max(0,Math.min(Lb,q));let s;
  if(u<=cn)s=u/(1-b*k);
  else {let lo=.4,hi=S;for(let j=0;j<51;j++){const p=(hi+lo)/2;if(ls(p)<u)lo=p;else hi=p;}s=(lo+hi)/2;}
  const [a,v,w]=pos(s),h=1-b*v;return [a,v/h,w/(h*h*h)];
 }
 function wave(q){
  if(q<=c*Lb){const v=template(q/c);return [c*v[0],v[1],v[2]/c];}
  if(q>=Lb)return [c*phi,0,0];
  const num=Math.max(0,Math.min(roll-1,Math.floor((q-c*Lb)/H))),u=(q-c*Lb)/H-num,slope=u<.5?-1:1,sg=[1,-1,-1,1][num%4],prev=[0,1,0,-1][num%4];
  const a=template(Math.abs(2*u-1)*Lb),amp=H*phi/Lb;
  return [c*phi+prev*amp+sg*H*(phi+slope*a[0])/(2*Lb),sg*a[1],sg*slope*a[2]*2*Lb/H];
 }
 const nodes=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],weights=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763],cuts=[0,c*cn,c*Lb];
 for(let j=0;j<roll;j++)for(const u of [(1-cn/Lb)/2,.5,(1+cn/Lb)/2,1])cuts.push(c*Lb+(j+u)*H);
 cuts[cuts.length-1]=Lb;
 const quad=(l,r)=>{let x=0,y=0;const mid=(l+r)/2,h=(r-l)/2;for(let i=0;i<4;i++)for(const sign of [-1,1]){const th=wave(mid+sign*h*nodes[i])[0];x+=h*weights[i]*Math.cos(th);y+=h*weights[i]*Math.sin(th);}return [x,y];};
 const xy=[[0,b]],cache=new Map();for(let j=1;j<cuts.length;j++){const z=quad(cuts[j-1],cuts[j]),p=xy[j-1];xy.push([p[0]+z[0],p[1]+z[1]]);}
 function center(s){
  if(cache.has(s))return cache.get(s);const q=ls(s);let i=0;while(i+1<cuts.length&&q>=cuts[i+1])i++;const [angle,kap,dk]=wave(q),x0=xy[i],extra=quad(cuts[i],q),p=pos(s);
  const v={x:x0[0]+extra[0],y:x0[1]+extra[1],co:Math.cos(angle),sn:Math.sin(angle),kap,dk,dq:1-b*p[1],d2q:-b*p[2]};cache.set(s,v);return v;
 }
 const add=(a,b)=>a.map((v,i)=>v+b[i]),mul=(a,k)=>a.map(v=>v*k);
 function tube(side,s,v,ds){
  const h=center(s),p=section(v),g=1-h.kap*(p.x-b),T=[side*h.co,h.sn,0],n=[-side*h.sn,h.co,0],nw=(x,z)=>[x*n[0],x*n[1],z],J=h.dq*g,dd=h.d2q*g-h.dq*h.dq*h.dk*(p.x-b);
  return [add([side*h.x,h.y,0],nw(p.x-b,p.z)),mul(T,ds*J),nw(p.x1,p.z1),add(mul(T,dd),mul(n,h.kap*g*h.dq*h.dq)),mul(T,-ds*h.dq*h.kap*p.x1),nw(p.x2,p.z2)];
 }
 const open={at(v){return {at(s){return tube(s<0?-1:1,Math.abs(s),v,s<0?-1:1);}};}};
 const caps=[-1,1].map(side=>{
  const h=center(S),old=ref.frame(side,e),angle=side*c*phi-Math.atan2(old.T[1],old.T[0]),co=Math.cos(angle),sn=Math.sin(angle),rot=x=>[co*x[0]-sn*x[1],sn*x[0]+co*x[1],x[2]],oldcenter=add(old.X,mul(old.n,b)),nc=[side*h.x,h.y,0],point=x=>add(nc,rot(x.map((v,i)=>v-oldcenter[i])));
  return {side,axis:[side*h.co,h.sn,0],disk(f,v){return point(ref.disk(side,f,v));},at(v){return {at(q){
   if(q<=e)return tube(side,.4+q,v,1);return ref.cap(side,q,v).map((x,i)=>i?rot(x):point(x));
  }};}};
 });
 return {open,caps,neutral:b,neutralHalfLength:Lb,centralFraction:c};
}

function certifyRearrangedCurvatureLaw(g,parent){
 const {I,Q,one,k,pi,add,sub,mul,div,sq,scale}=g,b=parent.neutralOrigin,w=parent.sectionWidth,R=Q(270259,1000000),L=Q(94,100),e=Q(8,1000),edge=Q(408,1000),half=Q(2,5),phi=mul(k,Q(404,1000));
 const width=div(w,I(2)),Lb=sub(edge,mul(b,phi)),peak=div(k,sub(one,mul(b,k))),c0=Q(9999,10000),c1=Q(47,100),angle=Q(955,1000),rim=Q(2704,10000),h=Q(2,10000);
 const angularPerturbation=mul(sub(one,c0),add(mul(Q(17,16),phi),mul(peak,Lb))),position=mul(angularPerturbation,add(add(Lb,L),add(add(rim,h),width))),D=add(I(parent.initialDiameterUpper),scale(position,2));
 const J=sub(one,mul(peak,add(width,R))),gamma=mul(peak,width),error=div(scale(gamma,2),add(one,sq(gamma)));
 const model=profile(g,100,4,10,97,true),sin=a=>model.trig(a,false),cos=a=>model.trig(a,true),A=mul(rim,sub(one,cos(angle))),B=mul(rim,sin(angle)),Aw=[A[0],add(A,h)[1]],Bw=[B[0],add(B,h)[1]];
 function halfChord(c){const t0=mul(mul(k,c),half),end=mul(c,phi),advance=add(div(sin(t0),mul(k,c)),mul(e,[cos(end)[0],cos(t0)[1]])),slope=div(mul(sub(one,c),phi),I(16)),project=[sub(one,div(sq(slope),I(2)))[0],1];return add(mul(c,advance),add(mul(cos(end),add(add(L,Bw),mul(mul(sub(one,c),Lb),project))),mul(Aw,sin(end))));}
 const a=halfChord(c0),z=halfChord(c1),marked=div(sub(z,a),D),haus=div(sub(z,div(D,I(2))),D);
 if(J[0]<=0||D[1]>=scale(R,10)[0]||marked[0]<=.30||haus[0]<=0||error[1]>=1)throw Error('undecided whole-body bound');
 return {initialCentralFraction:c0,terminalCentralFraction:c1,markerCapAngle:angle,neutralHalfLength:Lb,maximumNeutralCurvature:peak,minimumNormalStripJacobian:J[0],initialPerturbationOfAngleUpper:angularPerturbation[1],initialUniformMaterialDisplacementUpper:position[1],initialDiameterUpper:D[1],uniformReachLower:R[0],signedMaterialNormalizedLower:marked[0],unmarkedNormalizedLower:haus[0],staticMetricSpectralUpper:error[1],initialHalfChord:a,terminalHalfChord:z};
}
function actual(t,nodes=768){if(!(t>=0&&t<=1))throw Error('time outside [0,1]');const seed=neutral.actualNeutral(0,nodes),c=.9999+(.47-.9999)*t;return {seed,old:makeRearrangedWorld(seed,.9999),film:makeRearrangedWorld(seed,c)};}
module.exports={actual,makeRearrangedWorld,certifyRearrangedCurvatureLaw};
if(require.main===module){
 if(process.argv[2]==='--world'){const {seed,old,film}=actual(Number(process.argv[3]??1));console.log(JSON.stringify(closed.priceHuCompleteClosedSkin(seed.base,old.open,film.open,old.caps,film.caps,{end:seed.ref.end,radial:71,longitudinal:41,capRings:26,capAngles:43})));}
 else console.log(JSON.stringify(certifyRearrangedCurvatureLaw(geometry(100,0,true),neutral.prove())));
}
