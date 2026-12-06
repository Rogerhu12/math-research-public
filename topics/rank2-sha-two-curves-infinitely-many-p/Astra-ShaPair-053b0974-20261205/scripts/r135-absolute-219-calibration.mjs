// Run with Node.js beside the published 38-state Brandt certificate.
import {readFileSync} from 'node:fs';
import {runInNewContext} from 'node:vm';

const oldSource = readFileSync(new URL('./brandt219-certificate.mjs', import.meta.url), 'utf8');
const {period, mod, powMod, legendre} = runInNewContext(
  oldSource + '\n({period, mod, powMod, legendre})', {console: {log(){}}}
);
const A219=[0n,-960n,1140864n,604509056n,-12989094400n,296391310656n,-5959353943680n,205120871218688n,-1119292555100160n,3401822133907840n,-32773369586911488n,-537963888116713728n,10341982616265774080n,-86642154560557068928n,507055708652341489920n,-2197559748988599482880n,6962874556284444856320n,-15767681804110757729088n,21929764196711718780288n,3075483578829945386112n,-115971319966712852712960n,359464776755365136175552n,-679568574185786299188096n,916475206027677993827328n,-928889107412518723043328n,707727865768490548144384n,-338716527657265566008832n,-86074813597859855891968n,470771597677162053335040n,-708413904914202252875520n,751336158713655500908032n,-657652272555446290646016n,521330242354943521480704n,-383552240396424419147328n,245600549802830277221248n,-123979034163225702075264n,44595589662315163052544n,-9568501941347406922560n,261290763281727740544n,530656838268762408448n,-158567847899081228288n,19306348843863027072n,-1243368409084829952n,54318753910339328n,50910496206320640n,-19859430177304192n,2157039614449920n,-30518135112192n,-33583724474368n,1720093461824n,9075093120n,93148032n,-19251712n,-37824n,-128n];
const primes = [881,929,937,953,977,1009,1033,1049,1097,1129,1153,1193,1201,1217,1249,1289,1297,1321,1361,1409,1433,1481,1489,1553,1601];

function inverse(x, q) {
  if (mod(x,q) === 0) throw Error('division by zero at '+q);
  return powMod(x, q-2, q);
}

// Return coefficient[j] = [z^(Q-1-4j)]P219(z) times [z^(4j)]P3(z), modulo Q.
function coefficientArray(q) {
  const n=(q-1)/4;
  const zero=()=>Array(n+1).fill(0);
  const one=()=>{ const a=zero(); a[0]=1; return a; };
  function productCoefficient(a,b,k) {
    let total=0;
    for(let j=0;j<=k;j++) total+=a[j]*b[k-j];
    return mod(total,q);
  }
  const product=(a,b)=>a.map((_,k)=>productCoefficient(a,b,k));
  const R=one(), V=zero(), U=one();
  // R is z^-2/wp(z); V is z^-3 U'(z)/U(z). Indices are powers of z^4.
  for(let k=0;k<n;k++) {
    if(k) R[k]=mod(-6*productCoefficient(R,R,k-1)*inverse((4*k+1)*(4*k+2),q),q);
    V[k]=R[k]*inverse(4*k+3,q)%q;
    U[k+1]=productCoefficient(V,U,k)*inverse(4*k+4,q)%q;
  }
  const X=product(R,R);
  X.pop(); X.unshift(0);
  const t=one();
  for(let k=1;k<=n;k++) {
    let interior=0;
    for(let h=1;h<k;h++) interior+=t[h]*t[k-h];
    t[k]=mod((-X[k]-interior)*((q+1)/2),q);
  }
  let A=zero();
  for(let h=A219.length-1;h>=0;h--) {
    A=product(A,X);
    A[0]=Number((A219[h]%BigInt(q)+BigInt(q))%BigInt(q));
  }
  function seriesPower(base, exponent) {
    let v=one();
    while(exponent) {
      if(exponent%2) v=product(v,base);
      base=product(base,base);
      exponent=Math.floor(exponent/2);
    }
    return v;
  }
  const P=product(product(seriesPower(U,219),t),A);
  const reference=product(seriesPower(U,3),t);
  return reference.map((c,j)=>c*P[n-j]%q);
}

function primaryGenerator(q,iq) {
  for(let x=-Math.floor(Math.sqrt(q));x*x<=q;x++) {
    const y0=Math.sqrt(q-x*x);
    if(!Number.isInteger(y0)) continue;
    for(const y of [y0,-y0]) {
      if(Math.abs(x)%2===1 && y%2===0 && mod(x+y,4)===1 && mod(x+iq*y,q)===0)
        return [x,y];
    }
  }
  throw Error('missing Frobenius');
}

let total=0, modulusNorm=1n;
for(const q of primes) {
  if(q%8!==1 || q<=876 || 23040%q===0) throw Error('bad auxiliary');
  for(let h=2;h*h<=q;h++) if(q%h===0) throw Error('nonprime');
  let iq=1; while(iq*iq%q!==q-1) ++iq;
  const [x,y]=primaryGenerator(q,iq);
  const es=legendre(q,73)*legendre(q,3)*legendre(x-27*y,73);
  const {H,gen,N}=period(q);
  const coefficients=coefficientArray(q);
  const inverseGen4=powMod(gen,q-5,q);
  let b4=powMod(3+8*iq,4,q), seen=false;
  for(let k=0;k<N;k++) {
    let dividedTrace=0;
    for(let j=N;j>=0;j--) dividedTrace=mod(dividedTrace*b4+coefficients[j],q);
    const [real,imaginary]=H[k];
    if(mod(real+iq*imaginary+2*es*dividedTrace,q)!==0)
      throw Error('signed row mismatch at '+q+', angle '+k);
    if(Math.abs(real)===4 && imaginary===0) seen=true;
    b4=b4*inverseGen4%q;
  }
  if(!seen) throw Error('missing coefficient of absolute value four');
  total+=N;
  modulusNorm*=BigInt(q);
}
if(modulusNorm<=2n**242n) throw Error('insufficient Gaussian ideal norm');
console.log(primes.length+' prime ideals, '+total+' individual signed coefficients, product '+modulusNorm);
