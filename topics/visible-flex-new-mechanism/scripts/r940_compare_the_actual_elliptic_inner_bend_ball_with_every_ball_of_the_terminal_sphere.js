'use strict';
const geometry=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
const profile=require('./r940_compare_the_two_open_mouths_of_the_Hu_screw_patch_with_a_short_material_path.js');
function certifyUnmarkedEllipseBall(g,oldProfile,N=512,M=64,epsilonMicros=3400,hNum=290){
 const {I,Q,one,pi,add,sub,mul,div,root,sq,scale}=g,h=Q(hNum,1000),dt=div(h,I(N)),r=Q(276,1000),aspect=Q(9975,10000),rad=mul(r,aspect),K=div(one,Q(553,1000)),ka=mul(r,K),j0=sub(one,ka),d=Q(103,1000),q0=Q(43,100),er=Q(1,1000),half=Q(355,1000),leg=Q(92,100),b=add(mul(Q(553,1000),Q(156,100)),er),rho=Q(553,1000),R=Q(26890939411,100000000000),e=Q(epsilonMicros,1000000);
 const trig=oldProfile(g,100,4,10,97,true).trig,cos=x=>trig(x,true),kn=div(sub(K,div(d,r)),sub(one,mul(d,ka))),endK=div(kn,mul(mul(r,sq(aspect)),sub(one,mul(r,kn)))),delta=mul(j0,sub(q0,er)),exc=div(h,j0);
 if(sub(q0,exc)[0]<=-half[0]||add(q0,exc)[1]>=add(b,leg)[0]||div(h,rad)[1]>=div(pi,I(2))[0]||h[1]>=mul(pi,R)[0]||sub(sub(b,er),q0)[0]<sub(q0,er)[1])throw Error('uncontrolled material or cut radius');
 function cosLower(U){const z=sq(I(U)),z2=sq(z),z3=mul(z2,z);return sub(add(sub(one,div(z,I(2))),div(z2,I(24))),div(z3,I(720)))[0];}
 const dt2=sq(dt),dt3=mul(dt2,dt),dt4=sq(dt2);
 let sum=I(0),flatCells=0;
 for(let l=0;l<M;l++){
  let c=I(Math.max(0,cos(mul(pi,Q(l+1,2*M)))[0])),cMax=I(Math.min(1,cos(mul(pi,Q(l,2*M)))[1]));
  let U=Array.from({length:N},(_,j)=>div(scale(dt,j+1),rad)[1]);
  const valid=U.map((_,j)=>mul(scale(dt,j+1),cMax)[1]<=delta[0]);
  for(let pass=0;pass<5;pass++){let sumTheta=I(0);U=U.map((old,i)=>{
    if(!valid[i])return old;
    const raw=div(mul(c,j0),sub(one,mul(ka,I(cosLower(old))))),sqSpeed=sub(one,sq(raw));
    const next=div(mul(dt,root(I(0,Math.max(0,sqSpeed[1])))),rad);
    sumTheta=add(sumTheta,next);return Math.min(old,sumTheta[1]);
  });}
  let j=I(0),first=one,A=I(0);
  for(let i=0;i<N;i++){
   const cc=I(cosLower(U[i]));let k=I(0);if(valid[i])k=I(div(mul(mul(sq(aspect),K),cc),mul(r,sub(one,mul(ka,cc))))[0]);else flatCells++;
   const C=add(add(one,div(mul(k,dt2),I(2))),div(mul(sq(k),dt4),I(24))),S=add(dt,div(mul(k,dt3),I(6))),W=add(div(dt2,I(2)),div(mul(k,dt4),I(24)));
   A=I(add(A,add(mul(S,j),mul(W,first)))[0]);const next=I(add(mul(C,j),mul(S,first))[0]);first=I(add(mul(mul(k,S),j),mul(C,first))[0]);j=next;
  }
  sum=I(add(sum,A)[0]);
 }
 const oldArea=div(scale(sum,2),I(M)),L2=div(add(one,e),sub(one,e)),y=mul(mul(endK,L2),sq(h));let term=one,cs=I(0);
 for(let i=1;i<=14;i++){term=div(mul(term,y),I((2*i-1)*2*i));cs=add(cs,term);}
 const ratio=div(y,I(29*30));cs=add(cs,div(mul(term,ratio),sub(one,ratio)));const price=div(scale(mul(L2,cs),2),endK),margin=sub(oldArea,price);
 if(margin[0]<=0)throw Error('insufficient area gap '+JSON.stringify({oldArea,price,endK,flatCells}));
 return {radialSteps:N,directionalSectorsPerQuadrant:M,curvatureStepsUsingZero:flatCells,sourceRadius:h,terminalAbsNegativeCurvatureUpper:endK[1],initialAreaOverPiLower:oldArea[0],twoMetricDistortedFinalAreaOverPiUpper:price[1],areaOverPiMargin:margin[0],excludedCommonErrorPpm:epsilonMicros};
}
function prove(){return certifyUnmarkedEllipseBall(geometry(100,0,true),profile);}
module.exports={prove};if(require.main===module)console.log(JSON.stringify(prove(),null,2));
