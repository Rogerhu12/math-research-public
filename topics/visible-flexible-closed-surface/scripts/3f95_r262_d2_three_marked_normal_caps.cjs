'use strict';

// Three specified physical points must share one normal at the new point.
// Exact integer interval endpoints use units of 2^-128.
const prefix = require('./3f95_root_material_margin_d2_prefix.cjs');
const observer = require('./3f95_r262_d2_planar_band_observe.cjs');
const S=1n<<128n;
function floor(a,b) {
  if (b<=0n) throw Error('nonpositive denominator');
  return a<0n && a%b ? a/b-1n : a/b;
}
const rat=(a,b=1n)=>[floor(BigInt(a)*S,BigInt(b)),-floor(-BigInt(a)*S,BigInt(b))];
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
const low=a=>a.reduce((x,y)=>x<y?x:y), high=a=>a.reduce((x,y)=>x>y?x:y);
function mul(a,b) {
  const t=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];
  return [floor(low(t),S),-floor(-high(t),S)];
}
function div(a,b) {
  if (b[0]<=0n) throw Error('interval contains nonpositive denominator');
  return mul(a,[floor(S*S,b[1]),-floor(-S*S,b[0])]);
}
function sq(a) {
  const m=a[0]<=0n && a[1]>=0n ? 0n : low([a[0]*a[0],a[1]*a[1]]);
  return [floor(m,S),-floor(-high([a[0]*a[0],a[1]*a[1]]),S)];
}
function root(a) {
  if(a<0n) throw Error('negative square root');
  if(a<2n)return a;
  let x=1n<<BigInt(Math.ceil(a.toString(2).length/2));
  for(;;){const y=(x+a/x)>>1n;if(y>=x)return x;x=y;}
}
function sqrt(a) {
  const l=root(a[0]*S),h=root(a[1]*S);
  return [l,h*h===a[1]*S?h:h+1n];
}
function real(x) {
  const v=new DataView(new ArrayBuffer(8));v.setFloat64(0,x);
  const w=v.getBigUint64(0),e=Number((w>>52n)&2047n);
  if(e===2047)throw Error('nonfinite coefficient');
  let m=(w&((1n<<52n)-1n))|(e?1n<<52n:0n);
  if(w>>63n)m=-m;
  const h=(e||1)-1023-52;
  return h>=0?rat(m<<BigInt(h)):rat(m,1n<<BigInt(-h));
}
const norm=x=>x.reduce((a,y)=>add(a,sq(y)),rat(0));
const dot=(x,y)=>x.reduce((a,v,i)=>add(a,mul(v,y[i])),rat(0));
const scale=(x,k)=>x.map(a=>mul(a,k));
const plus=(x,y)=>x.map((v,i)=>add(v,y[i]));
const minus=(x,y)=>x.map((v,i)=>sub(v,y[i]));
function fixed(lowEnd,highEnd){return [rat(lowEnd,100000)[0],rat(highEnd,100000)[1]];}
function rim(body) {
  if(body.panels!==216 || body.angularCutoff!==40)throw Error('wrong material cut');
  const end=body.rows[216];
  const sums=[0,1].map(a=>{
    let y=rat(0),z=rat(0);
    for(let k=0;k<=40;k++){
      if(k%2) y=add(y,k%4===1?real(end[1][a][k]):neg(real(end[1][a][k])));
      else z=add(z,k%4===0?real(end[2][a][k]):neg(real(end[2][a][k])));
    }
    return [y,z];
  });
  const [[y,z],[v,w]]=sums,len=sqrt(norm([v,w]));
  return [[rat(0),y,z],[rat(0),div(w,len),div(neg(v),len)]];
}

// Return three half-spaces a.m>=b for one known oriented anchor (p,n).
function caps(q,p,n,r,D) {
  const d=minus(q,p).map(x=>div(x,r)),a=plus(d,n),b=minus(n,d);
  const R=sub(div(D,r),rat(2));
  return [[a,div(sub(add(norm(a),rat(1)),sq(R)),rat(2))],
          [a,div(sub(rat(3),norm(a)),rat(2))],
          [b,div(sub(rat(3),norm(b)),rat(2))]];
}
function testNormal(num,den) {
  const t=rat(num,den),w=add(rat(1),sq(t));
  return [rat(0),div(sub(rat(1),sq(t)),w),div(mul(rat(2),t),w)];
}
function pay(label,x) {
  if(x[0]<=0n)throw Error('failed '+label);
  return Number(floor(x[0]*1000000n,S))/1000000;
}
function prove(body) {
  const [p,n]=rim(body),mP=p.map(neg),mN=n.map(neg);
  const q=[fixed(-1,1),fixed(168599,168601),fixed(-93901,-93899)];
  const D=rat(389,100),r=rat(3825,10000);
  // If both retained parallel tangent planes choose the same spatial unit
  // normal, their inner centers remain 2P apart even at radius D/10.
  const equalNormals=pay('equal spatial normals would exceed D',
    sub(mul(rat(2),p[1]),mul(rat(4,5),D)));
  const orientation=pay('opposite outward side would exceed D',
    sub(mul(rat(2),add(r,add(p[1],mul(r,n[1])))),D));
  const [far,alpha]=caps(q,mP,mN,r,D)[0];
  const [near,beta]=caps(q,p,n,r,D)[2];
  const weight=rat(37), b=add(alpha,mul(weight,beta)),a=plus(far,scale(near,weight));
  pay('positive combined right side',b);
  const dual=pay('squared common-normal gap',sub(sq(b),norm(a)));
  const d=rat(386,100),rt=div(d,rat(10));
  const singles=[[p,n,testNormal(32,1000)],[mP,mN,testNormal(-267,1000)]].map(([x,y,m])=>
    Math.min(...caps(q,x,y,rt,d).map(([v,t])=>pay('independent cap',sub(dot(v,m),t)))));
  const inside=pay('centered positional diameter alone',sub(sq(div(d,rat(2))),norm(q)));
  const pair=caps(mP,p,n,rt,d).map(([v,t])=>pay('retained antipodes',sub(dot(v,mN),t)));
  return {diameter_strictly_over:'3.89', reach_condition:'reach >= D/10',
    box_center:['0','1.686','-.939'], box_half_side:'.00001',
    separate_pair_test_D:'3.86', equal_spatial_normals_gap_lower:equalNormals,
    orientation_margin_lower:orientation,
    common_normal_positive_gap_lower:dual, independent_normal_margins_lower:singles,
    retained_anchor_pair_margin_lower:Math.min(...pair), centered_position_squared_margin:inside};
}

if(require.main===module) {
  const body=prefix.build(),sha=observer.coefficientDigest(body);
  if(sha!==prefix.registered)throw Error('wrong original field');
  console.log(JSON.stringify({sha,...prove(body)}));
}
module.exports={prove,rim,caps,interval:{S,rat,real,add,sub,mul,sq,norm,plus,scale,pay}};
