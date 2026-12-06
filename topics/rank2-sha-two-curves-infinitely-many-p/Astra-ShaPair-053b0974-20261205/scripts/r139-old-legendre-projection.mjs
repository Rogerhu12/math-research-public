// Standalone arithmetic for the original 219/3 source. All coefficients are exact Gaussian integers or fractions.
const d=[3n,-8n], limit=72;
function bc(n,k){if(k<0||k>n)return 0n;let v=1n;for(let j=0;j<k;j++)v=v*BigInt(n-j)/BigInt(j+1);return v;}
const U=Array(limit+1).fill(0n),R=Array(limit+2).fill(0n),V=Array(limit+1).fill(0n);U[0]=1n;
for(let n=0;n<limit;n++){R[n+2]=(n===0?2n:0n)-6n*Array.from({length:n+1},(_,j)=>bc(n,j)*R[j]*R[n-j]).reduce((a,b)=>a+b,0n);V[n+1]=R[n];for(let j=0;j<=n;j++)U[n+1]+=bc(n,j)*V[j]*U[n-j];}
function dot(a,b){let result=Array(limit+1).fill(0n);for(let i=0;i<a.length&&i<=limit;i++)if(a[i])for(let j=0;j<b.length&&i+j<=limit;j++)if(b[j])result[i+j]+=bc(i+j,i)*a[i]*b[j];return result;}
let power=[1n];for(let i=0;i<73;i++)power=dot(power,U);
const Xjet=dot(R,R), target=U.map((u,n)=>{let x=1n,y=0n;for(let j=0;j<n;j++)[x,y]=[3n*x+8n*y,-8n*x+3n*y];return [u*x,u*y];}),D=[];
for(let j=0;j<=18;j++){const k=4*j,b=target[k].map(x=>{if(x%power[k])throw Error('nonintegral polynomial');return x/power[k];});D.push(b);for(let i=k;i<=limit;i++)target[i]=target[i].map((x,h)=>x-b[h]*power[i]);power=dot(power,Xjet);}
if(target.some(row=>row.some(x=>x)))throw Error('division polynomial mismatch');
function b3poly(D){const tmp=Array.from({length:37},()=>[0n,0n]);for(let j=0;j<=18;j++)for(let g=0;g<=36-2*j;g++){const x=((-4n)**BigInt(j))*((-1n)**BigInt(g))*bc(36-2*j,g);for(let h=0;h<2;h++)tmp[j+g][h]+=x*D[j][h];}const r=Array.from({length:55},()=>[0n,0n]);for(let j=0;j<D.length;j++)for(let k=0;k<tmp.length;k++){const [a,b]=D[j],[c,d]=tmp[k];r[j+k][0]+=a*c-b*d;r[j+k][1]+=a*d+b*c;}return r;}
const B=b3poly(D),C=B.map(([a,b])=>[a,-b]),n=18,monic=D.slice().reverse();
const zero=[0n,0n], one=[1n,0n];
const addG=(x,y)=>[x[0]+y[0],x[1]+y[1]];
const subG=(x,y)=>[x[0]-y[0],x[1]-y[1]];
const negG=x=>[-x[0],-x[1]];
const conj=x=>[x[0],-x[1]];
const mulG=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[1]*y[0]+x[0]*y[1]];
const nonzero=x=>x[0]!==0n || x[1]!==0n;
function exactDivideG(x,y) {
  const z=mulG(x,conj(y)), norm=y[0]**2n+y[1]**2n;
  if(!norm || z[0]%norm || z[1]%norm)throw Error('inexact Gaussian division');
  return z.map(v=>v/norm);
}
function gcd(a,b) {
  a=a<0n?-a:a; b=b<0n?-b:b;
  while(b) [a,b]=[b,a%b];
  return a;
}
function zeros(){return Array(n).fill(zero);}
function normalize(vector,denominator) {
  if(denominator<0n){vector=vector.map(negG);denominator=-denominator;}
  let content=denominator;
  for(const [x,y] of vector) {
    content=gcd(gcd(content,x),y);
    if(content===1n)break;
  }
  return [vector.map(([x,y])=>[x/content,y/content]),denominator/content];
}
function reduce(poly) {
  for(let j=poly.length-1;j>=n;j--) {
    if(!nonzero(poly[j]))continue;
    for(let i=0;i<n;i++)poly[j-n+i]=subG(poly[j-n+i],mulG(poly[j],monic[i]));
  }
  return poly.slice(0,n);
}
function polynomial(poly) {
  const padded=poly.slice();
  while(padded.length<n)padded.push(zero);
  return [reduce(padded),1n];
}
const realPoly=coeffs=>polynomial(coeffs.map(x=>[BigInt(x),0n]));
const scalar=(a,b=0)=>polynomial([[BigInt(a),BigInt(b)]]);
const X=realPoly([0,1]), unit=scalar(1), nil=scalar(0);
function add([a,d],[b,e]) {
  const factor=gcd(d,e),p=e/factor,q=d/factor;
  return normalize(a.map(([x,y],i)=>[x*p+b[i][0]*q,y*p+b[i][1]*q]),d*p);
}
function scale([a,d],s,t=0) {
  const c=[BigInt(s),BigInt(t)];
  return normalize(a.map(x=>mulG(x,c)),d);
}
const sub=(a,b)=>add(a,scale(b,-1));
function multiply([a,d],[b,e]) {
  const product=Array(2*n-1).fill(zero);
  for(let i=0;i<n;i++)if(nonzero(a[i]))
    for(let j=0;j<n;j++)if(nonzero(b[j]))product[i+j]=addG(product[i+j],mulG(a[i],b[j]));
  return normalize(reduce(product),d*e);
}
// Solve the regular multiplication system, using fraction-free elimination.
function inverse([a,d]) {
  let col=a;
  const rows=Array.from({length:n},()=>Array(n+1).fill(zero));
  rows[0][n]=[d,0n];
  for(let j=0;j<n;j++) {
    for(let i=0;i<n;i++)rows[i][j]=col[i];
    col=reduce([zero,...col]);
  }
  let previous=one;
  for(let k=0;k<n-1;k++){
    if(!nonzero(rows[k][k])) {
      let i=k+1;
      while(i<n&&!nonzero(rows[i][k]))i++;
      if(i===n)throw Error('noninvertible element');
      [rows[i],rows[k]]=[rows[k],rows[i]];
    }
    const pivot=rows[k][k];
    for(let i=k+1;i<n;i++) {
      for(let j=k+1;j<=n;j++) {
        const numerator=subG(mulG(rows[i][j],pivot),mulG(rows[i][k],rows[k][j]));
        rows[i][j]=exactDivideG(numerator,previous);
      }
      rows[i][k]=zero;
    }
    previous=pivot;
  }
  const det=rows[n-1][n-1],out=zeros();
  for(let j=n-1;j>=0;j--) {
    let rhs=mulG(det,rows[j][n]);
    for(let i=j+1;i<n;i++)rhs=subG(rhs,mulG(rows[j][i],out[i]));
    out[j]=exactDivideG(rhs,rows[j][j]);
  }
  return normalize(out.map(z=>mulG(z,conj(det))),det[0]**2n+det[1]**2n);
}
const sum=terms=>terms.reduce(add,nil);
const pow2=x=>multiply(x,x);
function assertEqual(x,y,label) {
  if(sub(x,y)[0].some(nonzero))throw Error(label);
}
function derivatives(poly) {
  let v=poly.slice();
  const result=[];
  for(let j=0;j<=4;j++) {
    result.push(polynomial(v));
    v=v.slice(1).map(([a,b],k)=>[a*BigInt(k+1),b*BigInt(k+1)]);
  }
  return result;
}
const bd=derivatives(B),cd=derivatives(C),invB=inverse(bd[0]);
const binomial=[[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]], f=[];
for(let i=0;i<=4;i++) {
  let v=cd[i];
  for(let j=1;j<=i;j++)v=sub(v,scale(multiply(bd[j],f[i-j]),binomial[i][j]));
  f.push(multiply(v,invB));
}
const u=realPoly([0,0,16,-16]),v=realPoly([0,12,-20]);
const du=realPoly([0,32,-48]),ddu=realPoly([32,-96]),dv=realPoly([12,-40]);
const lf=sum([multiply(u,f[2]),multiply(v,f[1])]);
const lf1=sum([multiply(u,f[3]),multiply(add(du,v),f[2]),multiply(dv,f[1])]);
const lf2=sum([multiply(u,f[4]),multiply(add(scale(du,2),v),f[3]),
  multiply(add(ddu,scale(dv,2)),f[2]),scale(f[1],-40)]);
