'use strict';
const A=require('./threefold_interval_v2'),P=require('./c3_finite_cap_enclosure'),C=require('./c3_cap_height_band');
function witness(mid,travel){
 const n=192,p=C.input.S,rad=P.radial(p[0],p[1],.52),ring=P.ring(p[0],rad,n,32);
 function angle(i){const k=((i%n)+n)%n;return P.trig(A.mul(P.pi,A.frac(2*(k>n/2?k-n:k),n)));}
 function at(z,i,kind){
  const [c,s]=angle(i),v=[A.zero,A.zero,A.zero],J=kind==='mid'?5:6;
  if(kind==='mid')v[1]=A.mul(A.frac(3),P.exact(z[17]));
  for(let j=1;j<=J;j++){const k=3*j,[co,si]=angle(k*i),off=(kind==='mid'?18:2)+3*(j-1),f=kind==='mid'?3:k;
   for(let a=0;a<3;a++)v[a]=A.add(v[a],A.mul(A.mul(A.frac(a===1&&kind==='travel'?-f:f),P.exact(z[off+a])),a===1?co:si));
  }
  const velocity=[A.sub(A.mul(c,v[0]),A.mul(s,v[1])),A.add(A.mul(s,v[0]),A.mul(c,v[1])),A.neg(v[2])],lN=ring.frames[i][2];
  return velocity.reduce((t,x,j)=>A.add(t,A.mul(x,lN[j])),A.zero);
 }
 function best(z,kind){let best=null,gap=0n;
  for(let i=1;i<32;i++){const a=at(z,i,kind),g=A.max([0n,a[0],-a[1]]);if(g>gap){gap=g;best={i,interval:a};}}
  if(!best||gap<A.B/1000000000n)throw Error('no certified shoulder motion');
  return {index:best.i,angle:'2*pi*index/192',interval:best.interval.map(String),denominator:String(A.B),approx:A.out(best.interval)};
 }
 return {south:[p[0],p[1],.52],radialSteps:rad.count,angularSteps:32,mid:best(mid,'mid'),travel:best(travel,'travel')};
}
module.exports={witness};if(require.main===module){const fs=require('fs'),path=require('path'),dir=process.argv[2],get=name=>JSON.parse(fs.readFileSync(path.join(dir,name+'.json'),'utf8')).z;console.log(JSON.stringify(witness(get('mid-phase'),get('travel'))));}
