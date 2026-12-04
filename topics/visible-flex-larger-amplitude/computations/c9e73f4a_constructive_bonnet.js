'use strict';
// Exploratory polar Bonnet cap and complete reflected-shoulder solver.
// All diagnostic geometry comes from independent three-dimensional frame integration.
// Run with Node 18+ and no third-party modules.
function odeRK(f,t,z,h){let a=f(t,z),b=f(t+h/2,z.map((x,i)=>x+h*a[i]/2)),c=f(t+h/2,z.map((x,i)=>x+h*b[i]/2)),d=f(t+h,z.map((x,i)=>x+h*c[i]));return z.map((x,i)=>x+h*(a[i]+2*b[i]+2*c[i]+d[i])/6)}
function cap(C,H0,e,n=120){let v=[0,0,H0,0,0,0,0,0,0],m=0;const F=(R,V)=>{let [h,p,H,ax,ay]=V,r=Math.exp(h),q=1-e**2*R**4,A=C/(r*r*q),D=(A*A-H*H)*r*r;return [p,R?D-p/R:D/2,-4*e*C*R/(r*r*q*q),r*(H+A),r*(H-A),r*Math.cos(ax),r*Math.cos(ay),r*Math.sin(ax),r*Math.sin(ay)]};for(let i=0;i<n;i++){m=Math.max(m,Math.abs(v[2])+C*Math.exp(-2*v[0])/(1-e**2*(i/n)**4));v=odeRK(F,i/n,v,1/n)}const [h,p,H,tx,ty,X,Y,Z,W]=v,r=Math.exp(h),A=C/(r*r*(1-e*e));m=Math.max(m,Math.abs(H)+A);return {C,H0,e,H,A,r,k:1+p,X,Y,Z,W,K:H*H-A*A,c:H-A,turn:[tx,ty],gap:Math.abs(Math.abs(X)-Math.abs(Y)),curv:m}}

function dmatrix(M){let N=M+1,A=Array.from({length:N},()=>Array(N).fill(0)),B=structuredMatrix(N);for(let i=0;i<=M;i++)for(let j=0;j<=M;j++){for(let l=1;l<M;l++){A[i][j]+=-4*l/M*(j===0||j===M?.5:1)*Math.sin(Math.PI*l*i/M)*Math.cos(Math.PI*l*j/M);B[i][j]+=4*l/M*Math.cos(Math.PI*l*i/M)*Math.sin(Math.PI*l*j/M)}}
return [A,B]}
function structuredMatrix(N){return Array.from({length:N},()=>Array(N).fill(0))}
function dot(a,b){let s=0;for(let i=0;i<a.length;i++)s+=a[i]*b[i];return s}
function solveMat(A,b){A=A.map((v,i)=>[...v,b[i]]);let n=A.length;for(let i=0;i<n;i++){let best=i;for(let j=i+1;j<n;j++)if(Math.abs(A[j][i])>Math.abs(A[best][i]))best=j;[A[best],A[i]]=[A[i],A[best]];let d=A[i][i];if(Math.abs(d)<1e-14)throw Error('singular');for(let j=i;j<=n;j++)A[i][j]/=d;for(let j=0;j<n;j++)if(i!==j){let e=A[j][i];for(let s=i;s<=n;s++)A[j][s]-=e*A[i][s]}}return A.map(v=>v[n])}


