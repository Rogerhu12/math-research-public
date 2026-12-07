// Positive upper-endpoint arithmetic, rounded out at every Q160 product/division.
const S = 1n << 160n;
const ceil = (a,b) => (a+b-1n)/b;
function dec(s) {
  const [a,b=''] = String(s).split('.');
  return ceil(BigInt(a+b)*S,10n**BigInt(b.length));
}
const mul = (a,b) => ceil(a*b,S);
const div = (a,b) => ceil(a*S,b);
const scale = (v,c) => v.map(a=>mul(a,c));
const tup = (a,b=0,c=0,r=0) => [a,b,c,r].map(dec);
const sum = (a,b) => a.map((x,i)=>x+b[i]);
const d=dec('.000000001'), root=dec('.000031623'); // upper sqrt(d)
const poly = a => a[0]+mul(d,a[1]+mul(root,a[2]));
const mag = a => poly(a)+mul(mul(d,d),a[3]);
function product(a,b) {
  return [mul(a[0],b[0]),mul(a[0],b[1])+mul(a[1],b[0]),
    mul(a[0],b[2])+mul(a[2],b[0]),
    mul(a[3],poly(b))+mul(mag(a),b[3])+mul(a[1]+mul(root,a[2]),b[1]+mul(root,b[2]))];
}
function reciprocal(a,n,den) {
  // The known lower bound is the exact rational n/den.
  const w=div(dec(den),dec(n)), w2=mul(w,w);
  const slope=a[1]+mul(root,a[2])+mul(d,a[3]);
  return [w,mul(a[1],w2),mul(a[2],w2),mul(w2,a[3]+mul(w,mul(slope,slope)))];
}
const sq=a=>product(a,a);
const rho=tup(10,10000000,200000000,120000000000000);
const mu=tup(6,50,0,2000), im=reciprocal(mu,14,10);
const a=product(rho,mu).map((v,i)=>div(mul(v,dec([2,2,1,2][i])),dec([3,5,3,7][i])));
const dq=tup(22,36000,0,19);
const p1=scale(product(sq(dq),product(sq(sq(im)),im)),dec('.3125'));
const p2=scale(product(tup(0,36000+1000000*22,0,38+5200000000000*22+1000000*36000),product(sq(im),im)),dec('.25'));
const p3=[0n,0n,0n,div(mul(dec(5830000000000),dec(10)),dec(14))];
const bore=product(sum(sum(p1,p2),p3),reciprocal(rho,13,100));
const pole=scale(product(product(rho,mu),sq(reciprocal(a,44,100))),div(dec(5),dec(36)));
const collar=bore[3]+pole[3]+mul(d,dec(6000));  // t^3 times regular cosecant
if(collar>=dec(2000000000000000000n)) throw Error('collar');
const six=process.argv.includes('--current-six-bands');
const five=six||process.argv.includes('--current-five-bands');
const X=five?dec('2669.3'):mul(mul(dec('1.89'),dec('1.89')),dec('1847.842')),Y=mul(dec(five?'1.21582':'1.89'),dec(9350));
function edgeChain(power) {
 const J=1n<<BigInt(power);
 const [m1,m2,n1,n2]=six?(power>=17?[10000n,9800n,15900n,14400n]:[10200n,9600n,13900n,11500n]):[9200n,9200n,16100n,13700n];
 const cut=(j,m)=>(six?27n*j/50n:five?9n*j/20n:8n*j/25n)-m;
 function loss(m) {const a=m*(six?468n:478n)*S/100000n;let term=S,t=S;for(let i=1n;i<=200n;i++){term=term*a/(S*i);t+=term}return ceil((six?1000000000000000000000n:600000000000000000000n)*S*S,t)}
 const gain=j=>ceil(S,3n*j),k1=cut(J,m1),a1=cut(J,n1),k2=cut(k1,m2),a2=cut(k1,n2),c2=cut(a1,n2),s=gain(k1),t=gain(k2);
 const f=mul(loss(m1),gain(a1)),er1=f+loss(n1);
 const er2=mul(mul(X,s),mul(loss(m2),gain(a2))+loss(n2))+mul(f,mul(X,gain(c2))+loss(n2))+mul(X,loss(n1));
 return {g:[S,mul(X,s),mul(mul(X,s),mul(X,t))],e:[0n,er1,er2]};
}
function asymmetric(left,right) {
  const a=edgeChain(left),b=edgeChain(right),fac=[2,6,24,120];
  let sum=0n;
  for(const [i,[m,n]] of [[1,0],[1,1],[2,1],[2,2]].entries()){
    const ordered=ceil(mul(a.g[m],b.g[n]),BigInt(fac[i]));
    sum+=mul(X,ordered+mul(a.e[m],b.g[n])+mul(a.g[m],b.e[n])+mul(a.e[m],b.e[n]));
  }
  sum+=mul(mul(dec(six?'25.73':130),mul(Y,Y)),mul(ceil(a.g[2],2n)+a.e[2],ceil(b.g[2],2n)+b.e[2]));
  return ceil(2n*mul(mul(dec('1.000001'),dec('1.000001')),sum),3n);
}


