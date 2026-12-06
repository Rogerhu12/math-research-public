/** Directed cubic-clock field packets. The normalized subcell variable lies in [-1,1].
 * Metric Taylor coefficients are Q160, scalar Bernstein and transport coefficients Q128.
 * True turning times are enclosed independently of the dyadic integration clock. */
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {bernsteinTimePowers} from './2026-12-06-e68bc6c3-R487-angular-time-model.mjs';
import {sqrt as sqrt160} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const {ONE,I,as,qr,add,sub,neg,mul,div,cd,fd,absTop,scalar,one,zero,two}=pairedFieldPrimitives();
const t160=x=>[x[0]<<32n,x[1]<<32n],t128=x=>[fd(x[0],1n<<32n),cd(x[1],1n<<32n)],sqr=x=>t128(sqrt160(t160(x)));
const zrow=n=>Array.from({length:n},()=>zero),trimp=a=>{while(a.length>1&&!a.at(-1)[0]&&!a.at(-1)[1])a.pop();return a;};
function plus(a,b){return trimp(Array.from({length:Math.max(a.length,b.length)},(_,i)=>add(a[i]||zero,b[i]||zero)));}
function times(a,b){const z=zrow(a.length+b.length-1);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)z[i+j]=add(z[i+j],mul(a[i],b[j]));return trimp(z);}
const scl=(p,v)=>trimp(p.map(x=>mul(x,v))),compose=(p,x)=>{let z=[zero];for(let i=p.length-1;i>=0;i--)z=plus(times(z,x),[p[i]]);return z;};
const Nrm=q=>q.reduce((a,x)=>a+absTop(x),0n),unc=x=>Array.isArray(x)?x:as(x),exact=x=>[x,x],half=qr(1n,2n);
export const roundedMaterialTurns=()=>[
 [I('4.6714182148456235921110179867694966838243')[0],I('4.6714182148456235921110179867694966920962')[1]],
 [I('6.2309203310779781974855897628389259470153')[0],I('6.2309203310779781974855897628389259552872')[1]]];
export function cubicMaterialCoordinates(lo,hi,turns=roundedMaterialTurns()){
 lo=unc(lo);hi=unc(hi);if(lo[0]<0n||hi[1]>ONE||lo[1]>=hi[0])throw Error('invalid material-time subcell');
 const s=[mul(half,add(lo,hi)),mul(half,sub(hi,lo))],a=turns[0],b=turns[1],L=sub(b,a),
 minus=plus([one],scl(s,I(-1))),s2=times(s,s),m2=times(minus,minus),
 southFactor=scl(plus([I(3)],scl(s,I(-2))),L),northFactor=scl(plus([one],scl(s,two)),L),
 southDelta=times(s2,southFactor),northDelta=times(m2,northFactor),
 tau=s[0][0]<ONE/2n?plus([a],southDelta):plus([b],scl(northDelta,I(-1))),
 tauS=scl(times(s,minus),scalar(L,6)),scaled=(l,r)=>scl(plus(scl(tau,two),[neg(add(l,r))]),div(one,sub(r,l)));
 return{s,minus,tau,tauS,southFactor,northFactor,southDelta,northDelta,scaled};
}
function composition(x){const powers=[[one]];return p=>{while(powers.length<p.length)powers.push(times(powers.at(-1),x));let out=[zero];for(let j=0;j<p.length;j++)out=plus(out,scl(powers[j],p[j]));return out;};}
function cosinePacket(T,rows,fee=0n){const K=rows.length-1,p=Math.max(...rows.map(x=>x.length)),re=Array.from({length:p},()=>zrow(2*K+1)),im=Array.from({length:p},()=>zrow(2*K+1));
 for(let j=0;j<=K;j++)for(let i=0;i<rows[j].length;i++){const v=j?mul(half,rows[j][i]):rows[j][i];re[i][K+j]=v;if(j)re[i][K-j]=v;}
 return T.fromIntervals(re,im,fee);}
function complexPacket(T,rows){if(rows.length%2)throw Error('bad complex vector');const K=rows.length/2-1,p=Math.max(...rows.map(x=>x.length)),re=Array.from({length:p},()=>zrow(2*K+1)),im=Array.from({length:p},()=>zrow(2*K+1));
 for(let j=0;j<=K;j++)for(let i=0;i<p;i++){const a=rows[2*j][i]||zero,b=rows[2*j+1][i]||zero;re[i][K-j]=re[i][K+j]=a;
  if(j){im[i][K+j]=b;im[i][K-j]=neg(b);}else if(b[0]||b[1])throw Error('imaginary constant');}
 return T.fromIntervals(re,im);}
