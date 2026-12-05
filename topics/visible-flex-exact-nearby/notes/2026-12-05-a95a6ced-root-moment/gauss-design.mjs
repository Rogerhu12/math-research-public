import fs from "node:fs";
import {sampleR395Metric} from "../2026-12-05-a95a6ced-physical-mixed-potential.mjs";
function highCap(data, spectral=256, cells=900, iterations=24, cutCells=0, xlen=5, relaxation=.65, stretch=.055, maxSaved=0) {
const fine=sampleR395Metric(1.1498119348148144,.5670942281529675,cells*8,xlen);
const root=fine.samples[0],N=cells-cutCells;const xs=Array.from({length:cells+1},(_,i)=>{const f=i/cells;return cells*(stretch*f+(1-stretch)*f*f);});
const sq=Math.sqrt(3)/6,cstage=[.5-sq,.5+sq],bc=[[.25,.25-sq],[.25+sq,.25]],nm=spectral+1,angs=2*spectral+9;
function sample(t){let p=t*8,i=Math.floor(p),j=Math.min(i+1,fine.samples.length-1),r=p-i,z={};
const l=Math.max(0,Math.min(i-1,fine.samples.length-4));for(let key in fine.samples[i]){let q=0;for(let j=0;j<4;j++){let b=1;for(let k=0;k<4;k++)if(k!==j)b*=(p-l-k)/(j-k);q+=b*fine.samples[l+j][key];}z[key]=q;}return z}
const sam=Array.from({length:N+1},(_,i)=>sample(xs[cutCells+i]));const hs=Array.from({length:N},(_,i)=>xlen/cells*(xs[cutCells+i+1]-xs[cutCells+i]));
const stages=Array.from({length:N},(_,i)=>cstage.map(c=>sample(xs[cutCells+i]*(1-c)+xs[cutCells+i+1]*c)));
function solve4(matrix,rhs){const n=matrix.length, cols=rhs[0].length,m=matrix.map((row,i)=>[...row,...rhs[i]]);
for(let i=0;i<n;i++){let p=i;for(let j=i+1;j<n;j++)if(Math.abs(m[j][i])>Math.abs(m[p][i]))p=j;
[m[i],m[p]]=[m[p],m[i]];const div=m[i][i];for(let j=i;j<n+cols;j++)m[i][j]/=div;
for(let k=0;k<n;k++)if(k!==i){let f=m[k][i];for(let j=i;j<n+cols;j++)m[k][j]-=f*m[i][j];}}
return m.map(row=>row.slice(n));}
const factors=new Float64Array(24*nm*N),rhs=new Float64Array(2*N*nm),ug=new Float64Array(2*N*nm),vg=new Float64Array(2*N*nm);
for(let j=0;j<nm;j++){let n=2*j,ratio=n;
for(let i=N-1;i>=0;i--){const h=hs[i],a=stages[i].map(z=>[[-2*z.v,-z.d],[-n*n,-z.v*(z.d+1)]]),e=stages[i].map(z=>[1,z.v]);
const mat=[],b=[];for(let k=0;k<2;k++)for(let l=0;l<2;l++){const row=[],right=[Number(l===0),Number(l===1),0,0];
for(let m=0;m<2;m++){for(let r=0;r<2;r++)row.push(Number(k===m&&l===r)-h*bc[k][m]*a[m][l][r]);
right[m+2]=h*bc[k][m]*e[m][l];}mat.push(row);b.push(right);}
const g=solve4(mat,b),out=[[1,0,0,0],[0,1,0,0]];
for(let l=0;l<2;l++)for(let z=0;z<4;z++)for(let k=0;k<2;k++)out[l][z]+=h/2*(a[k][l][0]*g[2*k][z]+a[k][l][1]*g[2*k+1][z]+Number(z===2+k)*e[k][l]);
const [mu,mv]=out,den=mv[1]-ratio*mu[1],r0=(ratio*mu[0]-mv[0])/den;const o=24*(j*N+i);for(let row=0;row<4;row++)for(let col=0;col<4;col++)factors[o+4*row+col]=g[row][col];for(let col=0;col<4;col++)factors[o+16+col]=mu[col];factors[o+20]=den;factors[o+21]=r0;factors[o+22]=(ratio*mu[2]-mv[2])/den;factors[o+23]=(ratio*mu[3]-mv[3])/den;ratio=r0;}}

let width=1;while(width<4*spectral+1)width*=2;
const rev=new Int32Array(width);for(let i=1,t=0;i<width;i++){let bit=width>>1;while(bit&&(t&bit)){t^=bit;bit>>=1;}t^=bit;rev[i]=t;}
const cos=Float64Array.from({length:width/2},(_,i)=>Math.cos(2*Math.PI*i/width)),sin=Float64Array.from({length:width/2},(_,i)=>Math.sin(2*Math.PI*i/width));
function transform(x,y,s){for(let i=1;i<width;i++){const j=rev[i];if(j>i){let z=x[i];x[i]=x[j];x[j]=z;z=y[i];y[i]=y[j];y[j]=z;}}
 for(let len=2;len<=width;len*=2){const half=len>>1,step=width/len;for(let i=0;i<width;i+=len)for(let j=0;j<half;j++){
 const a=i+j,b=a+half,k=j*step,c=cos[k],d=s*sin[k],u=c*x[b]-d*y[b],v=d*x[b]+c*y[b];x[b]=x[a]-u;y[b]=y[a]-v;x[a]+=u;y[a]+=v;}}}
const re=new Float64Array(width),im=new Float64Array(width),shift=new Float64Array(N+1),err=[];
const Urows=Array.from({length:maxSaved?N+1:0},()=>new Float64Array(maxSaved)),Vrows=Array.from({length:maxSaved?N+1:0},()=>new Float64Array(maxSaved));let polar=0;const uv0=Array.from({length:2},()=>new Float64Array(nm)),out=Array.from({length:2},()=>new Float64Array(nm));
for(let it=0;it<iterations;it++){for(let j=0;j<nm;j++){shift[N]=j===0?polar/2:0;
for(let i=N-1;i>=0;i--){const o=24*(j*N+i),p=nm*2*i+j;
 shift[i]=shift[i+1]/factors[o+20]+factors[o+22]*rhs[p]+factors[o+23]*rhs[p+nm];}
let u=j>0&&j<=data.length?data[j-1]/(2*j)*(root.a/sam[0].a)**2:0;
for(let i=0;i<=N;i++){const o=24*(j*N+i),v=(i===N?2*j:factors[o+21])*u+shift[i];
if(j<maxSaved&&it===iterations-1){Urows[i][j]=u;Vrows[i][j]=v;}if(i===0){uv0[0][j]=u;uv0[1][j]=v;}if(i===N){out[0][j]=u;out[1][j]=v;break;}
const p=nm*2*i+j,f0=rhs[p],f1=rhs[p+nm];
for(let k=0;k<2;k++){const l=o+k*8;
 ug[p+k*nm]=factors[l]*u+factors[l+1]*v+factors[l+2]*f0+factors[l+3]*f1;
 vg[p+k*nm]=factors[l+4]*u+factors[l+5]*v+factors[l+6]*f0+factors[l+7]*f1;}
u=factors[o+16]*u+factors[o+17]*v+factors[o+18]*f0+factors[o+19]*f1;}}
let change=0,maxC=0,minC=1e99,high=0;
for(let i=0;i<2*N;i++){const z=stages[i>>1][i%2],p=i*nm;
 re.fill(0);im.fill(0);re[0]=vg[p]+z.d0;
 for(let j=1;j<nm;j++){const n=2*j,v=vg[p+j],b=-n*ug[p+j];re[j]=(v+b)/2;re[width-j]=(v-b)/2;}
 transform(re,im,1);
 for(let j=0;j<width;j++){const C=re[j],B=im[j];minC=Math.min(minC,C);maxC=Math.max(maxC,C);re[j]=(z.d*(C-z.d0)**2+B*B)/C;im[j]=0;}
 transform(re,im,-1);
 for(let j=0;j<nm;j++){const v=re[j]*(j===0?1:2)/width;const df=v-rhs[p+j];change=Math.max(change,Math.abs(df));if(j>spectral*.85)high=Math.max(high,Math.abs(df));rhs[p+j]+=relaxation*df;}
 if(i===2*N-1)polar=rhs[p];}
err.push([change,minC,maxC,high]);if(!(minC>0)||!Number.isFinite(change))break;
if(process.env.CAP_VERBOSE)console.log("iteration",it+1,change,high,minC);
}
const bulk=[];for(let j=0;j<Math.min(26,nm);j++){let v=0;for(let i=0;i<N;i++)for(let k=0;k<2;k++){const o=(2*i+k)*nm+j,s=stages[i][k],W=s.v*s.v+s.a*s.a*s.d*s.d0*s.d0;if(j)v+=hs[i]*.5*s.a*(4*j*j-W)*ug[o];else v-=hs[i]*.5*s.a*s.v*(rhs[o]-s.d*vg[o]);}const final=j?sam[N].a*(out[1][j]-sam[N].v*out[0][j]):sam[N].a*out[1][0];const start=j?sam[0].v*sam[0].a*uv0[0][j]:0;bulk.push((v+start+final)/sam[0].a);}
return {bulk,sim:maxSaved?{U:Urows.map(x=>Array.from(x)),V:Vrows.map(x=>Array.from(x)),sam,hs,amplitude:fine.amplitude}:null,U:Array.from(uv0[0]),V:Array.from(uv0[1]),eU:Array.from(out[0]),eV:Array.from(out[1]),sam0:sam[0],samEnd:sam[N],amp:fine.amplitude,err};
}
const o=JSON.parse(fs.readFileSync(process.argv[2]));
const b=o.b||o.mixedNumerators.map(x=>Number(x)*2**-52);
const res=highCap(b,o.m??b.length,o.N??1000,o.iter??26,o.cut??0,o.xlen??5,o.omega??.65,o.stretch??.055,o.maxSaved??0);
fs.writeFileSync(process.argv[3],JSON.stringify(res));