const derivative4=sum([multiply(sub(scale(inverse(X),6),scalar(2)),lf),
  multiply(realPoly([-4,-4]),lf1),multiply(realPoly([0,16,-16]),lf2)]);
const doubleX=multiply(scale(multiply(X,pow2(sub(unit,X))),16),
  inverse(realPoly([1,4,6,4,1])));
const columns=[unit];
for(let j=1;j<n;j++)columns.push(multiply(columns[j-1],doubleX));
function doubleAction([vector,denominator]){
  const result=sum(vector.map(([a,b],k)=>scale(columns[k],a,b)));
  return normalize(result[0],result[1]*denominator);
}
function orbit(x) {
  const values=[];
  let v=x;
  for(let j=0;j<9;j++){values.push(v);v=doubleAction(v);}
  assertEqual(v,x,'incorrect doubling orbit');
  return values;
}
function quadraticTrace([vector,denominator]) {
  let trace=zero,v=vector;
  for(let i=0;i<n;i++) {trace=addG(trace,v[i]);v=reduce([zero,...v]);}
  return normalize(scalar(...trace)[0],denominator*9n);
}
function signedSum(v) {
  const half=sum(orbit(v));
  return scale(sub(scale(half,2),quadraticTrace(half)),4);
}
const jet=signedSum(derivative4),sq=pow2(f[0]);
assertEqual(scale(pow2(jet),4),scale(scalar(-3,8),23040n**2n),'fourth physical jet');
assertEqual(signedSum(f[0]),nil,'first old moment');
assertEqual(signedSum(sq),nil,'second old moment');
assertEqual(scale(signedSum(multiply(sq,f[0])),-23040),scale(jet,-3),'third old moment');
const oldOrbit=orbit(f[0]),halfProduct=oldOrbit.reduce(multiply,unit);
assertEqual(scale(halfProduct,512),unit,'signed norm endpoint');
const J=quadraticTrace(sum(oldOrbit));assertEqual(add(unit,scale(J,4)),scalar(-3,8),'full trace');
console.log('73-kernel: exact fourth jet, first three signed moments, trace and both nine-point norms verified.');

