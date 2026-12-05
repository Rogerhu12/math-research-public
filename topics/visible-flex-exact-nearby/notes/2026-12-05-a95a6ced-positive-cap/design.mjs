// Generate one finite trial for the independent exact interval inequalities.
// Every selected scalar in its JSON output is treated as an exact binary64 datum;
// no convergence or integration accuracy of this constructor is presumed.
import fs from "node:fs";
import crypto from "node:crypto";
function source(path,sha){const t=fs.readFileSync(new URL(path,import.meta.url),"utf8"),h=crypto.createHash("sha1").update("blob "+Buffer.byteLength(t)+"\0").update(t).digest("hex");if(h!==sha)throw Error("Pinned source differs: "+path);return t;}
const old=source("../2026-12-05-a95a6ced-physical-mixed-potential.mjs","2ce8999a5b7a13f7b01a513970482c558ccf55f5");
const preg=old.slice(old.indexOf("function smoothStep("),old.indexOf("// mixedSine[")).replace("export function sampleR395Metric","function sampleR395Metric");
const {sampleR395Metric,profileCurvature}=Function(preg+"return {sampleR395Metric,profileCurvature}")();
const exact=source("../../results/R399-physical-mixed-disk-check.mjs","95935cca7d4efc0bc2bb9e63795252d2693b2367");
const decimals=Function(exact.slice(exact.indexOf("const decimals="),exact.indexOf("function checkInput("))+";return decimals;")();
const frozenMixed=decimals.map(Number);
function solveGaussCap(data, spectral=64, cells=400, iterations=14, cutCells=1, xlen=5) {
const fine=sampleR395Metric(1.1498119348148144,.5670942281529675,cells*8,xlen);
const h=xlen/cells,root=fine.samples[0],N=cells-cutCells,sam=Array.from({length:N+1},(_,i)=>fine.samples[(cutCells+i)*8]);
const sq=Math.sqrt(3)/6,cstage=[.5-sq,.5+sq],bc=[[.25,.25-sq],[.25+sq,.25]],nm=spectral+1,angs=2*spectral+9;
function sample(t){let p=t*8,i=Math.floor(p),j=Math.min(i+1,fine.samples.length-1),r=p-i,z={};
const l=Math.max(0,Math.min(i-1,fine.samples.length-4));for(let key in fine.samples[i]){let q=0;for(let j=0;j<4;j++){let b=1;for(let k=0;k<4;k++)if(k!==j)b*=(p-l-k)/(j-k);q+=b*fine.samples[l+j][key];}z[key]=q;}return z}
const stages=Array.from({length:N},(_,i)=>cstage.map(c=>sample(cutCells+i+c)));
function solve4(matrix,rhs){const n=matrix.length, cols=rhs[0].length,m=matrix.map((row,i)=>[...row,...rhs[i]]);
for(let i=0;i<n;i++){let p=i;for(let j=i+1;j<n;j++)if(Math.abs(m[j][i])>Math.abs(m[p][i]))p=j;
[m[i],m[p]]=[m[p],m[i]];const div=m[i][i];for(let j=i;j<n+cols;j++)m[i][j]/=div;
for(let k=0;k<n;k++)if(k!==i){let f=m[k][i];for(let j=i;j<n+cols;j++)m[k][j]-=f*m[i][j];}}
return m.map(row=>row.slice(n));}
const H=Array.from({length:nm},()=>[]),U=Array.from({length:N+1},()=>new Float64Array(nm)),
 V=Array.from({length:N+1},()=>new Float64Array(nm)),ug=Array.from({length:2*N},()=>new Float64Array(nm)),
 vg=Array.from({length:2*N},()=>new Float64Array(nm)),rhs=Array.from({length:2*N},()=>new Float64Array(nm));
for(let j=0;j<nm;j++){let n=2*j,ratio=n;
for(let i=N-1;i>=0;i--){const a=stages[i].map(z=>[[-2*z.v,-z.d],[-n*n,-z.v*(z.d+1)]]),e=stages[i].map(z=>[1,z.v]);
const mat=[],b=[];for(let k=0;k<2;k++)for(let l=0;l<2;l++){const row=[],right=[Number(l===0),Number(l===1),0,0];
for(let m=0;m<2;m++){for(let r=0;r<2;r++)row.push(Number(k===m&&l===r)-h*bc[k][m]*a[m][l][r]);
right[m+2]=h*bc[k][m]*e[m][l];}mat.push(row);b.push(right);}
const g=solve4(mat,b),out=[[1,0,0,0],[0,1,0,0]];
for(let l=0;l<2;l++)for(let z=0;z<4;z++)for(let k=0;k<2;k++)out[l][z]+=h/2*(a[k][l][0]*g[2*k][z]+a[k][l][1]*g[2*k+1][z]+Number(z===2+k)*e[k][l]);
const [mu,mv]=out,den=mv[1]-ratio*mu[1],r0=(ratio*mu[0]-mv[0])/den;H[j][i]={g,mu,den,rnext:ratio,r0,k0:(ratio*mu[2]-mv[2])/den,k1:(ratio*mu[3]-mv[3])/den};ratio=r0;}}
const co=[],si=[];for(let p=0;p<angs;p++){let t=Math.PI*(p+.5)/angs;co.push(Array.from({length:nm},(_,j)=>Math.cos(2*j*t)));si.push(Array.from({length:nm},(_,j)=>Math.sin(2*j*t)));}
let polar=0;
for(let it=0;it<iterations;it++){for(let j=0;j<nm;j++){let shift=new Float64Array(N+1);shift[N]=j===0?polar/2:0;
for(let i=N-1;i>=0;i--){const z=H[j][i];shift[i]=shift[i+1]/z.den+z.k0*rhs[2*i][j]+z.k1*rhs[2*i+1][j];}
let u=j>0&&j<=data.length?data[j-1]/(2*j)*(root.a/sam[0].a)**2:0;
for(let i=0;i<=N;i++){const r=i===N?2*j:H[j][i].r0,v=r*u+shift[i];
U[i][j]=u;V[i][j]=v;if(i===N)break; const z=H[j][i], vec=[u,v,rhs[2*i][j],rhs[2*i+1][j]];
for(let k=0;k<2;k++){ug[2*i+k][j]=z.g[2*k].reduce((s,b,k)=>s+b*vec[k],0);
vg[2*i+k][j]=z.g[2*k+1].reduce((s,b,k)=>s+b*vec[k],0);}
u=z.mu.reduce((s,b,k)=>s+b*vec[k],0);}}
for(let i=0;i<2*N;i++){const z=stages[i>>1][i%2],r=new Float64Array(nm),u=ug[i],v=vg[i];
for(let p=0;p<angs;p++){let C=v[0]+z.d0,B=0;for(let j=1;j<nm;j++){C+=v[j]*co[p][j];B-=2*j*u[j]*si[p][j];}
let val=(z.d*(C-z.d0)**2+B*B)/C;for(let j=0;j<nm;j++)r[j]+=val*co[p][j];}
for(let j=0;j<nm;j++){const val=(j?2:1)*r[j]/angs;rhs[i][j]=.2*rhs[i][j]+.8*val;}if(i===2*N-1)polar=rhs[i][0];}}
return {U:U.map(v=>Array.from(v)),V:V.map(v=>Array.from(v)),sam,h,amplitude:fine.amplitude};
}function commonEndpointJets(o,validationAngles){
const {U,V,sam,h,amplitude}=o,N=sam.length,m=U[0].length-1, angles=2*m+11;
const stages=[], A0=[],D1=[],D2=[];
const trig=(count)=>({c:Array.from({length:count},(_,p)=>Array.from({length:m+1},(_,j)=>Math.cos(j*Math.PI*p/(count-1)))),s:Array.from({length:count},(_,p)=>Array.from({length:m+1},(_,j)=>Math.sin(j*Math.PI*p/(count-1))))});
const g=trig(angles),val=trig(validationAngles);
function ky(y){const w=.2225,p=.325,base=6.7*y+4*y*y+90*y**3,bp=6.7+8*y+270*y*y;const smooth=x=>x<=0?0:x>=1?1:x**3*(10+x*(-15+6*x)), ds=x=>x<=0||x>=1?0:30*x*x*(1-x)**2;
let k=(y-.015)/.16,l=(y-p-2.5*w)/(.8*w),G=amplitude*Math.exp(-(((y-p)/w)**2)),g=G*(1-smooth(l)),gp=G*(-2*(y-p)/w**2*(1-smooth(l))-ds(l)/(.8*w));return (1-smooth(k))*bp+smooth(k)*gp+ds(k)/.16*(.025+g-base)}
for(let i=0;i<N;i++){let s=sam[i],K=s.d*s.d0**2,ap=s.v, b=ap/s.a,Kp=ky(s.y),an=new Float64Array(m+1),ayn=new Float64Array(m+1),p1=[],p2=[];
for(let p=0;p<angles;p++){let C=V[i][0]+s.d0,Ct=0,B=0,Bt=0;
for(let j=1;j<=m;j++){let n=2*j,co=g.c[p][j],si=g.s[p][j];C+=V[i][j]*co;Ct-=n*V[i][j]*si;B-=n*U[i][j]*si;Bt-=n*n*U[i][j]*co;}
const A=(K+B*B)/C,At=(2*B*Bt-A*Ct)/C,Cy=Bt/s.a+b*(A-C),By=At/s.a-2*b*B,Ay=(Kp+2*B*By-A*Cy)/C;
for(let j=0;j<=m;j++){let w=(j?2:1)*(p===0||p===angles-1?.5:1)/(angles-1)*g.c[p][j];an[j]+=w*A;ayn[j]+=w*Ay;}}
A0.push([an[0],s.a*ayn[0]]);
for(let j=0;j<=m;j++){p1.push(an[j]-2*s.v*U[i][j]);p2.push(s.a*ayn[j]-2*s.v*p1[j]+2*s.a*s.a*K*U[i][j]);}
D1.push(p1);D2.push(p2);}

return {N,m,angles,g,val,A0,D1,D2,ky};
}
function hermiteRows(o,validationAngles=201,subdivisions=4) {
const {U,V,sam,h,amplitude}=o;const {N,m,val,A0,D1,D2,ky}=commonEndpointJets(o,validationAngles);
const layers=[],rmetric=[];
for(let i=0;i<N-1;i++)for(let level=0;level<(i===N-2?subdivisions+1:subdivisions);level++){
const t=level/subdivisions,i0=Math.max(0,Math.min(i-1,N-4)),lidx=i+t-i0,metric={};for(let key in sam[0]){let v=0;for(let j=0;j<4;j++){let b=1;for(let k=0;k<4;k++)if(j!==k)b*=(lidx-k)/(j-k);v+=b*sam[i0+j][key];}metric[key]=v;}
const {a,v,y}=metric,K=profileCurvature(y,amplitude),Kp=ky(y);let Am=A0[i][0],Am1=A0[i+1][0],Amx=A0[i][1],Anx=A0[i+1][1],ac2=3*(Am1-Am)-h*(2*Amx+Anx),ac3=2*(Am-Am1)+h*(Amx+Anx),av=Am+t*(h*Amx+t*(ac2+t*ac3)), ay0=(Amx+t*(2*ac2+t*3*ac3)/h)/a, Aco=[],Btco=[],Bsi=[],Bysi=[],Ayco=[];
for(let j=1;j<=m;j++){let u=U[i][j],p=h*D1[i][j],s=h*h*D2[i][j]/2,d=U[i+1][j]-u-p-s,d1=h*D1[i+1][j]-p-2*s,d2=h*h*D2[i+1][j]-2*s;
let c3=10*d-4*d1+.5*d2,c4=-15*d+7*d1-d2,c5=6*d-3*d1+.5*d2, y0=u+t*(p+t*(s+t*(c3+t*(c4+t*c5)))),
ux=(p+t*(2*s+t*(3*c3+t*(4*c4+5*c5*t))))/h,uxx=(2*s+t*(6*c3+t*(12*c4+20*c5*t)))/h**2,n=2*j;
Aco.push(ux+2*v*y0);Ayco.push((uxx+2*v*ux-2*a*a*K*y0)/a);Bsi.push(-n*y0);Bysi.push(-n*ux/a);Btco.push(-n*n*y0);}
const l=[],ly=[],res=[];
for(let p=0;p<validationAngles;p++){let A=av,Ay=ay0,B=0,By=0,Bt=0;for(let j=1;j<=m;j++){let co=val.c[p][j],si=val.s[p][j];A+=Aco[j-1]*co;Ay+=Ayco[j-1]*co;B+=Bsi[j-1]*si;By+=Bysi[j-1]*si;Bt+=Btco[j-1]*co;}
const kb=K+B*B;l.push(kb/A**2);ly.push((Kp+2*B*By)/A**2-2*kb*Ay/A**3);res.push((v*A*kb+a*A*(Kp+2*B*By)-a*kb*Ay-A*A*(Bt+v*A))/(A*A));
}
layers.push({l,ly,r:res});rmetric.push({...metric,K,Kp});}
return {layers,rmetric};
}function physicalNodes(o){const sam=o.sam,U=o.U;const {A0,D1,D2}=commonEndpointJets(o,3);
return sam.map((s,i)=>({y:s.y,u:U[i].slice(1),uy:D1[i].slice(1).map(x=>x/s.a),uyy:D2[i].slice(1).map((v,j)=>(v-s.v*D1[i][j+1])/(s.a*s.a)),mean:A0[i][0],mean_y:A0[i][1]/s.a}));}
function measure(data,angles,subdivisions){const {layers,rmetric:sam}=hermiteRows(data,angles,subdivisions);const N=sam.length,Z=new Array(N).fill(0);Z[N-1]=sam[N-1].a*.00085;for(let i=N-2;i>=0;i--){const s=sam[i],dt=sam[i+1].y-s.y,mid=(s.v/s.a+sam[i+1].v/sam[i+1].a)/2;
let lo=-Infinity;
for(let k=0;k<angles;k++){let l=(layers[i].l[k]+layers[i+1].l[k])/2,d=(layers[i].ly[k]+layers[i+1].ly[k])/2+mid;let den=l-d*dt/2;if(den>0)lo=Math.max(lo,((l+d*dt/2)*Z[i+1]+dt*(5*Math.max(Math.abs(layers[i].r[k]),Math.abs(layers[i+1].r[k]))+.0008))/den);}
Z[i]=lo;}
return Z.map((z,i)=>[sam[i].y,z/sam[i].a]);}
const trial=solveGaussCap(frozenMixed,96,700,17,2);
const nodes=physicalNodes(trial),weights=measure(trial,221,3);
const data={nodes,weights,amplitude:trial.amplitude,k:.8807720247,mixed:frozenMixed,exactMixed:decimals};
fs.writeFileSync(process.argv[2],JSON.stringify(data));
