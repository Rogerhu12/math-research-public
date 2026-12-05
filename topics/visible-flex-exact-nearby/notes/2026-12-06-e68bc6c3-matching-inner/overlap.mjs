import fs from "node:fs";
import path from "node:path";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import {readTrial,makeLibrary} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
import {library} from "./metric-library.mjs";
const [trial,roots,metric]=process.argv.slice(2);
if(!metric)throw Error("overlap.mjs INNER-TRIAL RESAMPLED-ROOTS NARROW-ROOT-ATLAS");
const D=readTrial(trial),G=JSON.parse(fs.readFileSync(metric)),L=makeLibrary(),libs=G.knots.map(s=>library(s,1800)),t=G.tables.map(z=>z.map(a=>a.map(v=>v.map(BigInt)))),r={};
for(const tag of ["m","zero","p"]){const group=[];for(let i=390;i<=436;i+=10)group.push(...readTrial(path.join(roots,tag+"-"+i+".json.gz")));
 r[tag]=group.map((q,j)=>{const v={y:q.s.y,m:q.m};if(j===6||j===46)v.a=[q[-1][0],q[1][0]];return v;});}

function cornerBounds(D,root,geo,e0,L,libs,tabs,F){
 const {S,interval:I,rational:R,add,sub,mul,div,square,absMax,minimum,maximum}=F;
 const zero=I(0),one=I(1),ang=L.buildTrig(1024),h=R(1,1024),ys=root.zero.map(z=>z.y),nodes=D.nodes;
 const sh=scale=>mul(h,I(scale)),sum=(p,q)=>Array.from({length:Math.max(p.length,q.length)},(_,i)=>add(p[i]??zero,q[i]??zero)),
  sm=(p,c)=>p.map(w=>mul(w,c)),prod=(p,q)=>{const v=Array.from({length:p.length+q.length-1},()=>zero);for(let i=0;i<p.length;i++)for(let j=0;j<q.length;j++)v[i+j]=add(v[i+j],mul(p[i],q[j]));return v;};
 function lag(x){return [sm(prod(x,sum(x,[I(-1)])),R(1,2)),sum([one],sm(prod(x,x),I(-1))),sm(prod(x,sum(x,[one])),R(1,2))];}
 const hor=(p,x)=>p.reduceRight((r,t)=>add(t,mul(r,x)),zero);
 function idx(y){let l=0,r=D.Y.length-1;while(r-l>1){const m=(l+r)>>1;if(D.Y[m]<=y)l=m;else r=m;}return l;}
 const raw=new Map();function get(j,i){const key=j+"-"+i;if(raw.has(key))return raw.get(key);const n=nodes[j][i],p=nodes[j][i+1],N=Math.max(n.u.length,p.u.length),pad=q=>({...q,...Object.fromEntries(["u","uy","uyy"].map(k=>[k,Array.from({length:N},(_,i)=>q[k][i]??0)]))});const s=L.onSegment(pad(n),pad(p),null);raw.set(key,s);return s;}
 const hull=(p,q)=>[minimum(p[0],q[0]),maximum(p[1],q[1])],cv=p=>{const f=R(p.r[0][0],L.unit),v=p.r.slice(1).reduce((a,r)=>a+absMax([r[0],r[0]]),0n),r=add(L.fi(p.err),R(v,L.unit));return add(f,[-r[1],r[1]]);};
 const result=[];
 for(const k of [6,46]){const y=ys[k],yy=L.fi(y),base=libs.map((lib,j)=>cv(lib.metricLocal(tabs[j],yy,yy).a));
 const vary=Math.max(...e0.slice(Math.floor(y*1e4)-1,Math.ceil(y*1e4)+2).map(a=>a[0])),pad=L.fi(.385*(1/32)**3*vary+1e-13)[1],gmin={};
 for(let cell=0;cell<32;cell++){const s=R(2*cell+1,1024),local=[s,h],b=lag(sm(local,8)),bm=lag(sum(sm(local,32),[I(-1)])),a=base.reduce((r,t,j)=>sum(r,sm(bm[j],t)),[[-pad,pad]]),a2=prod(a,a);
 const z=sub(yy,mul(I(".005"),s)),zeta=mul(h,I("-.005")),dx=absMax(zeta),zw=add(z,[-dx,dx]),i=idx(Number(z[0])/1e30),i0=idx(Number(zw[0])/1e30),i1=idx(Number(zw[1])/1e30);
 const shape=nodes.map((_n,j)=>{const q=get(j,i),x=div(sub(z,q.left),q.h),a=q.js.map(p=>hor(p,x)),b=q.djs.map(p=>hor(p,x)),rs=Array(a.length).fill(zero);
 for(let l=i0;l<=i1;l++){const u=get(j,l),left=L.fi(D.Y[l]),right=L.fi(D.Y[l+1]),span=[maximum(left[0],zw[0]),minimum(right[1],zw[1])];if(span[0]>span[1])continue;const t=div(sub(span,u.left),u.h);
 for(let n=0;n<rs.length;n++)if(n<u.ddjs.length)rs[n]=hull(rs[n],hor(u.ddjs[n],t));}
 return a.map((u,n)=>[u,mul(zeta,b[n]),mul(div(square(zeta),2),rs[n])]);});
 for(let sign=0;sign<2;sign++){const r=[root.m[k],root.zero[k],root.p[k]],N=r[0].a[sign].length-1,coeff=[],tails=[];
 for(let n=0;n<N;n++){let Q=[zero],U=[zero];for(let j=0;j<3;j++){Q=sum(Q,sm(b[j],L.fi(r[j].a[sign][n+1])));U=sum(U,prod(b[j],shape[j][n]??[zero]));}
 const delta=sum(Q,sm(prod(a2,U),I(-1)));coeff.push([delta[0]]);for(let j=1;j<delta.length;j++)tails[j]=add(tails[j]??zero,[0n,absMax(delta[j])]);}
 const P=L.angular(coeff,"cos"),tail=tails.reduce((a,b)=>a+(b?b[1]:0n),0n);
 const lo=L.fi(L.boundPoly(P,1,ang))[0]-tail,hi=L.fi(-L.boundPoly(P,-1,ang))[1]+tail,old=gmin[sign];
 gmin[sign]=old?hull(old,[lo,hi]):[lo,hi];}}
 result.push({y,gap:Object.fromEntries(Object.entries(gmin).map(([k,v])=>[k,v.map(String)]))});}
 return result;
}
function Mrange(D,root,fixed,L){const {S,interval:I,rational:R,add,sub,mul,div,square,absMax,minimum,maximum}=fixed;const zero=I(0),sumM=(...v)=>v.reduce((x,y)=>add(x,y)),up=x=>[0n,absMax(x)],Y=root.zero.map(q=>q.y);
const evalP=(c,t)=>c.reduceRight((v,a)=>add(a,mul(v,t)),zero);
function quint(p0,p1,py0,py1,h){const c=L.shortjet(L.fi(p0),L.fi(p1),L.fi(py0),L.fi(py1),h);return [c,L.di(c,h),L.di(L.di(c,h),h)];}
function lohi(c){return evalP(c,[0n,S]);}
function norms(kind){const maxima=[0n,0n,0n],shift=I(".005"),A=kind==="root"?[root.m,root.zero,root.p]:D.nodes;
for(let i=0;i+1<A[0].length;i++){const yy=kind==="root"?A[0][i].y:A[0][i].y;if(A[0][i+1].y<.03968||yy>.081)continue;const h=sub(L.fi(A[0][i+1].y),L.fi(yy)),co=A.map(z=>{const a=z[i],b=z[i+1];return kind==="root"?quint(a.m.m0,b.m.m0,a.m.d0,b.m.d0,h):quint(a.mean,b.mean,a.mean_y,b.mean_y,h);});const jets=Array.from({length:3},(_,d)=>{const a=co[0][d],b=co[1][d],c=co[2][d],v=b.map((x,k)=>div(sub(c[k],a[k]),2)),w=b.map((x,k)=>sub(div(add(c[k],a[k]),2),x));return [up(lohi(b)),up(lohi(v)),up(lohi(w))];});
const z=R(1,2),p=jets.map(([a,b,c])=>add(a,mul(z,add(b,mul(z,c))))),ds=jets.map(([a,b,c])=>mul(8,add(b,mul(2,mul(z,c))))),dd=jets.map(([a,b,c])=>mul(128,c));
const K=[p[0],ds[0],dd[0]];if(kind!=="root"){K[1]=add(K[1],mul(shift,p[1]));K[2]=sumM(K[2],mul(2,mul(shift,ds[1])),mul(square(shift),p[2]));}
for(let j=0;j<3;j++)maxima[j]=maximum(maxima[j],K[j][1]);}return maxima.map(v=>[0n,v]);}
const m=norms("root"),v=norms("inner"),G=m.map((r,j)=>add(r,v[j])),dt=sub(L.fi(Y.at(-1)),L.fi(Y[6]));const second=mul(dt,sumM(mul(I(".00024"),G[0]),mul(I(".0008"),G[1]),mul(I("1.3"),G[2])));
return {root:m.map(z=>String(z[1])),inner:v.map(z=>String(z[1])),I2:String(second[1]),interpLoss:String(div(mul(square(R(1,512)),second),8)[1])};}
function meanAnchors(D,root,G,errs,libs,tab,L,F){const {S,interval:I,rational:R,add,sub,mul,div,minimum,maximum}=F,zero=I(0),scale=25n*(1n<<90n),y1=root.zero[6].y,y2=root.zero[46].y;
function X(x){const d=new DataView(new ArrayBuffer(8));d.setFloat64(0,x);const u=d.getBigUint64(0),exp=Number((u>>52n)&2047n),v=(u&((1n<<52n)-1n))+(1n<<52n),shift=exp-1075+90;if(!(x>0&&shift>=0))throw Error("lattice");return (v*25n)<<BigInt(shift);}
const pos=y=>R(y,scale),left=X(y1),right=X(y2),ma=[root.m,root.zero,root.p];
function seg(rows,center,half,at,inner){let i=0,j=rows.length-1;while(j-i>1){const m=(i+j)>>1;if(2n*X(rows[m].y)<=at)i=m;else j=m;}
 const p=rows[i],q=rows[i+1],h=sub(L.fi(q.y),L.fi(p.y)),co=inner?L.shortjet(L.fi(p.mean),L.fi(q.mean),L.fi(p.mean_y),L.fi(q.mean_y),h):L.shortjet(L.fi(p.m.m0),L.fi(q.m.m0),L.fi(p.m.d0),L.fi(q.m.d0),h);
 return L.pack(L.shifted(co,div(sub(center,L.fi(p.y)),h),div(half,h)).map(z=>[z]),0);}
const lag=x=>[x*(x-1)/2,1-x*x,x*(x+1)/2],mix=(arr,b)=>L.sum(...arr.map((v,i)=>L.scaled(v,b[i]))),out=[];
for(let k=0;k<=32;k++){const s=k/512,shift=scale*BigInt(k)/(200n*512n),b=lag(s*8),bg=lag(32*s-1),cuts=[left,right];
 for(const v of root.zero)if(X(v.y)>left&&X(v.y)<right)cuts.push(X(v.y));
 for(const y of D.Y){const z=X(y)+shift;if(z>left&&z<right)cuts.push(z);}
 const mesh=[...new Set(cuts)].sort((a,b)=>a<b?-1:a>b?1:0);let integral=zero;
 for(let j=1;j<mesh.length;j++){const l=pos(mesh[j-1]),r=pos(mesh[j]),h=div(sub(r,l),2),c=div(add(l,r),2),z=sub(c,pos(shift)),mid=mesh[j]+mesh[j-1],zm=mid-2n*shift;
 const d=L.minus(mix(ma.map(t=>seg(t,c,h,mid,false)),b),mix(D.nodes.map(t=>seg(t,z,h,zm,true)),b)),A=mix(libs.map((lib,i)=>lib.metricLocal(tab[i],l,r).a),bg);
 const a=Math.max(0,Math.floor(Number(l[0])/1e30*1e4)-1),e=Math.min(errs.length,Math.ceil(Number(r[1])/1e30*1e4)+2),em=Math.max(...errs.slice(a,e).map(z=>z[0]));A.err+=.385*(1/32)**3*em+1e-12;
 integral=add(integral,mul(sub(r,l),L.avg(L.prod(A,d))));}
 out.push(integral);}
 const lo=out.reduce((a,b)=>minimum(a,b[0]),S),hi=out.reduce((a,b)=>maximum(a,b[1]),-S);
 return {vertices:33,lo:String(lo),hi:String(hi),first:out[0].map(String),last:out.at(-1).map(String)};
}
function weightMap(D,start,end,L,F){const {S,interval:I,rational:R,add,sub,mul,div,minimum,maximum}=F,z=I(0);
 function at(w,y){let lo=0,hi=w.length-1;while(hi-lo>1){const m=(lo+hi)>>1;if(w[m][0]<=y)lo=m;else hi=m;}const a=w[lo],b=w[lo+1];return add(L.fi(a[1]),mul(div(sub(L.fi(y),L.fi(a[0])),sub(L.fi(b[0]),L.fi(a[0]))),sub(L.fi(b[1]),L.fi(a[1]))));}
 let lower=100n*S,upper=0n,integral=I(0),initial=null;for(let j=start;j<=end;j++){const y=D.W[j],vals=D.weightCurves.map(w=>at(w,y)),sample=[0n,S/4n,S/2n].map(v=>{const x=[v,v],v2=mul(x,x),ls=[div(sub(v2,x),2),sub(1,v2),div(add(v2,x),2)];return vals.reduce((p,v,k)=>add(p,mul(ls[k],v)),z);}),p=[sample[0],sub(mul(2,sample[1]),div(add(sample[0],sample[2]),2)),sample[2]],l=p.reduce((a,v)=>minimum(a,v[0]),100n*S),h=p.reduce((a,v)=>maximum(a,v[1]),0n);
 lower=minimum(lower,l);upper=maximum(upper,h);if(initial!==null){const dy=sub(L.fi(y),L.fi(D.W[j-1]));integral=add(integral,mul(dy,div([initial+h,initial+h],2)));}initial=h;}
 return {start,end,lower:String(lower),upper:String(upper),radialIntegralUpper:String(integral[1]),scale:String(S)};
}
const g=cornerBounds(D,r,G,G.errors,L,libs,t,fixed),bounds=Mrange(D,r,fixed,L),n=meanAnchors(D,r,G,G.errors,libs,t,L,fixed),j=D.W.findIndex(y=>y>=r.zero[46].y),w=weightMap(D,456,j,L,fixed);
console.log(JSON.stringify({g,bounds,n,w}));

