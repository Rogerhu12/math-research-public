'use strict';
const geometry=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
const profile=require('./r940_compare_the_two_open_mouths_of_the_Hu_screw_patch_with_a_short_material_path.js');
const parent=require('./r940_fit_both_transition_profiles_around_the_complete_exact_ruled_Hu_face.js');
const {huPoseMatrix}=require('./r940_move_the_far_Hu_shell_by_true_six_parameter_relative_poses_and_reprice_the_complete_shoulder.js');
const {buildHuSeparatedCoreFilm}=require('./r940_place_both_narrower_Hu_cores_and_build_the_complete_physical_shoulder_between_them.js');
const {priceHuSectionAt,applyHuTransitionWorld}=require('./r940_attach_the_protected_Hu_terminal_shoulders_to_the_true_exterior_with_full_world_jet_controls.js');
function makeHuAngularGraphBack(base,initial,t,parameters){
 const k=base.elbow,B=base.bend,st=base.straight,P=base.period,mid=st+B+st/2,flat=initial(mid),j=flat.J;
 const coeff=parameters.angles,dy=t*parameters.shift+(parameters.transient??0)*Math.sin(Math.PI*t),cache=new Map(),extent=.4;
 function angle(s){const x=s/extent;
  const A=(1-t)*k+t*coeff[0],B=t*coeff[1],C=t*coeff[2];
  return [s*(A+x*x*(B+C*x*x)),A+x*x*(3*B+5*C*x*x),x*(6*B+20*C*x*x)/extent];}
 const nodes=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],weights=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 function curve(s){
  if(cache.has(s))return cache.get(s);
  let x=0,y=flat.x+dy;for(let g=0;g<8;g++){const h=s/16,m=s*(g+.5)/8;for(let n=0;n<4;n++)for(let sign of [-1,1]){const a=angle(m+sign*h*nodes[n])[0];x+=h*j*weights[n]*Math.cos(a);y+=h*j*weights[n]*Math.sin(a);}}
  const [a,b,bb]=angle(s),q={x,y,T:[Math.cos(a),Math.sin(a),0],N:[-Math.sin(a),Math.cos(a),0],b,bb};cache.set(s,q);return q;
 }
 return {at(v){const p=initial(v),hh=p.x-flat.x;return {at(s){const {x,y,T,N,b,bb}=curve(s),j0=j-b*hh;
  return [[x+hh*N[0],y+hh*N[1],p.z],T.map(q=>j0*q),[p.x1*N[0],p.x1*N[1],p.z1],
   T.map((q,i)=>-bb*hh*q+b*j0*N[i]),T.map(q=>-b*p.x1*q),[p.x2*N[0],p.x2*N[1],p.z2]];
 }};},curve};
}
function huCurvedBackWorld(base,balanced,initial,seed,phase,matrix,film,par={angles:[2.4,0,0],shift:-.22}){
 const t=Math.min(1,phase/.8);
 const empty=Array(6).fill(0),move=[0,0,0,0,0,0],old=[{t:0,pose:empty},{t:1,pose:empty}],now=[{clock:0,pose:empty},{clock:phase||1,pose:move},{clock:1,pose:move}];
 const donor={...seed,options:{...seed.options,pitch:.4,yaw:0,shift:0,shiftSine:0}};
 return film(base,balanced,(b,k,p)=>makeHuAngularGraphBack(b,initial,t,par),initial,donor,old,now,matrix,phase,{cut:.97,nearCompression:.085,farCompression:.025});
}
function certifyHuAngularBackAndNear(g,profile,par,nt=70,ns=70,settings={}){
 const {I,Q,k,one,zero,pi,add,sub,mul,div,sq,scale,neg,root,expneg}=g,N=4000,sh=Q(par[3],1000);
 const prof=profile(g,N,4,10,97,true),{J,B,du,W,lowAngle,trig}=prof,j0=J[N],x0=div(sub(one,j0),k),step=Q(2,5*ns);
 const a=Q(par[0],1000),bb=Q(par[1],1000),c=Q(par[2],1000),u=Q(589,10000),qp=mul(u,lowAngle(div(add(u,mul(Q(65,1000),mul(Q(4,10),B))),W)));
 const R=Q(270259,1e6),maxR=div(mul(mul(k,lowAngle(Q(1,10))),mul(Q(3,100),B)),k),deltaJ=mul(k,maxR);
 const maxK=I(Math.max(k[1],add(a,add(scale(bb,3),scale(c,5)))[1])),thetaFirst=add(a,add(bb,c));
 const rel=div(mul(add(k,maxK),maxR),I(prof.Jedge[0])),strain=add(scale(rel,2),sq(rel));
 const crossSectionCurvature=div(mul(I(16384),sq(sq(sq(Q(1,10))))),Q(7,25));
 if(maxK[1]>=10||mul(Q(2,5),I(Math.max(k[1],thetaFirst[1])))[1]>=div(pi,I(2))[0]||crossSectionCurvature[1]>=.001)throw Error('meridian or centerline is outside its certified chart');
 const fmax=mul(Q(31,500),mul(root(div(mul(k,I(6435)),mul(Q(7,25),sq(sq(sq(W)))))),mul(sq(sq(u)),u)));
 const skin=settings.exactFlatNear?zero:[-qp[1],qp[1]],back=[-maxR[1],maxR[1]],hup=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])],ex=[[],[]];
 for(let sign=0;sign<2;sign++)for(let i=0;i<=ns;i++){const a=expneg(scale(step,6*i));ex[sign].push(sign?a:div(one,a));}
 let closest=1,wit=null;const by=[];
 const absmin=v=>Math.max(0,v[0],-v[1]);const lo=(x,y)=>root(add(sq(I(absmin(x))),sq(I(absmin(y)))))[0];
 for(let it=0;it<=nt;it++){
  const t=it===nt?one:[Q(it,nt)[0],Q(it+1,nt)[1]],ntEnd=it===nt;
  const nr=[],fr=[],tac=add(k,mul(t,sub(a,k))),tbc=mul(t,bb),tcc=mul(t,c),yc=sub(add(x0,mul(t,sh)),mul(settings.transientMagnitude??Q(26,100),trig(mul(pi,t),false)));
  for(let sg=0;sg<2;sg++){let nx=zero,ny=zero,theta=zero,fx=zero,fy=yc;
   for(let i=0;i<ns;i++){const X=[Q(i,ns)[0],Q(i+1,ns)[1]],xx=sq(X),A=mul(mul(Q(2,5),X),add(tac,mul(xx,add(tbc,mul(tcc,xx)))));
    const fx1=add(fx,mul(mul(step,j0),trig(A,true))),fy1=add(fy,mul(mul(step,j0),trig(A,false)));
    fr.push([add(sg?neg(hup(fx,fx1)):hup(fx,fx1),back),add(hup(fy,fy1),back)]);fx=fx1;fy=fy1;
    if(!ntEnd){const E=hup(ex[sg][i],ex[sg][i+1]),inc=div(mul(k,sub(one,t)),add(one,mul(t,sub(E,one)))),th=add(theta,mul(step,inc)),ar=hup(theta,th);
     const x1=add(nx,mul(step,trig(ar,true))),y1=add(ny,mul(step,trig(ar,false)));
     nr.push([add(sg?neg(hup(nx,x1)):hup(nx,x1),skin),add(hup(ny,y1),skin)]);theta=th;nx=x1;ny=y1;}}
  }
  if(ntEnd&&settings.exactFlatNear)nr.push([I(-.4000000000000001,.4000000000000001),zero]);else if(ntEnd)nr.push([I(-.459,.459),[-fmax[1],fmax[1]]]);
  let d=1;for(const n of nr)for(const f of fr)d=Math.min(d,lo(sub(n[0],f[0]),sub(n[1],f[1])));
  if(d<closest){closest=d;wit=it;}by.push(d);
 }
 if(closest<=scale(R,2)[1]||strain[1]>=1e-6||add(I(maxR[1]),R)[1]>=div(j0,maxK)[0])throw Error('the requested moving patches failed a metric or rolling-ball inequality');
 return {crossSectionCurvature:crossSectionCurvature[1],maximumBackDisplacement:maxR[1],relativeMetricErrorBound:strain[1],minimumCenterlineRadius:div(j0,maxK)[0],halfAngleUpper:mul(Q(2,5),I(Math.max(k[1],thetaFirst[1])))[1],wholeTimeSeparationLower:closest,wit,by};
}
const parameters={angles:[1.520,2.207,.045],shift:-.304,transient:-.26};
function actual(t){
 const {base,bal,initial,seed,J}=parent.loadHuTransitionWorld();
 const film=huCurvedBackWorld(base,bal,initial,seed,t,huPoseMatrix,buildHuSeparatedCoreFilm,parameters);
 const gauge=(s,v)=>{const p=initial(v);return {J:p.J,vs:0,vz:1/p.H,w:v,ws:0,wv:1,wss:0,wsv:0,wvv:0};};
 return {base,seed,film,gauge,J};
}
module.exports={makeHuAngularGraphBack,certifyHuAngularBackAndNear,actual};
if(require.main===module){
 if(process.argv[2]==='--world'){const t=Number(process.argv[3]??1),a=actual(t);let f=a.film;
  if(process.argv[4]){const d=JSON.parse(require('fs').readFileSync(process.argv[4],'utf8')),l=d.terminalLayer;if(l&&t)f=applyHuTransitionWorld(a.base,f,a.gauge,a.J.bernsteinJets,l.options,l.result.c.map(x=>t*x));}
  console.log(JSON.stringify(priceHuSectionAt(a.base,a.seed,f,a.gauge,t,173,19)));
 }else{const g=geometry(100,0,true);console.log(JSON.stringify(certifyHuAngularBackAndNear(g,profile,[1520,2207,45,-304],150,120)));}
}
