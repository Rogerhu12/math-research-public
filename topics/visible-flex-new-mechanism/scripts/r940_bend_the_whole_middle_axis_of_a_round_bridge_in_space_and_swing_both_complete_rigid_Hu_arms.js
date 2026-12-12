'use strict';
const geometry=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
const profile=require('./r940_compare_the_two_open_mouths_of_the_Hu_screw_patch_with_a_short_material_path.js');
function makeSpatialHuBridge(time,parameters={}){
 if(time<0||time>1)throw Error('invalid time');
 const r=.276,rho=.553,a=.355,leg=.92,phi=1.56,er=.001,eb=.006,rim=.2704,ec=.0002,delta=(parameters.turn??.1)*time,psi=(parameters.spin??.96)*time,gamma=(parameters.skew??.08)*time;
 const lb=rho*phi+er,S=a+lb+leg,H=rim*Math.PI/2+ec;
 const sm=x=>x**3*(10-15*x+6*x*x),smD=x=>30*x*x*(1-x)*(1-x),F=x=>x**4*(2.5-3*x+x*x);
 const A=(x,y)=>x.map((v,i)=>v+y[i]),M=(x,c)=>x.map(v=>v*c),cv=(x,y,z)=>[x,y,z];
 const add=(x,y)=>x.map((v,i)=>v+y[i]),mul=(x,y)=>[x[0]*y[0],x[1]*y[0]+x[0]*y[1],x[2]*y[0]+2*x[1]*y[1]+x[0]*y[2]],scale=(x,c)=>x.map(z=>z*c),constant=x=>[x,0,0];
 const sin=x=>[Math.sin(x[0]),Math.cos(x[0])*x[1],Math.cos(x[0])*x[2]-Math.sin(x[0])*x[1]**2],cos=x=>[Math.cos(x[0]),-Math.sin(x[0])*x[1],-Math.sin(x[0])*x[2]-Math.cos(x[0])*x[1]**2];
 const ab=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],wt=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 function quad(f,x,y){let n=[0,0,0];const mid=(x+y)/2,h=(y-x)/2;for(let i=0;i<4;i++)for(const sign of [-1,1])n=A(n,M(f(mid+h*sign*ab[i]),h*wt[i]));return n;}
 function integrate(f,x,cuts){let v=[0,0,0],lo=0;for(const e of [...cuts,x]){const hi=Math.min(e,x);if(hi>lo)v=A(v,quad(f,lo,hi));lo=hi;if(lo>=x)break;}return v;}
 function shape(s){const den=a-eb/2;if(s<a-eb)return [s/den,1/den,0];const x=(a-s)/eb;return [1-eb*F(x)/den,sm(x)/den,-smD(x)/(eb*den)];}
 function armTilt(s){
  if(s<=0)return [0,0,0];if(s>=lb)return [phi,0,0];
  if(s<er)return [er*F(s/er)/rho,sm(s/er)/rho,smD(s/er)/(rho*er)];
  if(s>lb-er){const x=(lb-s)/er;return [phi-er*F(x)/rho,sm(x)/rho,-smD(x)/(rho*er)];}
  return [(s-er/2)/rho,1/rho,0];
 }
 function shaft(s){
  const f=shape(s),al=scale(f,-delta),be=scale(mul(f,add(constant(1),scale(f,-1))),gamma),ca=cos(al),sa=sin(al),cb=cos(be),sb=sin(be),q=add(scale(f,psi),scale(be,-1)),cq=cos(q),sq=sin(q);
  const T=[ca,mul(sa,cb),mul(sa,sb)],U=[scale(sa,-1),mul(ca,cb),mul(ca,sb)],V=[constant(0),scale(sb,-1),cb],n=U.map((w,i)=>add(mul(w,cq),mul(V[i],sq))),b=U.map((w,i)=>add(scale(mul(w,sq),-1),mul(V[i],cq)));
  return {T,n,b};
 }
 const j=shaft(a),get0=v=>v.map(q=>q[0]),TJ=get0(j.T),NJ=get0(j.n),BJ=get0(j.b);
 const cj=integrate(s=>get0(shaft(s).T),a,[a-eb]),memo=new Map();
 function arm(q){const ph=armTilt(q),c=cos(ph),sn=sin(ph);return {T:TJ.map((x,i)=>add(scale(c,x),scale(sn,NJ[i]))),n:TJ.map((x,i)=>add(scale(sn,-x),scale(c,NJ[i]))),b:BJ.map(constant)};}
 const bendEnd=integrate(s=>get0(arm(s).T),lb,[er,lb-er]),je=arm(lb),TE=get0(je.T),NE=get0(je.n),BE=get0(je.b),ce=A(A(cj,bendEnd),M(TE,leg)); 
 function chart(s){
  if(memo.has(s))return memo.get(s);let J,C;
  if(s<=a){J=shaft(s);C=integrate(v=>get0(shaft(v).T),s,[a-eb]);}
  else{const q=s-a;J=arm(q);C=q<lb?A(cj,integrate(v=>get0(arm(v).T),q,[er,lb-er])):A(A(cj,bendEnd),M(TE,q-lb));}
  const p={C:C.map((v,i)=>[v,J.T[i][0],J.T[i][1]]),n:J.n,b:J.b};memo.set(s,p);return p;
 }
 function capTheta(q){if(q<ec)return [q*q/(2*ec*rim),q/(ec*rim)];if(q>H-ec){const d=H-q;return [Math.PI/2-d*d/(2*ec*rim),d/(ec*rim)];}return [(q-ec/2)/rim,1/rim];}
 function capRad(q){const v=integrate(s=>{const th=capTheta(s)[0];return [Math.sin(th),Math.cos(th),0];},q,[ec,H-ec]);const [th,k]=capTheta(q);return {rr:[r-v[0],-Math.sin(th),-k*Math.cos(th)],ax:[v[1],Math.cos(th),-k*Math.sin(th)]};}
 function positive(s,theta){
  let C,n,b,rr;if(s<=S){({C,n,b}=chart(s));rr=constant(r);}
  else{const u=capRad(Math.min(H,s-S));rr=u.rr;n=NE.map(constant);b=BE.map(constant);C=ce.map((x,i)=>add(constant(x),scale(u.ax,TE[i])));}
  const c=Math.cos(theta),sn=Math.sin(theta),N=n.map((v,i)=>mul(rr,add(scale(v,c),scale(b[i],sn)))),V=n.map((v,i)=>mul(rr,add(scale(v,-sn),scale(b[i],c)))),X=C.map((v,i)=>add(v,N[i])),col=(v,k)=>v.map(x=>x[k]);
  return [col(X,0),col(X,1),col(V,0),col(X,2),col(V,1),M(col(N,0),-1)];
 }
 function at(side,s,theta){const v=positive(s,side*theta);if(side>0)return v;
  return v.map((row,k)=>{const flip=k===2||k===4?-1:1;return [-row[0]*flip,row[1]*flip,-row[2]*flip];});}
 function disk(side,x,y){const u=capRad(H);const p=A(A(ce,M(TE,u.ax[0])),M(A(M(NE,x),M(BE,side*y)),u.rr[0]));return side>0?p:[-p[0],p[1],-p[2]];}
 return {time,r,a,lb,S,H,at,disk,center(s){return get0(chart(s).C);},materialPeriod:2*Math.PI};
}