function model(cfg){
 const {M,J,L,C,H,e}=cfg,cap0=cap(C,H,e),N=M+1,sz=3*M+4,dy=L/J,[Da,Db]=dmatrix(M),casi=Math.PI*0.5;
 function read(v){let a=v.slice(0,N),c=v.slice(N,2*N),b=[0,...v.slice(2*N,2*N+M-1),0],r=v[3*M+1],k=v[3*M+2],K=v[3*M+3];return {a,b,c,r,k,K}}
 function pack(z){return [...z.a,...z.c,...z.b.slice(1,-1),z.r,z.k,z.K]}
 function initial(){let a=[],b=[],c=[];for(let j=0;j<=M;j++){let x=Math.cos(Math.PI*j/M),si=-Math.sin(Math.PI*j/M),den=1+e*e-2*e*x,co=((1+e*e)*x-2*e)/den;b.push(cap0.A*(1-e*e)*si/den);a.push(cap0.H+cap0.A*co);c.push(cap0.H-cap0.A*co)}
 return {a,b,c,r:cap0.r,k:cap0.k,K:cap0.K}}
 const start=initial();
 function seed(){let v=[],r=start.r,k=start.k,an=cfg.wig||.4;let phi0=Math.acos(Math.max(-1,Math.min(1,k)));for(let j=1;j<=J;j++){let t=j/J,dt=1/J,phi=phi0+(casi-phi0)*t + an*Math.sin(t*2*Math.PI),dphi=(casi-phi0)+2*Math.PI*an*Math.cos(t*2*Math.PI),phim=phi0+(casi-phi0)*(t-.5*dt)+an*Math.sin((t-.5*dt)*2*Math.PI);r*=Math.exp(dy*Math.cos(phim));k=Math.cos(phi);let c=Math.sin(phi)/r,a=dphi/(r*L),amp=(1-t)*cap0.A;
 let z={a:Array.from({length:N},(_,i)=>a+amp*Math.cos(Math.PI*i/M)),b:Array.from({length:N},(_,i)=>-amp*Math.sin(Math.PI*i/M)),c:Array.from({length:N},(_,i)=>c-amp*Math.cos(Math.PI*i/M)),r,k,K:c*a};v.push(...pack(z))}return v}
 function residual(v,report=false){let E=[],prev=start,kmax=0,rmax=0,minc=100,Ks=[],term;for(let j=0;j<J;j++){let next=read(v.slice(j*sz,(j+1)*sz));let mid=(p,q)=>p.map((z,i)=>(z+q[i])/2),a=mid(prev.a,next.a),b=mid(prev.b,next.b),c=mid(prev.c,next.c),k=(prev.k+next.k)/2,r=(prev.r+next.r)/2,K=(prev.K+next.K)/2;
 for(let i=0;i<N;i++){let h=(next.a[i]+next.c[i])/2,sp=Math.hypot((next.a[i]-next.c[i])/2,next.b[i]);kmax=Math.max(kmax,Math.abs(h)+sp);minc=Math.min(minc,next.c[i]);E.push((next.a[i]*next.c[i]-next.b[i]**2-next.K)*.5)}
 for(let i=1;i<M;i++)E.push(next.b[i]-prev.b[i]-dy*(dot(Da[i],a)-2*k*b[i]));
 for(let i=0;i<N;i++)E.push(next.c[i]-prev.c[i]-dy*(dot(Db[i],b)+k*(a[i]-c[i])));E.push(next.r-prev.r-dy*k*r,next.k-prev.k+dy*r*r*K);rmax=Math.max(rmax,next.r);Ks.push(next.K);prev=next}
 term=[...prev.b.slice(1,-1),prev.k];E.push(...term);
 if(report)return {max:Math.max(...E.map(Math.abs)),l2:Math.sqrt(dot(E,E)),term,minc,kmax,rmax,Ks};
 return E}
 return {seed,residual,sz,start,cap0,read,pack}}
function sparseLM(fun,v,steps,lam0=.001,dbg=false){let r=fun(v),n=v.length,f=dot(r,r),lambda=lam0,best=f;
 for(let st=0;st<steps;st++){let columns=Array.from({length:n},(_,j)=>{let x=v.slice(),h=1e-6*(1+Math.abs(x[j]));x[j]+=h;let y=fun(x),s=[];for(let i=0;i<y.length;i++){let d=(y[i]-r[i])/h;if(Math.abs(d)>1e-13)s.push([i,d])}return s}),rows=Array.from({length:r.length},()=>[]);for(let j=0;j<n;j++)for(let [i,z] of columns[j])rows[i].push([j,z]);let A=structuredMatrix(n),g=Array(n).fill(0);for(let i=0;i<rows.length;i++){for(let [j,z] of rows[i]){g[j]-=z*r[i];for(let [k,y] of rows[i])A[j][k]+=z*y}}for(let j=0;j<n;j++)A[j][j]+=lambda*(.05+A[j][j]);let d=solveMat(A,g),xx=v.map((z,j)=>z+d[j]),rr=fun(xx),ff=dot(rr,rr);if(ff<f){v=xx;r=rr;f=ff;lambda=Math.max(1e-12,lambda*.4)}else lambda*=4;if(f<1e-18)break}
return {v,f,lam:lambda}}

