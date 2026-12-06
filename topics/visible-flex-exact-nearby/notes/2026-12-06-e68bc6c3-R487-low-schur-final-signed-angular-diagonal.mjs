import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {visitBalancedElements} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
const {ONE,I,as,fd,cd,add,sub,neg,mul,div,sq,hull,zero,one,two,min,max,absTop,ep,upper}=pairedFieldPrimitives();
function isqrt(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const rt=a=>[isqrt(a[0]*ONE),isqrt(a[1]*ONE)+1n];
export function finalSignedAngularDiagonal(packet,radii,tag='.045'){
 const e=packet.e,N=256,P=1n<<21n,un=ONE/P,qt=x=>[Number(fd(x[0],un)),Number(cd(x[1],un))],tab=Array(N+1),warp=as(.43),den=sub(one,sq(warp)),dA=div(mul(I(3),add(one,sq(warp))),den),hB=div(mul(I(3),warp),den),log=I('.00011536')[1],wi=[ep(-log)[0],ep(log)[1]],du=I('.000648')[1],T=packet.times.at(-1);
 tab[0]=one;tab[N]=neg(one);tab[N/2]=zero;
 function cos(i){if(i>N)i=2*N-i;if(i>N/2)return neg(cos(N-i));if(tab[i])return tab[i];return tab[i]=rt(div(add(one,cos(i*2)),two));}
 const CT=Array.from({length:2*N},(_,i)=>qt(cos(i))),cdiff=Array.from({length:e+3},(_,j)=>{const z=mul(I(tag),I(j)),p=ep(z[1]),q=ep(-z[0]);return div(add(p,q),two)[1]-ONE;});
 function J(v,odd){const out=Array.from({length:v.length+1},()=>zero);for(let j=0;j<v.length;j++){out[j]=add(out[j],mul(dA,v[j]));if(odd&&!j)continue;const q=mul(hB,v[j]);out[j+1]=add(out[j+1],q);if(!odd||j!==1)out[Math.abs(j-1)]=add(out[Math.abs(j-1)],q);}return out;}
 function dda(v){return J(J(v.map((c,j)=>mul(I(-j),c)),true).map((c,j)=>mul(I(j),c)),false);}
 let maxReal=-Infinity,maxComplex=-Infinity,polar=-Infinity,norm=0n,where=null;
 const report=visitBalancedElements(packet,[],(idx,l,r,b)=>{
  const ll=l-4.63176731631274-1e-12,rr=r-4.63176731631272+1e-12,ww=radii(ll,rr),uu=radii.u(ll,rr),w2=sq(mul([as(ww[0])[0],as(ww[1])[1]],wi)),uInc=rr<.015625||ll>2.125?0n:du,u=[as(uu[0])[0]-uInc,as(uu[1])[1]+uInc],v=b.v.map(a=>a.reduce(hull)),p=b.p.map(a=>a.reduce(hull)),t=dda(v).map((a,j)=>div(add(a,mul(u,p[j]??zero)),w2));t[0]=sub(t[0],one);
  const c=t.map(qt),mag=c.reduce((s,x)=>s+Math.max(Math.abs(x[0]),Math.abs(x[1])),0);
  if(mag*Number(P)>=2**52)throw Error('signed row accumulator overflow');
  let raw=-Infinity;for(let j=0;j<=N;j++){let s=0;for(let k=0;k<c.length;k++){const a=c[k],d=CT[(k*j)%(2*N)];s+=Math.max(a[0]*d[0],a[0]*d[1],a[1]*d[0],a[1]*d[1]);}raw=Math.max(raw,Math.ceil(s/Number(P)));}
  const d2=t.reduce((s,x,j)=>s+BigInt(j*j)*absTop(x),0n),err=cd(10n*d2*P,8n*BigInt(N*N)*ONE),real=(raw+Number(err))/Number(P),price=t.reduce((s,x,j)=>s+cd(absTop(x)*cdiff[j],ONE),0n),cx=real+upper(price)+1e-13;
  const tAbs=t.reduce((s,x,j)=>s+cd(absTop(x)*ep(mul(I(tag),I(j))[1])[1],ONE),0n);
  if(cx>maxComplex){maxComplex=cx;where=[idx,l,r];}maxReal=Math.max(maxReal,real);if(l<.50000001||r>T-.50000001)polar=Math.max(polar,real);norm=max(norm,tAbs);
 });return {cells:report.cells,tag,wideMetric:true,maxReal,maxComplex,polarReal:polar,stripAbsolute:upper(norm),where};
}