function certifySpatialBridge(g,previous){
 const {I,Q,one,zero,pi,add,sub,mul,div,sq,root,scale}=g,p=previous(g,100,4,10,97,true);
 const sin=x=>p.trig(x,false),cos=x=>p.trig(x,true),r=Q(276,1000),rho=Q(553,1000),a=Q(355,1000),leg=Q(92,100),phi=Q(156,100),er=Q(1,1000),eb=Q(6,1000),rim=Q(2704,10000),ec=Q(2,10000),R=Q(270259,1e6),d=Q(1,10),psi=Q(96,100),gamma=Q(8,100),cy=Q(924,1000);
 const fprime=div(one,sub(a,div(eb,I(2)))),S=sin(phi),C=cos(phi),A=add(mul(rho,S),mul(leg,C)),B=add(mul(rho,sub(one,C)),mul(leg,S)),x=add(A,a),y=B;
 const ar2=add(add(sq(a),sq(sub(cy,rho))),add(sq(rho),scale(mul(rho,root(add(sq(a),sq(sub(cy,rho))))),2)));
 const end2=add(sq(x),sq(sub(y,cy))),D=scale(add(add(root(I(Math.max(ar2[1],end2[1]))),r),add(er,ec)),2);
 const P=add(A,mul(rim,C)),V=add(B,mul(rim,S)),start=add(add(a,P),add(er,ec));
 const endX=add(mul(add(a,P),cos(d)),mul(mul(V,cos(psi)),sin(d)));
 const endZ=sub(mul(V,sin(psi)),div(mul(mul(a,d),gamma),I(4))),half=root(add(sq(endX),sq(endZ))),gain=sub(half,start);
 const dK=mul(fprime,add(d,mul(d,gamma))),hmax=mul(mul(r,fprime),add(psi,div(mul(sq(d),gamma),I(2)))),jmax=mul(r,dK);
 const eShear=div(hmax,root(add(I(4),sq(hmax)))),E=add(eShear,mul(jmax,add(I(2),jmax)));
 const rad=add(r,R),centerCommon=cos(scale(d,2)),midFoot=sub(centerCommon,mul(rad,dK)),sideHalf=sub(mul(a,cos(d)),mul(rad,sin(d))),armFoot=sub(one,div(rad,rho));
 const e=Q(1,1e6),al=root(div(sub(one,e),add(one,e))),bt=div(one,al),gap=sub(bt,al),L=scale(a,2),loss=div(mul(mul(r,bt),gap),mul(al,R)),rp2=scale(mul(sq(bt),loss),2),vmin=root(sub(sq(al),rp2));
 const dif=sub(sq(bt),sq(al)),turn=div(dif,scale(mul(mul(r,al),vmin),4)),spin=div(dif,scale(mul(r,sq(al)),2)),speed=I(Math.max(sub(one,vmin)[1],sub(bt,one)[1])),Cerr=add(mul(L,speed),div(mul(mul(bt,turn),sq(L)),I(2))),rot=mul(L,add(turn,spin)),any=add(Cerr,scale(rot,3));
 if(D[1]>=scale(R,10)[0]||div(gain,D)[0]<=.3||midFoot[0]<=0||armFoot[0]<=0||sideHalf[0]<=0||E[1]>=.55||any[1]>=.000027)throw Error('uncertified bridge bound');
 return {initialDiameterUpper:D[1],uniformReachLower:R[0],markedTwoSignsLower:div(gain,D)[0],unmarkedLower:div(sub(half,div(D,I(2))),D)[0],finiteStaticMetricUpper:E[1],spatialMiddleCurvatureUpper:dK[1],middleNormalDiskInjectivityMargin:midFoot[0],openArmNormalJacobianMargin:armFoot[0],rollingRightArmXAxisSeparationLower:sideHalf[0],firstHalfChordUpper:start[1],lastHalfChordLower:half[0],arbitraryCircularBridgeAtOnePpm:{maxRadiusSlopeSquared:rp2[1],minCenterSpeed:vmin[0],maxBishopAngularSpeed:turn[1],maxMaterialAngularSpeed:spin[1],maxRelativeCapCenterPosition:Cerr[1],maxTerminalRotationRadians:rot[1],maxWholeWorldDisplacement:any[1]}};
}