function bnd(model,params){const {M,J,bound,weight,reg}=params,N=M+1;return v=>{let res=model.residual(v),prev=model.start;for(let j=0;j<J;j++){let x=model.read(v.slice(j*model.sz,(j+1)*model.sz));for(let i=0;i<N;i++){let hh=(x.a[i]+x.c[i])/2,ss=Math.hypot((x.a[i]-x.c[i])/2,x.b[i]);res.push(weight*Math.max(0,Math.abs(hh)+ss-bound)); if(reg)res.push(reg*(x.a[i]-prev.a[i]),reg*(x.c[i]-prev.c[i]),reg*(x.b[i]-prev.b[i]))}prev=x}return res}}
function resample(om,oc,v,nm,nc){let stages=[om.start];for(let j=0;j<oc.J;j++)stages.push(om.read(v.slice(j*om.sz,(j+1)*om.sz)));let out=[];for(let j=1;j<=nc.J;j++){let p=j*oc.J/nc.J,i=Math.min(oc.J-1,Math.floor(p)),f=p-i,v0=stages[i],v1=stages[i+1],z={};for(let key of ['r','k','K'])z[key]=v0[key]*(1-f)+v1[key]*f;for(let key of ['a','b','c']){let val=v0[key].map((t,h)=>t*(1-f)+f*v1[key][h]);z[key]=Array.from({length:nc.M+1},(_,h)=>{let u=Math.PI*h/nc.M,sum=0;for(let n=0;n<=oc.M;n++){let s=0;for(let l=0;l<=oc.M;l++){let w=l===0||l===oc.M?.5:1,ang=Math.PI*l*n/oc.M;s+=w*val[l]*(key==='b'?Math.sin(ang):Math.cos(ang))} s*=2/oc.M*(n===0||n===oc.M?.5:1);sum+=s*(key==='b'?Math.sin(u*n):Math.cos(u*n))}return sum})}out.push(...nm.pack(z))}return out}

