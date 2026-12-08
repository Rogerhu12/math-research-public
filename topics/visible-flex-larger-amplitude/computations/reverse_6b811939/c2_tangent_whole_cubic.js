'use strict';
const Meridian=require('./c2_tangent_meridian'),Quad=require('./c2_tangent_second_transfer'),Robin=require('./c2_tangent_robin'),Seed=require('./c2_tangent_physical_return');
function rk4(rhs,t,y,h){const shift=(v,a)=>y.map((e,i)=>e+a*v[i]);const a=rhs(t,y),b=rhs(t+h/2,shift(a,h/2)),c=rhs(t+h/2,shift(b,h/2)),d=rhs(t+h,shift(c,h));return y.map((e,i)=>e+h*(a[i]+2*b[i]+2*c[i]+d[i])/6);}
function force(r,rp,v,B,V,C,D){
 const Z=(r*V+3*rp*B)/2,Zp=2*rp*V,A=(4*Z**2+9*B**2)/(4*r),Ap=(8*Z*Zp+18*B*V)/(4*r)-A*rp/r;
 const P=A-4*C,Pp=Ap-4*D,ell=Z*Zp+3*B*V,W=(r*D-ell+15*rp*C-4*rp*A)/4;
 const Wp=-rp*Pp-(Zp**2+3*V**2)/4,Wm=rp*Ap-(Zp**2+5*V**2)/4;
 const A3=-(8*Z*W-3*B*(4*P+C))/(2*r);
 const D3=Zp*Wm+2*V*Ap+(Zp*Wp-2*V*Pp+V*D)/2;
 const L3=2*Zp*W-V*(4*P+C)+1.5*V*A+2*Z*(Wm-Wp/2)+3*B*(Ap+Pp/2);
 return 2*v*B*A3-2*B*D3/r+(rp*B/(r*r)-V/r)*L3;
}
function capData(u,k,steps){const u0=u*1e-4,t0=Math.log(u0),dt=Math.log(u/u0)/(2*steps);let y=[1,0],points=[];function shape(t){const x=Math.exp(t),a=x*x,s=Math.sqrt(1-2*a),r=2*x*(1-a)/k,zu=-4*x*s/k,rp=(2-6*a)/(k*zu),alpha=1-2*a/(1-2*a),beta=(-6*a-alpha*(1-3*a))/(1-a);return {x,s,r,zu,rp,alpha,beta,v:beta/(x*x*zu*zu)};}
 const rhs=(t,y)=>{const {alpha,beta}=shape(t);return [y[1],-(9-alpha)*y[1]-(20-5*alpha+15*beta)*y[0]];};
 for(let i=0;i<=2*steps;i++){const t=t0+i*dt,f=shape(t),x=f.x;points.push({...f,H:x**5*y[0],D:x**4*(5*y[0]+y[1])/f.zu});if(i<2*steps)y=rk4(rhs,t,y,dt);}return {points,dt};}
function transfer(p,N=96){const m=Meridian.make(p),w=m.p,u=w.u,k=2*u*(1-u*u)/w.rb,sw=w.swing===undefined?.51:w.swing,cap=capData(u,k,N),end=cap.points.at(-1);
 const dt=1/(2*N),points=[];let y=[-w.rw*sw/3,0,w.rw*sw*sw/15,0,-w.rw/15,0];
 function shape(x){const f=m.ref(x),c=Math.cos(f.theta),r=f.R,rp=-Math.tan(f.theta),v=-f.curvature/(r*c**3),dz=w.W*c;return {r,rp,v,dz};}
 function rhs(x,y){const {r,rp,v,dz}=shape(x),Z=(r*y[1]+3*rp*y[0])/2;return [y[1],-3*v*y[0],y[3],-15*v*y[2]+4*v*Z*y[1],y[5],-15*v*y[4]].map(v=>v*dz);}
 for(let i=0;i<=2*N;i++){const x=i*dt;points.push({...shape(x),y});if(i<2*N)y=rk4(rhs,x,y,dt);}
 const [B,V,Q,D,J,Jp]=y,ell=-3*k*B/(4*u**3),c0=2*u**3*ell**2/(3*k),d0=-u*ell**2/(2*end.s),det=Jp*end.H-J*end.D;
 if(Math.abs(det)<1e-15)throw Error('resonant fourth mode');const four=((Q-c0)*end.D-(D-d0)*end.H)/det,capAmp=(Jp*(Q-c0)-J*(D-d0))/det;
 let collar=0,polar=0;const weight=i=>i===0||i===2*N?1:i%2?4:2;for(let i=0;i<=2*N;i++){const {r,rp,v,dz,y}=points[i];collar+=weight(i)*dt*dz/3*force(r,rp,v,y[0],y[1],y[2]+four*y[4],y[3]+four*y[5]);const a=cap.points[i],x=a.x;polar+=weight(i)*cap.dt*(-x*a.zu)/3*force(a.r,a.rp,a.v,-4*x**3*ell/(3*k),x*ell/a.s,2*x**3*ell**2/(3*k)+capAmp*a.H,-x*ell**2/(2*a.s)+capAmp*a.D);}
 return {cost:collar+polar,collar,polar,first:V-u*ell/end.s,ell,four,capAmp,det,second:[Q+J*four-c0-end.H*capAmp,D+Jp*four-d0-end.D*capAmp]};}
function search({seed=172981,count=1350,N=48,save=10}={}){const pool=Quad.search({seed,count,N:52,keepAll:true}),rows=[];for(const b of (pool.all||pool.best)){try{const raw=Quad.branch(b.p,96),r=transfer(raw.p,N),geom=Robin.transfer(raw.p,96);rows.push({i:b.i,p:raw.p,geom:{CD:geom.refCD,D:geom.ref2R,support:geom.support},...r});}catch{}}const sign=a=>rows.filter(x=>a*x.cost>0).sort((a,b)=>Math.abs(a.cost)-Math.abs(b.cost));return {seed,count,N,qualified:pool.adopt,evaluated:rows.length,positive:sign(1).length,negative:sign(-1).length,smallPositive:sign(1).slice(0,save),smallNegative:sign(-1).slice(0,save)};}
function run(){const g=Seed.shootLine(Seed.seed0).p;return {checks:[48,96,192,384].map(N=>({N,...transfer(g,N)})),scan:search()};}if(require.main===module)console.log(JSON.stringify(run()));module.exports={capData,force,transfer,search,run};