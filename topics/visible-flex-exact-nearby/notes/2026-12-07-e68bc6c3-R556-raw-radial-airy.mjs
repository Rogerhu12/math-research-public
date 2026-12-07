import {currentMetricEnvelope} from './2026-12-07-e68bc6c3-R556-positive-form-envelope.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {I as I160,U as U160,Z as Z160,add as add160,mul as mul160,div as div160,scale as scale160,toFloat as float160} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

export function encloseAirySlope(){
 const C=[U160,Z160],S=[I160(8),U160];let t=U160,v=I160(8);
 for(let n=1;n<=68;n++){
   t=scale160(t,512,(3*n)*(3*n-1));v=scale160(v,512,(3*n+1)*(3*n));
   C[0]=add160(C[0],t);C[1]=add160(C[1],scale160(t,3*n,8));
   S[0]=add160(S[0],v);S[1]=add160(S[1],scale160(v,3*n+1,8));
 }
 const U=U160[0];if(t[1]>U/1000000000000n||v[1]>U/1000000000000n)throw Error('Airy truncation');
 // Each next differentiated or undifferentiated positive term is below half its predecessor.
 const S1up=add160(S[1],[0n,scale160(v,205,8)[1]]),Cup=add160(C[0],[0n,t[1]]);
 return [float160(div160(C[1],S1up))[0],float160(div160(Cup,S[0]))[1]];
}
const eps=2**-40,lo=x=>x===0?0:x*(1-eps),hi=x=>x===0?0:x*(1+eps);
const Q=2**128;
export function nonlinearCurvatureMesh(data,original,current,side,perOctave=96){
 const {ONE,I,qr,mul,neg,max}=pairedFieldPrimitives(),o=currentMetricEnvelope(data,original,current,side);
 if(!Number.isSafeInteger(perOctave)||perOctave<12||perOctave>512)throw Error('mesh count');
 const L=ONE/16n,points=[0n,L/(1n<<20n)];
 for(let j=20;j>0;j--){const left=L/(1n<<BigInt(j));for(let k=1;k<=perOctave;k++)points.push(left+left*BigInt(k)/BigInt(perOctave));}
 const rows=[];let kMax=0n;const lim=I('.00021')[0];
 for(let i=1;i<points.length;i++){
   const p=points[i-1],q=points[i],z=o.polar(p,q),k=o.k(z);k[0]=max(k[0],0n);
   if(q<=lim){const k1=o.kp(o.polar(0n,q)),b=mul([p,q],side?k1:neg(k1));k[0]=max(k[0],b[0]);k[1]=k[1]<b[1]?k[1]:b[1];}
   if(k[1]<k[0])throw Error('inconsistent positive mesh');
   kMax=max(kMax,k[1]);const h=Number(q-p)/Q,at=Number(q)/Q;
   rows.push([lo(h),hi(h),lo(Number(k[0])/Q),hi(Number(k[1])/Q),hi(at)]);
 }
 return {side,rows,kMax:hi(Number(kMax)/Q)};
}
function tanhc(xl,xh){
 let n=0;while(xh>.25){xl*=.25;xh*=.25;n++;}
 const C=x=>1+x*(.5+x*(1/24+x*(1/720+x/40320)));
 const S=x=>1+x*(1/6+x*(1/120+x*(1/5040+x/362880)));
 const cLo=lo(C(xl)),sLo=lo(S(xl)),cHi=hi(C(xh)+2*xh**5/3628800),sHi=hi(S(xh)+2*xh**5/39916800);
 let l=lo(sLo/cHi),r=hi(sHi/cLo);
 for(let j=0;j<n;j++){
   const a=lo(l/(1+hi(xh*r*r))),b=hi(r/(1+lo(xl*l*l)));
   l=a;r=b;xl*=4;xh*=4;
 }
 return [l,r];
}
function step(h,k,d,upper,dir){
 const xl=lo(k*h[0]*h[0]),xh=hi(k*h[1]*h[1]),t=tanhc(xl,xh),bl=lo(h[0]*t[0]),bh=hi(h[1]*t[1]);
 if(dir)return upper?hi(1/bl):lo(1/bh);
 return upper?hi((d+hi(k*bh))/(1+lo(d*bl))):lo((d+lo(k*bl))/(1+hi(d*bh)));
}
function atLambda(mesh,l){
 if(l===0)return [16,16];const s=l*l*l;if(!Number.isSafeInteger(s))throw Error('arithmetic design point');
 const a=mesh.rows;let last=a.length-1,dir=true;
 // A free or Dirichlet cut bounds every positive continuation.
 if(l>256){while(last>0&&a[last-1][4]>24/l)last--;dir=last===a.length-1;}
 let lower=0,upper=0;
 for(let i=last;i>=0;i--){
   const h=a[i],kl=lo(s*h[2]),ku=hi(s*h[3]);
   lower=step(h,kl,lower,false,i===last&&dir);
   upper=step(h,ku,upper,true,i===last);
 }
 return [lower,upper];
}
export function finiteRadialGap(mesh,germ,{stepLambda=2,lastLambda=8192}={}){
 const airy=encloseAirySlope(),scale=germ.display.rootScale,c=germ.display.rootShift,
   slope=[lo(airy[0]*scale[0]),hi(airy[1]*scale[1])],cuts=[16,32,64,128,256,512,1024,2048,4096,lastLambda];
 let prev=atLambda(mesh,0),left=0,bandHi=0,bandLo=0,k=0;const bands=[];
 for(let r=stepLambda;r<=lastLambda;r+=stepLambda){
   const next=atLambda(mesh,r);
   const u=next[1]-lo(slope[0]*left+c[0]),l=hi(slope[1]*r+c[1])-prev[0];
   bandHi=Math.max(bandHi,hi(u+1e-9));bandLo=Math.max(bandLo,hi(l+1e-9));
   if(r===cuts[k]){bands.push({lambdaFrom:k?cuts[k-1]:0,lambdaTo:r,minusAbsolute:bandLo,plusAbsolute:bandHi});k++;bandHi=0;bandLo=0;}
   prev=next;left=r;
 }
 return {side:mesh.side,meshCells:mesh.rows.length,stepLambda,lastLambda,kMax:mesh.kMax,airy,scale,rootShift:c,bands};
}