function angular(v,kind,u){let M=v.length-1,s=0;for(let n=0;n<=M;n++){let a=0;for(let j=0;j<=M;j++){let t=n*Math.PI*j/M;a+=(j===0||j===M?.5:1)*v[j]*(kind==='b'?Math.sin(t):Math.cos(t))}s+=(n===0||n===M?.5:1)*2*a/M*(kind==='b'?Math.sin(2*n*u):Math.cos(2*n*u))}return s}
function world(w,nq=48,nc=60,sub=8){let cfg=w.p,m=model(cfg),grid=[m.start],{J,L,M,C,H:H0,e}=cfg;for(let j=0;j<J;j++)grid.push(m.read(w.v.slice(j*m.sz,(j+1)*m.sz)));
 const v3=a=>Math.hypot(...a),sub3=(a,b)=>a.map((z,i)=>z-b[i]);
 const derFrame=(v,l,a,b)=>[...v.slice(3,6).map(z=>l*z),...v.slice(9,12).map(z=>l*a*z),...v.slice(9,12).map(z=>l*b*z),...v.slice(3,6).map((z,i)=>-l*(a*z+b*v[i+6]))];
 let world=[],errDiag=0,errMix=0,kapDesign=0,errMer=0,kmax=0,halfspace=[],angles=Array.from({length:nq},(_,j)=>2*Math.PI*j/nq);
 for(let u of angles){let s=[0,0,H0,0,0,0,Math.cos(u),Math.sin(u),0,-Math.sin(u),Math.cos(u),0,0,0,1],capRow=[];function capAt(R,v){let [h,p,H]=v,l=Math.exp(h),t=e*R**2,den=1+t*t-2*t*Math.cos(2*u),A=C/((1-t*t)*l*l),x=((1+t*t)*Math.cos(2*u)-2*t)/den,si=-(1-t*t)*Math.sin(2*u)/den;return [l,A,H+A*x,A*si,H-A*x]}
 function capEq(R,v){let [h,p,H]=v,[l,A,a,b]=capAt(R,v),D=l*l*(A*A-H*H);return [p,R?D-p/R:D/2,-4*e*C*R/(l*l*(1-e*e*R**4)**2),...derFrame(v.slice(3),l,a,b)]}
 for(let j=0;j<=nc;j++){let R=j/nc,[l,A,a,b,c]=capAt(R,s);if(j%Math.max(1,Math.floor(nc/12))===0||j===nc)capRow.push({v:s.slice(3),r:R*l,a,b,c,cap:true});if(j<nc)s=odeRK(capEq,R,s,1/nc)}
 let z=s.slice(3);const zgrid=grid.map(x=>({...x,a:angular(x.a,'a',u),b:angular(x.b,'b',u),c:angular(x.c,'c',u)}));
 let all=capRow;for(let j=0;j<J;j++){let left=zgrid[j],right=zgrid[j+1],dt=L/J/sub;const at=t=>['r','a','b','c','k','K'].map(s=>left[s]*(1-t)+right[s]*t);
 for(let h=0;h<sub;h++){let func=(t,v)=>{let [r,a,b]=at(t);return derFrame(v,r*L/J,a,b*1)};z=odeRK(func,h/sub,z,1/sub);if((h+1)%Math.max(1,Math.floor(sub/3))===0||h+1===sub){let [r,a,b,c,k,K]=at((h+1)/sub);all.push({v:z.slice(),r,a,b,c,k,K})}}}world.push(all)}
 const length=world[0].length;let pts=[],normals=[],end=world.map(col=>col[length-1].v);const mean=arr=>arr[0].map((_,i)=>arr.reduce((s,v)=>s+v[i],0)/arr.length),cn=mean(end.map(v=>v.slice(0,3))),n0=mean(end.map(v=>v.slice(3,6))),nn=n0.map(z=>z/v3(n0));let rimPlane=0,rimFrame=0,minHalf=Infinity,maxHalf=-Infinity,gaussDesign=0;
 function dphi(vals,i){let result=vals[0].map(()=>0);for(let j=0;j<nq;j++)if(i!==j){let w=.5*(Math.abs(i-j)%2?-1:1)/Math.tan((i-j)*Math.PI/nq);for(let k=0;k<result.length;k++)result[k]+=w*vals[j][k]}return result}
 for(let j=0;j<length;j++){let row=world.map(col=>col[j]),X=row.map(v=>v.v.slice(0,3)),E=row.map(v=>v.v.slice(3,6)),Xu=X.map((_,i)=>dphi(X,i)),Xuu=Xu.map((_,i)=>dphi(Xu,i)),Eu=E.map((_,i)=>dphi(E,i));for(let i=0;i<nq;i++){let {v,r,a,b,c,K,cap}=row[i],x=X[i],de=dot(sub3(x,cn),nn);maxHalf=Math.max(maxHalf,de);minHalf=Math.min(minHalf,de);if(j===length-1){rimFrame=Math.max(rimFrame,v3(sub3(v.slice(3,6),nn)));rimPlane=Math.max(rimPlane,Math.abs(de))}
 if(!j&&i)continue;pts.push(x);if(j&&r>0){let eq=Xu[i].map(z=>z/r),s=dot(eq,eq),f=dot(E[i],eq),det=s-f*f;
 errDiag=Math.max(errDiag,Math.abs(s-1));errMix=Math.max(errMix,Math.abs(f));errMer=Math.max(errMer,Math.abs(dot(E[i],E[i])-1));let [v1,v2,v3a]=E[i],[w1,w2,w3]=eq,raw=[v2*w3-v3a*w2,v3a*w1-v1*w3,v1*w2-v2*w1],nl=v3(raw),N=raw.map(z=>z/nl);normals.push(N);let A=a*dot(v.slice(9,12),N),B=dot(Eu[i],N)/r,C=dot(Xuu[i],N)/(r*r),tr=(A*s-2*B*f+C)/det,prod=(A*C-B*B)/det;kmax=Math.max(kmax,(Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-4*prod)))/2);kapDesign=Math.max(kapDesign,Math.abs((a+c)/2)+Math.hypot((a-c)/2,b));if(!cap)gaussDesign=Math.max(gaussDesign,Math.abs(a*c-b*b-K));}else normals.push(v.slice(9,12))}}
 let whole=[...pts,...pts.map(x=>{let off=2*dot(sub3(x,cn),nn);return x.map((z,i)=>z-off*nn[i])})],D2=0;for(let i=0;i<whole.length;i++)for(let j=0;j<i;j++){let [a,b,c]=whole[i],x=whole[j];let d=(a-x[0])**2+(b-x[1])**2+(c-x[2])**2;if(d>D2)D2=d}
 return {nq,nc,sub,points:pts.length,rimPlane,rimFrame,minHalf,maxHalf,errDiag,errMix,errMer,gaussDesign,kapDesign,kmax,Dsample:Math.sqrt(D2),sampleChordRatio:m.cap0.gap/Math.sqrt(D2)}}


// All cut, shoulder, amplitude and numerical-resolution choices for this experiment.
const input = { C: 1, H: 0.775, e: -0.5, L: 0.75, M: 4, J: 7, wig: 0.35 };
const fine = { ...input, L: 0.65, J: 10, bound: 3.6, weight: 0.8, reg: 0.002 };
function main() {
  const original = model(input);
  const free = sparseLM(original.residual, original.seed(), 64);
  const first = { p: input, v: free.v };
  const next = model(fine);
  const start = resample(original, input, free.v, next, fine);
  const constrained = sparseLM(bnd(next, fine), start, 60);
  const second = { p: fine, v: constrained.v };
  console.log(JSON.stringify({
    cap: original.cap0,
    raw: {design: original.residual(free.v,true),world:world(first)},
    bounded: {design:next.residual(constrained.v,true),world:world(second)}
  },null,2));
}
if (typeof require !== 'undefined' && require.main === module) main();

