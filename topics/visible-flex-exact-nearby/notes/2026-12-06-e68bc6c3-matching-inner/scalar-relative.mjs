import fs from "node:fs";
import path from "node:path";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import {input,readTrial,makeLibrary} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
import {library} from "./metric-library.mjs";
const [dir,geometry,signArg,limitArg="436",wArg="4096",rArg="40",pArg="32",restartArg="0"]=process.argv.slice(2);
const sg=Number(signArg),end=Number(limitArg),W=Number(wArg),R=Number(rArg),Q=Number(pArg),start=Number(restartArg);
if(![-1,1].includes(sg)||!Number.isInteger(end)||end<1||end>436)throw Error("parameter-root.mjs ROOTS GEOMETRY SIGN END W R Q");
const geo=JSON.parse(fs.readFileSync(geometry)),libs=geo.knots.map(s=>library(s,1800));
if(String(geo.knots)!=="0,0.03125,0.0625")throw Error("narrow root geometry");
const tab=geo.tables.map(t=>t.map(r=>r.map(v=>v.map(BigInt))));
const lib=makeLibrary(1700),trig=lib.buildTrig(W/2),rad=lib.buildTrig(R).co,pt=lib.buildTrig(Q).co;
const a=lib.rootMetric(lib.sub(lib.rational(2,3),lib.rational('993993685275221','10000000000000000000')))[0];
const a0=Number(a[0]+a[1])/2e30,qtrue=Array.from({length:385},(_,j)=>j&&j<=input.length?a0*a0*input[j-1]/(2*j):0);
function fields(r, left, W, trig, qtrue){
 
 function transform(x,y){for(let i=1,t=0;i<W;i++){let d=W>>1;while(t&d){t^=d;d>>=1;}t^=d;if(i<t){[x[i],x[t]]=[x[t],x[i]];[y[i],y[t]]=[y[t],y[i]];}}
 for(let l=2;l<=W;l*=2){const h=l/2,step=W/l;for(let i=0;i<W;i+=l)for(let j=0;j<h;j++){const k=j*step,u=i+j,v=u+h,co=trig.co[k],si=trig.si[k],a=co*x[v]-si*y[v],b=co*y[v]+si*x[v];x[v]=x[u]-a;y[v]=y[u]-b;x[u]+=a;y[u]+=b;}}}
 function wave(v,n){const freq=v.length-1;const x=new Float64Array(W),y=new Float64Array(W);let norm=0,ed=0;for(let j=n?1:0;j<=freq;j++){const f=(2*j)**n,b=v[j]*f;norm+=Math.abs(b);if(j===0){x[0]=b;continue;}const s=n%4<2?.5:-.5;if(n%2){y[j]=s*b;y[W-j]=-s*b;}else{x[j]=x[W-j]=s*b;}}
 transform(x,y);return {vals:x.slice(0,W/2+1),norm,err:5e-13*(1+norm)};}
 const zeroMean=r.q.map((x,j)=>j?x:0),dyQ=r.qy.map((x,j)=>j?x:0);
 const obj={y:r.s.y,am:0};
 for(let j=0;j<1;j++){obj['p'+j]=wave(r.P,j);obj['dp'+j]=wave(r.Py,j);}
 for(let j=0;j<2;j++){obj['q'+j]=wave(left?qtrue:zeroMean,j);obj['dq'+j]=wave(dyQ,j);}
 return obj;
}
function parametricWave(s0,s1,d0,d1,h){
 const m=s0.vals.length,level=Array.from({length:4},()=>new Float64Array(m));let err0=0,err1=0;
 const data=[s0.vals,s1.vals,d0.vals,d1.vals];const maxs=[0,0,0,0];
 for(let j=0;j<m;j++){for(let k=0;k<4;k++)maxs[k]=Math.max(maxs[k],Math.abs(data[k][j]));const u=data[0][j],v=data[1][j],p=h*data[2][j],r=h*data[3][j],dif=v-u;
 level[0][j]=u;level[1][j]=p;level[2][j]=3*dif-2*p-r;level[3][j]=p+r-2*dif;}
 // Bernstein Hermite basis on [0,1]: endpoints sum to one. Derivative sum <=3/h for values, <=2 for slopes.
 const vE=Math.max(s0.err,s1.err),pE=Math.max(d0.err,d1.err);
 const round=1e-13*(1+maxs[0]+maxs[1]+h*(maxs[2]+maxs[3]));
 err0=vE+h*pE+round;err1=3*vE/h+2*pE+round/h;
 return {lev:level,err0,err1};}
