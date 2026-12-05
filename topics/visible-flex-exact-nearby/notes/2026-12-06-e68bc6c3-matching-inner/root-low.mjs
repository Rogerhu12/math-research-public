import fs from "node:fs";
import path from "node:path";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import {input,readTrial,makeLibrary} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
import {library} from "./metric-library.mjs";
const [dir,geometry,signArg,limitArg="436",wArg="4096",rArg="40",pArg="32",restartArg="0"]=process.argv.slice(2);
const sg=Number(signArg),end=Number(limitArg),W=Number(wArg),R=Number(rArg),Q=Number(pArg),start=Number(restartArg);
if(![-1,1].includes(sg)||!Number.isInteger(end)||end<1||end>436)throw Error("parameter-root.mjs ROOTS GEOMETRY SIGN END W R Q");
const geo=JSON.parse(fs.readFileSync(geometry)),libs=geo.knots.map(library);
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
 for(let j=0;j<3;j++){obj['p'+j]=wave(r.P,j);obj['dp'+j]=wave(r.Py,j);}
 for(let j=0;j<4;j++){obj['q'+j]=wave(left?qtrue:zeroMean,j);obj['dq'+j]=wave(dyQ,j);}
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
function sampled(ar,br,mt,mean0,mean1,refs,W,R,spec,states,eps,slope,tables,cubic){
 const nw=W/2+1,hy=br.y-ar.y,polys={};for(const [base,max] of [['p',3],['q',4]])for(let j=0;j<max;j++)polys[base+j]=cubic(ar[base+j],br[base+j],ar['d'+base+j],br['d'+base+j],hy);
 const coeff=mt,geom=(poly,x)=>poly.co.reduceRight((a,b)=>a*x+b,0);
 const meanVec=(m0,m1,d0,d1,u)=>{const diff=m1-m0,s=hy*d0,e=hy*d1;return m0+u*(s+u*(3*diff-2*s-e+u*(s+e-2*diff)));};
 const poly=Object.values(polys).map(o=>o.lev),merr=1e-12*(1+Math.abs(mean0.m0)+Math.abs(mean1.m0)+Math.abs(mean0.d0)+Math.abs(mean1.d0));
 const centers=refs,rcmax=Math.max(...refs.flat().map(Math.abs));
 const fields=Array.from({length:12},()=>[Infinity,-Infinity]),sn=Array.from({length:2},()=>Array.from({length:4},()=>[Infinity,-Infinity]));const sg=[-1,1];
 function collect(z,v){if(v<z[0])z[0]=v;if(v>z[1])z[1]=v;}
 const zz=new Float64Array(7),dz=new Float64Array(7);
 for(let k=0;k<=R;k++){const u=(tables.rad[k]+1)/2,yy=ar.y+u*hy,x=2*u-1,a=geom(coeff.a,x),v=geom(coeff.v,x),K=geom(coeff.K,x),a2=a*a,a3=a*a2,a4=a2*a2;
 const am=meanVec(mean0.m0,mean1.m0,mean0.d0,mean1.d0,u),rho=eps-slope*yy;
 for(let j=0;j<nw;j++){for(let l=0;l<7;l++){const c=poly[l];zz[l]=c[0][j]+u*(c[1][j]+u*(c[2][j]+u*c[3][j]));dz[l]=(c[1][j]+u*(2*c[2][j]+3*u*c[3][j]))/hy;}
 const [P,pt,ptt,qq,p,w,wt]=zz,py=dz[0],pdy=dz[4],wdy=dz[5],qy=dz[3]+a*am,N=a4*K+p*p;
 const zf=[P,pt,ptt,p,w,wt,py,pdy,wdy,qy,a,v];for(let l=0;l<12;l++)collect(fields[l],zf[l]);
 for(let g=0;g<2;g++){if(states.only!==undefined&&states.only!==g)continue;const den=P+sg[g]*rho,p2=den*den,G=a2*p2*pdy+N*pt-2*p*w*den;
 const Gt=a2*(2*den*pt*pdy+p2*wdy)+N*ptt-2*(w*w+p*wt)*den;
 const G1=Gt*den-2*G*pt,NF=a3*den*(py-sg[g]*slope)-a*den*w-v*N,ND=N-a2*den*(qy+centers[g][0]*(1-u)+centers[g][1]*u);
 const vals=[G,G1,-sg[g]*NF,ND];for(let l=0;l<4;l++)collect(sn[g][l],vals[l]);}}}
 const max=x=>Math.max(Math.abs(x[0]),Math.abs(x[1]));
 const er=[polys.p0.err0,polys.p1.err0,polys.p2.err0,polys.q1.err0,polys.q2.err0,polys.q3.err0,polys.p0.err1,polys.q1.err1,polys.q2.err1,polys.q0.err1+2*merr+(2+Math.abs(mean0.m0)+Math.abs(mean1.m0)+hy*(Math.abs(mean0.d0)+Math.abs(mean1.d0)))*coeff.a.e,coeff.a.e,coeff.v.e].map(z=>z+1e-12);
 const A=(x,e=0)=>[Math.abs(x),e],add=(x,y)=>[x[0]+y[0],x[1]+y[1]+1e-14*(1+x[0]+y[0])],mul=(x,y)=>[x[0]*y[0],x[0]*y[1]+y[0]*x[1]+x[1]*y[1]+1e-14*(1+x[0]*y[0])],times=(c,x)=>mul(A(c),x);
 const [P,pt,ptt,p,w,wt,py,pdy,wdy,qy,a,v]=fields.map((z,j)=>A(max(z),er[j]));const kp=A(coeff.K.co.reduce((s,x)=>s+Math.abs(x),0),coeff.K.e),a2=mul(a,a),a3=mul(a2,a),a4=mul(a2,a2);
 const Nd=add(mul(a4,kp),mul(p,p)),pbar=add(P,A(eps+slope*Math.max(ar.y,br.y),1e-13)),pp2=mul(pbar,pbar),G=add(add(mul(mul(a2,pp2),pdy),mul(Nd,pt)),times(2,mul(mul(p,w),pbar)));
 const Gt=add(add(mul(a2,add(times(2,mul(mul(pbar,pt),pdy)),mul(pp2,wdy))),mul(Nd,ptt)),times(2,mul(add(mul(w,w),mul(p,wt)),pbar)));
 const G1=add(mul(Gt,pbar),times(2,mul(G,pt))),NF=add(add(mul(mul(a3,pbar),add(py,A(slope))),mul(mul(a,pbar),w)),mul(v,Nd)),ND=add(Nd,mul(mul(a2,pbar),add(qy,A(rcmax,1e-13))));
 const errs=[G[1],G1[1],NF[1],ND[1]];
 return {fields,sn:sn[states.only],er,errs};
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
const state=start?JSON.parse(fs.readFileSync(stem+start+".json")):{e0:1e-10,e1:1e-10,dl:-1e-13,dh:1e-13,F:Infinity};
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
const chosen={only:(sg+1)/2},rows=[];
let left=get(start);
for(let i=start;i<end;i++){
 const right=get(i+1),l=left[0].w.y,h=right[0].w.y,dt=h-l,atlas=libs.map((L,j)=>L.metricLocal(tab[j],L.fi(l),L.fi(h)));
 const lo=Math.max(0,Math.floor(l*10000)-1),hi=Math.min(geo.errors.length-1,Math.ceil(h*10000)+1);
 const spatial=geo.errors.slice(lo,hi+1).reduce((s,v)=>v.map((z,j)=>Math.max(z,s[j])),[0,0,0]);
 const keys=["a","v","K"],raw=keys.map((k,idx)=>{
  const pol=atlas.map(node=>node[k]),coef=pol.map(p=>p.r.map(r=>Number(r[0])/2**82)),e=1.25*Math.max(...pol.map(p=>p.err))+spatial[idx]*.385*.03125**3+2e-13;
  if(coef.some(c=>c.reduce((s,v)=>s+Math.abs(v),0)>10))throw Error("coefficient range");return {coef,e};});
 const uMid=combined(left,lag(.25)),vMid=combined(right,lag(.25));
 const midMetric=Object.fromEntries(keys.map((k,j)=>[k,{co:raw[j].coef[1],e:raw[j].e}]));
 const refs=[-1,1].map(s=>scalarReference(uMid,vMid,midMetric,dt,s));
 const fb=empty(12),nb=empty(4),fe=Array(12).fill(0),ne=Array(4).fill(0);
 for(let k=0;k<=Q;k++){
  const b=lag(pt[k]),bt=lag((1+pt[k])/4),u=combined(left,bt),v=combined(right,bt);
  const mt=Object.fromEntries(keys.map((name,j)=>[name,{co:raw[j].coef[0].map((_,a)=>sum3(b,raw[j].coef.map(p=>p[a]))),e:raw[j].e}]));
  const res=sampled(u.w,v.w,mt,u.mean,v.mean,refs,W,R,384,chosen,eps,slope,{rad},parametricWave);
  gather(fb,res.fields);gather(nb,res.sn);
  res.er.forEach((v,j)=>fe[j]=Math.max(fe[j],v));res.errs.forEach((v,j)=>ne[j]=Math.max(ne[j],v));
 }
 const bnd=fb.map((v,j)=>shape(v,fe[j],j<10?384:0,j===9?6:3,j===9?4:2,[1,3,5,7].includes(j))),sup=bnd.map(maxBox);
 const val=nb.map((v,j)=>shape(v,ne[j],[3,4,2,2][j]*384,[17,20,17,15][j],[12,14,12,10][j],j===0));
 const aL=bnd[10][0],aH=bnd[10][1],dL=bnd[0][0]-eps,dH=bnd[0][1]+eps;
 if(!(aL>1&&dL>.1))throw Error("denominator");
 const r0=maxBox(val[0])/(aL*aL*dL*dL),r1=maxBox(val[1])/(aL*aL*dL**3);
 let E=state.e0+.04*(dt+1e-14),J=state.e1+.6*(dt+1e-14),fc,D0,D1;
 for(let m=0;m<5;m++){
  const t=sup[3]+E,fpp=2/(aL*aL*dL),gf=2*sup[1]**2/dL**3+sup[2]/dL**2;
  fc=t*fpp;const fd=fc*sup[1]/dL,l0=fd+fpp*sup[4],l1=2*fd+fpp*(2*sup[4]+J),l10=(2*t*gf+4*sup[1]*sup[4]/dL**2)/(aL*aL)+fpp*sup[5];
  D0=r0+l0*E+1e-12;D1=r1+l1*J+l10*E+1e-12;
  if(!(D0<.04&&D1<.6))throw Error(JSON.stringify({i,l,r0,r1,D0,D1}));
  E=state.e0+D0*(dt+1e-14)+1e-13;J=state.e1+D1*(dt+1e-14)+1e-13;
 }
 const F=val[2][0]/(aH**3*dH)-J/(aL*aL)-sup[11]*fc*E/aL-1e-12;
 if(!(F>0))throw Error(JSON.stringify({i,l,F,E,J}));
 const dist=n=>[n/(aL*aL*dL),n/(aH*aH*dH)];
 const low=Math.min(...dist(val[3][0]))-fc*E,high=Math.max(...dist(val[3][1]))+fc*E;
 const addMean=(refs[chosen.only][0]+refs[chosen.only][1])/2;
 // A scalar sub-/supersolution shifted by a function of y alone has exactly
 // the same angular derivative. The HJ comparison charges only its scalar residual.
 if(state.cl===undefined){state.cl=state.dl;state.ch=state.dh;}
 state.cl+=dt*(Math.min(...dist(val[3][0]))+addMean)-1e-13*(1+Math.abs(low)+Math.abs(addMean));
 state.ch+=dt*(Math.max(...dist(val[3][1]))+addMean)+1e-13*(1+Math.abs(high)+Math.abs(addMean));
 state.dl+=dt*(low+addMean)-1e-13*(1+Math.abs(low));state.dh+=dt*(high+addMean)+1e-13*(1+Math.abs(high));
 state.e0=E;state.e1=J;state.F=Math.min(state.F,F);
 if((i+1)%10===0||i===start||i+1===end||i+1===396){fs.writeFileSync(stem+(i+1)+".json",JSON.stringify(state));rows.push([i+1,h,{...state},r0,r1]);console.log("row",JSON.stringify(rows.at(-1)));}
 left=right;
}
fs.writeFileSync(path.join(dir,"parameter-root-"+sg+"-"+end+".json"),JSON.stringify(rows));

