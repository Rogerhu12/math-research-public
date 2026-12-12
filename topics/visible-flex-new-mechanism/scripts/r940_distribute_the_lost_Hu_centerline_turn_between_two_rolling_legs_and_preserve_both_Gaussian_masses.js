'use strict';
const geometry=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
const neutral=require('./r940_bend_the_complete_Hu_sphere_about_the_neutral_line_of_its_centrally_symmetric_meridian_and_keep_both_integrals.js');
const closed=require('./r940_close_the_initial_Hu_annulus_by_rounding_its_true_convex_meridian_beyond_both_bends.js');
function makeGaussBalancedMovie(neutral,t,section){
 const {base,ref,film}=neutral,b=neutral.neutral,leg=ref.leg,N=8,h=leg/(2*N),theta0=base.elbow*(.4+ref.ext/2),c=1-.48*t;
 const amplitude=(1-c)*theta0/(leg*(7/8));
 const smooth=x=>x*x*x*(10-15*x+6*x*x),slope=x=>30*x*x*(1-x)*(1-x),primitive=x=>x**4*(2.5-3*x+x*x);
 function bend(u){if(u<.125){const x=8*u;return [smooth(x),8*slope(x),primitive(x)/8];}
  if(u>.875){const x=8*(1-u);return [smooth(x),-8*slope(x),7/8-primitive(x)/8];}return [1,0,u-1/16];}
 function wave(x){
  if(x<=0||x>=leg)return {angle:0,curvature:0,derivative:0};
  const j=Math.min(2*N-1,Math.floor(x/h)),u=x/h-j,v=bend(u),sign=Math.floor(j/2)%2?-1:1,even=j%2===0,mode=even?sign:-sign;
  return {angle:sign*amplitude*h*(even?v[2]:7/8-v[2]),curvature:mode*amplitude*v[0],derivative:mode*amplitude*v[1]/h};
 }
 const nodes=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],ws=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763],cuts=[0];
 for(let j=0;j<2*N;j++)for(const r of [.125,.875,1])cuts.push((j+r)*h);
 function quadrature(l,r){const a=(r+l)/2,d=(r-l)/2;let v=[0,0];for(let i=0;i<4;i++)for(const sign of [-1,1]){const z=wave(a+sign*d*nodes[i]).angle;v[0]+=ws[i]*d*Math.cos(z);v[1]+=ws[i]*d*Math.sin(z);}return v;}
 const integral=[[0,0]];for(let j=1;j<cuts.length;j++){const w=quadrature(cuts[j-1],cuts[j]),p=integral[j-1];integral.push([p[0]+w[0],p[1]+w[1]]);}
 const cache=new Map();
 function local(x){if(cache.has(x))return cache.get(x);
  let j=0;while(j+1<cuts.length&&cuts[j+1]<=x)j++;
  const q=wave(x),sn=Math.sin(q.angle),co=Math.cos(q.angle),part=quadrature(cuts[j],x),X=integral[j][0]+part[0]+b*sn,Y=integral[j][1]+part[1]+b*(1-co);
  const data={...q,sn,co,X,Y};cache.set(x,data);return data;}
 const caps=[-1,1].map((side,i)=>{
  const old=film.caps[i],f=film.curve(side*(.4+ref.ext)),T0=f.T.map(z=>side*z),n0=f.n;
  const vec=(x,y,z=0)=>[x*T0[0]+y*n0[0],x*T0[1]+y*n0[1],z],add=(a,b)=>a.map((x,i)=>x+b[i]),times=(a,s)=>a.map(x=>s*x);
  const end=local(leg),delta=vec(end.X-leg,end.Y),shift=p=>add(p,delta);
  return {side,axis:old.axis,disk(frac,v){return shift(old.disk(frac,v));},at(v){const prev=old.at(v),p=section(v);return {at(q){
   if(q<=ref.ext)return prev.at(q);
   if(q>=ref.ext+leg){const z=prev.at(q);return [shift(z[0]),...z.slice(1)];}
   const w=local(q-ref.ext),K=w.curvature,J=1+K*(b-p.x),T=vec(w.co,w.sn),n=vec(-w.sn,w.co),norm=(x,z)=>[x*n[0],x*n[1],z];
   return [add(f.X,add(vec(w.X,w.Y),norm(p.x,p.z))),times(T,J),norm(p.x1,p.z1),
    add(times(T,w.derivative*(b-p.x)),times(n,K*J)),times(T,-K*p.x1),norm(p.x2,p.z2)];
  }};}};
 });
 return {open:film.open,caps,endLoss:leg-local(leg).X,terminalPerpendicularDisplacement:local(leg).Y,amplitude};
}

function certifyBalancedLegs(){
 const g=geometry(100,0,true),{I,Q,one,k,add,sub,mul,div,sq,scale}=g,p=neutral.prove(),previous=p.spectralUpper,w=p.sectionWidth,b=div(w,I(2)),R=Q(270259,1e6),L=Q(94,100);
 const phi=mul(k,Q(404,1000)),d=Q(52,100),lost=mul(sub(one,d),phi),amplitude=div(lost,mul(L,Q(7,8))),slope=mul(amplitude,b);
 const norm= sub(one,mul(amplitude,add(R,b))),oldNorm=sub(one,mul(k,R));
 const low=sub(one,slope),high=add(one,slope),e1=div(sub(one,sq(low)),add(one,sq(low))),e2=div(sub(sq(high),one),add(sq(high),one));
 const maxTurn=div(lost,I(16)),loss=div(mul(L,sq(maxTurn)),I(2)),half=sub(p.terminalHalfChord,loss),D=I(p.initialDiameterUpper);
 const marked=div(sub(half,p.initialHalfChord),D),haus=div(sub(half,div(D,I(2))),D);
 if(Math.min(norm[0],oldNorm[0])<=0||Math.max(e1[1],e2[1])>=previous||marked[0]<=.30||haus[0]<=0)throw Error('leg contact, metric or displacement bound was lost');
 return {terminalCurvatureFraction:d,edgeRadius:R,maximumLegAngleDeviation:maxTurn[1],maximumLegCurvature:amplitude[1],legNormalStripJacobianLower:norm[0],oldCentralNormalStripJacobianLower:oldNorm[0],legMaximumSpectralError:Math.max(e1[1],e2[1]),wholeSpectralUpper:previous,terminalHalfChordLower:half[0],lossAtEachCompleteLegUpper:loss[1],initialHalfChordUpper:p.initialHalfChord[1],markedNormalizedLower:marked[0],unmarkedNormalizedLower:haus[0],initialDiameterUpper:p.initialDiameterUpper,constantNegativeGaussianMass:scale(phi,4),constantPositiveGaussianMass:add(scale(g.pi,4),scale(phi,4))};
}
module.exports={makeGaussBalancedMovie,certifyBalancedLegs};
if(require.main===module){
 if(process.argv[2]==='--world'){
 const t=Number(process.argv[3]??1),seed=neutral.actualNeutral(t),next=makeGaussBalancedMovie(seed,t,seed.section);
 console.log(JSON.stringify({endLoss:next.endLoss,transverseOffset:next.terminalPerpendicularDisplacement,checks:closed.priceHuCompleteClosedSkin(seed.base,seed.start.open,next.open,seed.start.caps,next.caps,{end:seed.ref.end,radial:71,longitudinal:11,capRings:26,capAngles:43})}));
 }else console.log(JSON.stringify(certifyBalancedLegs()));
}
