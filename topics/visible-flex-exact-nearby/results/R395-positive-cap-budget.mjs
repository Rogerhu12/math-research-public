// Outward fixed-point interval proof for the curvature and length of a positive cap.
// All interval endpoints and numerical comparisons use BigInt. Integer loop indices use Number.
// Printed intervals are floating summaries. The assertions compare exact integer endpoints.
// Run using node with no external packages. The mollifier can be any smooth nonnegative
// unit-mass kernel supported on [-1e-12,1e-12] in each normalized cutoff coordinate.
const S=10n**30n;
function lower(n,d){
  if(d<=0n)throw Error('division sign');
  return n>=0n?n/d:-((-n+d-1n)/d);
}
function upper(n,d){
  return -lower(-n,d);
}
function rational(n,d){
  n=BigInt(n);
  d=BigInt(d);
  return [lower(n*S,d),upper(n*S,d)];
}
function interval(x){
  if(Array.isArray(x))return x;
  if(typeof x==='bigint'||Number.isInteger(x))return [BigInt(x)*S,BigInt(x)*S];
  const [l,r='']=String(x).split('.');
  return rational(BigInt(l+r),10n**BigInt(r.length));
}
function neg(x){
  x=interval(x);
  return [-x[1],-x[0]];
}
function add(x,y){
  x=interval(x);
  y=interval(y);
  return [x[0]+y[0],x[1]+y[1]];
}
function sub(x,y){
  return add(x,neg(y));
}
function minimum(x,y){
  return x<y?x:y;
}
function maximum(x,y){
  return x>y?x:y;
}
function mul(x,y){
  x=interval(x);
  y=interval(y);
  const a=x[0]*y[0],b=x[0]*y[1],c=x[1]*y[0],d=x[1]*y[1];
  return [lower(minimum(minimum(a,b),minimum(c,d)),S),upper(maximum(maximum(a,b),maximum(c,d)),S)];
}
function div(x,y){
  y=interval(y);
  if(y[0]<=0n)throw Error('positive denominator '+y);
  return mul(x,[lower(S*S,y[1]),upper(S*S,y[0])]);
}
function square(x){
  x=interval(x);
  let low=x[0]<=0n&&x[1]>=0n?0n:minimum(x[0]**2n,x[1]**2n);
  return [lower(low,S),upper(maximum(x[0]**2n,x[1]**2n),S)];
}
function range(x,y){
  return [interval(x)[0],interval(y)[1]];
}
function absMax(x){
  return maximum(-x[0],x[1]);
}
function root(n,k){
  if(n<0n)throw Error('negative root');
  let p=1n,q=1n;
  while(q**k<=n)q*=2n;
  p=q/2n;
  while(q-p>1n){
    let b=(p+q)/2n;
    if(b**k<=n)p=b;
    else q=b;
  }
  return p;
}
function radical(x,k){
  x=interval(x);
  return [root(x[0]*S**(k-1n),k),root(x[1]*S**(k-1n),k)+1n];
}
function requireBound(ok,label){
  if(!ok)throw Error(label);
}
function rootMetric(c){
  let x=radical(c,3n),a=interval(1),b=interval(0),Z=interval(1),der=interval(0),p=interval(1);
  for(let j=1;j<=80;j++){
    let t=div(mul(rational(9,4),sub(b,mul(c,a))),(3*j)*(3*j-1));
    let prev=p;
    p=mul(p,c);
    Z=add(Z,mul(t,p));
    der=add(der,mul(j,mul(t,prev)));
    b=a;
    a=t;
  }
  // |z_j|<=2^-j by induction, from the recurrence (including j=1,2).
  // At c<=2/3 both tails from j=81, and that of sumJet j z_j c^(j-1), are <1e-30.
  Z=add(Z,[-1n,1n]);
  der=add(der,[-1n,1n]);
  let V=mul(-2,mul(square(x),der)),H=rational(8,25);
  let D=add(square(H),square(V)),Z2=square(Z);
  let slopeK=div(mul(2,mul(c,mul(square(H),mul(square(Z2),Z2)))),mul(square(D),radical(D,2n)));
  requireBound(slopeK[1]<interval('6.68')[0],'negative K derivative');
  return [div(1,Z),div(V,radical(D,2n))];
}
function expNegativePoint(r){
  let y=div(neg([r,r]),32),z=interval(1),t=z;
  for(let j=1;j<=30;j++){
    t=div(mul(t,y),j);
    z=add(z,t);
  }
  z=add(z,[-1n,1n]);
  for(let j=0;j<5;j++)z=square(z);
  return z;
}
function expNegative(z){
  requireBound(z[0]>=0n&&z[1]<=12n*S,'exp domain');
  return [expNegativePoint(z[1])[0],expNegativePoint(z[0])[1]];
}
const lead=rational(15,1000),peak=rational(325,1000),width=rational(2225,10000),blend=rational(16,100),floorK=rational(25,1000),end0=add(peak,mul(rational(5,2),width)),end1=add(peak,mul(rational(33,10),width)),tailWidth=sub(end1,end0);
function smooth(z){
  return mul(mul(square(z),z),add(10,mul(z,add(-15,mul(6,z)))));
}
function cutoffJet(s,start,w){
  let pad=div(w,1000000000000);
  s=[s[0]-pad[1],s[1]+pad[1]];
  if(s[1]<=start[0])return [interval(0),interval(0),interval(0)];
  if(s[0]>=add(start,w)[1])return [interval(1),interval(0),interval(0)];
  let T=div(sub(s,start),w);
  T=[maximum(0n,T[0]),minimum(S,T[1])];
  let U=sub(1,T),V=mul(T,U);
  return [[smooth([T[0],T[0]])[0],smooth([T[1],T[1]])[1]],div(mul(30,square(V)),w),div(mul(60,mul(V,sub(1,mul(2,T)))),square(w))];
}
function sumJet(X,Y){
  return X.map((x,k)=>add(x,Y[k]));
}
function differenceJet(X,Y){
  return X.map((x,k)=>sub(x,Y[k]));
}
function productJet(X,Y){
  return [mul(X[0],Y[0]),add(mul(X[1],Y[0]),mul(X[0],Y[1])),add(add(mul(X[2],Y[0]),mul(2,mul(X[1],Y[1]))),mul(X[0],Y[2]))];
}
function profile(s){
  let W=cutoffJet(s,lead,blend),E=differenceJet([interval(1),interval(0),interval(0)],cutoffJet(s,end0,tailWidth)),u=div(sub(s,peak),width),u2=square(u),g=expNegative(u2);
  let G=[g,div(mul(-2,mul(u,g)),width),div(mul(sub(mul(4,u2),2),g),square(width))],P=[mul(s,add(rational(67,10),mul(s,add(4,mul(90,s))))),add(rational(67,10),mul(s,add(8,mul(270,s)))),add(8,mul(540,s))];
  let base=W[0][0]===S&&W[0][1]===S?[floorK,interval(0),interval(0)]:sumJet(P,productJet(W,differenceJet([floorK,interval(0),interval(0)],P))),bump=productJet(W,productJet(E,G));
  return A=>sumJet(base,bump.map(x=>mul(A,x)));
}
function report(x){
  return x.map(v=>Number(v)/Number(S));
}
function certify(c){
  let [a0,l0]=rootMetric(c),low=rational(33665,10000),high=rational(33670,10000),As=[low,high,range(low,high)],state=As.map(()=>[a0,l0]),largest=0n;
  let N=20000,step=rational(1,N),h2=div(square(step),2),h3=div(mul(square(step),step),6),cells=Number(end1[0]*BigInt(N)/S);
  requireBound(end1[0]===end1[1]&&end1[0]*BigInt(N)===BigInt(cells)*S,'tail grid');
  cells++;
  let actualTail=add(end1,step);
  for(let i=0;i<cells;i++){
    let x0=rational(i,N),x1=rational(i+1,N),at=profile(x0),all=profile(range(x0,x1));
    for(let k=0;k<3;k++){
      let [a,l]=state[k],[K,Kp,Kpp]=all(As[k]),[q,qp]=at(As[k]);
      let aw=add(a,mul(step,range(-2,2))),lw=add(l,mul(step,range(-8,8)));
      requireBound(aw[0]>0n&&aw[1]<2n*S&&absMax(lw)<2n*S&&absMax(mul(K,aw))<8n*S,'local envelope: '+i);
      let third=neg(add(mul(Kp,aw),mul(K,lw))),fourth=neg(add(add(mul(Kpp,aw),mul(2,mul(Kp,lw))),neg(mul(square(K),aw))));
      state[k]=[add(add(a,mul(step,l)),add(neg(mul(h2,mul(q,a))),mul(h3,third))),add(sub(l,mul(step,mul(q,a))),add(neg(mul(h2,add(mul(qp,a),mul(q,l)))),mul(h3,fourth)))];
      if(k===2){
        let lap=add(Kpp,mul(div(lw,aw),Kp)),bound=mul(4,K);
        if(lap[0]<0n){
          requireBound(K[0]>0n,'positive K '+i);
          bound=sub(bound,div(lap,K));
        }
        largest=maximum(largest,bound[1]);
      }
    }
  }
  let energy=state.map(([a,l])=>add(square(l),mul(floorK,square(a))));
  requireBound(energy[0][1]<S&&energy[1][0]>S,'amplitude signs '+JSON.stringify(energy.map(report)));
  let [ae,le]=state[2];
  requireBound(le[1]<0n,'negative tail slope');
  // arcsin x / x <= 1+x^2/6+3*x^4/40 + x^6/[(1-x^2)*7] for x<1.
  let z=mul(floorK,square(ae)),factor=add(1,add(div(z,6),add(div(mul(3,square(z)),40),div(mul(square(z),z),mul(7,sub(1,z))))));
  let maxlen=add(actualTail,mul(ae,factor));
  requireBound(maxlen[1]<interval('1.6856')[0],'length');
  requireBound(largest<interval('53.69')[0],'curvature '+String(Number(largest)/Number(S)));
  return {
    radius:report(a0),slope:report(l0),amplitude:[report(low)[0],report(high)[1]],energies:energy.slice(0,2).map(report),upperLength:report(maxlen)[1],upperCofactor:Number(largest)/Number(S)
  };
}
const twoThirds = rational(2,3);
const frozen = sub(twoThirds,rational('993993685275221','10000000000000000000'));
for (const [name,c] of [['pure',twoThirds],['seven-term',frozen]]) {
  console.log(name, JSON.stringify(certify(c)));
}

