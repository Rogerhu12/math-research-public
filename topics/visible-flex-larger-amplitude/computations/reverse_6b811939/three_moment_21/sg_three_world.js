'use strict';
const T=require('../d2_sg_three_moment_waist'),S=require('./d2_sg_lightcone'),D=require('./ellipse_closed_xyz'),J=require('./d2_sg_closed');
const scale=.32,c=T.C/scale,r0=scale*T.R0,pi=Math.PI;
function tables(amplitude,N,width=.05){
 const G=T.createFamily(width),h=pi/(2*N),sig=[0],u=[0],yy=[0],zz=[0];
 function deriv(v){const rho=scale*G.density(v,amplitude);return [rho,Math.hypot(1,c*rho),-rho*Math.cos(v),-rho*Math.sin(v)];}
 function inc(a,b){const d=deriv(a),e=deriv((a+b)/2),f=deriv(b);return d.map((x,k)=>(b-a)*(x+4*e[k]+f[k])/6);}
 const arrays=[sig,u,yy,zz];
 for(let i=0;i<N;i++){const dx=inc(i*h,(i+1)*h);for(let k=0;k<4;k++)arrays[k].push(arrays[k][i]+dx[k]);}
 function invert(s,target,k){let a=0,b=N;while(b-a>1){const z=(a+b)>>1;if(s[z]<=target)a=z;else b=z;}
  const x=(target-s[a])/(s[b]-s[a]),x2=x*x,x3=x2*x,v=a*h,d=s[b]-s[a];
  const value=(2*x3-3*x2+1)*v+(x3-2*x2+x)*d/deriv(v)[k]+(-2*x3+3*x2)*(v+h)+(x3-x2)*d/deriv(v+h)[k];return [a,value];}
 function material(q){const [i,v]=invert(sig,q*r0,0),e=inc(i*h,v),rho=scale*G.density(v,amplitude);return [u[i]+e[1],[yy[i]+e[2],zz[i]+e[3]-zz[N],-Math.cos(v),-Math.sin(v),rho,1/rho]];}
 return {r0,mark:-zz[N]+yy[N],P:4*u[N],material,w0:ut=>{const v=invert(u,Math.max(0,Math.min(ut,u[N])),1)[1];return 2*Math.atan(1/(c*scale*G.density(v,amplitude)));}};
}
function provider(cfg){
 const table=tables(cfg.amplitude??0,cfg.native??16384,cfg.waistWidth??.05);
 function referenceWaist(Q,explicit=null){const rows=Array.from({length:Q+1},(_,i)=>{const [y,z,ty,tz,rho]=table.material(explicit?explicit[i]:pi*i/(2*Q))[1];return [[y,z],[r0*ty,r0*tz],[-r0*r0*tz/rho,r0*r0*ty/rho]];});return {radius:r0,rows};}
 return J.makeProvider({...cfg,waveC:c,mark:table.mark,referenceWaist},{provider:()=>table});
}
function run(cfg,x=null,log=()=>{}){const opt=provider(cfg),one=D.run(opt,x,log);return {cfg,x:one.x,hist:one.hist,audit:D.verify(one,cfg.auditN??310,cfg.auditQ??80)};}
module.exports={tables,provider,run};if(require.main===module){const fs=require('fs'),cfg=JSON.parse(process.argv[2]||'{}'),o=run(cfg,process.argv[4]?JSON.parse(fs.readFileSync(process.argv[4])).x:null,r=>console.log(JSON.stringify(r)));console.log(JSON.stringify(o.audit));if(process.argv[3])fs.writeFileSync(process.argv[3],JSON.stringify(o));}
