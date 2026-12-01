'use strict';

const parent=require('./3f95_short_waist_d2_periodic_cauchy_positions.cjs');
const dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0);
const length=a=>Math.hypot(...a);
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const unit=a=>a.map(x=>x/length(a));
function source(h,z,cosine,t) {
  const c=Math.cos(t),s=Math.sin(t);
  let h0=0,hd=0,r=0,rd=0,rdd=0;
  for(let j=0;j<h.length;j++){
    const k=2*(j+1),p=h[j],a=Math.cos(k*t),b=Math.sin(k*t);
    r+=p*a;rd-=k*p*b;rdd-=k*k*p*a;
    h0+=p*a/(1-k*k);hd-=k*p*b/(1-k*k);
  }
  const height=[0,0,0,0];
  for(let j=0;j<z.length;j++) {
    const k=2*j+1, a=k*t+(cosine?Math.PI/2:0);
    const sin=Math.sin(a),co=Math.cos(a);
    height[0]+=z[j]*sin;height[1]+=z[j]*k*co;
    height[2]-=z[j]*k*k*sin;height[3]-=z[j]*k*k*k*co;
  }
  return function curve(center) {
    const p=center+h0,rho=center+r, zz=height;
    const pos=[p*c-hd*s,p*s+hd*c,zz[0]],v=[-rho*s,rho*c,zz[1]];
    const a=[-rho*c-rd*s,-rho*s+rd*c,zz[2]];
    const d=[-(rdd-rho)*s-2*rd*c,(rdd-rho)*c-2*rd*s,zz[3]];
    const area=cross(v,a),speed=length(v),w=length(area);
    const T=unit(v),B=unit(area),normal=cross(B,T);
    return {pos,T,B,normal,speed,rho,curv:w/speed**3,tau:dot(area,d)/(w*w)};
  }
}
function inlet(h,z,cosine,n,metric,centerNodes=256) {
  const period=2*Math.PI;
  const angles=Array.from({length:centerNodes},(_,i)=>period*i/centerNodes);
  const table=angles.map(t=>source(h,z,cosine,t));
  let center=metric.f;
  for(let j=0;j<5;j++) {
    let speed=0,ds=0;
    for(const get of table){const v=get(center);speed+=v.speed;ds+=v.rho/v.speed}
    center-=(speed-metric.f*centerNodes)/ds;
  }
  const speeds=table.map(f=>f(center).speed);
  const coeff=[];
  // For a sine-only (or cosine-only) collection of odd vertical harmonics,
  // the positive speed is even with period pi. Retain all resolved modes.
  for(let k=2;k<centerNodes/2;k+=2){
    let c=0;for(let j=0;j<centerNodes;j++)c+=speeds[j]*Math.cos(k*angles[j]);
    coeff.push(2*c/centerNodes/k);
  }
  const rows=[];
  for(let j=0;j<n;j++){
    const u=period*j/n;
    let t=u;
    for(let i=0;i<8;i++) {
      let offset=0;for(let b=0;b<coeff.length;b++)offset+=coeff[b]*Math.sin(2*(b+1)*t);
      const speed=source(h,z,cosine,t)(center).speed;
      t-=(metric.f*(t-u)+offset)/speed;
    }
    rows.push(source(h,z,cosine,t)(center));
  }
  const axis=source(h,z,cosine,0)(center),quarter=source(h,z,cosine,Math.PI/2)(center);
  return {rows,center,delta:Math.abs(length(axis.pos)-length(quarter.pos))};
}
function solve({h=[.3,.055],z=[0,.01],cosine=false,angles=64,panels=160,delta=-.46,normNodes=256,onRow=null}) {
  if(!h.concat(z).every(Number.isFinite)||delta>=0||1+delta<=.045||angles%2||angles<16)throw Error('invalid input');
  const du=parent.derivative(angles),rate=parent.field(angles,du);
  const shoot=parent.inletShooting(4096),g=parent.metric(1,...shoot);
  const start=inlet(h,z,cosine,angles,g,normNodes);
  let state=new Float64Array(2+14*angles);
  state[0]=shoot[0];state[1]=shoot[1];
  for(let j=0;j<angles;j++){
    const a=start.rows[j],all=[-a.tau,a.curv,...a.pos,...a.B,...a.T,...a.normal];
    for(let i=0;i<14;i++)state[2+i*angles+j]=all[i];
  }
  let v=1,maxNorm=0,maxK=0,maxGram=0;
  let maxWhere=null;const levels=[];
  function save(j) {
    if(onRow)onRow({j,v,state,shooting:parent.metric(v,state[0],state[1])});
    for(let i=0;i<angles;i++){
      const v=[0,1,2].map(a=>state[2+(2+a)*angles+i]);maxNorm=Math.max(maxNorm,length(v));
    }
    if(j%Math.max(1,Math.floor(panels/48))===0||j===panels){
      const a=parent.observe(angles,v,state,du);levels.push(a);
      if(a.position_k>maxK)maxWhere=a.v;maxK=Math.max(maxK,a.position_k);
      maxGram=Math.max(maxGram,a.gram);
    }
  }
  save(0);
  for(let j=1;j<=panels;j++){
    const next=j===panels?1+delta:1+delta*j/panels;
    state=parent.rk(v,state,next-v,rate);v=next;save(j);
  }
  const diameter=2*maxNorm;
  return {h,z,cosine,angles,panels,delta,center:start.center,marks:start.delta,diameter,maxK,maxWhere,maxGram,
    KD:diameter*maxK,materialRatio:start.delta/diameter,levels};
}
if(require.main===module) {
  const options=process.argv[2]?JSON.parse(process.argv[2]):{};
  console.log(JSON.stringify(solve(options),null,2));
}
module.exports={solve,inlet,source};
