'use strict';
const A=require('./3f95_strong_tilted_circle_whole.cjs');
const {S,lo,hi,mn,mx,q,add,sub,mul,div,sq,sqrtI,Z,O,pi,trig,L,Y,disk}=A;
const abI=a=>[0n,A.abs(a)];
function proof(p,d,n=512,radial=4096) {
  const B=q(p,d);
  if(![[9,25],[9,20],[1,2],[13,25]].some(k=>k[0]===p&&k[1]===d)) throw Error('unregistered complete input');
  const step=div(L,q(n)), r=[O],v=[Z],cs=[],ss=[];
  for(let i=0;i<=n;i++){
    const a=q(i,n),theta=mul(div(pi,q(2)),mul(sq(a),sub(q(3),mul(q(2),a))));
    cs.push(trig(theta,true));ss.push(trig(theta,false));
    if(i){r.push(add(r[i-1],mul(step,[cs[i][0],cs[i-1][1]])));
          v.push(add(v[i-1],mul(step,[ss[i-1][0],ss[i][1]])));}
  }
  let norm=0n,support=10n*S,curvature=0n;
  const H=add(Y,v[n]);
  function tally(nn,sup,k){norm=mx(norm,nn[1]);support=mn(support,sup[0]);curvature=mx(curvature,k[1]);}
  for(let i=0;i<n;i++){
    let a=[q(i,n)[0],q(i+1,n)[1]],rr=[r[i][0],r[i+1][1]],zz=sub(H,[v[i][0],v[i+1][1]]);
    let co=[cs[i+1][0],cs[i][1]],si=[ss[i][0],ss[i+1][1]];
    tally(sqrtI(add(sq(rr),sq(zz))),add(mul(rr,si),mul(zz,co)),mul(div(mul(q(3),pi),L),mul(a,sub(O,a))));
    curvature=mx(curvature,div(si,rr)[1]);
    for(let amplitude of [B,q(3,25)]){
      let {b,bp,bpp,w}=disk(a,amplitude),co=trig(b,true),si=trig(b,false);
      let nb=sqrtI(add(add(sq(a),sq(H)),mul(q(2),mul(H,mul(a,si)))));
      let sup=div(sub(mul(H,co),abI(mul(w,a))),sqrtI(add(O,sq(w))));
      let kk=add(abI(add(mul(q(2),bp),mul(a,bpp))),mul(abI(bp),add(O,sq(w))));
      tally(nb,sup,[0n,mx(kk[1],2n*A.abs(bp))]);
    }
  }
  tally(sqrtI(add(sq(r[n]),sq(Y))),r[n],div(O,r[n]));
  // At phase pi a witness on y>0 sees the upper terminal disk with the
  // same horizontal projection and opposite signed height deviation.
  // The coefficient of -sin(u) is positive since beta(rw)+beta(r)<pi/2.
  const rw=q(3,8), bw=disk(rw,B).b;
  if(add(bw,B)[1]>=div(pi,q(2))[0])throw Error('azimuth minimizer failed');
  let held=S;
  for(let i=0;i<radial;i++){
    let u=[q(i,radial)[0],q(i+1,radial)[1]],beta=disk(u,B).b;
    let d2=add(sq(sub(u,rw)),mul(q(2),mul(u,mul(rw,sub(O,trig(add(bw,beta),true))))));
    held=mn(held,sqrtI(d2)[0]);
  }
  held=mn(held,sub(O,rw)[0]); // horizontal gap to all rounded shoulders / cylinder
  held=mn(held,sub(mul(q(2),H),q(3,25))[0]); // vertical gap to the full lower disk
  const reach=p===13?q(8,25):q(17,50);
  if(norm>=q(1541,1000)[0]||support<=reach[1]||mul([0n,curvature],reach)[1]>=S||
     div(reach,mul(q(2),[norm,norm]))[0]<=q(1,10)[1]||div([held,held],mul(q(2),[norm,norm]))[0]<=q(1,20)[1])
    throw Error('complete geometry threshold failed');
  const num=64*p*p,den=162*d*d+num,gcd=(a,b)=>b?gcd(b,a%b):a,k=gcd(num,den);
  const scalar=(v,up)=>Number(up?hi(v*1000000000n,S):lo(v*1000000000n,S))/1e9;
  return {upperAmplitude:[p,d],lowerAmplitude:[3,25],radial:n,witnessRadial:radial,
    all_norm_upper:scalar(norm,true),all_support_lower:scalar(support,false),all_principal_upper:scalar(curvature,true),
    held_lower:scalar(held,false),reach_lower:scalar(reach[0],false),D_upper:scalar(2n*norm,true),
    held_over_D_lower:scalar(div([held,held],[2n*norm,2n*norm])[0],false),
    reach_over_D_lower:scalar(div(reach,[2n*norm,2n*norm])[0],false),
    family_parameter:[0,'pi'],complete_relative_gram_exact:(num/k)+'/'+(den/k)};
}
module.exports={proof};
if(require.main===module){for(let [p,d] of [[9,25],[9,20],[1,2],[13,25]])console.log(JSON.stringify(proof(p,d)));}
