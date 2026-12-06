import {readFile} from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
import {readScalarNodes} from './2026-12-06-e68bc6c3-R487-46-scalar-nodes.mjs';
import {orderedRayComponents} from './2026-12-06-e68bc6c3-R487-46-scalar-ordered-ray-certificate.mjs';
/** An analytic continuation enclosure for the R487 fixed scalar's material single foot. */
// The input arrays are the supplied IEEE values themselves. Outward pad at every endpoint.
const err=x=>(Math.abs(x)+1e-290)*2**-47,lo=x=>x-err(x),hi=x=>x+err(x);
const pair=x=>[x,x],add=(a,b)=>[lo(a[0]+b[0]),hi(a[1]+b[1])],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b)),mag=a=>hi(Math.max(-a[0],a[1])),mul=(a,b)=>{const x=a[0]*b[0],y=a[0]*b[1],z=a[1]*b[0],t=a[1]*b[1];return [lo(Math.min(x,y,z,t)),hi(Math.max(x,y,z,t))];},scale=(a,k)=>k<0?neg(scale(a,-k)):[lo(k*a[0]),hi(k*a[1])],div=(a,b)=>{if(b[0]*b[1]<=0)throw Error('zero divisor');return mul(a,[lo(1/b[1]),hi(1/b[0])]);},sq=x=>[Math.max(0,lo(Math.max(0,x[0],-x[1])**2)),hi(Math.max(x[0]*x[0],x[1]*x[1]))],root=x=>{if(x[0]<0)throw Error('negative radicand');const a=Math.max(0,lo(Math.sqrt(x[0]))),b=hi(Math.sqrt(x[1]));if((a&&hi(a*a)>x[0])||lo(b*b)<x[1])throw Error('sqrt verification failed');return [a,b];},hull=(...v)=>[Math.min(...v.map(x=>x[0])),Math.max(...v.map(x=>x[1]))];
const Z=pair(0),O=pair(1);
function enExp(x){if(x<0||x>16)throw Error('exp range');const z=[0,hi(x/32)],a=pair(z[1]);let v=O;for(let j=23;j>0;j--)v=add(O,div(mul(a,v),pair(j)));v[1]=hi(v[1]+2e-28);for(let k=0;k<5;k++)v=mul(v,v);return v;}
function trigCenter(n,N,F){const m=((n+N)%(2*N)+2*N)%(2*N)-N,a=mul(pair(m/N),[3.141592653589792,3.141592653589795]),u=scale(a,1/8),q=neg(sq(u));let s=u,c=O,st=u,ct=O;for(let j=1;j<=10;j++){ct=div(mul(ct,q),pair(2*j*(2*j-1)));st=div(mul(st,q),pair(2*j*(2*j+1)));c=add(c,ct);s=add(s,st);}c=add(c,[-1e-27,1e-27]);s=add(s,[-1e-27,1e-27]);for(let j=0;j<3;j++){const n=scale(mul(s,c),2);c=sub(sq(c),sq(s));s=n;}const widen=x=>[Math.max(-1,lo(x[0]-F)),Math.min(1,hi(x[1]+F))];return [widen(c),widen(s)];}
const midpointRadius=x=>{const c=(x[1]+x[0])/2;return [c,hi(Math.max(c-x[0],x[1]-c))];};
function baseCoeffs(nodes,i,dt){
 return nodes[i].map((a,j)=>{const b=nodes[i+1][j],en=x=>[lo(x-2**-49),hi(x+2**-49)],v=en(a[0]),w=en(b[0]),p=en(a[1]),q=en(b[1]),s=en(a[2]),t=en(b[2]),h=div(dt,pair(5)),hh=div(sq(dt),pair(20));
 const vs=hull(v,add(v,mul(h,p)),add(v,add(scale(mul(h,p),2),mul(hh,s))),add(w,sub(mul(hh,t),scale(mul(h,q),2))),sub(w,mul(h,q)),w),ps=hull(p,add(p,div(mul(dt,s),pair(4))),add(sub(div(scale(sub(w,v),5),dt),scale(add(p,q),2)),div(mul(dt,sub(t,s)),pair(4))),sub(q,div(mul(dt,t),pair(4))),q);
 const m=3*j;return [vs,ps,scale(vs,-m),scale(vs,-m*m),scale(vs,m**3),scale(ps,-m),scale(ps,-m*m)].map(midpointRadius);});
}

