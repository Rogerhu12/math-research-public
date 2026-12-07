'use strict';
const {ringRows}=require('./c3_gauss_rows');
const F=require('./quadfast'),G=require('./quadcheck'),{FFT}=require('./r389_receiver_core');
const sum=(a,b,t=1)=>a.map((v,i)=>v+t*b[i]),dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],mul=(a,k)=>a.map(x=>x*k),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
function solve(H,b,n,lambda){let d=Array.from({length:n},(_,i)=>1/Math.sqrt(Math.max(H[n*i+i],1e-12)));const L=new Float64Array(n*n),x=new Float64Array(n);
 for(let i=0;i<n;i++)for(let j=0;j<=i;j++){let z=H[i*n+j]*d[i]*d[j]+(i===j?lambda:0);for(let k=0;k<j;k++)z-=L[i*n+k]*L[j*n+k];if(i===j){if(z<=0)throw Error('nonpositive normal matrix');L[i*n+j]=Math.sqrt(z);}else L[i*n+j]=z/L[j*n+j];}
 for(let i=0;i<n;i++){let s=-b[i]*d[i];for(let k=0;k<i;k++)s-=L[n*i+k]*x[k];x[i]=s/L[n*i+i];}
 for(let i=n-1;i>=0;i--){let s=x[i];for(let k=i+1;k<n;k++)s-=L[k*n+i]*x[k];x[i]=s/L[n*i+i];}return Array.from(x,(v,i)=>v*d[i]);}
function b3(x,d){if(Math.abs(x)>=2)return 0;let s=0;for(let k=0;k<5;k++)if(x+2>k)s+=[1,-4,6,-4,1][k]*(x+2-k)**(3-d);return s/[6,2,1][d];}
const ij=[[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]];
function kernel(o={}){
 const w=F.assemble(o),N=w.N,Q=o.Q||32,ft=new FFT(Q),M=o.modes||3,nRad=o.rad||12,e=o.e??.15,rays=[];
 const profile=ps=>{let a=[0];for(let i=1;i<ps.length;i++){const t=Math.acos(ps[i].p),u=Math.acos(ps[i-1].p),h=t-u;
 const c=ps===w.ps[0]?(o.nC??-.55):w.C;
 const f=t=>(1+c*Math.sin(t)**2)**(-1.5);a.push(a[i-1]+h*(f(t)+4*f((t+u)/2)+f(u))/6*(ps===w.ps[0]?1:w.lambda));}return a;};
 const sn=profile(w.ps[0]),ss=profile(w.ps[2]),Nend=sn.at(-1),L=w.shape[1]+w.shape[2],total=Nend+L+ss.at(-1),left=o.supportStart??.30,right=total-(o.pad??.15),dr=(right-left)/(nRad+3),modes=[];
 for(let j=-M;j<=M;j++)modes.push(['xy',1+3*j]);for(let j=0;j<=M;j++)modes.push(['z',3*j]);const n=nRad*modes.length+1;
 const qgrid=Array.from({length:Q},(_,j)=>j*2*Math.PI/(3*Q));
 function row(z,seg,s){
 const active=[],vi=[];for(let k=0;k<nRad;k++){const u=(s-left)/dr-(k+2);if(Math.abs(u)>=2)continue;for(let j=0;j<modes.length;j++){active.push(k*modes.length+j);vi.push([modes[j],[b3(u,0),b3(u,1)/dr,b3(u,2)/dr**2]]);}}
 const t=s/total;active.push(n-1);vi.push([['z',0],[t**3*(10-15*t+6*t*t),30*t*t*(1-t)**2/total,60*t*(1-t)*(1-2*t)/total**2]]);
 const make=q=>{const Y=G.jets(z,q,e,seg===0?1:-1);if(seg!==0){Y[0][2]+=w.H;Y[1]=mul(Y[1],-1);Y[4]=mul(Y[4],-1);}
 const basis=vi.map(([[type,k],r])=>ij.map(([i,j])=>{const f=r[i]*k**j;if(type==='z')return [0,0,f*Math.cos(k*q+j*Math.PI/2)];const ang=(k-1)*q+j*Math.PI/2;return [f*Math.cos(ang),f*Math.sin(ang),0];}));
 if(o.word){for(let j=0;j<active.length;j++){const v=o.word[active[j]];for(let h=0;h<6;h++)for(let d=0;d<3;d++)Y[h][d]+=v*basis[j][h][d];}return {Y};}return {Y,basis};};return {s,seg,active,ring:qgrid.map(make)};}
 let stride=o.stride||Math.max(1,Math.round(N/15));const pick=[];for(let j=0;j<3;j++){const ssj=w.ps[j].map((_,i)=>j===0?sn[i]:j===2?total-ss[i]:Nend+L-(i<=N?w.shape[1]*i/N:w.shape[1]+w.shape[2]*(i-N)/N));let p=new Set();if(o.knots)for(let k=-2;k<nRad+3;k++){const sk=left+(k+2)*dr;let i=0;for(let b=1;b<ssj.length;b++)if(Math.abs(ssj[b]-sk)<Math.abs(ssj[i]-sk))i=b;for(let b=Math.max(0,i-1);b<=Math.min(ssj.length-1,i+1);b++)p.add(b);}pick.push(p);}
 for(let j=0;j<3;j++){let R=w.ps[j];for(let i=0;i<R.length;i++){if((i%stride)&&i!==R.length-1&&!pick[j].has(i))continue;if(R[i].r<1e-10)continue;let s=j===0?sn[i]:j===2?total-ss[i]:Nend+L-(i<=N?w.shape[1]*i/N:w.shape[1]+w.shape[2]*(i-N)/N);rays.push(row(R[i],j,s));}}
 if(Q<4||(Q&(Q-1)))throw Error("angular grid must be a power of two");const markrow=rays.find(x=>x.seg===0&&Math.abs(x.s-Nend)<1e-6);return {w,ft,Q,n,rays,markrow,total,e};}
