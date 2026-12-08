'use strict';
const {FFT}=require('./r389_receiver_core'),P=require('./threefold_receiver_north');
function cap(C,b0,S,q,steps,visit){const A=P.scalar({C,b0,S,radial:2*steps}),h=S/steps,ft=new FFT(q),rays=Array.from({length:q},(_,j)=>j*2*Math.PI/q),ys=rays.map(a=>[0,0,0,Math.cos(a),Math.sin(a),0,-Math.sin(a),Math.cos(a),0,0,0,1]);
 function rhs(y,ii){const d=new Float64Array(12);for(let k=0;k<3;k++){
 d[k]=y[3+k];d[3+k]=ii[0]*y[9+k];d[6+k]=ii[1]*y[9+k];d[9+k]=-ii[0]*y[3+k]-ii[1]*y[6+k];}return d;}
 visit([0,0,0],[0,0,-1]);
 for(let i=0;i<=steps;i++){
 if(i){const dq=[0,1,2].map(k=>ft.op(ys.map(y=>y[k]),1));for(let k=0;k<q;k++){const y=ys[k],u=y.slice(3,6),v=dq.map(x=>x[k]),n=[u[2]*v[1]-u[1]*v[2],u[0]*v[2]-u[2]*v[0],u[1]*v[0]-u[0]*v[1]],l=Math.hypot(...n);
 visit(y.slice(0,3),n.map(a=>a/l));}}
 if(i===steps)break;const a=A.rows[2*i],m=A.rows[2*i+1],b=A.rows[2*i+2];
 for(let k=0;k<q;k++){const y=ys[k],fn=z=>A.A.coeff(z,rays[k]),v0=rhs(y,fn(a)),v1=rhs(y.map((v,n)=>v+h*v0[n]/2),fn(m)),v2=rhs(y.map((v,n)=>v+h*v1[n]/2),fn(m)),v3=rhs(y.map((v,n)=>v+h*v2[n]),fn(b));ys[k]=y.map((v,n)=>v+h*(v0[n]+2*v1[n]+2*v2[n]+v3[n])/6);}
 }}
function prices(rows,tau){let lo=-Infinity,hi=Infinity;for(const [v,k] of rows){if(k>1e-12)hi=Math.min(hi,(v-tau)/k);else if(k< -1e-12)lo=Math.max(lo,(v-tau)/k);else if(v<tau)return {lo:1,hi:0};}return {lo,hi};}
function whole(rows,C,D){const tau=.1*D,intersection=prices(rows,tau);let l=-D,r=D;for(let i=0;i<46;i++){let m=(l+r)/2,p=prices(rows,m);if(p.lo<=p.hi)l=m;else r=m;}const t=prices(rows,l);return {D,C,tau,curvatureRadius:1/C,sampleSupport:l,optCenter:(t.lo+t.hi)/2,centerInterval:intersection,points:rows.length};}
module.exports={cap,prices,whole};