const ns=six?[21,20,19,18,17,16]:five?[21,20,19,18,17]:[21,20,19,18],li=ns.map(n=>1n<<BigInt(n)),id=ns.map((_,i)=>i);
const rem=ns.map(k=>ns.map(l=>asymmetric(Math.max(k,l),Math.min(k,l))));
const waves=rem.map(row=>row.map(r=>dec(8900)+mul(dec('2.01'),r)));
const capsS=['.172044','.234316','.339802','.534608','.954852','2.01152'].map(dec);
const capsN=['.378647','.538705','1.623058','13.230034','156.270441','733.667098'].map(dec);
const highS=['.005114066','.005830778','.006770836','.008173336','.010587339','.015324261'].map(dec);
const highN=['.011460403','.014019501','.024417608','.069433718','.234807468','.505141545'].map(dec);
const nu=['41.921','70.786','125.036','230','432','829'].map(dec);
const rt=dec('.816497'),inv3=dec('.577351'),e=(side,i,j)=>side[Math.max(i,j)];
function mix(left,right,i,j) {
 let fee=0n;
 for(const k of id){
  fee+=ceil(mul(rt,mul(e(left,i,k),waves[k][j])+mul(waves[i][k],e(right,k,j)))+ceil(2n*mul(e(left,i,k),e(right,k,j)),3n),li[k]);
  for(const l of id)fee+=ceil(mul(inv3,mul(e(left,i,k),mul(waves[k][l],e(right,l,j)))),li[k]*li[l]);
 }
 return fee;
}
const B=rem.map((row,i)=>row.map((r,j)=>{
 const a=mix(capsN,capsS,i,j),b=mix(capsN,capsS,j,i);return ceil(r+dec(five?'819':'1298.605')+dec('20.001')+nu[Math.max(i,j)]+2n*mul(inv3,e(capsN,i,j)+e(capsS,i,j))+(a>b?a:b)+dec('.00001'),S);
}));
function high(left,right,j){
 let cost=dec('.19721')+2n*mul(inv3,highN[j]+highS[j]);
 for(const k of id){
  cost+=ceil(mul(rt,mul(left[k],waves[k][j]))+ceil(2n*mul(left[k],e(right,k,j)),3n),li[k]);
  for(const l of id)cost+=ceil(mul(inv3,mul(left[k],mul(waves[k][l],e(right,l,j)))),li[k]*li[l]);
 }
 return cost;
}
const h=id.map(j=>{const a=high(highN,capsS,j),b=high(highS,capsN,j);return a>b?a:b;});
let hh=dec('.05202')+mul(dec('.577352'),dec('.000180159774')+dec('.000407559102'));
for(const k of id){
 hh+=ceil(2n*mul(highN[k],highS[k]),3n*li[k]);
 for(const l of id)hh+=ceil(mul(inv3,mul(highN[k],mul(waves[k][l],highS[l]))),li[k]*li[l]);
}
if(hh>=dec('.0526'))throw Error('exceptional diagonal');
const limits=six?[[974,1003,1060,1187,1600,3501],[1003,1004,1061,1187,1602,3521],[1060,1061,1063,1190,1609,3607],[1187,1187,1190,1198,1637,4013],[1600,1602,1609,1637,1804,6479],[3501,3521,3607,4013,6479,51437]]:five?[[892,921,977,1098,1482],[921,922,979,1103,1511],[977,979,985,1122,1634],[1098,1103,1122,1215,2255],[1482,1511,1634,2255,6895]]:[[1379,1439,1648,2750],[1439,1581,2290,6626],[1648,2290,5389,25427],[2750,6626,25427,146770]];
for(const i of id)for(const j of id)if(B[i][j]>BigInt(limits[i][j]))throw Error('complement cost exceeds table');
const hu=(six?['.288','.292','.307','.365','.591','1.484']:five?['.232','.236','.250','.305','.513']:['.220','.225','.247','.355']).map(dec),w=six?[65n,70n,90n,120n,225n,750n]:five?[35n,40n,50n,70n,110n]:[20n,24n,40n,80n];
for(const i of id)if(h[i]>hu[i])throw Error('sparse cross exceeds table');
if(id.reduce((ss,i)=>ss+ceil(mul(hu[i],hu[i]),w[i]),0n)>mul(dec(six?'.096':five?'.0891':'.0879'),dec(six?'.096':five?'.0891':'.0879')))throw Error('weighted cross');
// Alternating sine lower bound through degree seven; x<1 at all cuts.
const thresholds=six?[384n,2400n,2600n,2600n,3600n,17000n]:five?[384n,1152n,1280n,1536n,2816n]:[384n,3072n,7168n,32768n],piLo=3141592653589793238n*S/1000000000000000000n;
const dLo=id.map(i=>{const x=piLo*thresholds[i]/li[i],x2=mul(x,x),x3=mul(x,x2),x5=x*x/S*x/S*x/S*x/S,x7=mul(mul(x3,x2),x2);return 2n*li[i]*(x-ceil(x3,6n)+x5/120n-ceil(x7,5040n));});
const diag=dLo.map((d,i)=>d-w[i]*S-B[i][i]*S), off=B.map(row=>row.map(x=>x*S));
const piv=six?[1300n,12000n,13000n,12800n,15000n,500n]:five?[1480n,5600n,5600n,5400n,500n]:[1013n,15654n,35546n,8586n];
for(const i of id){
 if(diag[i]<=piv[i]*S)throw Error('positive pivot');
 for(const j of id.filter(j=>j>i)){
  diag[j]-=div(mul(off[j][i],off[j][i]),diag[i]);
  for(const k of id.filter(k=>k>j)){
   off[k][j]+=div(mul(off[k][i],off[j][i]),diag[i]);off[j][k]=off[k][j];
  }
 }
}
const readable=x=>Number(ceil(x*1000000n,S))/1e6;
console.log(JSON.stringify({repeated:rem.map(row=>row.map(readable)),B:B.map(row=>row.map(Number)),h:h.map(readable),hh:readable(hh),pivots:diag.map(v=>Number(v/S))}));
