import path from "node:path";
import fs from "node:fs";
import {readTrial,makeLibrary,input,mixed,width,slope,crossings} from "./common.mjs";
const [dir,signArg] = process.argv.slice(2);
const sign=Number(signArg);
if(![-1,1].includes(sign)||!dir)throw Error("root-check.mjs DIR -1|1");
const raw=readTrial(path.join(dir,"root.json.gz"));
const {root,means,signed}=raw;
if(root.length<437||means.length!==root.length||signed[sign].length!==root.length)throw Error("root shape");
const lib=makeLibrary(1700),tab=lib.buildTable(),W=8192,R=128;
const trig=lib.buildTrig(W/2),row={rad:lib.buildTrig(R).co};
const a=lib.rootMetric(lib.sub(lib.rational(2,3),lib.rational('993993685275221','10000000000000000000')))[0];
const mid=Number(a[0]+a[1])/2e30;
const q0=Array.from({length:385},(_,j)=>j&&j<=input.length?mid*mid*input[j-1]/(2*j):0);
const errors=[0,0,0];
for(let j=1;j<q0.length;j++){
 if(j>mixed.length)continue;
 const exact=lib.div(lib.mul(lib.square(a),lib.rational(BigInt(mixed[j-1]),2n**52n)),2*j);
 const e=Number(lib.absMax(lib.sub(exact,lib.fi(q0[j]))))/1e30;
 for(let n=0;n<3;n++)errors[n]+=e*(2*j)**n;
}
if(!(errors[0]<1e-13&&errors[1]<1e-10&&errors[2]<1e-10))throw Error("initial jets "+errors);
const at=i=>({r:{...root[i],q:signed[sign][i].q,qy:signed[sign][i].qy},
 m:{m0:means[i].mean,d0:means[i].mean_y}});
