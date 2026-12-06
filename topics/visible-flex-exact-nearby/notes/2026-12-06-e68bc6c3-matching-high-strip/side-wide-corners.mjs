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
const old=JSON.parse(fs.readFileSync(new URL("./side-overlap-receipt.json",import.meta.url))).cornersAndMeans;
if(String(old.g)!==String(g)||String(old.T)!==String(T)||old.y1!==y1||old.y2!==y2)throw Error("wrong common mean receipt");const M=old.mean,W=old.weight;
const c1=[corner(y1,2,-1),corner(y1,2,1)],c2=[corner(y2,125,-1),corner(y2,125,1)],req=[-BigInt(c2[0][0])+BigInt(c1[0][1])-BigInt(M[0])+BigInt(W[1]),BigInt(c2[1][1])-BigInt(c1[1][0])+BigInt(M[1])+BigInt(W[1])];
console.log(JSON.stringify({inner:c1,outer:c2,mean:M,weight:W,required:req.map(String),scale:String(S)}));