export function physicalElementPowers(block){return {v:block.v.map(p=>bernsteinTimePowers(p).map(t128)),p:block.p.map(p=>bernsteinTimePowers(p).map(t128))};}
export function cubicPhysicalElement(T,parent,field,clock,localMetric=null){
 const x=clock.scaled(as(parent.a),as(parent.b)),r=composition(x),m=parent.model,
 qMetric=(p,fee)=>cosinePacket(T,[r(p.map(t128))],t128(fee)[1]),
 vr=field.v.map(r),pr=field.p.map(r),v=cosinePacket(T,vr),vt=cosinePacket(T,pr),
 rc=localMetric?composition(clock.scaled(localMetric.a,localMetric.b)):r,mm=localMetric?.model??m,
 layer=(p,fee)=>cosinePacket(T,[rc(p.map(t128))],t128(fee)[1]),u=layer(mm.u,mm.uRemainder),k=layer(mm.k,mm.kRemainder),invW2=qMetric(parent.reciprocal,parent.reciprocalRemainder);
 return{v,vt,u,k,invW2,clockDerivative:cosinePacket(T,[clock.tauS]),...field.angularBuilder?.(T,vr,pr)};
}
function interpolationWeights(n){const x=Array.from({length:n+1},(_,j)=>as(j===0?0:j===n?1:(1-Math.cos(Math.PI*j/n))/2));return x.map((v,j)=>{
 let p=[one],den=one;for(let k=0;k<=n;k++)if(k!==j){p=times(p,[neg(x[k]),one]);den=mul(den,sub(v,x[k]));}
 return p.map(v=>div(v,den));});}
export function transportElementPowers(hi,lo,initial,samples){
 const n=samples.length-1,p=interpolationWeights(n),d=sub(as(lo),as(hi)),H=[],dH=[],end=[];
 for(let j=0;j<initial.length;j++){let v=[zero];for(let i=0;i<=n;i++)v=plus(v,scl(p[i],as(samples[i][j])));
  dH.push(v);const h=[unc(initial[j]),...v.map((x,i)=>div(mul(d,x),I(i+1)))];H.push(h);end.push(h.reduce(add,zero));}
 return {hi,lo,H,dH,end};
}
export function cubicTransportElement(T,el,clock){
 const d=sub(as(el.lo),as(el.hi)),x=scl(plus(clock.s,[neg(as(el.hi))]),div(one,d)),r=composition(x);
 return{U:complexPacket(T,el.H.map(r)),Us:complexPacket(T,el.dH.map(r))};
}
export function positiveRadialSquareRoot(T,P){
 if(P.K)throw Error('radial square-root only');const a=P.re.map(row=>row[0]),r=[sqr(exact(a[0]))];
 for(let i=1;i<a.length;i++){let sum=zero;for(let j=1;j<i;j++)sum=add(sum,mul(r[j],r[i-j]));r.push(div(sub(exact(a[i]),sum),mul(two,r[0])));}
 const c=cosinePacket(T,[r]),lower=r[0][0]-Nrm(r.slice(1));if(lower<=0n)throw Error('subdivide for positive square-root branch');
 const residual=T.subtract(T.multiply(c,c),P).total,fee=cd(residual*ONE,lower);
 return T.model(c.re,c.im,c.error+fee);
}
/** Taylor model of the positive divided curvature around a genuine simple root.
 * Terminal root k=0 is used exactly, even though its location is an interval.
 * The caller must supply a window containing the whole subcell and lying in
 * a single root germ. Tails from flat switch asymptotics are not differentiated. */
export function materialRootGerm(D,which,width='0.000001',turns=roundedMaterialTurns()){
 const r=t160(turns[which]),L=t160(I(width)),center=[r[0]-D.southJoin[1],r[1]-D.southJoin[0]],
 domain=which?[center[0]-L[1],center[1]]:[center[0],center[1]+L[1]],q=D.evaluate(center,L,domain),range=D.evaluate(domain,L,domain),n=D.order;
 if(range.kError[1]||q.kError[1])throw Error('root germ has a flat absolute remainder with no derivative price');
 const den=I(width),p=[];for(let j=1;j<n;j++){let v=div(t128(q.k[j]),den);if((which?(j%2===0):true))v=neg(v);p.push(v);}
 // q.k[j] is the jth normalized Taylor coefficient (physical width to power j).
 // The positive divided curvature equals +k'(r) or -k'(r) at the two roots.
 const fee=div([0n,t128(range.k[n])[1]>-t128(range.k[n])[0]?t128(range.k[n])[1]:-t128(range.k[n])[0]],den)[1];
 return {which,width:den,p,fee,n};
}
export function cubicRootSpeed(T,physical,clock,germ=null){
 const M=T.multiply;
 if(!germ)return positiveRadialSquareRoot(T,M(T.subtract(T.constant(0),physical.k),physical.invW2));
 const delta=germ.which?clock.northDelta:clock.southDelta,x=scl(delta,div(one,germ.width));
 const radius=absTop(x[0])+Nrm(x.slice(1));
 if(radius>ONE)throw Error('subdivide root expansion window');
 let power=ONE;for(let j=0;j<germ.n-1;j++)power=cd(power*radius,ONE);
 const ratio=cosinePacket(T,[compose(germ.p,x)],cd(germ.fee*power,ONE)),
 factor=cosinePacket(T,[germ.which?clock.northFactor:clock.southFactor]),pre=cosinePacket(T,[germ.which?clock.minus:clock.s]);
 return M(pre,positiveRadialSquareRoot(T,M(M(factor,ratio),physical.invW2)));
}
export function cubicElementPrimitives(){return {trimp,plus,times,scl,compose,cosinePacket,complexPacket,interpolationWeights,t128,unc};}
