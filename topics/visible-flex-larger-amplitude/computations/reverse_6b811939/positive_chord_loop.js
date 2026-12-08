'use strict';
const polar=require('./positive_chord_complete_latitude'),sleeve=require('./chord_characteristic_sleeve');
function rates(w,e,k,phase){
 const [l,m,n]=e.trows[phase],L=k?m:l,M=k?n:m,
 h1=(e.g22*L-e.g12*M)/e.D,h2=(e.g11*M-e.g12*L)/e.D,
 c=[e.pr[k],e.pr[k+1],[h1,h2]],nc=[-L,-M,0];
 const d=w.slice(3+3*k,6+3*k);
 for(let i=0;i<3;i++)for(let j=0;j<3;j++)d.push(c[i][0]*w[3+j]+c[i][1]*w[6+j]+nc[i]*w[9+j]);
 return d;
}
function circuit(g,tab,phases){
 const n=g.n,nq=g.nq;
 const path=[[0,0]];
 for(let i=1;i<=n;i++)path.push([i,0]);
 for(let j=1;j<=nq;j++)path.push([n,j]);
 for(let i=n-1;i>=0;i--)path.push([i,nq]);
 for(let j=nq-1;j>=0;j--)path.push([0,j]);
 return phases.map((tau,s)=>{
 const init=g.seed(0,tau);let w=init.slice();
 for(let b=1;b<path.length;b++){
  const [i,j]=path[b-1],[i2,j2]=path[b],dir=Number(i===i2),h=(i2-i)*g.h+(j2-j)*g.k,e=tab[i][j],f=tab[i2][j2];
  const a=rates(w,e,dir,s),at=(z,d,h)=>z.map((x,j)=>x+h*d[j]);
  const mid=z=>{const q=rates(z,e,dir,s),v=rates(z,f,dir,s);return q.map((x,j)=>(x+v[j])/2);};
  const c=mid(at(w,a,h/2)),d=mid(at(w,c,h/2)),p=rates(at(w,d,h),f,dir,s);
  w=w.map((x,j)=>x+h*(a[j]+2*c[j]+2*d[j]+p[j])/6);
 }
 return Array.from({length:4},(_,i)=>Math.hypot(...w.slice(3*i,3*i+3).map((x,j)=>x-init[3*i+j])));
 });
}
function run(n=64,width=.032,mode='signed'){
 const phases=[0,.5,1],g=polar.solve(n,n,width,mode);
 let loops;
 g.receive=t=>loops=circuit(g,t,phases);
 const a=sleeve.audit(g,phases);
 return {...a,loops};
}
module.exports={run,circuit};
if(require.main===module)console.log(JSON.stringify(run(+process.argv[2]||64,+process.argv[3]||.032,process.argv[4]||'signed')));
