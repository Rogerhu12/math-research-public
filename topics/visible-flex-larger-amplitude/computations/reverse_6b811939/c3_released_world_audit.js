'use strict';
const G=require('./c3_released_gauss_shape'),P=require('./c3_polar_support'),N=require('./threefold_receiver_north'),E=require('./c3_finite_fermi'),D=require('./c3_active_cold'),C=require('./c3_cap_height_band'),{FFT}=require('./r389_receiver_core');
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),cross=(u,v)=>[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]],mul=(v,x)=>v.map(y=>y*x);
function audit(x,y,seed,g,z,read,o){
 const M=G.make(read,g,seed,o.cut,o.K,true).prep(x,y,read,o),q=o.Q,ang=Array.from({length:q},(_,i)=>2*Math.PI*i/q),L=M.rows.at(-1).s,field=M.model.apply(z),pts=[],norm=[],rows=[],mt=[],ft=new FFT(q);let Cmax=0,mark=0,where=null;
 function visit(x,n){norm.push([dot(x,n),n[2]]);}
 function add(xx){const a=xx[0],b=xx[q/2],dz=a[2]-b[2],v=Math.hypot(a[0]+b[0],dz),m=.5*(a[2]+b[2]);mark=Math.max(mark,-a[0]*b[0]>=dz*dz/2&&Math.SQRT2*Math.max(Math.abs(m),Math.abs(C.input.H-m))>2*v?v:Math.abs(a[0]+b[0]));pts.push(...xx);}
 for(const [sgn,pr] of [[1,[C.input.N[0],C.input.N[1],o.cut]],[-1,C.input.S]]){
 const [co,b0,S]=pr,la=sgn>0?1:C.input.lambda,Z=sgn>0?0:C.input.H,world=v=>[la*v[0],la*v[1],Z+sgn*la*v[2]],r=N.run({C:co,b0,S,Q:q,steps:o.steps,cloud:true,meshRings:o.cloudRings||70});Cmax=Math.max(Cmax,r.actualC/la);for(const xx of r.cloud)add(xx.map(world));
 P.cap(co,b0,S,q,o.steps,(v,n)=>visit(world(v),[n[0],n[1],sgn*n[2]]));}
 const old=M.rows[0].s,threshold=L/(o.cloudRings||70),snap=z=>z.map(v=>v.map(u=>u.slice()));let prev=-10;
 for(let i=0;i<M.rows.length;i++){
 const a=M.rows[i],Y=snap(a.y);field(a.s,L,ang,Y);rows.push({s:a.s,w:Y});const p=[0,1,2].map(k=>ft.op(Y.map(v=>v[0][k]),1)),b=[0,1,2].map(k=>ft.op(Y.map(v=>v[1][k]),1)),c=p.map(x=>ft.op(x,1));
 for(let j=0;j<q;j++){const [X,U,l]=Y[j],V=p.map(v=>v[j]),B=b.map(v=>v[j]),D=c.map(v=>v[j]),N0=cross(U,V),det=dot(N0,N0),nu=mul(N0,1/Math.sqrt(det)),e=dot(U,U),f=dot(U,V),G=dot(V,V),ll=dot(l,nu),mm=dot(B,nu),nn=dot(D,nu),h=(G*ll+e*nn-2*f*mm)/(2*det),C=Math.abs(h)+Math.sqrt(Math.max(0,h*h-(ll*nn-mm*mm)/det));if(C>Cmax){Cmax=C;where=[a.s,j,q];}visit(X,nu);}
 if(a.s-prev>=threshold||i===M.rows.length-1){add(Y.map(v=>v[0]));prev=a.s;}
 let A1=0,B1=0,ap=a.g0.a1,bp=a.g0.b1,bpp=a.g0.b2;
 for(const [st,f,df,dd] of a.rad){const u=z[st+M.model.d-2],v=z[st+M.model.d-1];A1+=f*u;B1+=f*v;ap+=df*u;bp+=df*v;bpp+=dd*v;}
 const A=a.g0.A*Math.exp(A1),B=a.g0.B*Math.exp(B1),K=-(.5*bpp+.25*bp*(bp-ap))/A;mt.push({s:a.s,h:Math.sqrt(A),r:Math.sqrt(B),p:.5*Math.sqrt(B/A)*bp,K});}
 const box=D.diameter(pts),Cval=10/box.D,ray=E.solve(rows,q,o.rays||32,o.raySteps||180);delete ray.outputs;
 const compute=(pr,sgn,lambda)=>{const [C,b0,S]=pr,r=N.scalar({C,b0,S,radial:2048}).rows.at(-1);return [r.r**2*lambda*r.a*(1+sgn*r.g),r.r**2*lambda*r.a*(1-sgn*r.g)];},s=compute(C.input.S,1,C.input.lambda),n=compute([C.input.N[0],C.input.N[1],o.cut],-1,1),ws=[],tau=[0];
 for(let i=1;i<mt.length;i++){const a=mt[i-1],b=mt[i],ds=b.s-a.s;tau[i]=tau[i-1]+ds*.5*(a.h/a.r+b.h/b.r);}
 const T=tau.at(-1),rhs=[Math.exp(-3*T)*n[0]-s[0],n[1]-Math.exp(-3*T)*s[1]];let invalidK=0;
 for(let i=0;i<mt.length;i++){const a=mt[i],h=.5*(mt[Math.min(i+1,mt.length-1)].s-mt[Math.max(0,i-1)].s),U=(Cval*Cval+a.K)/(2*Cval),v=a.K>0?2*(U-Math.sqrt(a.K))/Math.PI:4*U/Math.PI,w=2*h*a.h*a.r*v;if(Math.abs(a.K)>Cval*Cval)invalidK++;ws.push([w*(a.p-3)*Math.exp(-3*tau[i]),w*(a.p+3)*Math.exp(-3*(T-tau[i]))]);}
 let ratio=0,at=null;for(let j=0;j<720;j++){const u=Math.cos(Math.PI*j/720),v=Math.sin(Math.PI*j/720),demand=Math.abs(rhs[0]*u+rhs[1]*v),cap=ws.reduce((s,p)=>s+Math.abs(p[0]*u+p[1]*v),0);if(demand/cap>ratio){ratio=demand/cap;at=[j,720,demand,cap];}}
 const e=M.evaluate(z);delete e.H;delete e.b;return {metric:e,C:Cmax,where,D:box.D,CD:Cmax*box.D,seven:mark,ratio:mark/box.D,diameterPair:box.witness,cloud:box.n,support:P.whole(norm,Cmax,box.D),fermi:ray,moment:{ratio,at,T,invalidK}};
}module.exports={audit};