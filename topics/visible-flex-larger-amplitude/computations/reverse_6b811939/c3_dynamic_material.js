'use strict';
const {FFT}=require('./r389_receiver_core'),B=require('./c3_two_release_case'),S=require('./c3_frozen_arc_design'),X=require('./c3_two_collar'),Si=require('./c3_selected_case');
const dot=(x,y)=>x[0]*y[0]+x[1]*y[1]+x[2]*y[2],cross=(x,y)=>[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]];
function weights(x,Q){
 const xi=x*Q/(2*Math.PI),j=Math.round(xi),i=(j%Q+Q)%Q,v=new Float64Array(Q);
 if(Math.abs(xi-j)<4e-12){v[i]=1;return v;}
 let sum=0;for(let k=0;k<Q;k++){v[k]=(k%2?-1:1)/Math.tan(Math.PI*(xi-k)/Q);sum+=v[k];}
 for(let k=0;k<Q;k++)v[k]/=sum;return v;
}
function arc(Y,ft,angles){
 const Q=Y.length,op=(k,j)=>ft.op(Y.map(y=>y[k][j]),1),d=[0,1,2].map(j=>op(0,j)),e=[0,1,2].map(j=>op(1,j)),f=[0,1,2].map(j=>op(2,j)),dd=d.map(a=>ft.op(a,1)),v=[],vs=[],vss=[];
 for(let k=0;k<Q;k++){const a=d.map(x=>x[k]),b=e.map(x=>x[k]),c=f.map(x=>x[k]),l=Math.hypot(...a),ls=dot(a,b)/l;v[k]=l;vs[k]=ls;vss[k]=(dot(b,b)-ls*ls+dot(a,c))/l;}
 const avg=a=>a.reduce((s,x)=>s+x,0)/Q,R=avg(v),Rs=avg(vs),Rss=avg(vss),u=v.map(x=>x/R),uq=ft.op(u,1),us=vs.map((x,i)=>(x-Rs*u[i])/R),uss=vss.map((x,i)=>(x-Rss*u[i]-2*Rs*us[i])/R),pr=a=>{const x=ft.op(a,-1);return x.map(v=>v-x[0]);},P=pr(u.map(x=>x-1)),Ps=pr(us),Pss=pr(uss),T=angles.map((a,i)=>a+P[i]);T.push(2*Math.PI);
 const out=[],Y1=Array.from({length:3},(_,b)=>Array.from({length:3},(_,j)=>Y.map(y=>y[b][j])));let prev=0,err=0,min=Infinity;
 for(const t of angles){while(T[prev+1]<t&&prev<Q-1)prev++;const lo=angles[prev],hi=2*Math.PI*(prev+1)/Q;let x=lo+(hi-lo)*(t-T[prev])/(T[prev+1]-T[prev]),w;
 const evalWith=(w,a)=>{let s=0;for(let j=0;j<Q;j++)s+=w[j]*a[j];return s;};
 for(let i=0;i<4;i++){w=weights(x,Q);const g=x+evalWith(w,P)-t;if(Math.abs(g)<6e-15)break;x=Math.max(lo,Math.min(hi,x-g/evalWith(w,u)));}
 w=weights(x,Q);const at=a=>evalWith(w,a),pq=at(u),qs=-at(Ps)/pq,qss=-(at(Pss)+2*at(us)*qs+at(uq)*qs*qs)/pq;min=Math.min(min,pq);err=Math.max(err,Math.abs(x+at(P)-t));
 out.push([Y1[0].map(at),Y1[1].map((a,j)=>at(a)+qs*at(d[j])),Y1[2].map((a,j)=>at(a)+2*qs*at(e[j])+qs*qs*at(dd[j])+qss*at(d[j]))]);}
 return {out,R,err,min};
}
function data(get,read,o,portion){
 const Q=o.Q,ft=new FFT(Q),angle=Array.from({length:Q},(_,j)=>2*Math.PI*j/Q),j=get('joint'),g=get('target'),prior=get('weak').z,seed=get('peak'),b=get('both').z,sel=get('selected').z,
 M=X.make(read,g,seed,prior,B.opts.south,B.opts.cut,B.opts.K,!!o.knots).prep(j.x,j,read,o),L=M.rows.at(-1).s,pa=M.model.apply(b),pb=S.controls(L,Si.options.k,Si.options.j).apply(sel);
 // A material shift h over the spatial threefold orbit has the same local-frame
 // values as any shift h+2pi*k/3. Use an exact integer mesh shift when possible.
 let shift=null;for(let k=0;k<Q;k++)if(Math.abs(3*k/Q-portion/2-Math.round(3*k/Q-portion/2))<1e-12){shift=k;break;}
 if(shift===null)throw Error('phase unavailable on this grid');const off=2*Math.PI*shift/Q,ca=Math.cos(off),sa=Math.sin(off),rotate=(t,v)=>[Math.cos(t)*v[0]+Math.sin(t)*v[1],-Math.sin(t)*v[0]+Math.cos(t)*v[1],v[2]];
 let inv=0,pq=Infinity,circle=0,minDet=Infinity;
 for(const r of M.rows){
  const Y=r.y.map(w=>w.map(x=>x.slice()));pa(r.s,L,angle,Y);pb(r.s,L,angle,Y);const a=arc(Y,ft,angle);inv=Math.max(inv,a.err);pq=Math.min(pq,a.min);
  const yy=a.out,d=[0,1,2].map(j=>ft.op(yy.map(y=>y[0][j]),1)),sq=[0,1,2].map(j=>ft.op(yy.map(y=>y[1][j]),1)),dd=d.map(x=>ft.op(x,1)),rows=yy.map((y,j)=>{
   const jets=[y[1],d.map(v=>v[j]),y[2],sq.map(v=>v[j]),dd.map(v=>v[j])], [U,V,S,B,C]=jets,n=cross(U,V),det=dot(n,n),Kg=(dot(n,S)*dot(n,C)-dot(n,B)**2)/det**2;
   circle=Math.max(circle,Math.abs(Math.hypot(...V)/a.R-1));minDet=Math.min(minDet,det);
   return {jets:jets.map(v=>rotate(angle[j],v)),I:[dot(U,U),dot(U,V),dot(V,V),det],Kg};
  });
  r.e=rows.map((v,j)=>({base:rows[(shift+j)%Q].jets,I:v.I,Kg:v.Kg,w:1/Q,ds:0,dq:1}));
  r.y=yy.map((v,j)=>yy[(shift+j)%Q].map(x=>[ca*x[0]+sa*x[1],-sa*x[0]+ca*x[1],x[2]]));r.rad=[];
 }
 return {M,shift,off,angle,arcCheck:{inverse:inv,pq,circle,minDet},L};
}
module.exports={arc,data};