// The original, unmultiplied degree-one leg. Its orbit products are interchanged by [1+i].
const rLeg=multiply(polynomial(D.map(conj)),inverse(polynomial(D)));
const hPlus=orbit(rLeg).reduce(multiply,unit), hSum=quadraticTrace(hPlus), hMinus=sub(hSum,hPlus);
assertEqual(scale(hSum,32),scalar(-1,3),'single-leg trace');
assertEqual(scale(multiply(hPlus,hMinus),512),unit,'single-leg norm');
const hRatio=multiply(hPlus,inverse(hMinus));
assertEqual(add(hRatio,inverse(hRatio)),scalar(-6,-3),'quadratic old unit');
const Vout=pow2(pow2(hRatio));
assertEqual(add(Vout,inverse(Vout)),scalar(-673,1800),'old unit fourth power');
// Independent check of the complete original R43 polynomial on the good fibre.
const A219=[0n,-960n,1140864n,604509056n,-12989094400n,296391310656n,-5959353943680n,205120871218688n,-1119292555100160n,3401822133907840n,-32773369586911488n,-537963888116713728n,10341982616265774080n,-86642154560557068928n,507055708652341489920n,-2197559748988599482880n,6962874556284444856320n,-15767681804110757729088n,21929764196711718780288n,3075483578829945386112n,-115971319966712852712960n,359464776755365136175552n,-679568574185786299188096n,916475206027677993827328n,-928889107412518723043328n,707727865768490548144384n,-338716527657265566008832n,-86074813597859855891968n,470771597677162053335040n,-708413904914202252875520n,751336158713655500908032n,-657652272555446290646016n,521330242354943521480704n,-383552240396424419147328n,245600549802830277221248n,-123979034163225702075264n,44595589662315163052544n,-9568501941347406922560n,261290763281727740544n,530656838268762408448n,-158567847899081228288n,19306348843863027072n,-1243368409084829952n,54318753910339328n,50910496206320640n,-19859430177304192n,2157039614449920n,-30518135112192n,-33583724474368n,1720093461824n,9075093120n,93148032n,-19251712n,-37824n,-128n];
const prime=1193, iReduction=1007, generator=[169,706], kappa=4;
const residue=x=>(x%prime+prime)%prime;
function powerMod(x,n){let acc=1;while(n){if(n%2)acc=residue(acc*x);x=residue(x*x);n=Math.floor(n/2);}return acc;}
function pointAdd(P,Q){
  if(!P)return Q;
  if(!Q)return P;
  const [x,y]=P,[u,v]=Q;
  if(x===u&&residue(y+v)===0)return null;
  const slope=x===u ? residue((3*x*x-1)*powerMod(residue(2*y),prime-2))
    : residue((y-v)*powerMod(residue(x-u),prime-2));
  const t=residue(slope*slope-x-u);
  return [t,residue(slope*(x-t)-y)];
}
function pointMultiple(P,n){let acc=null;while(n){if(n%2)acc=pointAdd(acc,P);P=pointAdd(P,P);n=Math.floor(n/2);}return acc;}
function atPrime([a,b]){
  const q=BigInt(prime);
  return Number(((a+BigInt(iReduction)*b)%q+q)%q);
}
const bcMod=B.map(atPrime),ccMod=C.map(atPrime),aMod=A219.map(a=>atPrime([a,0n]));
const legSquares=new Set(Array.from({length:36},(_,j)=>((j+1)**2)%73));
const evalMod=(poly,x)=>poly.reduceRight((r,c)=>residue(r*x+c),0);
function sectionRatios(P){
  if(!P)return [1,0];
  if(!P[0])return undefined;
  const x=powerMod(P[0],prime-3), den=evalMod(bcMod,x);
  if(!den)return undefined;
  const inv=powerMod(den,prime-2);
  return [residue(evalMod(ccMod,x)*inv),residue(evalMod(aMod,x)*inv)];
}
if(pointMultiple(generator,73))throw Error('old order');
const it=[residue(-generator[0]),residue(iReduction*generator[1])];
if(pointAdd(pointMultiple(generator,3),pointMultiple(it,65)))throw Error('wrong Gaussian kernel');
const nodes=Array.from({length:72},(_,j)=>[pointMultiple(generator,j+1),legSquares.has(j+1)?1:-1]);
const squares=new Map();for(let y=0;2*y<prime;y++)squares.set(residue(y*y),y);
const checked=new Set();
for(let x=1;x<prime;x++){
  const rx=powerMod(x,prime-3), y=squares.get(residue(residue(x*x)*x-x));
  if(y===undefined||checked.has(rx))continue;
  const P=[x,y], ratios=sectionRatios(P);
  if(!ratios)continue;
  let total=0, regular=true;
  for(const [S,chi] of nodes){
    const f=sectionRatios(pointAdd(P,S));
    if(!f){regular=false;break;}
    total=residue(total+chi*f[0]);
  }
  if(!regular)continue;
  if(ratios[1]!==residue(kappa*total))throw Error('original Legendre sum');
  checked.add(rx);
}
if(checked.size!==237 || residue(kappa*kappa*(3-8*iReduction)+4)!==0)throw Error('finite calibration');
console.log('All 237 regular X coordinates agree for the original polynomial at 1193.');