function scalarMesh(ar,br,mt,m0,m1,refs,rad,chosen,eps,slope){
 const h=br.y-ar.y,p0=parametricWave(ar.p0,br.p0,ar.dp0,br.dp0,h),q0=parametricWave(ar.q0,br.q0,ar.dq0,br.dq0,h),q1=parametricWave(ar.q1,br.q1,ar.dq1,br.dq1,h);
 const [pT,bT,qT]=[p0.lev,q1.lev,q0.lev],Y=m1.m0-m0.m0,M=[m0.m0,h*m0.d0,3*Y-h*(2*m0.d0+m1.d0),h*(m0.d0+m1.d0)-2*Y],sg=chosen?1:-1;
 const ranges=Array.from({length:5},()=>[Infinity,-Infinity]);function put(j,x){if(x<ranges[j][0])ranges[j][0]=x;if(x>ranges[j][1])ranges[j][1]=x;}
 const geo=(v,x)=>v.co.reduceRight((p,d)=>p*x+d,0);
 for(let k=0;k<=R;k++){const u=(1+rad[k])/2,x=2*u-1,y=ar.y+h*u,a=geo(mt.a,x),K=geo(mt.K,x),a2=a*a,n0=a2*a2*K,mean=M[0]+u*(M[1]+u*(M[2]+u*M[3])),offset=a*mean+refs[chosen][0]*(1-u)+refs[chosen][1]*u,rho=sg*(eps-slope*y);put(0,a);
 for(let j=0;j<pT[0].length;j++){const P=pT[0][j]+u*(pT[1][j]+u*(pT[2][j]+u*pT[3][j])),p=bT[0][j]+u*(bT[1][j]+u*(bT[2][j]+u*bT[3][j])),qy=(qT[1][j]+u*(2*qT[2][j]+3*u*qT[3][j]))/h+offset;
 const N=n0+p*p-a2*(P+rho)*qy;put(1,P);put(2,p);put(3,qy);put(4,N);}}
 const mag=z=>Math.max(Math.abs(z[0]),Math.abs(z[1])),A=(x,e=0)=>[Math.abs(x),e],plus=(x,y)=>[x[0]+y[0],x[1]+y[1]+1e-14*(1+x[0]+y[0])],mul=(x,y)=>[x[0]*y[0],x[0]*y[1]+y[0]*x[1]+x[1]*y[1]+1e-14*(1+x[0]*y[0])];
 const eMean=1e-12*(1+Math.abs(m0.m0)+Math.abs(m1.m0)+Math.abs(m0.d0)+Math.abs(m1.d0)),eQ=q0.err1+2*eMean+(2+Math.abs(m0.m0)+Math.abs(m1.m0)+h*(Math.abs(m0.d0)+Math.abs(m1.d0)))*mt.a.e+3e-12,err=[mt.a.e+1e-12,p0.err0+1e-12,q1.err0+1e-12,eQ],V=ranges.slice(0,4).map((z,j)=>A(mag(z),err[j])),a2=mul(V[0],V[0]),K=A(mt.K.co.reduce((s,x)=>s+Math.abs(x),0),mt.K.e+1e-12),z=plus(plus(mul(mul(a2,a2),K),mul(V[2],V[2])),mul(mul(a2,plus(V[1],A(eps+slope*br.y,2e-13))),V[3]));
 return {ranges:[ranges[0],ranges[1],ranges[4]],errors:[err[0],err[1],z[1]+1e-12]};
}
function scalarReference(u,v,mt,hy,sg){
 const c=[],states=[u,v],geom=(p,x)=>p.co.reduceRight((y,k)=>x*y+k,0);
 for(let k=0;k<=1;k++){const x=k?1:-1,z=states[k],a=geom(mt.a,x),K=geom(mt.K,x),P=z.w.p0.vals[0],
    qy=z.w.dq0.vals[0]+a*z.mean.m0;
 c.push((a*a*K)/(P+sg*(eps-slope*z.w.y))-qy);}
 return c;
}

const tags=["m","zero","p"],eps=.000066,slope=.0006,maxBox=z=>Math.max(Math.abs(z[0]),Math.abs(z[1]));
const stem=path.join(dir,`checked-${sg}-${W}-${R}-${Q}-`);
if(!Number.isInteger(start)||start<0||start>=end)throw Error("invalid restart");