// On the sphere of radius 2.091, add the two lowest allowable distances
// to that meridian's root and to the common pole. All caps use the actual
// frozen R392 root window and length at most 1.690.
function checkSphere() {
  const radius = interval('2.091');
  const length = interval('1.690');
  const rimLow = interval('1.036');
  const rimHigh = interval('1.250');
  const rootHeight = interval('.804');
  const poleHeight = add(rootHeight, radical(sub(square(length), square(interval('1.151'))), 2n));
  const positiveLower = z => [maximum(0n, z), maximum(0n, z)];
  let least = 10n * S;
  const subdivisions = 6400;
  for (let i = 0; i < subdivisions; i++) {
    const horizontal = mul(radius, range(rational(i, subdivisions), rational(i + 1, subdivisions)));
    const heightSquared = sub(square(radius), square(horizontal));
    const height = radical([maximum(0n, heightSquared[0]), maximum(0n, heightSquared[1])], 2n);
    const radialGap = positiveLower(maximum(rimLow[0] - horizontal[1], horizontal[0] - rimHigh[1]));
    const rimGap = positiveLower(height[0] - rootHeight[1]);
    const poleGap = positiveLower(height[0] - poleHeight[1]);
    const first = radical(add(square(radialGap), square(rimGap)), 2n);
    const second = radical(add(square(horizontal), square(poleGap)), 2n);
    least = minimum(least, add(first, second)[0]);
  }
  requireBound(least > length[1], 'sphere focus');
  console.log('sphere distance sum lower', Number(least) / Number(S));
}
checkSphere();

