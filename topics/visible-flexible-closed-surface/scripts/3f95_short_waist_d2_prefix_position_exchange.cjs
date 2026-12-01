'use strict';
const model=require('./3f95_short_waist_d2_full_complement.cjs');
const kernel=require('./3f95_short_waist_d2_closed_position_steps.cjs');
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
const cross=(x,y)=>x.map((_,i)=>x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3]);
const caps={K:[2.585,.06],G:[0,1],D:[1.911,.038]};
const val=(x,kind)=>(x-caps[kind][0])/caps[kind][1];
const merit=x=>Math.max(val(x.gram,'G'),val(x.K,'K'),val(x.D/2,'D'));
function choose(data,c) {
 const bins=new Map();
 function push(site,x,value,kind,sign,a,b) {
  const tag=[kind,sign,site.chart,Math.floor(site.s/data.L*40),Math.floor(site.n/4)].join('/');
  if(!bins.has(tag)||bins.get(tag).b<value)bins.set(tag,{site,x,b:value,kind,sign,a,bt:b});
 }
 for(const s of data.data){
  const x=kernel.sample(s,c), A=x.y[0],B=x.y[1]/Math.SQRT2,C=x.y[2];
  for(const sign of [-1,1]){
   let t=.5*Math.atan2(sign*2*B,sign*(A-C)),co=Math.cos(t),si=Math.sin(t);
   push(s,x,val(sign*(co*co*A+2*co*si*B+si*si*C),'G'),'G',sign,co/Math.sqrt(s.e),si/Math.sqrt(s.g));
   const d=x.G-x.F*x.F/x.E,l=x.l/x.E,m=(x.m-x.F*l)/Math.sqrt(x.E*d),n=(x.n-2*x.F*x.m/x.E+x.F*x.F*l/x.E)/d;
   t=.5*Math.atan2(sign*2*m,sign*(l-n));co=Math.cos(t);si=Math.sin(t);
   push(s,x,val(sign*(co*co*l+2*co*si*m+si*si*n),'K'),'K',sign,co/Math.sqrt(x.E)-si*x.F/(x.E*Math.sqrt(d)),si/Math.sqrt(d));
  }
  push(s,x,val(x.norm,'D'),'D',1,0,0);
 }
 const rows=[];
 for(const kind of ['K','G','D'])for(const sign of (kind==='D'?[1]:[-1,1])){
  const chosen=[...bins.values()].filter(x=>x.kind===kind&&x.sign===sign);
  chosen.sort((a,b)=>b.b-a.b);rows.push(...chosen.slice(0,kind==='K'?32:24));
 }
 const N=c.length;
 for(const r of rows){
  const {site:s,x,kind,d,sign,a,bt:b}=r;
  const J=new Float64Array(N),T=x.v.map((v,i)=>a*v+b*x.u[i]);
  if(kind==='K'){
   const acc=x.ss.map((v,i)=>a*a*v+2*a*b*x.su[i]+b*b*x.uu[i]),k=dot(acc,x.nn),at=acc.map((v,i)=>v-k*x.nn[i]);
   const dv=cross(x.u,at).map((v,i)=>v/x.w-2*k*a*T[i]),du=cross(at,x.v).map((v,i)=>v/x.w-2*k*b*T[i]);
   for(let j=0;j<N;j++){
    const [B,Bs,Bss]=s.B[j],[A,Au,Auu]=s.A[j];
    J[j]=sign*(a*a*Bss*dot(A,x.nn)+2*a*b*Bs*dot(Au,x.nn)+b*b*B*dot(Auu,x.nn)+Bs*dot(dv,A)+B*dot(du,Au))/caps.K[1];
   }
  }
  if(kind==='G')for(let j=0;j<N;j++)J[j]=2*sign*(a*s.B[j][1]*dot(T,s.A[j][0])+b*s.B[j][0]*dot(T,s.A[j][1]))/caps.G[1];
  if(kind==='D')for(let j=0;j<N;j++)J[j]=s.B[j][0]*dot(x.p,s.A[j][0])/x.norm/caps.D[1];
  r.J=J;delete r.site;delete r.x;
 }
 return rows;
}
function riesz(P){
 const n=P.cols.length,H=new Float64Array(n*n),data=P.data;
 // Integrate physical H^2 on the actual chart grid. This positive matrix
 // changes the proposal norm and leaves every checked nonlinear observation intact.
 for(let i=0;i<data.length;i+=2) {
   const z=data[i],W=z.B.map((b,j)=>{const a=z.A[j];
    return [a[0].map(x=>x*b[0]*1.5),a[0].map(x=>x*b[1]),a[1].map(x=>x*b[0]/Math.sqrt(z.g)),
      a[0].map(x=>x*.15*b[2]),a[1].map(x=>x*.20*b[1]/Math.sqrt(z.g)),a[2].map(x=>x*.15*b[0]/z.g)].flat();
   });
   for(let j=0;j<n;j++)for(let k=0;k<=j;k++){
    let v=0;for(let t=0;t<18;t++)v+=W[j][t]*W[k][t];H[j*n+k]+=v;
   }
 }
 for(let j=0;j<n;j++){
   H[j*n+j]+=.000002*data.length;
   for(let k=0;k<=j;k++){let v=H[j*n+k];for(let t=0;t<k;t++)v-=H[j*n+t]*H[k*n+t];H[j*n+k]=k===j?Math.sqrt(v):v/H[k*n+k]}
 }
 return function(row){const q=Float64Array.from(row);
  for(let j=0;j<n;j++){let v=q[j];for(let k=0;k<j;k++)v-=H[j*n+k]*q[k];q[j]=v/H[j*n+j]}
  for(let j=n-1;j>=0;j--){let v=q[j];for(let k=j+1;k<n;k++)v-=H[k*n+j]*q[k];q[j]=v/H[j*n+j]}
  return q;
 };
}
function direction(rows,inv,trust=1){
 const m=rows.length,n=rows[0].J.length,K=Array.from({length:m},()=>new Float64Array(m));
 const H=rows.map(r=>inv(r.J));
 const diag={G:[],K:[],D:[]};
 for(let i=0;i<m;i++)for(let j=0;j<=i;j++){
   let v=0;for(let k=0;k<n;k++)v+=rows[i].J[k]*H[j][k];
   K[i][j]=K[j][i]=v;if(i===j)diag[rows[i].kind].push(v);
 }
 const medium=x=>x.sort((a,b)=>a-b)[Math.floor(x.length/2)];
 const lambda=trust/Math.max(.0000001,medium(diag.G),medium(diag.D)),w=new Float64Array(m),s=new Float64Array(m);
 let start=0;for(let i=1;i<m;i++)if(rows[i].b>rows[start].b)start=i;
 w[start]=1;s.set(K[start]);
 for(let z=0;z<5000;z++) {
   let hi=-Infinity,lo=Infinity,i=0,j=start;
   for(let a=0;a<m;a++){const v=rows[a].b-lambda*s[a];if(v>hi){hi=v;i=a}if(w[a]>1e-14&&v<lo){lo=v;j=a}}
   if(hi-lo<2e-6)break;
   const v=Math.min(w[j],(hi-lo)/(lambda*Math.max(1e-20,K[i][i]+K[j][j]-2*K[i][j])));
   w[j]-=v;w[i]+=v;for(let a=0;a<m;a++)s[a]+=v*(K[i][a]-K[j][a]);
 }
 const dx=new Float64Array(n);
 for(let i=0;i<m;i++)if(w[i])for(let j=0;j<n;j++)dx[j]-=lambda*w[i]*H[i][j];
 return dx;
}
function fastScore(S,dirs,a,P) {
 let gmax=0,Kmax=0,r2=0,whereK=null,whereG=null;
 for(let j=0;j<S.length;j++){
   const b=S[j],d=dirs[j],v0=b[3]+a*d[3],v1=b[4]+a*d[4],v2=b[5]+a*d[5],u0=b[6]+a*d[6],u1=b[7]+a*d[7],u2=b[8]+a*d[8];
   const E=v0*v0+v1*v1+v2*v2,F=v0*u0+v1*u1+v2*u2,G=u0*u0+u1*u1+u2*u2;
   const s=P.data[j],e=s.eg??s.e,f=s.fg??0,g=s.gg??s.g,gap=g-f*f/e,aa=E/e-1,cc=(G-2*f*F/e+f*f*E/(e*e))/gap-1,bb=(F-f*E/e)/Math.sqrt(e*gap),gm=(Math.abs(aa+cc)+Math.hypot(aa-cc,2*bb))*.5;
   const n0=v1*u2-v2*u1,n1=v2*u0-v0*u2,n2=v0*u1-v1*u0,w=Math.hypot(n0,n1,n2);
   const h=k=>((b[k]+a*d[k])*n0+(b[k+1]+a*d[k+1])*n1+(b[k+2]+a*d[k+2])*n2)/w;
   const l=h(9),m=h(12),n=h(15),det=w*w,tr=(l*G+n*E-2*m*F)/det,kg=(l*n-m*m)/det,K=(Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-4*kg)))/2;
   const dr=(b[0]+a*d[0])**2+(b[1]+a*d[1])**2+(b[2]+a*d[2])**2;
   if(gm>gmax){gmax=gm;whereG=j}if(K>Kmax){Kmax=K;whereK=j}r2=Math.max(r2,dr);
 }
 return {gram:gmax,K:Kmax,D:2*Math.sqrt(r2),whereK,whereG};
}
function fields(data,c,dir=false) {
 return data.data.map(s=>{
   const x=kernel.sample(s,c),flat=[...x.p,...x.v,...x.u,...x.ss,...x.su,...x.uu];
   if(dir){const z=kernel.sample(s,[]),orig=[...z.p,...z.v,...z.u,...z.ss,...z.su,...z.uu];return flat.map((v,i)=>v-orig[i]);}
   return flat;
 });
}
function robust(P,regular,c0,count) {
 for(const s of P.data){const z=kernel.sample(s,[]),bs=z.v[2]-s.V[2],bu=z.u[2]-s.U[2];s.eg=s.e+bs*bs;s.fg=bs*bu;s.gg=s.g+bu*bu;}
 const inv=riesz(regular);let c=Float64Array.from(c0),old=kernel.score(P,c),history=[old];
 for(let j=0;j<count;j++) {
    const C=choose(P,c),X=fields(P,c);let best=null;
    for(const trust of [.35,2,10]){
      const dx=direction(C,inv,trust),D=fields(P,dx,true);
      for(const a of [1,.7,.45,.25,.12,.05]){
       const sc=fastScore(X,D,a,P),cost=merit(sc);
       if(cost<merit(old)&&(!best||cost<best.cost))best={cc:c.map((v,k)=>v+a*dx[k]),sc,cost,trust,scale:a};
      }
    }
    if(!best)break;
    c=best.cc;old=best.sc;history.push({...old,trust:best.trust,scale:best.scale});
 }
 return {history,c:Array.from(c)};
}

module.exports={robust,merit,choose,riesz,direction,fastScore,fields};