let cached=-1,chunks;
function get(i){
 const key=i-i%10;if(key!==cached){chunks=tags.map(tag=>readTrial(path.join(dir,tag+"-"+key+".json.gz")));cached=key;}
 return chunks.map(c=>{const q=c[i%10],z={...q,q:q[sg][0],qy:q[sg][1]};
   return {w:fields(z,i===0,W,trig,qtrue),mean:q.m};});
}
const lag=u=>[u*(u-1)/2,1-u*u,u*(u+1)/2];
const sum3=(b,x)=>b[0]*x[0]+b[1]*x[1]+b[2]*x[2];
function combined(src,b){
 const out={y:src[0].w.y},mean={m0:sum3(b,src.map(v=>v.mean.m0)),d0:sum3(b,src.map(v=>v.mean.d0))};
 for(const key of Object.keys(src[0].w)){if(key==="y"||key==="am")continue;
 const [p,q,r]=src.map(v=>v.w[key]),n=p.vals.length,vals=new Float64Array(n);
 for(let j=0;j<n;j++)vals[j]=b[0]*p.vals[j]+b[1]*q.vals[j]+b[2]*r.vals[j];
 const abs=b.map(Math.abs),norm=sum3(abs,[p.norm,q.norm,r.norm]),err=sum3(abs,[p.err,q.err,r.err])+1e-13*(1+norm);
 out[key]={vals,norm,err};}
 return {w:out,mean};
}
function shape(box,err,dx,dz,dp,odd){
 const args=[Math.PI*dx/W,Math.PI*dz/(2*R),Math.PI*dp/(2*Q)];
 if(args.some(q=>q>=Math.PI/2-1e-8))throw Error("insufficient interpolation mesh");
 // cos(x) >= 1-x²/2+x⁴/24-x⁶/720 for 0<=x<pi/2. An explicit rounded lower evaluation.
 const lower=x=>{x+=1e-13;const t=x*x;return 1-t/2+t*t/24-t*t*t/720-1e-13;};
 const multiply=args.reduce((p,x)=>p/lower(x),1)*(1+1e-13),mid=odd?0:(box[0]+box[1])/2;
 const half=((odd?maxBox(box):(box[1]-box[0])/2)+err+1e-12)*multiply+1e-13;
 return [mid-half,mid+half];
}
const empty=n=>Array.from({length:n},()=>[Infinity,-Infinity]);
function gather(box,vals){for(let j=0;j<box.length;j++){box[j][0]=Math.min(box[j][0],vals[j][0]);box[j][1]=Math.max(box[j][1],vals[j][1]);}}
const chosen=(sg+1)/2,rows=[];
let left=get(start);
for(let i=start;i<end;i++){
 const right=get(i+1),l=left[0].w.y,h=right[0].w.y,dt=h-l,atlas=libs.map((L,j)=>L.metricLocal(tab[j],L.fi(l),L.fi(h)));
 const lo=Math.max(0,Math.floor(l*10000)-1),hi=Math.min(geo.errors.length-1,Math.ceil(h*10000)+1),spatial=geo.errors.slice(lo,hi+1).reduce((s,v)=>v.map((z,j)=>Math.max(z,s[j])),[0,0,0]);
 const keys=["a","K"],raw=keys.map(k=>{const idx=k==="a"?0:2,pol=atlas.map(node=>node[k]),coef=pol.map(p=>p.r.map(r=>Number(r[0])/2**82)),e=1.25*Math.max(...pol.map(p=>p.err))+spatial[idx]*.385*.03125**3+2e-13;if(coef.some(c=>c.reduce((s,v)=>s+Math.abs(v),0)>10))throw Error("coefficient range");return {coef,e};});
 const noderef=[0,1,2].map(i=>{const b=lag(i*.25),leftA=combined(left,b),rightA=combined(right,b),mt=Object.fromEntries(keys.map((k,j)=>[k,{co:raw[j].coef[i],e:raw[j].e}]));return [-1,1].map(sign=>scalarReference(leftA,rightA,mt,dt,sign));}),fb=empty(3),fe=[0,0,0];
 if(noderef.flat(2).some(v=>Math.abs(v)>=.00007))throw Error("reference bound");
 for(let k=0;k<=Q;k++){const b=lag(pt[k]),bt=lag((1+pt[k])/4),u=combined(left,bt),v=combined(right,bt),mt=Object.fromEntries(keys.map((key,j)=>[key,{co:raw[j].coef[0].map((_,n)=>sum3(b,raw[j].coef.map(p=>p[n]))),e:raw[j].e}]));
 const refs=[0,1].map(s=>[0,1].map(k=>sum3(b,noderef.map(z=>z[s][k]))));const out=scalarMesh(u.w,v.w,mt,u.mean,v.mean,refs,rad,chosen,eps,slope);gather(fb,out.ranges);out.errors.forEach((w,j)=>fe[j]=Math.max(w,fe[j]));}
 const a=shape(fb[0],fe[0],0,3,2,false),P=shape(fb[1],fe[1],384,3,2,false),N=shape(fb[2],fe[2],768,15,10,false),den=[a[0]**2*(P[0]-eps),a[1]**2*(P[1]+eps)];if(a[0]<=1||den[0]<=.1)throw Error("den");
 const reference=noderef.map(z=>dt*(z[chosen][0]+z[chosen][1])/2),ds=[Math.min(N[0]/den[0],N[0]/den[1]),Math.max(N[1]/den[0],N[1]/den[1])],amp=Math.max(...noderef.flat(2).map(Math.abs)),pad=1.3e-13*(1+amp+Math.max(Math.abs(ds[0]),Math.abs(ds[1])));
 rows.push([i,l,h,dt*ds[0]-pad,dt*ds[1]+pad,reference]);left=right;
}
console.log(JSON.stringify(rows));
