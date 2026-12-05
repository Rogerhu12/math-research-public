/** Serialize outward frozen input, radial Taylor balls and exact-root rotations.
 * Binary file contains little-endian binary64 numbers. No generated arrays
 * are repository inputs. The first line of stdout describes the layout.
 */
import fs from 'node:fs';
import {calculate,S} from './2026-12-05-a95a6ced-frozen-waist-integer-fourier.mjs';
import {radialData,ivTrig,addI,subI,negI,mulI,divI,sqrtI,widen,I,rootTable,ivMetric,rowNorm} from './2026-12-05-a95a6ced-continuous-negative-zero-residual.mjs';
const eps=Number.EPSILON,up=x=>Math.abs(x)*(1+20*eps)+1e-290;
const zero=[0,0],one=[1,1],c=2/3-.0000993993685275221;
const e=[.025787485927693726,-.01396476898176856,-.009436620122505223,-.004508596104744795,-.0004251855697270804,.002526516656604447,.0006175430231490779];
function data(M,J,N,d){
 const W=calculate(18),h=Math.PI/(2*J),rho=new Float64Array(M+1),F=new Float64Array(M+8);
 const rerr=[0,0,0,0],E=[1,0,0,0],NORM=[0,0,0,0],fe=[];
 function include(k,v){
  const l=Number(v[0])/Number(S),u=Number(v[1])/Number(S),x=(l+u)/2,er=up(u-l+8*eps*Math.max(Math.abs(l),Math.abs(u)));
  if(k<=M)rho[k]=x;
  for(let j=0;j<=3;j++)rerr[j]=up(rerr[j]+(k?2:1)*(2*k)**j*(k<=M?er:up(Math.abs(x)+er)));
 }
 include(0,W.constant);
 const cut=Math.min(...Object.keys(W.tails).map(Number).filter(k=>k>=M));
 if(!Number.isFinite(cut))throw Error('cutoff missing');
 for(const [k,v] of W.rho){if(k>cut)break;include(k,v);}
 for(let j=0;j<=3;j++){rerr[j]=up(rerr[j]+Number(W.tails[cut][j]));NORM[j]=rowNorm(rho,j);}
 for(let k=0;k<F.length;k++){let f=rho[k]??0;for(let j=1;j<=7;j++)f+=e[j-1]*j*((rho[Math.abs(k-j)]??0)+(rho[k+j]??0));F[k]=f;}
 for(let d=0;d<=3;d++){for(let j=1;j<=7;j++)E[d]=up(E[d]+2*Math.abs(j*e[j-1])*(2*j)**d);}
 const B=[[1],[1,1],[1,2,1],[1,3,3,1]];
 for(let j=0;j<=3;j++){let v=0;for(let i=0;i<=j;i++)v=up(v+B[j][i]*E[j-i]*(rerr[i]+80*eps*NORM[i]));fe.push(v);}
 const hh=widen(I(h),3*eps*h),xr=radialData(c),sz=d+1;
 const zc=v=>Array.from({length:sz},(_,j)=>j?zero:v);
 const plus=(p,q)=>p.map((v,i)=>addI(v,q[i]));
 const times=(p,q)=>p.map((_,i)=>{let a=zero;for(let j=0;j<=i;j++)a=addI(a,mulI(p[j],q[i-j]));return a;});
 const norm=(p,v)=>p.map(q=>mulI(q,v));
 const quot=(a,b)=>{let q=[];for(let k=0;k<sz;k++){let s=a[k];for(let i=0;i<k;i++)s=subI(s,mulI(q[i],b[k-i]));q.push(divI(s,b[0]));}return q;};
 const sqr=(a)=>{let q=[sqrtI(a[0])],d=mulI(I(2),q[0]);for(let k=1;k<sz;k++){let s=a[k];for(let i=1;i<k;i++)s=subI(s,mulI(q[i],q[k-i]));q.push(divI(s,d));}return q;};
 const horner=(a,x)=>{let q=zc(zero);for(let i=a.length-1;i>=0;i--)q=plus(times(q,x),zc(a[i]));return q;};
 function jets(j){
  const t=j*h,[s0,c0]=ivTrig(t-3e-15,t+3e-15),si=[s0],co=[c0];
  for(let k=1;k<sz;k++){si.push(divI(mulI(hh,co[k-1]),I(k)));co.push(divI(negI(mulI(hh,si[k-1])),I(k)));}
  const x=norm(times(si,si),xr.X),x2=times(x,x),x3=times(x2,x);
  const z=horner(xr.D,x3),zx=horner(xr.D.slice(1).map((q,i)=>mulI(I(i+1),q)),x3);
  for(let k=0;k<sz;k++){z[k]=widen(z[k],up(1e-21*(h/.019)**k));zx[k]=widen(zx[k],up(1e-19*(h/.019)**k));}
  const v=norm(times(x2,zx),I(-2)),D=plus(zc(mulI(xr.H,xr.H)),times(v,v)),sq=sqr(D),sc=norm(times(si,co),mulI(I(3),xr.X));
  const A=quot(times(sc,sq),z),beta=quot(times(sc,v),z),Q=plus(zc(xr.C),norm(x3,I(-1))),zz=times(z,z);
  const K=quot(norm(times(times(x,Q),times(zz,zz)),negI(mulI(xr.H,xr.H))),times(D,D));
  let ro=[A,times(A,K),beta,times(beta,K)],vwhole=ivMetric(t,t+h,c),n0=ivMetric(t,t,c).n;
  return [...vwhole.n,...vwhole.q,vwhole.coef[0][1],vwhole.coef[2][1],n0[1],...ro.flat(2)];
 }
 const fn=F.map(x=>x),[twc,tws]=rootTable(N);
 return {M,J,N,d,h,rho,F:fn,rerr,fe,twc,tws,jets,radialTail:up(11000*(h/.019)**(d+1)/(1-h/.019))};}
function main(){const [out,...nums]=process.argv.slice(2),[M,J,N,d]=nums.map(Number);
 if(!(M>0&&J>=1024&&N>=8*M+16&&N===2**Math.round(Math.log2(N))&&d>=8&&d<=16))throw Error('invalid sizes');
 const a=data(M,J,N,d),fh=fs.openSync(out,'w'),emit=v=>{let f=v instanceof Float64Array?v:Float64Array.from(v);fs.writeSync(fh,Buffer.from(f.buffer,f.byteOffset,f.byteLength));};
 emit([M,J,N,d,a.h,a.radialTail,...a.rerr,...a.fe]);emit(a.rho);emit(a.F);emit(a.twc);emit(a.tws);for(let j=0;j<J;j++)emit(a.jets(j));fs.closeSync(fh);
 console.log(JSON.stringify({M,J,N,d,h:a.h,radialTail:a.radialTail,rawRhoErrors:a.rerr,rawClockErrors:a.fe,layout:'14 header, M+1 rho, M+8 clock, N/2 cos, N/2 sin, J rows each 7+8*(d+1) scalar interval endpoints'}));}
export {data};
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('negative-jet-interval-input.mjs'))main();
