'use strict';
const F=require('./3f95_short_waist_d2_closed_position_steps.cjs');
const ring=require('./3f95_short_waist_d2_full_complement.cjs').ring;
const basic=require('./3f95_short_waist_d2_periodic_cauchy_positions.cjs').basic;
const W=require('./3f95_short_waist_d2_cooriented_graph.cjs').window;
const baseRows=s=>[s.P,s.V,s.U,s.Pss,s.Psu,s.Puu];
const xy=(v,w)=>v[0]*w[0]+v[1]*w[1];
const dot=(v,w)=>xy(v,w)+v[2]*w[2];
function setup(D,config) {
 for(const s of D.data){
   const flat=s.chart===1||s.chart===4,inner=s.chart===2||s.chart===3,sign=s.chart<3?-1:1;
   const radial=ring(inner?-1:1,s.v,sign,flat),sv=s.sgn/radial.w,svv=-radial.wv/radial.w**3;
   const [k,extentOut,extentIn,center]=config;
   let [h,hv,hvv]=flat?[1,0,0]:W(s.v,1,inner?extentIn:extentOut);
   const q=flat?{F:0,Fv:0,Fw:0}:basic(s.v);
   s.patch={h,hs:hv*sv,hss:hvv*sv*sv+hv*svv,sk:sign*k,
       z:[sign*(center-1.25*q.F-.5*k*1.05**2),-1.25*sign*q.Fv*sv,0,
          -1.25*sign*(q.Fw*sv*sv+q.Fv*svv),0,0]};
   const z=F.sample(s,[]),init=baseRows(s);
   s.mark=[z.p,z.v,z.u,z.ss,z.su,z.uu].map((a,i)=>a[2]-init[i][2]);
   const bs=s.mark[1],bu=s.mark[2];
   s.eg=s.e+bs*bs;s.gg=s.g+bu*bu;s.fg=bs*bu;
 }
 return D;
}
function product(x,y) {
  const [p,v,u,a,b,c]=x,[q,w,z,d,f,g]=y;
  return [xy(p,q),xy(v,q)+xy(p,w),xy(u,q)+xy(p,z),
          xy(a,q)+2*xy(v,w)+xy(p,d),xy(b,q)+xy(v,z)+xy(u,w)+xy(p,f),
          xy(c,q)+2*xy(u,z)+xy(p,g)];
}
function act(s,raw,variation) {
 const {h,hs,hss,z,sk}=s.patch;
 const source=variation||raw,prod=product(raw,source);
 const f=prod.map((x,i)=>(variation?sk*x:z[i]+.5*sk*x)-source[i][2]);
 const dz=[h*f[0],h*f[1]+hs*f[0],h*f[2],h*f[3]+2*hs*f[1]+hss*f[0],h*f[4]+hs*f[2],h*f[5]];
 return source.map((a,i)=>[a[0],a[1],a[2]+dz[i]+(variation?0:s.mark[i])]);
}
function cart(s,c) {
 const x=F.sample(s,c);
 return [x.p,x.v,x.u,x.ss,x.su,x.uu].map((a,i)=>[a[0],a[1],a[2]-s.mark[i]]);
}
function column(s,j) {
 const [R,D,H]=s.B[j],[a,b,c]=s.A[j];
 return [[R,a],[D,a],[R,b],[H,a],[D,b],[R,c]].map(([t,p])=>p.map(q=>t*q));
}
function inspect(s,jets) {
 const [p,v,u,a,b,c]=jets,w=v.map((_,i)=>v[(i+1)%3]*u[(i+2)%3]-v[(i+2)%3]*u[(i+1)%3]);
 const area=Math.hypot(...w),n=w.map(x=>x/area),E=dot(v,v),F=dot(v,u),G=dot(u,u);
 const L=dot(n,a),M=dot(n,b),N=dot(n,c),tr=(L*G+N*E-2*M*F)/area**2,kg=(L*N-M*M)/area**2;
 const K=(Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-4*kg)))/2,H=s.fg/s.eg,g=s.gg-s.fg*H;
 const A=E/s.eg-1,B=(F-H*E)/Math.sqrt(s.eg*g),C=(G-2*H*F+H*H*E)/g-1;
 return {p,v,u,n,A,B,C,K,D:2*Math.hypot(...p),gram:(Math.abs(A+C)+Math.hypot(A-C,2*B))/2};
}
function observe(D,c){
 let gram=0,K=0,diam=0,sum=0,worst,whereK,flatJac=Infinity;
 for(const s of D.data){
   const q=inspect(s,act(s,cart(s,c)));
   if(q.gram>gram){gram=q.gram;worst=[s.chart,s.v,s.n];}
   if(q.K>K){K=q.K;whereK=[s.chart,s.v,s.n];}
   diam=Math.max(diam,q.D);sum+=q.A**2+2*q.B**2+q.C**2;
   if(s.chart===1||s.chart===4)flatJac=Math.min(flatJac,Math.abs(q.v[0]*q.u[1]-q.v[1]*q.u[0]));
 }
 return {gram,K,D:diam,rms:Math.sqrt(sum/D.data.length),worst,whereK,flatJac};
}
function proposal(D,c,old,phase,reg) {
 const N=c.length,H=new Float64Array(N*N),rhs=new Float64Array(N),rows=[0,1,2].map(()=>new Float64Array(N));
 let count=0;
 for(let i=phase;i<D.data.length;i+=5){
   const site=D.data[i],raw=cart(site,c),p=inspect(site,act(site,raw)),r=site.fg/site.eg,gg=site.gg-r*site.fg;
   const wt=1+30*(p.gram/old.gram)**6;
   for(let j=0;j<N;j++){
      const d=act(site,raw,column(site,j)),de=2*dot(p.v,d[1]),df=dot(p.u,d[1])+dot(p.v,d[2]),dg=2*dot(p.u,d[2]);
      rows[0][j]=de/site.eg;rows[1][j]=Math.SQRT2*(df-r*de)/Math.sqrt(site.eg*gg);
      rows[2][j]=(dg-2*r*df+r*r*de)/gg;
   }
   const y=[p.A,Math.SQRT2*p.B,p.C];count++;
   for(let j=0;j<N;j++){
     const a=wt*rows[0][j],b=wt*rows[1][j],d=wt*rows[2][j];
     rhs[j]-=a*y[0]+b*y[1]+d*y[2];
     for(let k=0;k<=j;k++)H[j*N+k]+=a*rows[0][k]+b*rows[1][k]+d*rows[2][k];
   }
 }
 for(let j=0;j<N;j++){
   const {j:r,k}=D.cols[j];
   const a=r>=18?1/[.041,.079,.13][Math.floor((r-18)/2)]:r>=10?1/[.045,.11,.25,.5][Math.floor((r-10)/2)]:r*Math.PI/D.L;
   H[j*N+j]+=count*reg*(1+a*a+k*k)**2;
   for(let k=0;k<=j;k++){let x=H[j*N+k];for(let t=0;t<k;t++)x-=H[j*N+t]*H[k*N+t];H[j*N+k]=j===k?Math.sqrt(x):x/H[k*N+k];}
 }
 for(let i=0;i<N;i++){let x=rhs[i];for(let j=0;j<i;j++)x-=H[i*N+j]*rhs[j];rhs[i]=x/H[i*N+i];}
 for(let i=N-1;i>=0;i--){let x=rhs[i];for(let j=i+1;j<N;j++)x-=H[j*N+i]*rhs[j];rhs[i]=x/H[i*N+i];}
 return rhs;
}
function run(P,Q,c0,steps) {
 let c=Float64Array.from(c0),old=observe(P,c),check=observe(Q,c),history=[{old,check}];
 for(let it=0;it<steps;it++){
   const d=proposal(P,c,old,it%5,8e-5);let best=null;
   for(const a of [1,.5,.25,.10,.035,.012]){
     const cn=c.map((v,i)=>v+a*d[i]),o=observe(P,cn);
     if(!(o.K<2.606&&o.D<3.833&&o.gram<old.gram))continue;
     const q=observe(Q,cn);if(!(q.K<2.606&&q.D<3.833&&q.gram<check.gram))continue;
     if(!best||Math.max(o.gram,q.gram)<Math.max(best.o.gram,best.q.gram))best={cn,o,q,a};
   }
   if(!best)break;
   c=best.cn;old=best.o;check=best.q;
   history.push({old,check,scale:best.a});
 }
 return {c:[...c],history};
}
module.exports={setup,act,cart,column,observe,run,proposal};
