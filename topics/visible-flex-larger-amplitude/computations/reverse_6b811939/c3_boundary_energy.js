'use strict';
// PL primal Dirichlet trial and divergence-free dual flux on [0,L] x R/Z.
// Both are variational tests: neither requires convergence of the linear solve.
const D=require('./c3_true_material_distances'),P=2*Math.PI/3,dot=(a,b)=>{let s=0;for(let i=0;i<a.length;i++)s+=a[i]*b[i];return s;};
function assemble(m,time){
 const rows=D.metricRows(m,time),Q=m.o.Q,n=rows.length,N=n*Q,ng=N+1,diag=new Float64Array(ng),circ=new Float64Array(N),a0=[],a1=[],weight=[];
 const material=rows.map(row=>row.g.map(([E,F,G])=>{F*=P;G*=P*P;const t=Math.sqrt(E*G-F*F);if(!(t>0))throw Error('nonpositive shoulder');return [G/t,-F/t,E/t,t];}));
 let whole=0;
 function tri(ids,derivatives,area){
 const g=[0,0,0,0];for(const id of ids){const v=material[Math.floor(id/Q)][id%Q];for(let k=0;k<4;k++)g[k]+=v[k]/3;}
 whole+=area*g[3];diag[N]+=area*g[2];
 for(let i=0;i<3;i++){const [x,y]=derivatives[i],a=x*g[0]+y*g[1],b=x*g[1]+y*g[2];circ[ids[i]]+=area*b;diag[ids[i]]+=area*(x*a+y*b);
 for(let j=0;j<i;j++){const [xx,yy]=derivatives[j];a0.push(ids[i]);a1.push(ids[j]);weight.push(area*(a*xx+b*yy));}}
 }
 for(let i=0;i<n-1;i++){const ds=rows[i+1].s-rows[i].s,inv=1/ds,vol=ds/(2*Q);if(!(ds>0))throw Error('unsorted shoulder');
 for(let j=0;j<Q;j++){const k=(j+1)%Q,l=i*Q+j,u=i*Q+k,h=l+Q,v=u+Q;tri([l,h,v],[[-inv,0],[inv,-Q],[0,Q]],vol);tri([l,v,u],[[0,-Q],[inv,0],[-inv,Q]],vol);}}
 const left=Int32Array.from(a0),right=Int32Array.from(a1),w=Float64Array.from(weight);
 function apply(x,out=new Float64Array(ng)){
  for(let i=0;i<ng;i++)out[i]=diag[i]*x[i];
  for(let i=0;i<left.length;i++){const a=left[i],b=right[i],v=w[i];out[a]+=v*x[b];out[b]+=v*x[a];}
  for(let i=0;i<N;i++){out[i]+=circ[i]*x[N];out[N]+=circ[i]*x[i];}return out;
 }
 return {Q,n,N,ng,diag,area:3*whole,apply};
}
function cg(S,r,free,iters){
 const x=new Float64Array(S.ng),y=Float64Array.from(r),p=new Float64Array(S.ng),z=new Float64Array(S.ng),a=new Float64Array(S.ng);
 for(let i=0;i<S.ng;i++){if(!free(i))y[i]=0;p[i]=z[i]=y[i]/S.diag[i];}let c=dot(y,z),initial=c,steps=0;
 for(;steps<iters&&c>Math.max(1e-30,initial*1e-19);steps++){S.apply(p,a);const den=dot(p,a);if(!(den>0))throw Error('CG energy');const step=c/den;
 for(let i=0;i<S.ng;i++)if(free(i)){x[i]+=step*p[i];y[i]-=step*a[i];z[i]=y[i]/S.diag[i];}
 const next=dot(y,z),ratio=next/c;for(let i=0;i<S.ng;i++)p[i]=z[i]+ratio*p[i];c=next;
 }
 return {x,steps,residual:Math.sqrt(c/(initial||1))};
}
function energy(m,t,J=2,iters=450){
 const S=assemble(m,t),{N,Q,ng}=S,traces=[],names=[];
 traces.push([Array(Q).fill(0),Array(Q).fill(1)]);names.push('unit north boundary');
 for(let i=0;i<2;i++)for(let j=1;j<=J;j++)for(let k=0;k<2;k++){
  const f=[Array(Q).fill(0),Array(Q).fill(0)];f[i]=Array.from({length:Q},(_,q)=>(k?Math.sin:Math.cos)(2*Math.PI*q*j/Q));traces.push(f);names.push((i?'north':'south')+' '+(k?'sin ':'cos ')+3*j);}
 let steps=0,residual=0;const z=[];
 for(const [a,b] of traces){const fixed=new Float64Array(ng);fixed.set(a);fixed.set(b,N-Q);const kf=S.apply(fixed);const u=cg(S,kf.map(x=>-x),i=>i>=Q&&i<N-Q,iters);for(let i=0;i<N;i++)u.x[i]+=fixed[i];
 const load=new Float64Array(ng);for(let j=0;j<Q;j++){const l=(j+Q-1)%Q,r=(j+1)%Q;load[j]=(a[r]-a[l])/2;load[N-Q+j]=(b[l]-b[r])/2;load[N]+=(b[j]-a[j])/Q;}
 const v=cg(S,load,i=>i!==0,iters);steps=Math.max(steps,u.steps,v.steps);residual=Math.max(residual,u.residual,v.residual);z.push([u.x,S.apply(u.x),v.x,S.apply(v.x),load]);
 }
 const U=z.map(a=>z.map(b=>dot(a[0],b[1]))),L=z.map(a=>z.map(b=>dot(a[4],b[2])+dot(b[4],a[2])-dot(a[2],b[3])));
 return {U,L,names,area:S.area,steps,residual};
}
function maxeig(L,U){
 const n=L.length,C=Array.from({length:n},()=>new Float64Array(n));
 for(let i=0;i<n;i++)for(let j=0;j<=i;j++){let v=(U[i][j]+U[j][i])/2;for(let k=0;k<j;k++)v-=C[i][k]*C[j][k];if(i===j){if(!(v>1e-14))throw Error('singular boundary form');C[i][i]=Math.sqrt(v);}else C[i][j]=v/C[j][j];}
 const Z=Array.from({length:n},()=>new Float64Array(n)),A=Array.from({length:n},()=>new Float64Array(n)),V=Array.from({length:n},(_,i)=>Float64Array.from({length:n},(_,j)=>+(i===j)));
 for(let i=0;i<n;i++)for(let j=0;j<n;j++){let s=L[i][j];for(let k=0;k<i;k++)s-=C[i][k]*Z[k][j];Z[i][j]=s/C[i][i];}
 for(let i=0;i<n;i++)for(let j=0;j<n;j++){let s=Z[i][j];for(let k=0;k<j;k++)s-=C[j][k]*A[i][k];A[i][j]=s/C[j][j];}
 for(let step=0;step<40*n*n;step++){
 let q=1,p=0,kmax=0;for(let i=1;i<n;i++)for(let j=0;j<i;j++)if(Math.abs(A[i][j])>kmax){kmax=Math.abs(A[i][j]);p=j;q=i;}if(kmax<1e-13)break;
 const th=.5*Math.atan2(2*A[p][q],A[q][q]-A[p][p]),c=Math.cos(th),s=Math.sin(th),a=A[p][p],b=A[p][q],d=A[q][q];
 for(let i=0;i<n;i++)if(i!==p&&i!==q){const v=A[i][p],w=A[i][q];A[p][i]=A[i][p]=c*v-s*w;A[q][i]=A[i][q]=s*v+c*w;}
 A[p][p]=c*c*a-2*c*s*b+s*s*d;A[q][q]=s*s*a+2*c*s*b+c*c*d;A[p][q]=A[q][p]=0;
 for(let i=0;i<n;i++){const v=V[i][p],w=V[i][q];V[i][p]=c*v-s*w;V[i][q]=s*v+c*w;}
 }
 let k=0;for(let i=1;i<n;i++)if(A[i][i]>A[k][k])k=i;const beta=new Float64Array(n);
 for(let i=n-1;i>=0;i--){let u=V[i][k];for(let j=i+1;j<n;j++)u-=C[j][i]*beta[j];beta[i]=u/C[i][i];}
 return {ratio:A[k][k],weights:[...beta]};
}
function compare(m,ts,J=2,iters=450){
 const ref=energy(m,0,J,iters),out=[];for(const t of ts){const v=t===0?ref:energy(m,t,J,iters),a=maxeig(v.L,ref.U),b=maxeig(ref.L,v.U),lead=a.ratio>b.ratio?a:b,R=Math.max(1,lead.ratio);
 let ownBracket=null;try{ownBracket=maxeig(v.U,v.L).ratio;}catch(e){if(e.message!=='singular boundary form')throw e;}
 out.push({time:t,area:v.area,areaFloor:Math.abs(v.area/ref.area-1),forward:a.ratio,reverse:b.ratio,dirichletFloor:(R*R-1)/(R*R+1),largestDirection:a.ratio>b.ratio?'phase/source':'source/phase',weights:lead.weights,iterations:v.steps,cgResidual:v.residual,ownBracket});}
 return {Q:m.o.Q,boundaryTraces:ref.names,phase:out,scope:'Variational brackets with sampled triangle Hodge coefficient. Continuous geometry needs quadrature enclosures on each trial energy.'};
}
module.exports={assemble,cg,energy,maxeig,compare};
