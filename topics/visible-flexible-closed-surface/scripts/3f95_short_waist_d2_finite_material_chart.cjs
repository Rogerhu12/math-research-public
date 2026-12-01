'use strict';
const F=require('./3f95_short_waist_d2_prefix_finite.cjs');
const Six=require('./3f95_short_waist_d2_prefix_six.cjs');
const Graph=require('./3f95_short_waist_d2_cooriented_graph.cjs');
const D=require('./3f95_short_waist_d2_fixed_prefix_positions.cjs');
const M=require('./3f95_short_waist_d2_full_complement.cjs');
const config=[.024,.54,.55,1.196],N=11,modes=7;
const dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0);
function binomial(n,k){let z=1;for(let j=1;j<=k;j++)z=z*(n-j+1)/j;return z;}
function basis(x,u){
 const B=(n,k)=>k<0||k>n?0:binomial(n,k)*x**k*(1-x)**(n-k);
 const out=[];
 for(let i=3;i<=N-3;i++){
  const b=B(N,i),d=N*(B(N-1,i-1)-B(N-1,i));
  for(let k=0;k<=modes;k++)for(const axis of (k?[0,1]:[0])){
    const q=k*u,a=axis?Math.sin(q):Math.cos(q),f=k*(axis?Math.cos(q):-Math.sin(q));
    out.push([axis,i,k,b*a,d*a,b*f]);
  }
 }
 return out;
}
function closure(c,desc,levels=4){
 const rows=[0,1].map((_,axis)=>Array.from({length:N+1},()=>Array(modes+1).fill(0)));
 desc.forEach(([axis,i,k],j)=>rows[axis][i][k]=c[j]);
 let partition=[rows];const half=p=>{
   const left=[],right=[];let level=p;
   while(level.length){left.push(level[0]);right.unshift(level.at(-1));
      level=level.slice(0,-1).map((r,i)=>r.map((v,k)=>(v+level[i+1][k])/2));}
   return [left,right];
 };
 for(let i=0;i<levels;i++)partition=partition.flatMap(P=>{
   const [a,b]=P.map(half);return [[a[0],b[0]],[a[1],b[1]]];
 });
 return [0,1].map(axis=>Math.max(...partition.map(P=>{
   const M=P[axis];let rx=0,ru=0;
   for(let i=0;i<=N;i++){
     ru=Math.max(ru,M[i].reduce((s,x,k)=>s+k*Math.abs(x),0));
     if(i<N)rx=Math.max(rx,2**levels*N*M[i].reduce((s,x,k)=>s+Math.abs(M[i+1][k]-x),0));
   }
   return rx+ru;
 })));
}
function targets(field,j,nr,nu,dr,du){
 const end=j===5?field.body.end:1;
 const xx=Array.from({length:nr+1},(_,i)=>i===0?0:i===nr?1:(i+dr)/nr);
 const vs=xx.map(x=>Six.coordinate(j,x*end).v),r=Array.from({length:6},()=>[]);
 r[5-j]=vs;
 const base=M.full({...D.section(field.body),angles:8,offset:0,chartRadii:r,junctions:2,flatSamples:2});
 const tab=new Map(base.tables.filter(s=>s.chart===5-j).map(s=>[s.v,s]));
 return xx.flatMap((x,i)=>{
   const row=tab.get(vs[i]),g=M.ring(j===3?-1:1,vs[i],-1,false);
   return Array.from({length:nu},(_,k)=>{
     const u=2*Math.PI*(k+du)/nu;
     return {x,u,id:j,end,e:row.e*g.w*g.w,endg:row.g,phi:basis(x,u)};
   });
 });
}
function actual(field,site,c,needRows){
 const {x,u,id,end,e,endg:g,phi}=site,p=[x,u,1,0,0,1];
 for(let j=0;j<c.length;j++)if(c[j]){
    const [a,,,v,vx,vu]=phi[j],z=c[j];
    p[a]+=z*v;p[2+2*a]+=z*vx;p[3+2*a]+=z*vu;
 }
 const [xp,up,fx,fu,hx,hu]=p,t=Math.min(end,Math.max(0,xp*end));
 if(Math.abs(t-xp*end)>1e-12)throw Error('material map left its chart');
 const Q=Graph.jets(F.query(field,id,t,up,0,false),id,t,...config);
 const [P,V,U,A,B,C]=Q,v=V.map((s,i)=>s*fx+U[i]*hx/end),w=U.map((s,i)=>V[i]*end*fu+s*hu);
 const den=Math.sqrt(e*g),a=dot(v,v)/e-1,b=dot(v,w)/den,d=dot(w,w)/g-1;
 const op=(Math.abs(a+d)+Math.hypot(a-d,2*b))/2;
 const out={op,res:[a,Math.SQRT2*b,d],point:[id,x*end,u]};
 if(!needRows)return out;
 out.jac=phi.map(([axis,,,val,dx,du])=>{
   const v0=axis?B:A,u0=axis?C:B,mag=axis?val:val*end;
   const dv=v0.map((z,i)=>mag*(z*fx+u0[i]*hx/end)+(axis?U[i]*dx/end:V[i]*dx));
   const dw=v0.map((z,i)=>mag*(z*end*fu+u0[i]*hu)+(axis?U[i]*du:V[i]*end*du));
   return [2*dot(v,dv)/e,Math.SQRT2*(dot(w,dv)+dot(v,dw))/den,2*dot(w,dw)/g];
 });
 return out;
}
function observe(field,grid,c){
 let op=0,sum=0,where=null;
 for(const s of grid){
   const q=actual(field,s,c,false);
   if(q.op>op){op=q.op;where=q.point;}sum+=dot(q.res,q.res);
 }
 return {peak:op,rms:Math.sqrt(sum/grid.length),where};
}
function delta(field,grid,c,peak){
 const n=c.length,H=new Float64Array(n*n),y=new Float64Array(n);
 for(const s of grid){
   const q=actual(field,s,c,true),w=1+40*(q.op/peak)**8;
   for(let i=0;i<n;i++){
     const a=q.jac[i];y[i]-=w*dot(a,q.res);
     for(let j=0;j<=i;j++){const b=q.jac[j];H[i*n+j]+=w*(a[0]*b[0]+a[1]*b[1]+a[2]*b[2]);}
   }
 }
 for(let i=0;i<n;i++){
   H[i*n+i]+=.001*grid.length*(1+(grid[0].phi[i][2]/5)**4);
   for(let j=0;j<=i;j++){
     let x=H[i*n+j];for(let k=0;k<j;k++)x-=H[i*n+k]*H[j*n+k];
     H[i*n+j]=i===j?Math.sqrt(x):x/H[j*n+j];
   }
 }
 for(let i=0;i<n;i++){let x=y[i];for(let j=0;j<i;j++)x-=H[i*n+j]*y[j];y[i]=x/H[i*n+i];}
 for(let i=n-1;i>=0;i--){let x=y[i];for(let j=i+1;j<n;j++)x-=H[j*n+i]*y[j];y[i]=x/H[i*n+i];}
 return y;
}
function fit(field,j,steps,warm=null){
 const a=targets(field,j,20,42,.313,.17),b=targets(field,j,27,51,.721,.519);
 let c=warm?Float64Array.from(warm):new Float64Array(a[0].phi.length),r=observe(field,a,c),s=observe(field,b,c),history=[{r,s}];
 for(let k=0;k<steps;k++){
   const dc=delta(field,a,c,r.peak);let best=null;
   for(const f of [1,.6,.3,.13,.05,.016]){
      const z=c.map((x,i)=>x+f*dc[i]),l=closure(z,a[0].phi);
      if(Math.max(...l)>.85)continue;
      const A=observe(field,a,z);if(A.peak>=r.peak)continue;
      const B=observe(field,b,z);if(B.peak>=s.peak)continue;
      if(!best||Math.max(A.peak,B.peak)<Math.max(best.A.peak,best.B.peak))best={A,B,z,f,l};
   }
   if(!best)break;
   c=best.z;r=best.A;s=best.B;history.push({r,s,scale:best.f,lipschitz:best.l});
 }
 const check=targets(field,j,61,111,.363,.777);
 return {id:j,c:[...c],history,independent:[observe(field,check,c.map(()=>0)),observe(field,check,c)]};
}
module.exports={basis,closure,targets,actual,observe,fit};