function priceCompleteSpatialBridge(t){
 const A=makeSpatialHuBridge(0),B=makeSpatialHuBridge(t),dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0),sub=(x,y)=>x.map((v,i)=>v-y[i]),cross=(x,y)=>[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]];
 const G=j=>[dot(j[1],j[1]),dot(j[1],j[2]),dot(j[2],j[2])],det=g=>g[0]*g[2]-g[1]**2,R=.270259,sites=[],stats={t,relativeInitial:0,focus:0,ordinary:0};
 const cuts=[0,A.a-.006,A.a,A.a+.001,A.a+A.lb-.001,A.a+A.lb,A.S,A.S+.0002,A.S+A.H-.0002,A.S+A.H];
 function addSurface(i,s,theta){
  const j=B.at(i,s,theta),a=A.at(i,s,theta),w=G(j),g=G(a),d=det(w),n=cross(j[1],j[2]).map(x=>x/Math.sqrt(d)),tr=(w[2]*g[0]+w[0]*g[2]-2*w[1]*g[1])/det(g),de=d/det(g);
  stats.relativeInitial=Math.max(stats.relativeInitial,(Math.abs(tr-2)+Math.sqrt(Math.max(0,tr*tr-4*de)))/2);
  const z=j.slice(3).map(x=>dot(x,n)),trS=(w[2]*z[0]+w[0]*z[2]-2*w[1]*z[1])/d;
  stats.focus=Math.max(stats.focus,R*(Math.abs(trS)+Math.sqrt(Math.max(0,trS*trS-4*(z[0]*z[2]-z[1]*z[1])/d)))/2);
  sites.push([j[0],n]);
 }
 for(const i of [-1,1]){
  for(let m=0;m+1<cuts.length;m++)for(let j=0;j<5;j++)for(let k=0;k<19;k++)addSurface(i,cuts[m]+(cuts[m+1]-cuts[m])*(j+.49)/5,2*Math.PI*(k+.23)/19);
  const center=B.disk(i,0,0),dx=sub(B.disk(i,1,0),center),dy=sub(B.disk(i,0,1),center),v=cross(dx,dy),n=v.map(x=>x/Math.hypot(...v));
  sites.push([center,n]);
  for(const m of [.33,.66,.99])for(let k=0;k<19;k++)sites.push([B.disk(i,m*Math.cos(k*2*Math.PI/19),m*Math.sin(k*2*Math.PI/19)),n]);
 }
 for(let j=0;j<sites.length;j++)for(let k=0;k<j;k++){const d=sub(sites[j][0],sites[k][0]),m=dot(d,d);if(m>1e-20)stats.ordinary=Math.max(stats.ordinary,2*R*Math.max(Math.abs(dot(sites[j][1],d)),Math.abs(dot(sites[k][1],d)))/m);}
 const axisRight=B.disk(1,0,0),axisLeft=B.disk(-1,0,0),mid=[.07,.14,.23,.31].map(s=>B.center(s));
 stats.endpointHalfChord=Math.hypot(...sub(axisRight,axisLeft))/2;stats.middleCenterTetrahedronSixVolume=dot(sub(mid[1],mid[0]),cross(sub(mid[2],mid[0]),sub(mid[3],mid[0])));stats.orderedPairs=sites.length*(sites.length-1);return stats;
}

function prove(){return certifySpatialBridge(geometry(100,0,true),profile);}
module.exports={prove,makeSpatialHuBridge,priceCompleteSpatialBridge};
if(require.main===module)console.log(JSON.stringify(process.argv[2]==='--world'?priceCompleteSpatialBridge(Number(process.argv[3]||0)):prove(),null,2));
