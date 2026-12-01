'use strict';

const producer=require('./3f95_r262_d2_planar_band_field.cjs');
const expected='0794feadba4ff5329b44aac1698a2b74bee83e206838422fbf2ca7a612591f1e';
const whole=1n<<1074n;
function dyadic(x) {
 const b=new ArrayBuffer(8),v=new DataView(b);v.setFloat64(0,x,false);
 const word=v.getBigUint64(0,false),sign=word>>63n ? -1n : 1n;
 const e=(word>>52n)&2047n,m=word&((1n<<52n)-1n);
 if(e===2047n)throw Error('nonfinite coefficient');
 return sign*(e===0n?m:((1n<<52n)+m)<<(e-1n));
}
function dot(a,b){return a.reduce((s,x,j)=>s+x*b[j],0n)}
function cross(a,b){return a.map((_,i)=>a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3])}
function data(row,co,si,q) {
 if(co*co+si*si!==q*q)throw Error('angle must be a rational unit circle point');
 const m=row[0][0].length-1,d=whole*q**BigInt(m),cs=[];
 let x=1n,y=0n;
 for(let k=0;k<=m;k++){
  const factor=q**BigInt(m-k);cs.push([x*factor,y*factor]);
  [x,y]=[x*co-y*si,x*si+y*co];
 }
 function vector(a,b){return row.map((p,axis)=>p[a].reduce((s,c,k)=>{
    const [C,S]=cs[k],basis=axis===1?(b===0?S:C):(b===0?C:-S);
    return s+dyadic(c)*basis*(b===0?1n:BigInt(k));
 },0n))}
 return {d,P:vector(0,0),V:vector(1,0),U:vector(0,1),A:vector(2,0)};
}
function makeBody() {
 const b=producer.build([.29073,.20,-.01435,.00008],96,224,.54);
 b.rows=b.rows.map(row=>row.map(axis=>axis.map(a=>a.slice(0,41))));
 return b;
}
function check(b,sha) {
 if(sha!==expected || b.knots.at(-1)!==.54)throw Error('original cut40 body identity required');
 const row=b.rows.at(-1);
 if(!row.every(axis=>axis.every(a=>a.length===41)))throw Error('angular field degree');
 const near=data(row,24n,7n,25n),tip=data(row,0n,1n,1n);
 const N=cross(near.V,near.U),d=dot(N,near.A),E=dot(near.V,near.V),N2=dot(N,N);
 if(!N2||!E||(100n*d*near.d)**2n<=262n**2n*N2*E**2n)throw Error('radial normal curvature');
 const r2=dot(tip.P,tip.P),v2=dot(tip.V,tip.V),out=-dot(tip.P,tip.V);
 if(!v2||out<=0n||r2*10000n**2n<=18962n**2n*tip.d**2n)throw Error('outgoing position or direction');
 if(10000n**2n*out**2n<=2805n**2n*r2*v2)throw Error('outgoing unit slope');
 // For p,-p with opposite unit tangents whose radial projection is a>0,
 // follow both complete geodesics for a/K. Each gains at least a^2/(2K)
 // in its outward support direction by |gamma''|<=K. Thus KD>=2K|p|+a^2.
 const numerator=2n*262n*18962n*100n+2805n**2n,denominator=10000n**2n;
 if(numerator<=10n*denominator)throw Error('reach fraction comparison');
 return {sha,degree:40,terms:b.rows.length*9*41,cut:.54,
    marked_curvature_point:['24/25','7/25'],normal_curvature_lower:'262/100',
    diameter_point:['0','1'],norm_lower:'18962/10000',outgoing_slope_lower:'2805/10000',
    closed_extension_K_times_D_strict_lower:[String(numerator),String(denominator)],
    corresponding_reach_over_D_strict_upper:[String(denominator),String(numerator)]};
}
if(require.main===module) {
 const b=makeBody();
 const sha=require('./3f95_r262_d2_planar_band_observe.cjs').coefficientDigest(b);
 console.log(JSON.stringify(check(b,sha),null,2));
}
module.exports={dyadic,data,makeBody,check};