function bounded(v){for(const z of Object.values(v))if(!Number.isFinite(z))throw Error("nonfinite error");}
function fields(r, left, W, trig, qtrue){
 
 function transform(x,y){for(let i=1,t=0;i<W;i++){let d=W>>1;while(t&d){t^=d;d>>=1;}t^=d;if(i<t){[x[i],x[t]]=[x[t],x[i]];[y[i],y[t]]=[y[t],y[i]];}}
 for(let l=2;l<=W;l*=2){const h=l/2,step=W/l;for(let i=0;i<W;i+=l)for(let j=0;j<h;j++){const k=j*step,u=i+j,v=u+h,co=trig.co[k],si=trig.si[k],a=co*x[v]-si*y[v],b=co*y[v]+si*x[v];x[v]=x[u]-a;y[v]=y[u]-b;x[u]+=a;y[u]+=b;}}}
 function wave(v,n){const freq=v.length-1;const x=new Float64Array(W),y=new Float64Array(W);let norm=0,ed=0;for(let j=n?1:0;j<=freq;j++){const f=(2*j)**n,b=v[j]*f;norm+=Math.abs(b);if(j===0){x[0]=b;continue;}const s=n%4<2?.5:-.5;if(n%2){y[j]=s*b;y[W-j]=-s*b;}else{x[j]=x[W-j]=s*b;}}
 transform(x,y);return {vals:x.slice(0,W/2+1),norm,err:5e-13*(1+norm)};}
 const zeroMean=r.q.map((x,j)=>j?x:0),dyQ=r.qy.map((x,j)=>j?x:0);
 const obj={y:r.s.y,am:r.qy[0]/r.s.a};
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
function meshCell(ar,br,mt,mean0,mean1,late,W,R,spec,states,eps,slope,tables,cubic){
 const nw=W/2+1,hy=br.y-ar.y,polys={};for(const [base,max] of [['p',3],['q',4]])for(let j=0;j<max;j++)polys[base+j]=cubic(ar[base+j],br[base+j],ar['d'+base+j],br['d'+base+j],hy);
 const ap=Object.entries(mt).filter(([k])=>['a','v','K'].includes(k)).map(([k,v])=>[k,{co:v.r.map(z=>Number(z[0])/2**82),e:v.err+1e-13}]);
 if(ap.some(([,v])=>v.co.reduce((n,c)=>n+Math.abs(c),0)>10))throw Error("metric conversion range");
 const coeff=Object.fromEntries(ap),geom=(poly,x)=>poly.co.reduceRight((a,b)=>a*x+b,0);
 const meanVec=(m0,m1,d0,d1,u)=>{const diff=m1-m0,s=hy*d0,e=hy*d1;return m0+u*(s+u*(3*diff-2*s-e+u*(s+e-2*diff)));};
 const poly=Object.values(polys).map(o=>o.lev),merr=1e-12*(1+Math.abs(mean0.m0)+Math.abs(mean1.m0)+Math.abs(mean0.d0)+Math.abs(mean1.d0));
 const centers=late ? [-1,1].map(sg=>[0,1].map(u=>{const x=2*u-1,a=geom(coeff.a,x),K=geom(coeff.K,x),am=meanVec(mean0.m0,mean1.m0,mean0.d0,mean1.d0,u),pc=polys.p0.lev,qc=polys.q0.lev,P=pc[0][0]+u*(pc[1][0]+u*(pc[2][0]+u*pc[3][0])),qy=(qc[1][0]+u*(2*qc[2][0]+3*u*qc[3][0]))/hy+a*am;return a*a*K/(P+sg*(eps-slope*(ar.y+u*hy)))-qy;})) : [[0,0],[0,0]];
 const rcmax=Math.max(...centers.flat().map(Math.abs));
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
 function bern(v,err,ang,rad,odd=false){const q=(2.719**2/16)*((2*Math.PI*ang/W)**2+(Math.PI*rad/R)**2);if(q>=.94)throw Error('mesh insufficient');const mid=odd?0:(v[1]+v[0])/2,delta=((odd?max(v):(v[1]-v[0])/2)+err+1e-12)/(1-q);return [mid-delta,mid+delta];}
 const bnd=fields.map((v,i)=>bern(v,er[i],i<10?spec:0,i===9?6:3,[1,3,5,7].includes(i))),sup=bnd.map(max);
 const [P,pt,ptt,p,w,wt,py,pdy,wdy,qy,a,v]=fields.map((z,j)=>A(max(z),er[j]));const kp=A(coeff.K.co.reduce((s,x)=>s+Math.abs(x),0),coeff.K.e),a2=mul(a,a),a3=mul(a2,a),a4=mul(a2,a2);
 const Nd=add(mul(a4,kp),mul(p,p)),pbar=add(P,A(eps+slope*Math.max(ar.y,br.y),1e-13)),pp2=mul(pbar,pbar),G=add(add(mul(mul(a2,pp2),pdy),mul(Nd,pt)),times(2,mul(mul(p,w),pbar)));
 const Gt=add(add(mul(a2,add(times(2,mul(mul(pbar,pt),pdy)),mul(pp2,wdy))),mul(Nd,ptt)),times(2,mul(add(mul(w,w),mul(p,wt)),pbar)));
 const G1=add(mul(Gt,pbar),times(2,mul(G,pt))),NF=add(add(mul(mul(a3,pbar),add(py,A(slope))),mul(mul(a,pbar),w)),mul(v,Nd)),ND=add(Nd,mul(mul(a2,pbar),add(qy,A(rcmax,1e-13))));
 const errs=[G[1],G1[1],NF[1],ND[1]];
 const aL=bnd[10][0],aH=bnd[10][1],dL=bnd[0][0]-eps,dH=bnd[0][1]+eps;
 if(aL<1||dL<.1)throw Error('denominator');const dt=hy+1e-14,hj=[];
 for(let g=0;g<2;g++){if(states.only!==undefined&&states.only!==g)continue;const val=sn[g].map((x,j)=>bern(x,errs[j],[3,4,2,2][j]*spec,[17,20,17,15][j],j===0));
 const r0=max(val[0])/(aL**2*dL**2),r1=max(val[1])/(aL**2*dL**3),st=states[g];
 let e0=st.e0+.04*dt,e1=st.e1+.6*dt,fc,D0,D1,L0,L1,L10,tight0,tight1;
 for(let it=0;it<(late?5:1);it++){const t=sup[3]+e0;fc=2*t/(aL*aL*dL);const fd=fc*sup[1]/dL,fpp=2/(aL*aL*dL),gf=2*sup[1]**2/dL**3+sup[2]/dL**2;
 L0=fd+fpp*sup[4];L1=2*fd+fpp*(2*sup[4]+e1);L10=(2*t*gf+4*sup[1]*sup[4]/dL**2)/(aL*aL)+fpp*sup[5];
 D0=r0+L0*e0;D1=r1+L1*e1+L10*e0;tight0=st.e0+D0*dt+1e-13;tight1=st.e1+D1*dt+1e-13;
 if(it===0&&(D0>=.04||D1>=.6))throw Error('jet supersolution');e0=tight0;e1=tight1;}
 const minF=val[2][0]/(aH**3*dH)-tight1/aL**2-sup[11]/aL*fc*tight0;
 const scalar=(centers[g][0]+centers[g][1])/2,dmin=scalar+Math.min(val[3][0]/(aL*aL*dL),val[3][0]/(aH*aH*dH))-fc*tight0,dmax=scalar+Math.max(val[3][1]/(aL*aL*dL),val[3][1]/(aH*aH*dH))+fc*tight0;
 hj.push({D0,D1,minF,dmin,dmax,r0,r1,L0,L1,L10,e0:tight0,e1:tight1,physical:sn[g],errs});
 if(![D0,D1,minF,dmin,dmax,r0,r1].every(Number.isFinite)||Math.max(Math.abs(dmin),Math.abs(dmax))>=1||D0>=.04-1e-12||D1>=.6-1e-12||minF<=1e-12)throw Error(JSON.stringify({y:ar.y,g,D0,D1,minF,r0,r1,tight0,tight1,vals:sn[g],errs}));
 Object.assign(st,{e0:tight0,e1:tight1,dl:st.dl+dt*dmin-1e-13,dh:st.dh+dt*dmax+1e-13,F:Math.min(st.F,minF)});
 }return hj;}
const states=[-1,1].map(()=>({e0:1e-10,e1:1e-10,dl:-1e-13,dh:1e-13,F:Infinity}));
states.only=(sign+1)/2;
const report={initial:errors,pressMoment:root[0].P[2]/(2*mid)};
let prev=at(0),left=fields(prev.r,true,W,trig,q0);
for(let k=0;k<crossings[1];k++){
 const next=at(k+1),right=fields(next.r,false,W,trig,q0),mt=lib.metricLocal(tab,lib.fi(left.y),lib.fi(right.y));
 meshCell(left,right,mt,prev.m,next.m,k>=crossings[0],W,R,384,states,width,slope,row,parametricWave);
 const actual=states[states.only];
 bounded(actual);
 if(crossings.includes(k+1)){
   report[k+1]={...actual};console.log(k+1,right.y,actual);
 }
 prev=next;left=right;
}
fs.writeFileSync(path.join(dir,"hj-"+sign+".json"),JSON.stringify(report));
console.log("root sign",sign,report);

