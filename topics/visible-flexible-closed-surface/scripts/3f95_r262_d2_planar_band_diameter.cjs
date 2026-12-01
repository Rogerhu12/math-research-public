'use strict';

// Exact 96-bit fixed-point enclosures. Products retain both endpoints. The
// only transcendental input is pi, enclosed by the alternating Machin series.
const field=require('./3f95_r262_d2_planar_band_field.cjs');
const SCALE=1n<<96n;
function floor(a,b) {
  if(b<=0n) throw Error('positive denominator required');
  const q=a/b;
  return a<0n && a%b ? q-1n : q;
}
function rational(a,b=1n) {
  a=BigInt(a)*SCALE;b=BigInt(b);
  return [floor(a,b),-floor(-a,b)];
}
function number(x) {
  if(!Number.isFinite(x)) throw Error('nonfinite coefficient');
  const bits=new DataView(new ArrayBuffer(8));
  bits.setFloat64(0,x);
  const word=bits.getBigUint64(0), e=Number((word>>52n)&2047n);
  let m=word&((1n<<52n)-1n);
  if(e) m+=1n<<52n;
  if(word>>63n) m=-m;
  const h=(e||1)-1023-52;
  return h>=0?rational(m<<BigInt(h)):rational(m,1n<<BigInt(-h));
}
const zero=[0n,0n],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]];
const sub=(a,b)=>add(a,neg(b)),abs=a=>a[1]>-a[0]?a[1]:-a[0];
function mul(a,b) {
  const p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];
  let lo=p[0],hi=lo;
  for(let i=1;i<4;i++){if(p[i]<lo)lo=p[i];if(p[i]>hi)hi=p[i];}
  return [floor(lo,SCALE),-floor(-hi,SCALE)];
}
function div(a,b) {return [floor(a[0],b),-floor(-a[1],b)];}
function atanRecip(n) {
  let sum=zero,p=n;
  for(let j=0;j<76;j++) {
    const term=rational(1n,BigInt(2*j+1)*p);
    sum=add(sum,j%2?neg(term):term); p*=n*n;
  }
  return [sum[0],sum[1]+rational(1n,153n*p)[1]];
}
const pi=sub(mul(rational(16),atanRecip(5n)),mul(rational(4),atanRecip(239n)));
function sinSmall(x) {
  // Alternating Taylor at 0 for 0 <= x <= pi/2. After degree 47 the
  // next term is positive. Each operation uses the outward intervals above.
  const xx=mul(x,x);let sum=zero,t=x;
  for(let j=0;j<24;j++) {
    sum=add(sum,j%2?neg(t):t);
    t=div(mul(t,xx),BigInt((2*j+2)*(2*j+3)));
  }
  return [sum[0],sum[1]+t[1]];
}
function trigTable(n) {
  const quarter=n/4,first=[];
  for(let i=0;i<=quarter;i++)first.push(sinSmall(div(mul(pi,rational(2*i)),BigInt(n))));
  first[0]=zero;first[quarter]=rational(1);
  return Array.from({length:n},(_,i)=>{
    const j=i%quarter,q=Math.floor(i/quarter);
    return q===0?first[j]:q===1?first[quarter-j]:q===2?neg(first[j]):neg(first[quarter-j]);
  });
}
function control(body,i,j,axis,k,h) {
  const isLeft=j<3, end=isLeft?i:i+1;
  let [p,v,a]=body.rows[end][axis].map(x=>number(x[k]));
  if(end===0&&axis===2&&k===0){v=rational(391,160);a=rational(5,2);}
  if(j===0||j===5)return p;
  const hv=mul(isLeft?h:neg(h),v);
  if(j===1||j===4)return add(p,div(hv,5n));
  return add(p,add(div(mul(rational(2),hv),5n),div(mul(mul(h,h),a),20n)));
}
function ceilRoot(a) {
  if(a===0n)return 0n;
  let r=1n<<BigInt(Math.ceil(a.toString(2).length/2));
  while(true){const t=(r+a/r)>>1n;if(t>=r)break;r=t;}
  return r*r===a?r:r+1n;
}
function decimal(a,up,places=15) {
  const factor=10n**BigInt(places);
  const n=up?-floor(-a*factor,SCALE):floor(a*factor,SCALE);
  const p=n.toString().padStart(places+1,'0');
  return p.slice(0,-places)+'.'+p.slice(-places);
}
function check(body,n) {
  if(n%4||n<64)throw Error('angular circle grid');
  const sin=trigTable(n),q=n/4,kmax=body.n/2;
  let global=0n,endpointLower=0n,material=0n,count=0;
  for(let i=0;i<body.panels;i++) {
    const h=sub(number(body.knots[i+1]),number(body.knots[i]));
    for(let j=0;j<6;j++) {
      let point=Array.from({length:q+1},()=>0n),derivativeBound=0n;
      const axes=[];
      for(let axis=0;axis<3;axis++){
        let minAtFirst=zero,minAtQuarter=zero;
        let p0=0n,p1=0n,p2=0n;
        const terms=[];
        for(let k=0;k<=kmax;k++){
          const a=control(body,i,j,axis,k,h);
          if(a[0]===0n&&a[1]===0n)continue;
          const magnitude=abs(a),freq=BigInt(k);
          p0+=magnitude;p1+=freq*magnitude;p2+=freq*freq*magnitude;
          terms.push([k,a]);
        }
        derivativeBound+=2n*(-floor(-(p1*p1+p0*p2),SCALE));
        for(let l=0;l<=q;l++){
          let val=zero;
          for(const [k,a] of terms){
            const t=sin[(k*l+(axis===1?0:q))%n];val=add(val,mul(a,t));
          }
          if(l===0)minAtFirst=val;if(l===q)minAtQuarter=val;
          const z=abs(val);point[l]+=-floor(-z*z,SCALE);
        }
        axes.push([minAtFirst,minAtQuarter]);
      }
      const d=div(mul(mul(pi,pi),[derivativeBound,derivativeBound]),BigInt(2*n*n))[1];
      const maximum=point.reduce((m,x)=>x>m?x:m,0n)+d;
      if(maximum>global)global=maximum;
      if((j===0||j===5)){
        for(let z=0;z<=1;z++){
          let l=0n;
          for(let axis=0;axis<3;axis++){
            const v=axes[axis][z],a=v[0]>0n?v[0]:v[1]<0n?-v[1]:0n;
            l+=floor(a*a,SCALE);
          }
          if(l>endpointLower)endpointLower=l;
        }
      }
      if(i===0&&j===0){
        const x=axes[0][0],y=axes[1][1];
        if(x[0]<=0n||y[0]<=0n)throw Error('first-quadrant axis radii');
        const d=sub(x,y);material=d[0]>0n?d[0]:d[1]<0n?-d[1]:0n;
      }
      count++;
    }
  }
  const D=2n*ceilRoot(global*SCALE);
  const DL=2n*(ceilRoot(endpointLower*SCALE)-1n);
  return {n,controls:count,diameter_upper:decimal(D,true),diameter_lower:decimal(DL,false),
    material_lower:decimal(material,false),material_ratio_lower:decimal(floor(material*SCALE,D),false),
    target_ratio_strict:20n*material>D};
}
if(require.main===module) {
  const name=process.argv[2]||'reserve',N=Number(process.argv[3]||96);
  const body=field.build(field.cases[name],N,224,.54);
  const digest=require('./3f95_r262_d2_planar_band_observe.cjs').coefficientDigest(body);
  console.log(JSON.stringify({identity:digest,case:name,...check(body,Number(process.argv[4]||256))}));
}
module.exports={check};
