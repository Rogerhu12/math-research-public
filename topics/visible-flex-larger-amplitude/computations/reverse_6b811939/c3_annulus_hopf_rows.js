'use strict';
// Unknowns are independent real H harmonics and both signs of the Hopf field
// at every interior meridian node. The linearized Gauss rows are local.
// The integrated Codazzi relations couple adjacent nodes even at K=0.
// Both true cap traces are clamped. Six relative pose rows are a rank-six update.
const E=require('./c3_annulus_deformation_case'),F=require('./c3_frozen_arc_refine');
const dot=(a,b)=>a.reduce((s,x,j)=>s+x*b[j],0),add=(a,b,f=1)=>a.map((v,j)=>v+f*b[j]),mul=(a,f)=>a.map(v=>v*f),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
function subsample(w,ds=1,dq=1){if(w.N%ds||w.Q%dq)throw Error('integer grid divisor');const g={...w,N:w.N/ds,Q:w.Q/dq,t:w.t.filter((_,i)=>i%ds===0),meridian:w.meridian.filter((_,i)=>i%ds===0)},cut=x=>x.filter((_,i)=>i%ds===0).map(r=>Object.values(r).filter((_,j)=>j%dq===0));for(const k of ['A','At','Aq','H','P'])g[k]=cut(w[k]);if(w.material)g.material=Object.fromEntries(Object.entries(w.material).map(([k,v])=>[k,cut(v)]));return g;}
function bandFactor(a,regularize){const n=a.length,b=a[0].length-1,L=a.map(r=>new Float64Array(b+1));for(let i=0;i<n;i++)for(let j=Math.max(0,i-b);j<=i;j++){let v=a[i][i-j]+(j===i?regularize*(1+a[i][0]):0);for(let k=Math.max(0,i-b);k<j;k++)v-=L[i][i-k]*L[j][j-k];if(i===j){if(!(v>0))throw Error('nonpositive band pivot');L[i][0]=Math.sqrt(v);}else L[i][i-j]=v/L[j][0];}
 return u=>{let x=Float64Array.from(u);for(let i=0;i<n;i++){let v=x[i];for(let j=Math.max(0,i-b);j<i;j++)v-=L[i][i-j]*x[j];x[i]=v/L[i][0];}for(let i=n-1;i>=0;i--){let v=x[i];for(let j=i+1;j<=Math.min(n-1,i+b);j++)v-=L[j][j-i]*x[j];x[i]=v/L[i][0];}return x;};}
