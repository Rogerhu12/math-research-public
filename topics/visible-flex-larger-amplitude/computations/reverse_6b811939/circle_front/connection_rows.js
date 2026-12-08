'use strict';
const J=require('./joint_ray_world');
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
function targets(a,g){const [X,u,v,A,B,C]=a,h=g.A,k=g.rp/(h*g.r);return [dot(u,A)/h**3-g.logAp/h,dot(v,A)/h**2,dot(u,B)/h**2,dot(v,B)/h-k,dot(u,C)/h+k,dot(v,C)];}
function jac(a,b,z,d,e,r,h){const [v,w,x]=b,[X,U,V,A,B,C]=a;return [(d*dot(v,A)+e*dot(U,v))/h**3,(z/r*dot(w,A)+e*dot(V,v))/h**2,(d*dot(v,B)+d/r*dot(U,w))/h**2,(z/r*dot(w,B)+d/r*dot(V,w))/h,(d*dot(v,C)+z/(r*r)*dot(U,x))/h,z/r*dot(w,C)+z/(r*r)*dot(V,x)];}
function evaluator(geo,observed=null){return (data,x,needs,options)=>{const n=data.nb,H=needs?new Float64Array(n*n):null,b=needs?new Float64Array(n):null,out=options.observe;let jrow=0,cost=0,peak=[0],squares=0,area=0;
 const o=J.evalWorld(data,x,needs,{...options,observe(t,r,rows,E,G){const g=data.gs[jrow++],h=g.radialMetric.A,kg={...g.radialMetric,r};if(out)out(t,r,rows,E,G);
   const rs=g.rs,ff=data.ff,ids=rs.flatMap(([i])=>Array.from({length:ff-2},(_,j)=>i*ff+j));for(let i=0;i<rows.length;i++){const actual=rows[i],jet=actual.a,eq=targets(jet,kg),q=2*Math.PI*i/data.Q,wt=g.ds*r*g.pts[i].w,lambda=options.connection||0;
     for(let z=0;z<6;z++)if(Math.abs(eq[z])>peak[0])peak=[Math.abs(eq[z]),t,q,z,eq[z]];const er=eq.reduce((a,b)=>a+b*b,0);cost+=wt*lambda*er;squares+=wt*er;area+=wt;
     if(needs&&lambda&&ids.length){const cols=rs.flatMap(([idx,f,df,ddf])=>g.pts[i].basis.slice(0,ff-2).map(B=>jac(jet,B,f,df,ddf,r,h)));
      for(let u=0;u<ids.length;u++){const I=ids[u],x=cols[u],w=wt*lambda;b[I]-=w*(x[0]*eq[0]+x[1]*eq[1]+x[2]*eq[2]+x[3]*eq[3]+x[4]*eq[4]+x[5]*eq[5]);
       for(let j=0;j<=u;j++){const y=cols[j];H[I*n+ids[j]]+=w*(x[0]*y[0]+x[1]*y[1]+x[2]*y[2]+x[3]*y[3]+x[4]*y[4]+x[5]*y[5]);}}}
   }}});
 if(needs)for(let i=0;i<n;i++){if(i%data.ff>=data.ff-2){o.b[i]=0;for(let j=0;j<n;j++){o.H[i*n+j]=0;o.H[j*n+i]=0;}for(const z of o.rankRows)z[1][i]=0;continue;}o.b[i]+=b[i];for(let j=0;j<=i;j++)o.H[i*n+j]+=H[i*n+j];}
 o.obj+=cost/o.mass;o.metrics.connectionPeak=peak;o.metrics.connectionRms=Math.sqrt(squares/(6*area));return o;};}
module.exports={evaluator,targets,jac};
