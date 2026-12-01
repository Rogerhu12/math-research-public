'use strict';
/* Compare directly differentiated positions with the integrated Gauss defect
   on the R395 inner wall. Both results are floating-point diagnostics. */
const {inner}=require('./3f95_short_waist_codazzi_moments.cjs');
function radial(t,y,u,amp){
  const b=inner(t), [alpha,f,ft]=b.metric,co=Math.cos(3*u),si=Math.sin(3*u);
  const l1=amp*16*t*t*(1-t)*(1-t),l=b.l+l1*co,l_u=-3*l1*si;
  const m=y[0]*si,m_u=3*y[0]*co,n=b.n+y[1]*co;
  const dy=y.map(()=>0);
  dy[0]=-3*alpha*l1/f-2*ft*y[0]/f;
  dy[1]=3*alpha*y[0]/f+ft*(l1-y[1])/f;
  for(let c=0;c<3;c++){
    const e=y[2+c],v=y[5+c],normal=y[8+c],eu=y[11+c],vu=y[14+c],nu=y[17+c];
    dy[2+c]=alpha*l*normal;
    dy[5+c]=alpha*m*normal;
    dy[8+c]=-alpha*(l*e+m*v);
    dy[11+c]=alpha*(l_u*normal+l*nu);
    dy[14+c]=alpha*(m_u*normal+m*nu);
    dy[17+c]=-alpha*(l_u*e+l*eu+m_u*v+m*vu);
    dy[20+c]=alpha*eu;
    dy[25+c]=alpha*e;
  }
  dy[23]=alpha*f*Math.abs(l*n-m*m-b.l*b.n);
  dy[24]=alpha*y[23];
  return dy;
}
function sample(y,t){
  const b=inner(t),f=b.metric[1],e=y.slice(2,5),v=y.slice(5,8),U=y.slice(20,23);
  const diff=U.map((a,i)=>a-f*v[i]);
  const H=Math.hypot(...diff);
  const E=e.reduce((s,a)=>s+a*a,0);
  const F=e.reduce((s,a,i)=>s+a*U[i],0)/f,G=U.reduce((s,a)=>s+a*a,0)/(f*f);
  return {e:Math.abs(E-1),H,gram:(Math.abs(E+G-2)+Math.hypot(E-G,2*F))/2,upper:2*y[24]/f+(y[24]/f)**2,gap:H-y[24]};
}
function go(amp,steps,count){
  const stats={E:0,gram:0,integral_upper:0,transport_excess:0,edgeHeight:0};
  for(let j=0;j<count;j++){
    const u=Math.PI*(j+.21)/(3*count),ct=Math.cos(u),st=Math.sin(u),r=inner(0).metric[1];
    let y=[0,0,0,0,-1,-st,ct,0,ct,st,0,0,0,0,-ct,-st,0,-st,ct,0,-r*st,r*ct,0,0,0,r*ct,r*st,0];
    const grid=Array.from({length:steps+1},(_,i)=>i/steps).concat([1-.045]).sort((a,b)=>a-b);
    for(let i=0;i+1<grid.length;i++){
      const t=grid[i],dt=grid[i+1]-t;
      const a=radial(t,y,u,amp);
      const b=radial(t+dt/2,y.map((v,k)=>v+dt*a[k]/2),u,amp);
      const c=radial(t+dt/2,y.map((v,k)=>v+dt*b[k]/2),u,amp);
      const d=radial(t+dt,y.map((v,k)=>v+dt*c[k]),u,amp);
      y=y.map((v,k)=>v+dt*(a[k]+2*b[k]+2*c[k]+d[k])/6);
      const z=sample(y,t+dt);
      stats.E=Math.max(stats.E,z.e);
      stats.gram=Math.max(stats.gram,z.gram);
      stats.integral_upper=Math.max(stats.integral_upper,z.upper);
      stats.transport_excess=Math.max(stats.transport_excess,z.gap);
    }
    stats.edgeHeight=Math.max(stats.edgeHeight,Math.abs(y[27]+1.25*(1-.045+2*.045**2/7)));
  }
  return stats;
}
module.exports={go};
if(require.main===module){
  const flat=go(0,480,3),bent=go(.24,480,37);
  if(flat.gram>2e-8||bent.transport_excess>1e-9||bent.gram>=bent.integral_upper)throw new Error(JSON.stringify({flat,bent}));
  console.log(JSON.stringify({flat,bent}));
}
