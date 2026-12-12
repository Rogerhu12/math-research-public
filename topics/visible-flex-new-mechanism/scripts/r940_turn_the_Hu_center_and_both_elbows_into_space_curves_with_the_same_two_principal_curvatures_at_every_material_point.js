'use strict';
const geometry=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
const profile=require('./r940_compare_the_two_open_mouths_of_the_Hu_screw_patch_with_a_short_material_path.js');
function makePointwiseIsocurvedSphere(time){
 if(time<0||time>1)throw Error('invalid time');
 const r=.276,rho=.553,a=.355,leg=.92,phi=1.515,er=.001,eb=.006,rim=.2704,ec=.0002,initialMiddleTurn=.045,centralSpin=.6*time,armSpin=.475*time;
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
 function rotatedFrame(a,b,v){
  const m=Math.hypot(a,b),x=a/m,z=b/m,turn=scale(v,m),c=cos(turn),s=sin(turn),j=add(constant(1),scale(c,-1));
  return {T:[add(c,scale(j,x*x)),scale(s,z),scale(j,x*z)],n:[scale(s,-z),c,scale(s,x)],b:[scale(j,x*z),scale(s,-x),add(c,scale(j,z*z))]};
 }
 function shaft(s){return rotatedFrame(centralSpin,initialMiddleTurn,shape(s));}
 const j=shaft(a),get0=v=>v.map(q=>q[0]),TJ=get0(j.T),NJ=get0(j.n),BJ=get0(j.b);
 const cj=integrate(s=>get0(shaft(s).T),a,[a-eb]),memo=new Map();
 function arm(q){
  const v=rotatedFrame(armSpin,1,armTilt(q)),k=[TJ,NJ,BJ],out={};
  for(const col of ['T','n','b'])out[col]=k[0].map((_,i)=>k.reduce((a,n,j)=>add(a,scale(v[col][j],n[i])),constant(0)));
  return out;
 }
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

function encloseSharedPrincipalCurvatures(g,profile,n=2500){
 const {I,Q,one,pi,add,sub,mul,div,root,sq,scale,neg}=g,p=profile(g,100,4,10,97,true),sin=x=>p.trig(x,false),cos=x=>p.trig(x,true),r=Q(276,1000),R=Q(270259,1e6),rho=Q(553,1000),l=Q(355,1000),er=Q(1,1000),eb=Q(6,1000),k=Q(45,1000),phi=Q(1515,1000),psi=Q(6,10),spin=Q(475,1000),den=sub(l,div(eb,I(2))),lb=add(mul(rho,phi),er),leg=Q(92,100),rim=Q(2704,10000),ec=Q(2,10000),cy=Q(93,100);
 const aplus=(v,w)=>v.map((x,i)=>add(x,w[i])),smul=(v,b)=>v.map(x=>mul(x,b)),zero=[I(0),I(0),I(0)],base=I(0);
 function rotation(a,b,v){const m=root(add(sq(a),sq(b))),x=div(a,m),z=div(b,m),t=mul(m,v),c=cos(t),s=sin(t),j=sub(one,c);
  return [[add(c,mul(j,sq(x))),mul(s,z),mul(j,mul(x,z))],[neg(mul(s,z)),c,mul(s,x)],[mul(j,mul(x,z)),neg(mul(s,x)),add(c,mul(j,sq(z)))]];
 }
 function compose(frame,dir){return frame.reduce((acc,w,i)=>aplus(acc,smul(w,dir[i])),zero);}
 function cover(t){
  const A=mul(I(t),psi),B=mul(I(t),spin),frame=rotation(A,k,one),stepC=div(l,I(n)),stepB=div(lb,I(n));let C=zero,m=0;
  const radius=(v,h)=>add(root(add(add(sq(v[0]),sq(sub(v[1],cy))),sq(v[2]))),h)[1],ek=sub(l,eb);
  function track(direction,h){if(!t)m=Math.max(m,radius(C,h));C=aplus(C,smul(direction,h));}
  for(let i=0;i<n;i++){const s=[scale(stepC,i)[0],scale(stepC,i+1)[1]],f=s[1]<=ek[0]?div(s,den):[Math.max(0,div(ek,den)[0]),1];track(rotation(A,k,f)[0],stepC);}
  for(let i=0;i<n;i++){const q=[scale(stepB,i)[0],scale(stepB,i+1)[1]],v=q[0]>=er[1]&&q[1]<=sub(lb,er)[0]?div(sub(q,div(er,I(2))),rho):[Math.max(0,Math.min(phi[0],div(sub(q,er),rho)[0])),Math.max(0,Math.min(phi[1],div(q,rho)[1]))];track(compose(frame,rotation(B,one,v)[0]),stepB);}
  const T=compose(frame,rotation(B,one,phi)[0]);if(!t)m=Math.max(m,radius(C,base));C=aplus(C,smul(T,leg));if(!t)m=Math.max(m,radius(C,base));
  const polar=aplus(C,smul(T,[rim[0],add(rim,ec)[1]])),half=root(add(sq(polar[0]),sq(polar[2])));
  return {half,D:scale(add(add(I(m),r),ec),2)};
 }
 const old=cover(0),end=cover(1),h0=div(mul(r,psi),sub(den,mul(r,k))),h1=div(mul(r,spin),sub(rho,r)),h=I(Math.max(h0[1],h1[1])),E=div(h,root(add(I(4),sq(h)))),motion=div(sub(end.half,old.half),old.D),gap=div(sub(end.half,div(old.D,I(2))),old.D),turn=scale(add(k,phi),2);
 if(turn[1]>=pi[0]||add(r,R)[1]>=rho[0]||R[1]>=rim[0]||old.D[1]>=scale(R,10)[0]||motion[0]<=.3||gap[0]<=0||E[1]>=.237)throw Error('incomplete pointwise-curvature enclosure');
 const u=div(r,rho),z=sub(one,sq(u));
 const energy=mul(scale(sub(mul(rho,phi),er),2),mul(div(pi,r),mul(mul(sq(div(one,rho)),sq(div(spin,rho))),div(add(one,div(sq(u),I(4))),mul(mul(sq(z),z),root(z))))));
 return {terminalDirichletEnergyIncreaseFromConstantElbowsLower:energy[0],initialDiameterUpper:old.D[1],initialHalfChord:old.half,finalHalfChord:end.half,reach:R[0],totalAbsoluteCenterTurn:turn,globalNormalDiskJacobianLower:sub(one,div(add(r,R),rho))[0],registeredTwoSignedLower:motion[0],unmarkedLower:gap[0],centerShear:h0[1],armShear:h1[1],metricErrorUpper:E[1],quadratureIntervalsPerCurvatureBlock:n};
}

function priceIsocurvedWorld(t){
 const A=makePointwiseIsocurvedSphere(0),B=makePointwiseIsocurvedSphere(t),dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0),sub=(x,y)=>x.map((v,i)=>v-y[i]),cross=(x,y)=>[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]];
 const Z=makePointwiseIsocurvedSphere(1);
 const G=j=>[dot(j[1],j[1]),dot(j[1],j[2]),dot(j[2],j[2])],det=g=>g[0]*g[2]-g[1]**2,R=.270259,sites=[],stats={t,relativeInitial:0,focus:0,ordinary:0};
 const cuts=[0,A.a-.006,A.a,A.a+.001,A.a+A.lb-.001,A.a+A.lb,A.S,A.S+.0002,A.S+A.H-.0002,A.S+A.H];
 function addSurface(i,s,theta){
  const j=B.at(i,s,theta),a=A.at(i,s,theta),w=G(j),g=G(a),d=det(w),n=cross(j[1],j[2]).map(x=>x/Math.sqrt(d)),tr=(w[2]*g[0]+w[0]*g[2]-2*w[1]*g[1])/det(g),de=d/det(g);
  stats.relativeInitial=Math.max(stats.relativeInitial,(Math.abs(tr-2)+Math.sqrt(Math.max(0,tr*tr-4*de)))/2);
  const oN=cross(a[1],a[2]).map(x=>x/Math.sqrt(det(g))),oldII=a.slice(3).map(x=>i*dot(x,oN)),nowII=j.slice(3).map(x=>i*dot(x,n)),flat=G(Z.at(i,s,theta)),hh=g.map((x,k)=>(x+flat[k])/2),tt=(w[2]*hh[0]+w[0]*hh[2]-2*w[1]*hh[1])/det(hh);stats.staticMetric=Math.max(stats.staticMetric??0,(Math.abs(tt-2)+Math.sqrt(Math.max(0,tt*tt-4*d/det(hh))))/2);stats.fixedTensor=Math.max(stats.fixedTensor??0,...oldII.map((x,k)=>Math.abs(x-nowII[k]-(g[k]-w[k])/.276)));stats.areaDensityRelative=Math.max(stats.areaDensityRelative??0,Math.abs(Math.sqrt(d/det(g))-1));const traceOld=(g[2]*oldII[0]+g[0]*oldII[2]-2*g[1]*oldII[1])/det(g),traceNow=(w[2]*nowII[0]+w[0]*nowII[2]-2*w[1]*nowII[1])/d;stats.traceDifference=Math.max(stats.traceDifference??0,Math.abs(traceOld-traceNow));stats.gaussDifference=Math.max(stats.gaussDifference??0,Math.abs(det(oldII)/det(g)-det(nowII)/d));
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


function prove(){return encloseSharedPrincipalCurvatures(geometry(100,0,true),profile,4000);}
module.exports={makePointwiseIsocurvedSphere,prove,priceIsocurvedWorld};
if(require.main===module)console.log(JSON.stringify(process.argv[2]==='--world'?priceIsocurvedWorld(Number(process.argv[3]||0)):prove(),null,2));