function evaluate(model,x,opt={},build=false){
 const {w,n,rays,markrow,Q,ft}=model,H=build?new Float64Array(n*n):null,rhs=build?new Float64Array(n):null,E0=opt.Cmax??2.72,R0=opt.Rmax??1.88,center=opt.center??1.73,M0=opt.label??.78,cr=opt.cw??.4,rw=opt.rw??2.4,support=opt.support??.37,sw=opt.sw??.3;
 let points=[];let atArc=[],perSeg=[0,0,0];let atC=[],amin=1e9;let cost=0,maxC=0,raw=0,arc=0,rmax=0,hmin=Infinity,mark=0,norm=rays.length*Q,stats=[];
 let gauss=0,whereGauss=[],areaRmsGauss=0;const gtops=[null,null,null],tops=[null,null,null],dirs=[],diffs=[];for(let beta of [0,.2,.40,.6,.85,1.2,Math.PI/2])for(let az of beta?[0,Math.PI/10,Math.PI/6]:[0]){dirs.push([Math.sin(beta)*Math.cos(az),Math.sin(beta)*Math.sin(az),Math.cos(beta)]);diffs.push([null,null]);}
 const addrow=(r,D,ind,wt)=>{const R=wt*r;cost+=R*R;if(!build||!R&&!D)return;for(let j=0;j<ind.length;j++){let v=D[j]*wt,i=ind[j];rhs[i]+=R*v;for(let l=0;l<=j;l++)H[n*i+ind[l]]+=v*(D[l]*wt);}};
 for(let rr of rays){
 const I=[],A=rr.active,m=A.length,meanE=new Float64Array(m),meanG=new Float64Array(m);
 let Em=0,Gm=0,avg=0,speed=0,vs=0;
 for(let k=0;k<Q;k++){const {Y,basis}=rr.ring[k],P=Y.map(a=>a.slice());for(let j=0;j<m;j++){const v=x[A[j]];if(!v)continue;for(let h=0;h<6;h++){const a=basis[j][h];for(let d=0;d<3;d++)P[h][d]+=v*a[d];}}
 const [F,S,T,ss,st,tt]=P,E=dot(S,S),B=dot(S,T),g=dot(T,T),det=E*g-B*B,jac=Math.sqrt(det);if(!(jac>1e-9))return {cost:1e20};
 const no=mul(cross(S,T),-1/jac),l=dot(no,ss),m12=dot(no,st),n22=dot(no,tt),hh=(g*l-2*B*m12+E*n22)/(2*det),delta=Math.sqrt(Math.max(0,hh*hh-(l*n22-m12*m12)/det)),kap=hh+(hh>=0?delta:-delta);
 if(opt.cloud)for(let rot=0;rot<3;rot++){const b=2*Math.PI*(rot+k/Q)/3;points.push([Math.cos(b)*F[0]-Math.sin(b)*F[1],Math.sin(b)*F[0]+Math.cos(b)*F[1],F[2]]);}
 const off=[F[0],F[1],F[2]-center],r=Math.hypot(...off),bweight=opt.qz??1,tau=opt.tau??0,ax=[off[0]-tau*no[0],off[1]-tau*no[1],bweight*(F[2]-(opt.qcenter??center)-tau*no[2])],h=dot(ax,no),a=det/g,v=Math.sqrt(g),dv=dot(T,st)/v;
 if(Math.abs(kap)>maxC){maxC=Math.abs(kap);atC=[rr.seg,rr.s,k];}amin=Math.min(amin,Math.sqrt(det/g));rmax=Math.max(rmax,r);hmin=Math.min(hmin,h);Em+=E/Q;Gm+=g/Q;speed+=v/Q;vs+=dv/Q;avg+=a*v/Q;
 let dE=[],dF=[],dG=[],dC=[],dR=[],dH=[];
 if(build){let vi=[m12-kap*B,kap*E-l];if(Math.hypot(...vi)<1e-9)vi=[kap*g-n22,m12-kap*B];const s=Math.sqrt(Math.max(1e-24,E*vi[0]**2+2*B*vi[0]*vi[1]+g*vi[1]**2));vi=mul(vi,1/s);
 const v1=vi[0]**2,v2=2*vi[0]*vi[1],v3=vi[1]**2,II=sum(sum(mul(ss,v1),st,v2),tt,v3);
 for(let j=0;j<m;j++){const [X,U,V,L,K,Z]=basis[j],a=2*dot(U,S),b=dot(U,T)+dot(V,S),c=2*dot(V,T);dE.push(a);dF.push(b);dG.push(c);meanE[j]+=a/Q;meanG[j]+=c/Q;
 const nc=mul(sum(cross(U,T),cross(S,V)),-1/jac),dn=sum(nc,no,-dot(no,nc));
 dC.push(Math.sign(kap)*(dot(dn,II)+v1*dot(no,L)+v2*dot(no,K)+v3*dot(no,Z)-kap*(v1*a+v2*b+v3*c)));
 dR.push(dot(off,X)/r);dH.push(opt.originalSupport ? -dot(off,dn)-dot(no,X) : -dot(ax,dn)-(X[0]-tau*dn[0])*no[0]-(X[1]-tau*dn[1])*no[1]-bweight*(X[2]-tau*dn[2])*no[2]);
 }}
 const speedFloor=opt.speedFloor??.62,speedCeil=opt.speedCeil??1.5,speedCost=opt.speedCost??.75;
 if(a<speedFloor**2||a>speedCeil**2){const sign=a<speedFloor**2?-1:1,da=dE.map((v,j)=>sign*(v-2*B*dF[j]/g+B*B*dG[j]/(g*g)));addrow(sign*(a-(sign<0?speedFloor**2:speedCeil**2)),da,A,speedCost);}
 if(!tops[rr.seg]||tops[rr.seg].v<Math.abs(kap))tops[rr.seg]={v:Math.abs(kap),d:dC,ind:A};
 if(opt.Dtarget)for(let rot=0;rot<3;rot++){const t=2*Math.PI*(rot+k/Q)/3,c=Math.cos(t),s=Math.sin(t);
 for(let i=0;i<dirs.length;i++){const [x,y,z]=dirs[i],ux=x*c+y*s,uy=-x*s+y*c,v=F[0]*ux+F[1]*uy+F[2]*z;for(let j=0;j<2;j++){const prev=diffs[i][j];if(!prev||(j===0?v<prev.v:v>prev.v))diffs[i][j]={v,ind:A,d:build?basis.map(B=>B[0][0]*ux+B[0][1]*uy+B[0][2]*z):[]};}}}
 if(Math.abs(kap)>E0)addrow(Math.abs(kap)-E0,dC,A,cr);if(r>R0)addrow(r-R0,dR,A,rw);if(h<support)addrow(support-h,dH,A,sw);
 const dvt=build?basis.map((z,j)=>(dot(z[2],st)+dot(T,z[4]))/v-dv*dG[j]/(2*g)):[];I.push({P,E,B,g,det,v,dv,a,dE,dF,dG,dvt,F,basis});}
 if(opt.gaussWeight||opt.diagGauss){const block=ringRows(I,build);
 for(let k=0;k<Q;k++){const z=block.rows[k];if(Math.abs(z.err)>gauss){gauss=Math.abs(z.err);whereGauss=[rr.s,k,block.k0,z.physical];}areaRmsGauss+=z.err*z.err;
 if(opt.gaussWeight)addrow(z.err,z.d,A,opt.gaussWeight);}}
 const qt=ft.op(I.map(v=>(v.dv/speed-v.v*vs/speed**2)/3),-1);avg/=speed;
 const aj=[];if(opt.arc&&build){for(let j=0;j<m;j++){let dR=0,dRs=0,dA=0,dv=[],da=[];for(let z of I){
 const v=z.dG[j]/(2*z.v),a=z.dE[j]-2*z.B*z.dF[j]/z.g+z.B*z.B*z.dG[j]/(z.g*z.g);dv.push(v);da.push(a);dR+=v/Q;dRs+=z.dvt[j]/Q;dA+=(a*z.v+z.a*v)/Q;}
 dA=(dA-avg*dR)/speed;
 const qtj=ft.op(I.map((z,i)=>(z.dvt[j]/speed-z.dv*dR/speed**2-dv[i]*vs/speed**2-z.v*dRs/speed**2+2*z.v*vs*dR/speed**3)/3),-1);
 aj.push({dR,dA,dv,da,qtj});}}
 for(let k=0;k<Q;k++){const z=I[k],ee=z.E/Em-1,gg=z.g/Gm-1,ff=z.B/Math.sqrt(Em*Gm),mix=(z.B/(speed*z.v)-qt[k]+qt[0])*speed/Math.sqrt(avg),ar=z.a/avg-1+mix**2;
 const ah=Math.abs(ar/2)+Math.hypot(ar/2,mix);if(ah>arc){arc=ah;atArc=[rr.seg,rr.s,k,ar,mix];}perSeg[rr.seg]=Math.max(perSeg[rr.seg],ah);raw=Math.max(raw,Math.abs((ee+gg)/2)+Math.hypot((ee-gg)/2,ff));
 if(opt.arc){const dm=aj.map(({dA,dR,dv,qtj},j)=>(z.dF[j]/z.v-z.B*dv[k]/z.g-dR*(qt[k]-qt[0])-speed*(qtj[k]-qtj[0]))/Math.sqrt(avg)-mix*dA/(2*avg));
 const de=aj.map(({da,dA},j)=>(da[k]-z.a*dA/avg)/avg+2*mix*dm[j]);if(opt.gpeak&&(!gtops[rr.seg]||ah>gtops[rr.seg].v)){const u=Math.max(1e-14,Math.hypot(ar/2,mix)),d=de.map((v,j)=>(Math.sign(ar)/2+ar/(4*u))*v+mix/u*dm[j]);gtops[rr.seg]={v:ah,d,ind:A};}
 const pp=opt.peak??0;mixedrow(ar,de,1);mixedrow(mix,dm,Math.SQRT2);function mixedrow(v,d,wt){addrow(v*(1+pp*Math.abs(v)),d.map(y=>y*(1+2*pp*Math.abs(v))),A,wt);}continue;}
 addrow(ee,z.dE.map((v,j)=>(v-(ee+1)*meanE[j])/Em),A,1);addrow(gg,z.dG.map((v,j)=>(v-(gg+1)*meanG[j])/Gm),A,1);
 addrow(ff,z.dF.map((v,j)=>v/Math.sqrt(Em*Gm)-ff*.5*(meanE[j]/Em+meanG[j]/Gm)),A,Math.SQRT2);}
 if(rr===markrow){const a=I[0],b=I[Q/2],diff=[a.F[0]-b.F[0],a.F[2]-b.F[2]],d=Math.hypot(...diff);
 mark=(a.F[0]*b.F[0]>=diff[1]**2/2&&Math.SQRT2*Math.abs((a.F[2]+b.F[2])/2)>2*d)?d:Math.abs(diff[0]);if(mark<M0){const der=A.map((_,j)=>mark===d?-((a.basis[j][0][0]-b.basis[j][0][0])*diff[0]+(a.basis[j][0][2]-b.basis[j][0][2])*diff[1])/d:-Math.sign(diff[0])*(a.basis[j][0][0]-b.basis[j][0][0]));addrow(M0-mark,der,A,Math.sqrt(norm)*4);}}
 }
 if(opt.gpeak)for(let t of gtops)if(t&&t.v>(opt.gcap??0))addrow(t.v-(opt.gcap??0),t.d,t.ind,opt.gpeak*Math.sqrt(norm/3));
 if(opt.cpeak)for(let t of tops)if(t.v>E0)addrow(t.v-E0,t.d,t.ind,opt.cpeak*Math.sqrt(norm/3));
 if(opt.Dtarget)for(let i=0;i<dirs.length;i++){const pair=diffs[i],z=dirs[i][2];for(let a of [{v:0,ind:[],d:[]},{v:z*(w.H+x.at(-1)),ind:[n-1],d:[z]}]){if(a.v<pair[0].v)pair[0]=a;if(a.v>pair[1].v)pair[1]=a;}
 const d=pair[1].v-pair[0].v;if(d<opt.Dtarget)continue;const idx=[...new Set([...pair[0].ind,...pair[1].ind])].sort((a,b)=>a-b),dd=build?idx.map(j=>{let u=pair[1].ind.indexOf(j),v=pair[0].ind.indexOf(j);return (u>=0?pair[1].d[u]:0)-(v>=0?pair[0].d[v]:0);}):[];addrow(d-opt.Dtarget,dd,idx,(opt.dweight??1)*Math.sqrt(norm/dirs.length));}
 rmax=Math.max(rmax,Math.abs(center),Math.abs(w.H+x.at(-1)-center));const pole=w.H+x.at(-1)-center;if(pole>R0)addrow(pole-R0,[1],[n-1],Math.sqrt(norm)*.6);
 if(opt.cloud)points.push([0,0,0],[0,0,w.H+x.at(-1)]);return {...(opt.cloud?{points}:{}),cost:cost/norm,gauss,whereGauss,gridRmsGauss:Math.sqrt(areaRmsGauss/norm),arc,atArc,perSeg,raw,maxC,atC,amin,diameterProxy:2*rmax,hmin,mark,...(build?{H,rhs}:{})};}
function optimize(o={}){const K=kernel(o);let x=o.start||Array(K.n).fill(0),lambda=o.lambda||.01,steps=o.steps??20,stats=[];for(let t=0;t<steps;t++){const a=evaluate(K,x,o,true),{H,rhs,...s}=a;if(!H)throw Error("initial map lost immersion");let yes=false;for(let r=0;r<7;r++){const d=solve(H,rhs,K.n,lambda);for(let j=0;j<6;j++){let z=sum(x,d,2**(-j)),v=evaluate(K,z,o);if(v.cost<a.cost*(1-1e-9)){x=z;yes=true;stats.push(v);lambda=Math.max(.00005,lambda*.7);break;}}if(yes)break;lambda*=4;}if(!yes)break;}
 return {x,stats,final:evaluate(K,x,o)};}
module.exports={kernel,evaluate,optimize};