function upPow(x,n){let p=1;for(let j=0;j<n;j++)p=hi(p*x);return p;}
export function growingTube(nodes,t,model,N,input,degree=7){
 const orders=degree+4;let current=hi(input); const metrics=Array.from({length:N},(_,s)=>Array.from({length:129},(_,j)=>{const x=trigCenter(j*(2*s+1),N,0);const cs=x.map(midpointRadius);if(cs.some(p=>p[1]>2e-10))throw Error("Fourier basis roundoff");return cs;}));
  const report={N,input,degree,cells:0,clock:0,exp:0,peak:0,C:100,D:100,speed:0},trace=[];
 for(let i=0;i<t.length-1;i++){if(t[i+1]<.0395512||t[i]>1.599262)continue;const R=hi(current*(1+(t[i+1]-t[i])*14)+2e-10); const eps=1e-10, lens=N/2,dr=hi(3.141592653589795/(3*N)),rad=root(add(sq(pair(dr)),sq(pair(R))))[1],Z2=[0,hi(R*R)],Ds=[O,[-dr,dr],[lo(-R*R/2),hi(dr*dr/2)]],facs=[1];for(let n=1;n<orders+4;n++)facs.push(facs[n-1]*n);for(let n=3;n<=degree;n++){const x=hi(upPow(rad,n)/facs[n]*(1+1e-12));Ds[n]=[-x,x];}
 const e=Array.from({length:129},(_,j)=>enExp(hi(3*j*R))[1]),Wts=Float64Array.from({length:129},(_,j)=>{let x=3*j*rad;return e[j]*hi(upPow(x,degree+1)/facs[degree+1]*(1+1e-12));});

const dt=add(sub(pair(t[i+1]),pair(t[i])),[-1.1e-12,1.1e-12]),cf=baseCoeffs(nodes,i,dt),{w,k,u}=model(t[i],t[i+1]),W=sq(w),G=root([Math.max(0,-k[1]),Math.max(0,-k[0])]),tail=new Float64Array(8),dc=Array.from({length:129},()=>new Float64Array(2*orders)),unc=new Float64Array(2*orders);
 for(let j=0;j<129;j++){const m=3*j,xy=cf[j].slice(0,2);for(let h=0;h<2;h++){const [val,er]=xy[h];let pow=1;for(let l=0;l<orders;l++){const ix=2*l+h,sign=(l%4===1||l%4===2)?-1:1;dc[j][ix]=sign*val*pow;unc[ix]+=pow*(er+1e-9*(Math.abs(val)+er)+1e-290);if(l<4)tail[ix]+=Wts[j]*pow*(Math.abs(val)+er);pow*=m;}}}
 let cost=0;
 for(const table of metrics){const centers=new Float64Array(2*orders);for(let j=0;j<129;j++){const co=table[j][0][0],si=table[j][1][0],arr=dc[j];for(let l=0;l<orders;l++){const mulj=(l&1)?si:co;centers[2*l]+=mulj*arr[2*l];centers[2*l+1]+=mulj*arr[2*l+1];}}
 const re=(f,l)=>{let s=Z;for(let j=0;j<=degree;j++){const ix=2*(j+l)+f,m=centers[ix],d=hi(2e-280+unc[ix]*(1+1e-10));s=add(s,mul([lo(m-d),hi(m+d)],Ds[j]));}const e=hi(tail[2*l+f]*(1+1e-10)+1e-280);return add(s,[-e,e]);};
 const V=re(0,0),Vd=re(0,1),Va=Vd,Vad=re(0,2),Vaa=Vad,Vaad=re(0,3),P=re(1,0),Pd=re(1,1),Pa=Pd,Pad=re(1,2);
 // Imaginary part divided by y equals the mean real angular derivative on the vertical segment.
 const C0=sub(add(Vaa,mul(u,P)),W),Ci=add(Vaad,mul(u,Pd)),M0=sub(Pa,mul(u,Va)),Mi=sub(Pad,mul(u,Vad)),D0=add(sub(sub(scale(mul(V,W),2),sq(P)),sq(Va)),mul(Z2,add(sq(Pd),sq(Vad)))),Di=scale(sub(sub(mul(W,Vd),mul(P,Pd)),mul(Va,Vad)),2);
 if(C0[1]>=0||D0[0]<=0)throw Error(JSON.stringify({i,N,R,C0,D0}));const ad=root(add(sq(D0),mul(Z2,sq(Di)))),r0=root(scale(add(ad,D0),.5)),ri=div(Di,scale(r0,2)),X0=sub(mul(G,r0),M0),Xi=sub(mul(G,ri),Mi),ratio=div(Ci,C0),den=mul(C0,add(O,mul(Z2,sq(ratio)))),e=div(sub(Xi,mul(X0,ratio)),den);
 cost=Math.max(cost,e[1]);report.C=Math.min(report.C,-C0[1]);report.D=Math.min(report.D,D0[0]);report.speed=Math.max(report.speed,div(add([0,mag(X0)],mul(pair(R),[0,mag(Xi)])),neg(C0))[1]);}
 const nx=hi(current*enExp(hi(cost*dt[1]))[1]);if(nx>R)throw Error(JSON.stringify({i,current,nx,R,cost}));current=nx;report.output=current;trace.push([i,cost,current,R]);report.peak=Math.max(cost,report.peak);report.exp=hi(report.exp+hi(cost*dt[1]));report.clock=hi(report.clock+dt[1]);report.cells++;}
 return {report,trace};}

