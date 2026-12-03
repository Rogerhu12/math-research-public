import { writeFileSync } from 'node:fs';
function test(rings,nt,M,K){
 const D=M+K-1,n=4*D+1,au=4*M+1,twopi=2*Math.PI;
 const ss=Array.from({length:n},(_,i)=>twopi*(i+.25)/n);
 const radians=Array.from({length:nt},(_,i)=>twopi*i/nt);
 const theta=Array.from({length:au},(_,i)=>twopi*i/au);
 const dirs=Array.from({length:8},(_,i)=>({m:(i*7+1)%(M+1),deg:1+(i*11+3)%D,alpha:i*.415,beta:.52*i}));
 function hf(q,u,v){return Math.cos(v.deg*q+v.beta)*Math.cos(v.m*u+v.alpha)}
 function cardinal(delta,n){delta=(delta+9*Math.PI)%twopi-Math.PI;let den=n*Math.sin(delta/2);return Math.abs(delta)<1e-13?1:Math.sin(n*delta/2)/den}
 const E=ss.map(()=>new Float64Array(au));const direct=dirs.map(()=>new Float64Array(dirs.length));
 for(let r=0;r<rings;r++){const p=.32+2.45*((r*.61803398875)%1);
  const I=ss.map(t=>cardinal(p-t,n)), eff=new Float64Array(au);
  for(let k=0;k<nt;k++){const u=radians[k];const l=(1.3+Math.cos(p*6.12+(k%11))-.4*Math.sin(39*u+9.02*p)+.7*Math.cos(25*u))*(.2+(r%5)*.11);
   for(let j=0;j<au;j++)eff[j]+=l*cardinal(u-theta[j],au);
   const b=dirs.map(v=>hf(p,u,v));for(let i=0;i<b.length;i++)for(let j=0;j<b.length;j++)direct[i][j]+=l*b[i]*b[j];
  } for(let i=0;i<n;i++)for(let j=0;j<au;j++)E[i][j]+=I[i]*eff[j];
 }
 const red=dirs.map(()=>new Float64Array(dirs.length));
 for(let r=0;r<n;r++)for(let k=0;k<au;k++){const b=dirs.map(v=>hf(ss[r],theta[k],v));for(let i=0;i<b.length;i++)for(let j=0;j<b.length;j++)red[i][j]+=E[r][k]*b[i]*b[j]}
 let d2=0,w2=0,max=0;for(let i=0;i<dirs.length;i++)for(let j=0;j<dirs.length;j++){let d=red[i][j]-direct[i][j];d2+=d*d;w2+=direct[i][j]**2;max=Math.max(max,Math.abs(d))}
 return {source_rings:rings,source_angular:nt,effective_rings:n,effective_angular:au,coarse_M:M,coarse_K:K,matrix_relative_Frobenius:Math.sqrt(d2/w2),matrix_max_absolute:max};
}
function radial(K,M){
 const size=4*(K+M-1)+1,per=2*Math.PI;
 const delta=(a,b,n)=>{let d=((a-b+9*Math.PI)%per)-Math.PI;return Math.abs(d)<1e-14?1:Math.sin(n*d/2)/(n*Math.sin(d/2))};
 const mult=(a,b)=>[a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]];
 const scale=(a,s)=>a.map(v=>v*s);
 function evalP(t,m){const S=[Math.sin(t),Math.cos(t),-Math.sin(t)],C=[Math.cos(t),-Math.sin(t),-Math.cos(t)];let base=[1,0,0];
  for(let k=1;k<=m;k++)base=scale(mult(S,base),-(2*k-1));const raw=[base];
  if(K>1)raw.push(scale(mult(C,base),2*m+1));
  for(let j=2;j<K;j++){const l=m+j,pc=mult(C,raw[j-1]);raw.push(pc.map((x,k)=>((2*l-1)*x-(l+m-1)*raw[j-2][k])/(l-m)))}
  return raw.map((x,j)=>{let l=m+j,v=(2*l+1)/(4*Math.PI);for(let k=l-m+1;k<=l+m;k++)v/=k;return scale(x,Math.sqrt(v))})}
 let max=[0,0,0],normal=[0,0,0],ss=Array.from({length:size},(_,j)=>per*(j+.25)/size),us=Array.from({length:141},(_,i)=>.31+(Math.PI-.62)*((i*.61803398875)%1));
 for(let m=0;m<=M;m++){let nodes=ss.map(q=>{let ref=q>Math.PI;return evalP(ref?per-q:q,m).map(a=>a.map((v,d)=>ref?v*(-1)**(d+m):v))});
  for(let u of us){let act=evalP(u,m),weights=ss.map(q=>delta(u,q,size));for(let j=0;j<K;j++)for(let d=0;d<3;d++){let v=0;for(let k=0;k<size;k++)v+=weights[k]*nodes[k][j][d];max[d]=Math.max(max[d],Math.abs(v-act[j][d]));normal[d]=Math.max(normal[d],Math.abs(act[j][d]))}}}
 return {K,M,periodic_nodes:size,source_check_angles:us.length,maximum_absolute_per_derivative:max,normalized_max_per_derivative:max.map((x,i)=>x/Math.max(1,normal[i]))};
}
const out={schema:'q151-nonlinear-weighted-trial-shoulder-moment-software-check-v1',scope:'Synthetic numerical checks of the finite trigonometric product identity and a normalized associated-Legendre recurrence on independently sampled interior arcs. These do not exercise the actual SciPy basis, a deformed shell, contact, or an equilibrium.',weighted_products:[test(41,64,4,5),test(97,128,8,7),test(47,128,16,14)],radial_derivatives:[radial(16,8),radial(24,20),radial(24,24)]};
if(out.weighted_products.some(v=>v.matrix_relative_Frobenius>2e-11)||out.radial_derivatives.some(v=>v.normalized_max_per_derivative.some(x=>x>2e-11)))throw Error('Finite basis reconstruction differs');
writeFileSync(process.argv[2],JSON.stringify(out,null,2)+'\n');
