import fs from "node:fs";
import path from "node:path";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import {readTrial,makeLibrary} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
import {library} from "./side-metric-library.mjs";
const [file,rootDir,geometry]=process.argv.slice(2),D=readTrial(file),G=JSON.parse(fs.readFileSync(geometry)),L=makeLibrary(),libs=G.knots.map(t=>library(t,30200)),tab=G.tables.map(rows=>rows.map(r=>r.map(v=>v.map(BigInt))));
const Y=JSON.parse(fs.readFileSync(path.join(rootDir,"material-y.json"))),tags=["m","zero","p"],rr=tags.map(tag=>{const rows=[];for(let j=240;j<=365;j+=10)rows.push(...readTrial(path.join(rootDir,tag+"-"+j+".json.gz")));return rows;}),y1=Y[242],y2=Y[365];
if(D.weightCurves.some(q=>q.length!==D.W.length||q.some((w,i)=>w[0]!==D.W[i])))throw Error("fixed physical weight knots");
const T=JSON.parse(fs.readFileSync(path.join(rootDir,"trial-knots.json"))),g=G.knots,hg=(g[2]-g[0])/2,ht=(T[2]-T[0])/2;
if(String(T)!==String(D.knots)||g[0]<T[0]||g[2]>T[2]||!(D.Y[0]<=y1&&D.Y.at(-1)>=y2&&rr.every(rows=>rows[2].s.y===y1&&rows[125].s.y===y2)))throw Error("common positive overlap");
const {S,interval:I,rational:R,add,sub,mul,div,minimum,maximum}=fixed,{fi,pack,poly,prod,sum,scaled,minus,avg}=L,trig=L.buildTrig(1024);
const lag=x=>[x*(x-1)/2,1-x*x,x*(x+1)/2],basis=g.map(t=>lag((t-T[1])/ht)),cs=p=>[p[1],scaled(minus(p[2],p[0]),.5),minus(scaled(sum(p[0],p[2]),.5),p[1])],mc=p=>cs(basis.map(v=>sum(...p.map((a,j)=>scaled(a,v[j]))))),zero=()=>pack([[I(0)]],0),norm=p=>p.norm+p.err+1e-17;
const idx=(A,x)=>{let l=0,r=A.length-1;while(r-l>1){const m=(r+l)>>1;if(A[m]<=x)l=m;else r=m;}return l;};
function metric(l,r){
 const a=libs.map((M,j)=>M.metricLocal(tab[j],fi(l),fi(r)).a),i=Math.max(0,Math.floor(l*G.grid)-2),k=Math.min(G.errors.length,Math.ceil(r*G.grid)+2);
 const da=1.25*Math.max(...a.map(p=>p.err))+.385*hg**3*Math.max(...G.errors.slice(i,k).map(v=>v[0]))+2e-13;
 return [cs(a.map(p=>poly(0,p.r,0))),da];
}
function upfield(j,y){
 const i=idx(D.Y,y),A=D.nodes[j],a=A[i],b=A[i+1],N=Math.max(a.u.length,b.u.length),pad=v=>({...v,...Object.fromEntries(["u","uy","uyy"].map(k=>[k,Array.from({length:N},(_,i)=>v[k][i]??0)]))});
 return L.section(L.onSegment(pad(a),pad(b),null),fi(y),fi(y)).U;
}
const pmul=(a,b)=>Array.from({length:a.length+b.length-1},(_,k)=>sum(...a.flatMap((v,j)=>b[k-j]?[prod(v,b[k-j])]:[])));
const peval=(a,u)=>a.reduceRight((v,co)=>sum(co,scaled(v,u)),zero());
function corner(y,k,sg){const [a,da]=metric(y,y),U=mc(tags.map((_,j)=>upfield(j,y))),Q=mc(rr.map(rows=>L.angular(rows[k][sg][0].slice(1).map(v=>[fi(v)]),"cos"))),a2u=pmul(pmul(a,a),U),D=a2u.map((p,j)=>minus(Q[j]??zero(),p)),sumN=u=>u.reduce((x,p)=>x+norm(p),0),N=128;
 const err=(2*sumN(a)+da)*da*sumN(U),mod=D.reduce((z,p,j)=>z+j*norm(p),0)/N,loss=(err+mod)*(1+1e-11)+3e-12;
 let lo=S,hi=-S;for(let c=0;c<N;c++){const P=peval(D,(2*c+1-N)/N);lo=minimum(lo,fi(L.boundPoly(P,1,trig)-loss)[0]);hi=maximum(hi,fi(-L.boundPoly(P,-1,trig)+loss)[1]);}return [String(lo),String(hi)];}