function sinLower(x) {
  x = interval(x);
  const u = square(x);
  const u2 = square(u);
  return mul(x, sub(add(sub(1, div(u, 6)), div(u2, 120)), div(mul(u2, u), 5040)));
}
function cosLower(x) {
  const u = square(interval(x));
  return sub(add(sub(1, div(u, 2)), div(square(u), 24)), div(mul(square(u), u), 720));
}
const phase = interval('.880');
const collar = interval('.197');
const phaseUsed = add(phase, mul(interval('1.64'), mul(collar, radical(collar, 2n))));
const grip = add(interval('.650'), mul(interval('.957'), collar));
const translation = mul(interval('2.72'), mul(sinLower('.44'), cosLower('.5')));
const harmonic = mul(rational(2, 3), mul(interval('.96'), mul(interval('1.129'), mul(sinLower('.88'), sinLower(1)))));
const tail = div(add(div(mul(2, interval('.871')), 63), div(interval('.0456'), 3)), interval('.9772'));
const held = sub(mul(interval('.15'), sub(add(translation, harmonic), tail)), mul(4, interval('.001402')));
requireBound(phaseUsed[1] < interval('1.02610')[0], 'aperture');
requireBound(grip[0] > interval('.8364')[1], 'fixed diameter');
requireBound(held[0] > interval('.21061')[1], 'whole-image support margin');
console.log('aperture upper, grip lower, held lower', Number(phaseUsed[1])/Number(S), Number(grip[0])/Number(S), Number(held[0])/Number(S));