export function complexTubeModel(data,t){const {radialField,I,hex,floatHex,min,f128,sqrt}=orderedRayComponents(),fr=radialField(data,8192),lam=[I('-.000103')[0],I('.000103')[1]],m=new Map();for(let j=0;j<t.length-1;j++){const l=t[j],h=t[j+1];if(h<.0395512||l>1.599262)continue;const a=min(hex(floatHex(l-6e-13))[0],fr.cut),b=min(hex(floatHex(h+6e-13))[1],fr.cut),v=fr.query(a,b,lam);m.set(l,{w:f128(sqrt(v.w2)),u:f128(v.u),k:f128(v.k)});}return l=>m.get(l);}
export function labelPrices(co,r,maxSpeed,span){let s=O,lip=Z;for(let j=0;j<co.length;j++){const m=3*(j+1),a=hi(Math.abs(co[j])+2e-17);s=add(s,mul(pair(a),enExp(hi(m*r))));lip=add(lip,pair(hi(m*a)));}const B=hi(mag(s)-1+maxSpeed*span+.687);let e; // Use a verified lower Taylor polynomial before reciprocation.
 const pow=lo(.00096*65536/32);let lower=1,term=1;for(let i=1;i<=31;i++){term=lo(term*pow/i);lower=lo(lower+term);}e=div(O,pair(lower));for(let j=0;j<5;j++)e=mul(e,e);
 const den=x=>lo(x-x*x/2-1e-16),tail0=hi(2*B*e[1]/den(.00096)),tailHalf=hi(2*B*e[1]/den(.00048));return {labelNorm:hi(mag(s)-1),derivativeDeparture:lip[1],defectSup:B,realTailAfter65536:tail0,halfStripTailAfter131072:tailHalf};}
export async function verifyRayTube(){const nm='2026-12-06-e68bc6c3-',json=async path=>JSON.parse(await readFile(new URL('./'+nm+path,import.meta.url),'utf8')), [n,t,d,label]=await Promise.all([readScalarNodes(),json('amplitude-scalar-witness-R487-848-clock.json'),json('amplitude-frozen-conformal-metric-data.json'),json('R487-46-scalar-one-odd-label.json')]);const buf=new DataView(new ArrayBuffer(8));const times=t.nodes.map(h=>{buf.setBigUint64(0,BigInt('0x'+h));return buf.getFloat64(0);});if(times.length!==848||n.length!==848)throw Error('scalar archive identity');const out=growingTube(n,times,complexTubeModel(d,times),512,.00032,7).report,lp=labelPrices(label.base.phase.coefficients,out.output,out.speed,out.clock);if(!(out.output<.01093&&out.exp<3.531&&out.C>.5179&&out.D>.6357&&out.speed<1.789&&lp.defectSup<3.53&&lp.realTailAfter65536<5e-24&&lp.halfStripTailAfter131072<1e-23))throw Error(JSON.stringify([out,lp]));return {opticalTube:out,oddLabel:lp};}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href)console.log(JSON.stringify(await verifyRayTube(),null,2));
