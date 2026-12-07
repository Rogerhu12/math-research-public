// Quantitative complete angular cohomology on the quadratic lock of R516.
const Q=1n<<192n;
const ceil=(a,b)=>-floor(-a,b);
function floor(a,b){let z=a/b;return a<0n&&a%b!==0n?z-1n:z;}
const upMul=(x,y)=>ceil(x*y,Q),loMul=(x,y)=>floor(x*y,Q);
const div=(x,y)=>ceil(x*Q,y);
function sqrtFloor(x){if(x<2n)return x;let y=1n<<BigInt(Math.ceil(x.toString(2).length/2));for(;;){const z=(y+x/y)/2n;if(z>=y)return y;y=z;}}
const sqrtUp=x=>sqrtFloor(x*Q)+1n;
const dec=(n,d=1n)=>ceil(n*Q,d);
const out=x=>Number(ceil(x*1000000n,Q))/1000000;
function expNeg(x){const n=1n<<20n;let t=ceil(Q*Q,Q+floor(x,n));for(let k=0;k<20;k++)t=upMul(t,t);return t;}
function expSmall(x){if(x>=Q)throw Error("large exponential");let f=div(Q,Q-floor(x,256n)-1n);for(let k=0;k<8;k++)f=upMul(f,f);return f;}
function atanInverse(d){let lo=0n,hi=0n,p=d;for(let k=0;k<64;k++){const den=BigInt(2*k+1)*p, a=floor(Q,den), b=ceil(Q,den);if(k&1){lo-=b;hi-=a;}else{lo+=a;hi+=b;}p*=d*d;}return [lo,hi+ceil(Q,129n*p)];}
function price(K=120000,split=65500){
 const rt=sqrtFloor(3n*Q*Q), al=floor(-1114n*Q+3n*rt,1693n), ah=ceil(-1114n*Q+3n*(rt+1n),1693n);
 const pl=floor(314159265358979323846n*Q,100000000000000000000n);
 // Upper decimal for pi, wider than one Q192 ulp of the displayed truncation.
 const piHi=dec(314159265358979323847n,100000000000000000000n);
 const atan5=atanInverse(5n),atan239=atanInverse(239n);
 if(16n*atan5[0]-4n*atan239[1]<pl || 16n*atan5[1]-4n*atan239[0]>piHi)throw Error("pi");
 const moments=[0n,0n,0n];let min=Q;
 const bLo=floor(75n*Q,100000n),bHi=dec(75n,100000n),decay=div(Q,Q+2n*bLo);
 const left=[];left[split]=Q;for(let j=split-1;j>0;j--)left[j]=loMul(left[j+1],Q-2n*bHi);
 let right=Q;
 for(let j=1;j<=K;j++){const n=BigInt(j),r=((n*al)%Q+Q)%Q;
   const d=(r<Q-r?r:Q-r)-n*(ah-al);
   if(d<=0n)throw Error("unseparated mode");
   if(d<min)min=d;
   const x=upMul(piHi,d),x3=ceil(upMul(upMul(x,x),x),6n);
   // 2sin(pi*d) is increasing on [0,1/2]; sin t >= t-t^3/6.
   const den=2n*(loMul(pl,d)-x3);
   let w;if(j<=split){w=div(Q,Q+left[j]);}else{right=upMul(right,decay);w=div(right,Q+right);}
   const weight=upMul(ceil(Q**3n,den*den)*2n,w);
   moments[0]+=weight;moments[1]+=weight*n*n;moments[2]+=weight*n**4n;
 }
 const delta=dec(58405n,1000000n), M=10n**19n*Q;
 const gamma=floor(9615n*Q,100000n), n=BigInt(K+1), eu=expNeg(loMul(floor(75n*Q,100000n),n*Q));
 const expSplit=expNeg(bLo*BigInt(split));
 const weightNorm=sqrtUp(upMul(delta,delta)+2n*upMul(upMul(M,expSplit),upMul(M,expSplit)));
 const beta=floor(75n*Q,100000n), bs=[],tails=[];
 for(let k=0;k<3;k++){
   // successive absolute tail ratio <= (1+1/n)^(k+1)/(1+b)
   let ratio=div(Q,Q+beta);
   for(let j=0;j<k+1;j++)ratio=upMul(ratio,dec(n+1n,n));
   const tail=div(upMul(div(2n*M,4n*gamma),eu)*n**BigInt(k+1),Q-ratio);
   bs.push(upMul(weightNorm,sqrtUp(moments[k]))+tail);tails.push(tail);
 }
 const g=bs[0]+dec(210252n,1000000n),gp=bs[1]+dec(590474n,1000000n);
 const f=dec(144876n,1000000n),mean=dec(4415n,1000n);
 const gauge={};for(const J of [11700,32768,49152,65536,262144]){
  const j=BigInt(J),mu=ceil(g,j);
  const response=upMul(expSmall(2n*mu),upMul(mu,f)+upMul(mean,ceil(gp,j*j)+ceil(f,j)))+ceil(upMul(mean,mean),2n*j);
  gauge[J]={generator:out(mu),completeSameDirectionPrice:out(response)};
 }
 return {K,split,highGauge:gauge,weightedParsevalUpper:out(weightNorm),degreeStrip:.00075,complexResidualUpper:1e19,realResidualUpper:.058405,
   squaredDivisorMomentsSqrtUpper:moments.map(v=>out(sqrtUp(v))),
   highTailUpper:tails.map(out),cohomologicalResidualDerivativeOrders:bs.map(out)};
}
export {price};
if(typeof process!=="undefined" && process.argv[1] && import.meta.url.endsWith(process.argv[1])) console.log(JSON.stringify(price(),null,2));
