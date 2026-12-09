import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

export const manifest={
 '2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs':'7f6bc48900087f2fd2fe174210849a15fe3d9ab9',
 '2026-12-08-e68bc6c3-R607-angular-and-radial-columns.mjs':'ddbef1cfe0a18b697d12a21c79c7ed07451869cf',
 '2026-12-07-e68bc6c3-R557-high-derivative-finite-leakage.mjs':'407312965e0e1d3180c5613518e7521915ee8d29',
 '2026-12-07-e68bc6c3-R557-nonlinear-radial-in-label-fourier.mjs':'b5f58d250a2f4c6197df7d8c1fbdc03d29302474',
 '2026-12-08-e68bc6c3-R593-forty-seven-low-mixed-caps.mjs':'9fe91f46e270f91d4d88d9353cb25755359eb8c2',
 '2026-12-08-e68bc6c3-R616-real-curvature-and-subcollar-prices.md':'3fcea7fa742a3b5cacfc0f13fe09876413c3dd34',
 '2026-12-08-e68bc6c3-R616-sturm-to-material-and-label-heads.mjs':'9740b323bdf0408cddeeab82b4caf5ebd8208ec5'
};
const names=['I','U','Z','add','sub','mul','div','sq','sqrt','exp','log','scale','toFloat'];
function part(s,a,b){const i=s.indexOf(a),j=s.indexOf(b,i);if(i<0||j<i)throw Error('missing formula '+a);return s.slice(i,j)}
function once(s,a,b){if(s.split(a).length!==2)throw Error('formula identity '+a);return s.replace(a,b)}
const choose=(n,k)=>{let a=1n;for(let j=1;j<=k;j++)a=a*BigInt(n-j+1)/BigInt(j);return a};