function solve(w,options={},first=null,boundary=E.cap){
 const {order=1,J=7,Jh=6,cw=5,poseW=2,prior=.0005,south=1,north=1}=options,N=w.N,Q=w.Q,S=N+1,odd=order===1,harm=Array.from({length:Jh+(odd?0:1)},(_,j)=>j+(odd?1:0)),modes=Array.from({length:2*J+1},(_,j)=>j-J),hc=harm.length,d=hc+modes.length,unk=(N-1)*d,dt=w.T/N;
 const trig=(j,l)=>[Math.cos(2*Math.PI*j*l/Q),Math.sin(2*Math.PI*j*l/Q)],hs=harm.map(l=>Array.from({length:Q},(_,j)=>trig(j,l)[odd?1:0])),cs=modes.map(m=>Array.from({length:Q},(_,j)=>trig(j,m))),np=i=>i===0||i===N,edges=[0,N].map((i,a)=>{const b=boundary(w,i,order),rr=(a?north:south)**order;return {...b,H:mul(b.H,rr),P:b.P.map(v=>mul(v,rr)),omega:mul(b.omega,rr),omega2:mul(b.omega2,rr),x1:mul(b.x1,rr),x2:mul(b.x2,rr)};});
 const edgeValues=edges.map(b=>[...hs.map((v,j)=>dot(v,b.H)*(harm[j]?2:1)/Q),...cs.map(c=>b.P.reduce((s,p,j)=>s+(odd?p[1]*c[j][0]-p[0]*c[j][1]:p[0]*c[j][0]+p[1]*c[j][1]),0)/Q)]);
 const band=Array.from({length:unk},()=>new Float64Array(2*d)),rhs=new Float64Array(unk),ids=i=>Array.from({length:d},(_,k)=>(i-1)*d+k);
 function row(i,x,k,y,value,wt){const ix=[],co=[];for(const [t,r] of [[i,x],[k,y]])if(r){if(np(t))value-=dot(r,edgeValues[t?1:0]);else for(let j=0;j<d;j++)if(r[j]){ix.push((t-1)*d+j);co.push(r[j]);}}for(let j=0;j<ix.length;j++){const v=ix[j],a=wt*co[j];rhs[v]+=a*value;for(let l=0;l<=j;l++){const p=ix[l];band[Math.max(p,v)][Math.abs(p-v)]+=a*co[l];}}}
 const tr=Array.from({length:S},(_,i)=>{const B=[],T=[];for(let m=0;m<modes.length;m++){const a=[],b=[];for(let j=0;j<hc;j++){let v=0,z=0;for(let k=0;k<Q;k++){const [c,s]=cs[m][k],f=hs[j][k]/Q;v+=f*w.A[i][k]*(odd?-s:c);z+=.5*f*(odd?w.At[i][k]*s+w.Aq[i][k]*c:-w.At[i][k]*c+w.Aq[i][k]*s);}a.push(v);b.push(3*modes[m]*v+z);}B.push(a);T.push(b);}return {B,T};});
 const vpose=Array.from({length:7},()=>new Float64Array(unk)),e0=edges[0],eN=edges[1],Xend=w.meridian[N].X,Xstart=w.meridian[0].X,om0=odd?e0.omega:e0.omega2,x0=odd?e0.x1:e0.x2,omN=odd?eN.omega:eN.omega2,xN=odd?eN.x1:eN.x2;
 const want=[...add(omN,om0,-1),...add(add(xN,x0,-1),cross(om0,add(Xend,Xstart,-1)),-1),0];
 for(let i=0;i<=N;i++){const wt=(np(i)?.5:1)/N,df=wt*w.T,z=w.meridian[i],deltaX=add(Xend,z.X,-1);
  for(let q=0;q<Q;q++){const a=w.A[i][q],h=w.H[i][q],[u,v]=w.P[i][q],ls=[...hs.map(f=>2*h*f[q]),...cs.map(c=>-8*(odd?-u*c[q][1]+v*c[q][0]:u*c[q][0]+v*c[q][1])/(a*a))],fr=odd?0:first.H[i][q]**2-4*dot(first.P[i][q],first.P[i][q])/(a*a);row(i,ls,0,null,-fr,wt/Q);}
  const spin=Array.from({length:d},(_,k)=>{const H=k<hc?hs[k][0]:0,re=(!odd&&k>=hc)?1:0,im=(odd&&k>=hc)?1:0,a=w.A[i][0];return add(mul(z.Ft,-2*im/a),z.Fq,-H-2*re/a);});
  if(!odd){const b=mul(cross(first.omega[i],first.acc[i]),.5),v=add(cross(b,deltaX),mul(cross(first.omega[i],cross(first.omega[i],z.Ft)),.5));for(let k=0;k<6;k++)want[k]-=df*(k<3?b[k]:v[k-3]);}
  for(let j=0;j<d;j++){const b=spin[j],v=[...b,...cross(b,deltaX),j<hc?dot(hs[j],w.A[i])/Q:0];for(let k=0;k<7;k++)if(np(i))want[k]-=df*v[k]*edgeValues[i?1:0][j];else vpose[k][(i-1)*d+j]=df*v[k];}
 }
 for(let i=0;i<N;i++){for(let m=0;m<modes.length;m++){const k=3*modes[m],f=k>0?i+1:i,t=k>0?i:i+1,sg=k>0?-1:1,z=Math.abs(k)*dt,e=Math.exp(-z),lo=z<1e-4?dt*(.5-z/3+z*z/8):dt*(1-(z+1)*e)/(z*z),hi=z<1e-4?dt*(.5-z/6+z*z/24):dt*(z+Math.expm1(-z))/(z*z);
   const a=Array(d).fill(0),b=a.slice();for(let j=0;j<hc;j++){a[j]=-.5*tr[t].B[m][j]-sg*hi*tr[t].T[m][j];b[j]=.5*e*tr[f].B[m][j]-sg*lo*tr[f].T[m][j];}a[hc+m]=1;b[hc+m]=-e;row(t,a,f,b,0,cw*cw/(N*dt*dt));}
  if(prior)for(let j=0;j<hc;j++){const a=Array(d).fill(0),b=a.slice();a[j]=1;b[j]=-1;row(i,a,i+1,b,0,prior**2/(N*dt*dt));}
 }
 const apply=bandFactor(band,1e-11),v=apply(rhs),wgt=vpose.map((_,j)=>j===6?2:poseW),C=vpose.map((c,j)=>c.map(x=>x*wgt[j])),Y=C.map(apply),P=C.map((c,i)=>Y.map((y,j)=>j<=i?dot(c,y)+(i===j):0)),b=want.map((v0,i)=>v0*wgt[i]-dot(C[i],v)),sol=F.factor(P,6,1e-12)(b);for(let i=0;i<unk;i++)for(let k=0;k<7;k++)v[i]+=Y[k][i]*sol[k];
 const values=Array.from({length:S},(_,i)=>np(i)?edgeValues[i?1:0]:Array.from(v.slice((i-1)*d,i*d))),H=values.map(row=>Array.from({length:Q},(_,q)=>hs.reduce((s,h,j)=>s+h[q]*row[j],0))),Pfield=values.map(row=>Array.from({length:Q},(_,q)=>cs.reduce((v,c,j)=>add(v,odd?[-c[q][1],c[q][0]]:c[q],row[hc+j]),[0,0])));
 const md=E.moduleOf(w,J,order,first,(_,i)=>edges[i?1:0]),actual=md.residual(H);let gap=0;for(let i=0;i<S;i++)for(let j=0;j<Q;j++)gap=Math.max(gap,Math.hypot(...add(Pfield[i][j],actual.P[i][j],-1)));
 return {values,H,field:actual,result:{N,Q,J,Jh,variables:unk,prior,cw,poseW,south,north,integratedCheck:actual.summary,maxProjectedHopfGap:gap,maxH:Math.max(...H.map(r=>Math.max(...r.map(Math.abs))))}};
}
module.exports={solve,subsample};
