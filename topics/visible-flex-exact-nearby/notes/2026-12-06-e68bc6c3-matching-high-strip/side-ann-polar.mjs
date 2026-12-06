import fs from "node:fs";
import {original,run} from "./reference.mjs";
import {library} from "./side-metric-library.mjs";
import {readTrial} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
const source=original("../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs","282f1340bb42555cdd9797dffcc4273f6d8fa885e761d4b92dc308b6b37cb31d");
const id=source.indexOf('const names = "S,interval');
if(id<0)throw Error("library export list");
const donor=new URL("../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs",import.meta.url).href;
const mod=await run(source.replace('new URL(file, import.meta.url)','new URL(file,'+JSON.stringify(donor)+')').replace('fixedScalar,polarCross','fixedScalar,polarPotential,polarCross'));
const [trial,geom]=process.argv.slice(2),v=readTrial(trial),G=JSON.parse(fs.readFileSync(geom)),L=mod.makeLibrary(),lib=G.knots.map(s=>library(s,30000)),tab=G.tables.map(t=>t.map(r=>r.map(w=>w.map(BigInt))));
const {interval:I,rational:R,fi,add,sub,mul,div,range,pack,prod,scaled,sum,minus,poly,avg,boundPoly,polarPotential,bothSignedFields,absMax}=L;
const T=L.buildTrig(1024),N=1024,qs=Array.from({length:5},()=>I(0)),ws=Array.from({length:5},()=>I(0)),Y=v.Y,W=v.W;
if(String(G.knots)!=="0.4375,0.4453125,0.453125"||G.coordinate!=="fixed"||String(v.knots)!=="0.4375,0.453125,0.46875")throw Error("atlas");
const start=W.indexOf(Y.find(y=>y>=1.31)),end=W.length-1;
if(start<0||W[start]>1.315||W[end]<1.482||W[end]>1.49)throw Error("rings");
function idx(a,x,fn){let i=0,j=a.length-1;while(j-i>1){const m=(i+j)>>1;if(fn(a[m])<=x)i=m;else j=m;}return i;}
const val=x=>x,rawCfs=rows=>[rows[1],scaled(minus(rows[2],rows[0]),.5),minus(scaled(sum(rows[2],rows[0]),.5),rows[1])];
const lag=u=>[u*(u-1)/2,1-u*u,u*(u+1)/2],mix=G.knots.map(t=>lag((t-v.knots[1])/(v.knots[2]-v.knots[1]))),cfs=rows=>rawCfs(mix.map(b=>sum(...rows.map((p,i)=>scaled(p,b[i])))));
function metric(z0,z1){
 const l=fi(z0),r=fi(z1),items=lib.map((M,k)=>{return M.metricLocal(tab[k],l,r).a;});
 const lo=Math.max(0,Math.floor(z0*G.grid)-2),hi=Math.min(G.errors.length,Math.ceil(z1*G.grid)+2);
 const bound=Math.max(...G.errors.slice(lo,hi).map(z=>z[0]));
 const e=1.25*Math.max(...items.map(p=>p.err))+.385*.0078125**3*bound+1e-13;
 return [rawCfs(items.map(p=>poly(0,p.r,0))),e];
}
function full(p){return p.norm+p.err+1e-15;}
let errM=I(0),errW=I(0),pieces=0;
function integrate(i,l,r){
 const a=fi(l),b=fi(r),c=div(add(a,b),2),h=div(sub(b,a),2),delta=sub(b,a),[A,err]=metric(l,r),yc=fi(Y[i]),hh=sub(fi(Y[i+1]),yc);
 const means=cfs(v.nodes.map(nn=>{const a=nn[i],b=nn[i+1],co=L.shortjet(fi(a.mean),fi(b.mean),fi(a.mean_y),fi(b.mean_y),hh);return pack(L.shifted(co,div(sub(c,yc),hh),div(h,hh)).map(z=>[z]),0);}));
 const weights=cfs(v.weightCurves.map(cur=>{const q=idx(cur,(l+r)/2,z=>z[0]),[y0,w0]=cur[q],[y1,w1]=cur[q+1],d=div(sub(fi(w1),fi(w0)),sub(fi(y1),fi(y0)));return pack([[add(fi(w0),mul(d,sub(c,fi(y0))))],[mul(d,h)]],0);}));
 const e=mul(delta,fi(err));errM=add(errM,mul(e,fi(means.reduce((t,p)=>t+full(p),1e-14))));errW=add(errW,mul(e,fi(weights.reduce((t,p)=>t+full(p),1e-14))));
 for(let j=0;j<3;j++)for(let k=0;k<3;k++){const d=j+k;qs[d]=add(qs[d],mul(delta,avg(prod(A[j],means[k]))));ws[d]=add(ws[d],mul(delta,avg(prod(A[j],weights[k]))));}
 pieces++;
}
for(let j=start;j<end;j++){const l=W[j],r=W[j+1],c=[l];for(let k=idx(Y,l,val)+1;k<Y.length&&Y[k]<r;k++)c.push(Y[k]);c.push(r);for(let p=0;p+1<c.length;p++)integrate(idx(Y,(c[p]+c[p+1])/2,val),c[p],c[p+1]);}
const wide=(z,e)=>add(z,[-e[1],e[1]]),horner=(co,x)=>co.reduceRight((a,b)=>add(b,mul(x,a)),I(0));
const coeff=zs=>[zs[1],div(sub(zs[2],zs[0]),2),sub(div(add(zs[2],zs[0]),2),zs[1])],kcoef=coeff(mix.map(b=>v.k.reduce((h,k,i)=>add(h,mul(fi(k),fi(b[i]))),I(0))));
const toFloat=z=>Number(z)/1e30,abs=z=>toFloat(absMax(z))*(1+1e-13)+1e-15;
function ring(z){
 const n=Y.indexOf(z);if(n<0)throw Error("needs exact Fourier knot");
 const [A,err]=metric(z,z),ac=A.map(avg),U=cfs(v.nodes.map(nn=>{const u=nn[n].u,row=Array(2*u.length+1).fill(0n).map(()=>I(0));for(let j=0;j<u.length;j++)row[u.length-j-1]=row[u.length+j+1]=div(fi(u[j]),2);return pack([row],u.length);}));
 return {U,ac,err};
}
const rings=[ring(W[start]),ring(W[end])];let low=I(100)[1],high=I(-100)[0];
for(let n=0;n<N;n++){
 const x=R(2*n+1-N,N),xx=[R(2*n-N,N)[0],R(2*n+2-N,N)[1]],k=horner(kcoef,xx),kp=Number(horner(kcoef,x)[0])/1e30;
 if(k[0]<I(".85")[0]||k[1]>I(".88")[1])throw Error("k range");const dk=abs(sub(k,fi(kp)));
 const bounds=rings.map(({U,ac,err})=>{
  const a=wide(horner(ac,xx),fi(err)),af=Number(horner(ac,x)[0])/1e30,da=abs(sub(a,fi(af))),ah=toFloat(a[1])+1e-13;
  if(a[0]<0n||ah>.48)throw Error("spherical radius");
  const xp=toFloat(x[0]),pol=sum(U[0],scaled(U[1],xp),scaled(U[2],xp*xp)),du=(full(U[1])+2*full(U[2]))/N+1e-13;
  const tail=polarPotential(L.fixedScalar(af),kp),disc=minus(scaled(pol,af*af),tail);
  const cost=(.26+2*ah*(full(pol)+du))*da+ah*ah*du+.14*dk+2e-12;
  return [fi(boundPoly(disc,1,T)-cost)[0],fi(-boundPoly(disc,-1,T)+cost)[1]];
 });
 const M=wide(horner(qs,xx),errM),F=wide(horner(ws,xx),errW),[a,b]=bounds;
 const p=add(add(M,F),sub([b[0],b[0]],[a[1],a[1]]))[0],q=add(sub(M,F),sub([b[1],b[1]],[a[0],a[0]]))[1];if(p<low)low=p;if(q>high)high=q;
}
const result={start,end,rings:[W[start],W[end]],pieces,paramCells:N,upperGap:String(low),lowerGap:String(high),meanGeometryError:String(errM[1]),weightGeometryError:String(errW[1]),scale:"1e30"};console.log(JSON.stringify(result));if(!(low>0n&&high<0n))process.exitCode=1;
