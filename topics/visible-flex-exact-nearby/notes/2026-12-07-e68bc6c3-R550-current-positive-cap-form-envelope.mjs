// Both actual R540 q_m positive caps. All new metric controls vanish here.
// R542 keeps the true far-cap supersolutions. R546 supplies the new local jets.
// R542's global |S_b|<8.152 and |Delta S|<=1.006e-9 justify 8.153 below.
import {positiveReferenceCurvature} from './2026-12-06-e68bc6c3-R487-positive-tail-supersolution.mjs';
import {makePositiveReferenceMesh,positiveTanhcInterval} from './2026-12-06-e68bc6c3-R498-common-radial-sturm-certificate.mjs';
const U=1n<<128n;
const floor=(x,d)=>x>=0n?x/d:-((-x+d-1n)/d);
const ceil=(x,d)=>-floor(-x,d);
const rat=(p,q=1n)=>[floor(p*U,q),ceil(p*U,q)];
const exact=x=>[x,x],plus=(x,y)=>[x[0]+y[0],x[1]+y[1]],minus=x=>[-x[1],-x[0]];
const times=(x,y)=>{const p=[x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]].sort((a,b)=>a<b?-1:a>b?1:0);return [floor(p[0],U),ceil(p[3],U)];};
const over=(x,y)=>{if(y[0]<=0n)throw Error('nonpositive denominator');return times(x,[floor(U*U,y[1]),ceil(U*U,y[0])]);};
const one=exact(U),zero=exact(0n);
function expPositive(p){
 if(p>5n*U)throw Error('outside exponential bound');const a=[floor(p,32n),ceil(p,32n)];let e=one,b=one;
 for(let i=1;i<=18;i++){b=times(a,b);b=[floor(b[0],BigInt(i)),ceil(b[1],BigInt(i))];e=plus(e,b);}
 e=[e[0],e[1]+2n*ceil(times(a,b)[1],19n)];for(let i=0;i<5;i++)e=times(e,e);return e;
}
const expEnd=p=>p>=0n?expPositive(p):over(one,expPositive(-p));
function env(log,vel,h){const next=plus(log,times(exact(h),vel));return {next,range:[expEnd(log[0]<next[0]?log[0]:next[0])[0],expEnd(log[1]>next[1]?log[1]:next[1])[1]]};}
function advance(D,a,c,h){const rate=over(exact(c),exact(a)),x=times(rate,times(exact(h),exact(h))),b=times(exact(h),positiveTanhcInterval(x[0],x[1]));
 if(D===null)return over(exact(a),b);
 const den=plus(one,over(times(exact(D),b),exact(a)));
 return over(plus(exact(D),times(exact(c),b)),den);
}
export function currentCapFormEnvelope(data,side,cells=4096,physicalLayers=null){
 const m=makePositiveReferenceMesh(data,side,cells),oracle=positiveReferenceCurvature(data,4.061398403453756e-6),root=m.root,L=U/16n;
 if(oracle.centralBaseSlope()[1]+rat(1n,10000n)[1]>=rat(332n,1000n)[0])throw Error('central slope bound for the northern radius failed');
 const bmin=side?rat(4723999989n,10000000000n):rat(5506999989n,10000000000n),Wmin=side?rat(11245999998n,10000000000n):rat(6443999998n,10000000000n),wmin=side?one:rat(997n,1000n),wmax=side?rat(185n,100n):rat(1003n,1000n),
  F=rat(2012546n,100000000000000n),grad=rat(2105n,1000n),Bmax=rat(8153n,1000n),zeta=side?rat(3043n,1000n):rat(1276n,1000n),tiny=rat(1n,1000000n);
 const common=over(times(F,times(grad,wmax)),times(bmin,Wmin)),wrongSign=over(F,times(bmin,bmin));
 let la=zero,ld=zero,pos=0n,aa=U,amin=U,er=0n;const rows=[];
 for(const r of m.row){const h=r[0],to=pos+h,z=side?[root[0]+pos,root[1]+to]:[root[0]-to,root[1]-pos],u=oracle.u(z),k=[r[1],r[2]];
  if(u[0]<0n||u[1]>rat(side?390n:86n,1000n)[1])throw Error('meridian slope outside its geometric bound');
  let bFloor=bmin,hmax=plus(over(times(u,Bmax),bmin),common)[1],hmin=-plus(times(u,wrongSign),common)[1];
  if(physicalLayers&&to<=rat(15n,1000n)[0]){
   const cuts=[zero,rat(1n,1000n),rat(25n,10000n),rat(5n,1000n),rat(1n,100n),rat(15n,1000n)];
   const layers=physicalLayers.filter(x=>x.side===(side?'north':'south'));
   if(layers.length!==5)throw Error('incomplete physical turning-layer certificate');
   let lo=null,hi=null,b=null;
   for(let z=0;z<5;z++)if(pos<=cuts[z+1][1]&&to>=cuts[z][0]){
    const row=layers[z],q=row.diagonalRatioQ128.map(BigInt),v=BigInt(row.minNegativeBttQ128);
    if(lo===null||q[0]<lo)lo=q[0];if(hi===null||q[1]>hi)hi=q[1];if(b===null||v<b)b=v;
   }
   if(lo===null)throw Error('gap between turning-layer estimates');
   const cross=plus(times(u,[lo,hi]),[-common[1],common[1]]);if(cross[0]>hmin)hmin=cross[0];if(cross[1]<hmax)hmax=cross[1];
   if(b>bFloor[0])bFloor=[b,b];
  }
  const rot=[hmin,hmax],localFac=over(times(rat(2n),grad),times(wmin,bFloor)),
   Wrate=times(localFac,plus(k,over(times(times(wmax,wmax),F),Wmin)))[1],g=plus(minus(u),[-Wrate,Wrate]),
   a=env(la,side?plus(g,rot):minus(plus(g,rot)),h),d=env(ld,side?plus(g,minus(rot)):minus(plus(g,minus(rot))),h);
  la=a.next;ld=d.next;aa=aa>a.range[1]?aa:a.range[1];amin=amin<a.range[0]?amin:a.range[0];
  er+=times(exact(h),times(exact(a.range[1]),over(times(rat(2n),k),bmin)))[1];
  rows.push({h,k,a:a.range,d:d.range});pos=to;
 }
 const far=times(zeta,expEnd(la[1]))[1],tinyBound=over(times(rat(3n),times(times(wmax,wmax),times(F,exact(aa)))),times(bmin,Wmin))[1];
 if(tinyBound>=tiny[0])throw Error('off-shell potential exceeds declared bound');
 const reserve=amin-times(exact(L),plus(exact(far),plus(exact(er),times(tiny,exact(L)))))[1];
 if(reserve<=0n)throw Error('a zero-boundary low channel could be unbounded below');
 return {rows,far,L,bmin,tiny,zeroTraceReserve:reserve};
}
/** Spectral parameter is the eigenvalue of the weighted angular Sturm operator divided by q0^2. */
export function priceWholePositiveForm(model,nu){
 const s=Array.isArray(nu)?times(nu,nu):rat(BigInt(nu)**2n),pe=model.tiny,L=exact(model.L),correction=times(rat(2n),times(pe,times(L,L)))[1];
 let lower=-model.far,upper=null;
 for(let i=model.rows.length-1;i>=0;i--){const r=model.rows[i],alo=r.a[0]-correction,ahi=r.a[1],
   factor=plus(times(s,exact(r.d[0])),minus(over(times(rat(2n),exact(ahi)),model.bmin))),
   cl=times(exact(r.k[0]),factor)[0],
   ch=plus(times(exact(r.k[1]),times(s,exact(r.d[1]))),pe)[1];
  if(factor[0]<0n||alo<=0n)throw Error('this high-frequency evaluation requires nonnegative lower cell potential');
  lower=advance(lower,alo,cl,r.h)[0];upper=advance(upper,ahi,ch,r.h)[1];
 }
 lower-=times(rat(2n),times(pe,L))[1];return [lower.toString(),upper.toString()];
}