export function sharedSturmRadialColumns(A,inputs,pairs=[[60000,36000],[64000,36000],[64000,40000],[65536,45000]],side=1){
 const {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat}=A,values=names.map(k=>A[k]);
 const pow=(x,n,d=1)=>{if(d!==1)return exp(scale(log(x),n,d));if(n<0)return div(U,pow(x,-n));let v=U;for(let k=0;k<n;k++)v=mul(v,x);return v};
 const up=x=>[x[1],x[1]],mn=(x,y)=>x[1]<=y[1]?up(x):up(y);
 // Divide the large normalized moments directly; a rounded tiny reciprocal
 // would destroy all useful high-order accuracy while remaining an upper bound.
 const qdiv=(a,b)=>{if(a[0]<0n||b[0]<=0n)throw Error('positive direct quotient');
  const t=U[0],lo=a[0]*t/b[1],z=a[1]*t,hi=z/b[0]+(z%b[0]?1n:0n);return[lo,hi]};
 const abs=x=>x[0]>=0n?x:x[1]<=0n?[-x[1],-x[0]]:[0n,x[1]>-x[0]?x[1]:-x[0]];
 const sum=xs=>xs.reduce(add,Z);
 if(side!==0&&side!==1)throw Error('side');
 if(pairs.some(p=>p.length!==2||p.some(x=>!Number.isSafeInteger(x)||x<1)))throw Error('integer nonconstant label bands');
 const N=32,R=16,K=65536;
 let rs=part(inputs.current,'function relativeJets','function sharpenedRadial');
 rs=once(rs,"const old=c.side==='south'?['1.53483727','16.012093','8447.420631']:['1.14360110','6.790900','5030.869329'];",
  "const old=c.side==='south'?['1.527263026','8.248126865','2354.760596']:['1.137957557','1.057008376','586.471367'];");
 const {relativeJets,truePotentialJets}=Function(rs+'\nreturn {relativeJets,truePotentialJets};')();
 let hs=part(inputs.high,'const pw=','export function priceHighDerivativeRadial');
 const p=hs.indexOf('const m=I(c.m),M=I(c.M),jets='),q=hs.indexOf(' const comp=bell(jets,N)',p);
 if(p<0||q<0)throw Error('true label jets');
 hs=hs.slice(0,p)+'const m=I(c.m),M=I(c.M),jets=relativeJets(A,c,N+1);\n'+hs.slice(q);
 const help=Function(...names,'A','relativeJets',hs+'\nreturn {blockBound,coefficientRows};')(...values,A,relativeJets);
 const raw=Function(...names,inputs.radial.replace(/^import .*;\n/gm,'').replace(/^export /gm,'')+'\nreturn {currentRadialParameters,actualRadialTail};')(...values);
 const ts=part(inputs.lowMixed,'const wider=[','const sharp=pars.map');
 const tail=Function('raw','I','div','mul',ts+'\nreturn tail;')(raw,I,div,mul);
 const caps=[
  {side:'south',m:'.8103879867',M:'1.529222600',B:'11.363128',C:'9108.462',v:'2.519492',L:'3.740500',q:'1.008',d:'1.94'},
  {side:'north',m:'.9015611125',M:'1.139416560',B:'3.363889',C:'5581.584',v:'1.295724',L:'2.913660',q:'.921',d:'.939'}
 ],c={...raw.currentRadialParameters[side],...caps[side]};
 const bell=(jets,nmax)=>{
  const b=Array.from({length:nmax+1},()=>Array(nmax+1).fill(Z));b[0][0]=U;
  for(let n=1;n<=nmax;n++)for(let k=1;k<=n;k++)for(let j=1;j<=n-k+1;j++)
   b[n][k]=add(b[n][k],scale(mul(jets[j],b[n-j][k-1]),choose(n-1,j-1)));
  return b;
 };
 // psi o chi = identity. All inverse-jet bounds are positive majorants.
 const psi=relativeJets(A,c,N+2),chi=Array(N+2).fill(Z),bi=Array.from({length:N+2},()=>Array(N+2).fill(Z));
 bi[0][0]=U;chi[1]=div(U,I(c.m));bi[1][1]=chi[1];
 for(let n=2;n<=N+1;n++){
  for(let k=2;k<=n;k++)for(let j=1;j<=n-k+1;j++)
   bi[n][k]=add(bi[n][k],scale(mul(chi[j],bi[n-j][k-1]),choose(n-1,j-1)));
  chi[n]=div(sum(Array.from({length:n-1},(_,j)=>mul(psi[j+2],bi[n][j+2]))),I(c.m));bi[n][1]=chi[n];
 }
 // T* g=(chi')^(1/6) g o chi. The L2 Jacobian is included:
 // |amplitude derivative| / sqrt(chi') <= sum |(1/6)_k| M^(k+1/3) B_nk.
 const ab=bell([Z,...chi.slice(2)],N),amp=Array(N+1).fill(Z);amp[0]=pow(I(c.M),1,3);let falling=U;
 for(let k=1;k<=N;k++){
  falling=mul(falling,sub(scale(U,1,6),I(k-1)));
  for(let n=k;n<=N;n++)amp[n]=add(amp[n],mul(mul(abs(falling),pow(I(c.M),3*k+1,3)),ab[n][k]));
 }
 const adjRows=[];
 for(let n=0;n<=N;n++){
  const row=Array(n+1).fill(Z);row[0]=amp[n];
  for(let l=1;l<=n;l++)for(let k=l;k<=n;k++)row[l]=add(row[l],scale(mul(amp[n-k],bi[k][l]),choose(n,k)));
  adjRows.push(row);
 }
 const v=I(c.v),V=truePotentialJets(A,c,N+2).map(x=>scale(x,1,9)),Vplus=V.slice();Vplus[0]=add(U,scale(v,2,9));
 const ls=[...new Set(pairs.map(x=>x[1]))],lowMom=new Map();
 for(const L of ls){
  const ll=I(L),j6=pow(ll,1,6),powers=[U];for(let n=1;n<=N;n++)powers.push(mul(powers[n-1],ll));
  const dp=[adjRows.map(row=>mul(j6,sum(row.map((z,l)=>mul(z,powers[l])))))];
  for(let r=1;r<=R;r++){
   dp[r]=[];
   for(let n=0;n<=N-2*r;n++)dp[r][n]=add(dp[r-1][n+2],sum(Array.from({length:n+1},(_,l)=>scale(mul(Vplus[l],dp[r-1][n-l]),choose(n,l)))));
  }
  lowMom.set(L,dp.map(row=>row[0]));
 }
 const lowerColumn=(L,k)=>{
  const moments=lowMom.get(L),den=add(U,sq(I(k)));let best=up(moments[0]),order=0,power=U;
  for(let r=1;r<=R;r++){power=mul(power,den);const z=qdiv(moments[r],power);if(z[1]<best[1]){best=up(z);order=r}}
  return {norm:best,order};
 };
 const cs=help.coefficientRows(c,N),js=[...new Set(pairs.map(x=>x[0]))],jp=new Map(),j6=new Map();
 for(const J of js){const pp=[U];for(let n=1;n<=N;n++)pp.push(mul(pp[n-1],I(J)));jp.set(J,pp);j6.set(J,pow(I(J),1,6))}
 const edges=[0,1,2,8,32,128,512,1024,2048,4096,8192,12288,16384];for(let k=17408;k<=K;k+=1024)edges.push(k);
 const Q=div(pow(div(I(c.qmax),I(3)),2,3),I(c.d)),M=I(c.M),m=I(c.m),T0=pow(M,1,3),T1=pow(M,4,3),aa=div(scale(I(c.B),5,6),pow(m,2,3));
 const rows=pairs.map(([J,L])=>({J,L,total:Z,bands:[]}));
 for(let ix=0;ix+1<edges.length;ix++){
  const k=edges[ix],b=edges[ix+1],kk=sqrt(add(U,sq(I(k)))),s1=add(T1,div(aa,kk)),star=sqrt(add(sq(s1),sq(div(T0,kk)))),
   dd=add(sq(I(b)),scale(v,2,9)),tt=add(sq(I(b)),scale(v,1,9)),
   lambda=k<2?Z:pow(div(sub(scale(sq(I(k)),9),v),sq(I(c.qmax))),1,3),
   upper=pow(div(add(scale(sq(I(b)),9),v),sq(I(c.qmin))),1,3),rb=help.blockBound(c,lambda,upper,tail);
  const weights=[rb];for(let n=1;n<=N;n++)weights.push(mul(rb,n%2?mul(pow(tt,n-1),dd):pow(tt,n)));
  const memo=new Map(),dn=(n,z)=>{
   const key=n+','+z;if(memo.has(key))return memo.get(key);
   let w=n<2?sqrt(weights[2*z+n]):add(dn(n-2,z+1),sum(Array.from({length:n-1},(_,r)=>scale(mul(V[r],dn(n-2-r,z)),choose(n-2,r)))));
   memo.set(key,w);return w;
  },ds=Array.from({length:N+1},(_,n)=>dn(n,0));
  const noProjection=mul(rb,mul(pow(T0,5,3),mul(pow(star,1,3),pow(add(U,dd),1,6)))),high=new Map(),low=new Map();
  for(const J of js){
   let price=up(noProjection),order=0;const powers=jp.get(J);
   for(let n=1;n<=N;n++){
    const ell=mul(j6.get(J),sum(cs[n-1].map((z,l)=>mul(qdiv(z,powers[n-l]),qdiv(ds[l],powers[l]))))),e=sq(ell);
    if(e[1]<price[1]){price=up(e);order=n}
   }high.set(J,{price,order});
  }
  for(const L of ls){const q=lowerColumn(L,k);low.set(L,{price:mul(rb,sq(q.norm)),order:q.order})}
  for(const row of rows){const h=high.get(row.J),l=low.get(row.L),cost=mul(Q,sqrt(mul(h.price,l.price)));
   row.total=add(row.total,cost);row.bands.push({lo:k,hi:b,radialQ160:rb.map(String),highOrder:h.order,adjointPower:l.order,upper:toFloat(cost)[1]});
  }
 }
 const k=I(K),lam=scale(pow(k,2,3),2);
 if(mul(lam,I(c.A))[0]<I(2)[1])throw Error('complete scaled radial tail');
 const tc=tail(c,[lam[0],lam[0]]),kk=sqrt(add(U,sq(k))),s1=add(T1,div(aa,kk)),star=sqrt(add(sq(s1),sq(div(T0,kk)))),a=add(add(U,sq(k)),scale(v,2,9));
 if(!tc||tc[0]<0n)throw Error('radial tail absent');
 for(const row of rows){
  const h=mn(mul(tc,mul(pow(T0,5,3),mul(pow(star,1,3),pow(a,1,6)))),
   mul(pow(I(row.J),-1,3),mul(tc,mul(pow(T0,4,3),mul(pow(s1,2,3),pow(a,1,3)))))),
   low=lowerColumn(row.L,K),l=mul(tc,sq(low.norm)),cost=mul(Q,sqrt(mul(h,l)));
  row.tail={start:K,adjointPower:low.order,Q160:cost.map(String),upper:toFloat(cost)[1]};
  row.total=add(row.total,cost);row.Q160=row.total.map(String);row.upper=toFloat(row.total)[1];delete row.total;
 }
 return {scope:'R607 complete signed scalar radial summand in actual R609 labels, both orientations; all Sturm modes and tail; nonzero finite label input',
  state:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',side:c.side,highDerivativeOrder:N,adjointPowerOrder:R,completeTailCut:K,parameters:c,
  adjointJets:chi.slice(1).map(x=>x.map(String)),rows};
}
if(typeof process!=='undefined'&&process.argv[1]?.includes('R634-common-sturm-finite-band')){
 const texts={};
 for(const [name,want] of Object.entries(manifest)){
  const s=readFileSync(new URL(name,import.meta.url),'utf8'),got=createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0').update(s).digest('hex');
  if(got!==want)throw Error('different scientific input '+name+' '+got);texts[name]=s;
 }
 const inputs={current:texts['2026-12-08-e68bc6c3-R607-angular-and-radial-columns.mjs'],high:texts['2026-12-07-e68bc6c3-R557-high-derivative-finite-leakage.mjs'],
  radial:texts['2026-12-07-e68bc6c3-R557-nonlinear-radial-in-label-fourier.mjs'],lowMixed:texts['2026-12-08-e68bc6c3-R593-forty-seven-low-mixed-caps.mjs']};
 const out=JSON.stringify(sharedSturmRadialColumns(A,inputs))+'\n';
 process.stdout.write(out);process.stderr.write(JSON.stringify({bytes:Buffer.byteLength(out),sha256:createHash('sha256').update(out).digest('hex')})+'\n');
}