const X=[...new Set([y1,y2,...Y,...D.Y,...D.W].filter(y=>y>=y1&&y<=y2))].sort((a,b)=>a-b),m=Array.from({length:5},()=>I(0)),w=m.slice();let mer=I(0),wer=I(0);
function mean(a,b,c,h,kind){
 const x=fi(a.s?.y??a.y),width=sub(fi(b.s?.y??b.y),x);
 const C=kind==="root"?L.shortjet(fi(a.m.m0),fi(b.m.m0),fi(a.m.d0),fi(b.m.d0),width):L.shortjet(fi(a.mean),fi(b.mean),fi(a.mean_y),fi(b.mean_y),width);
 return pack(L.shifted(C,div(sub(c,x),width),div(h,width)).map(v=>[v]),0);
}
for(let k=0;k+1<X.length;k++){
 const l=X[k],r=X[k+1],y=(l+r)/2,i=idx(Y,y)-240,j=idx(D.Y,y),v=idx(D.W,y),a=fi(l),b=fi(r),c=div(add(a,b),2),h=div(sub(b,a),2),dt=sub(b,a),[aa,da]=metric(l,r);
 const mm=mc(tags.map((_,n)=>minus(mean(rr[n][i],rr[n][i+1],c,h,"root"),mean(D.nodes[n][j],D.nodes[n][j+1],c,h,"inner"))));
 const WW=mc(D.weightCurves.map(q=>{const [u,w0]=q[v],[z,w1]=q[v+1],s=div(sub(fi(w1),fi(w0)),sub(fi(z),fi(u)));return pack([[add(fi(w0),mul(s,sub(c,fi(u))))],[mul(h,s)]],0);}));
 for(const [target,basis] of [[m,mm],[w,WW]])for(let p=0;p<3;p++)for(let q=0;q<3;q++)target[p+q]=add(target[p+q],mul(dt,avg(prod(aa[p],basis[q]))));
 mer=add(mer,mul(dt,fi(da*mm.reduce((s,p)=>s+norm(p),1e-13)+1e-15)));wer=add(wer,mul(dt,fi(da*WW.reduce((s,p)=>s+norm(p),1e-13)+1e-15)));
}
function range(co,e){let lo=S,hi=-S;for(let j=0;j<128;j++){const s=[R(2*j-128,128)[0],R(2*j+2-128,128)[1]],v=co.reduceRight((z,k)=>add(k,mul(s,z)),I(0));lo=minimum(lo,v[0]-e[1]);hi=maximum(hi,v[1]+e[1]);}return [String(lo),String(hi)];}
const c1=[corner(y1,2,-1),corner(y1,2,1)],c2=[corner(y2,125,-1),corner(y2,125,1)],M=range(m,mer),W=range(w,wer);
const req=[-BigInt(c2[0][0])+BigInt(c1[0][1])-BigInt(M[0])+BigInt(W[1]),BigInt(c2[1][1])-BigInt(c1[1][0])+BigInt(M[1])+BigInt(W[1])];
console.log(JSON.stringify({g,T,y1,y2,pieces:X.length-1,inner:c1,outer:c2,mean:M,weight:W,meanGeometryError:String(mer[1]),weightGeometryError:String(wer[1]),required:req.map(String),scale:String(S)}));
