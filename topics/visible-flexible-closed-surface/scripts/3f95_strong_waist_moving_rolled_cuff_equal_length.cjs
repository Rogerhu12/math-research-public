'use strict';
// Numerical quadrature for the explicit, equal-length rolled-cuff motion.
// The exact definitions use the integrals and the local implicit root.
const A=1/64,R=51/50,left=1/5,right=41/50,pi=Math.PI,n=4;
function jet(v,d=0){return [v,d,0,0]}
function add(a,b){return a.map((v,i)=>v+b[i])}
function scale(a,k){return a.map(x=>k*x)}
function mul(a,b){return a.map((_,i)=>{let x=0;for(let j=0;j<=i;j++)x+=a[j]*b[i-j];return x})}
function inv(a){const b=jet(1/a[0]);for(let i=1;i<n;i++){let x=0;for(let j=1;j<=i;j++)x+=a[j]*b[i-j];b[i]=-x/a[0]}return b}
function root(a){const b=jet(Math.sqrt(a[0]));for(let i=1;i<n;i++){let z=0;for(let k=1;k<i;k++)z+=b[k]*b[i-k];b[i]=(a[i]-z)/(2*b[0])}return b}
function trig(a){const s=jet(Math.sin(a[0])),c=jet(Math.cos(a[0]));for(let i=1;i<n;i++){let b=0,d=0;for(let j=1;j<=i;j++){b+=j*a[j]*c[i-j];d-=j*a[j]*s[i-j]}s[i]=b/i;c[i]=d/i}return [s,c]}
function pow(a,k){let r=jet(1);for(let i=0;i<k;i++)r=mul(r,a);return r}
function shape(x){
  const z=jet(x,1),[s,c]=trig(scale(z,3)),l=scale(s,A),d=scale(c,3*A),dd=scale(l,-9);
  const [h,g]=trig(l),w=root(add(mul(g,g),mul(d,d))),iw=inv(w);
  const wp=mul(mul(d,iw),add(dd,scale(mul(g,h),-1)));
  const lm=add(scale(mul(iw,add(mul(g,h),dd)),-1),mul(mul(d,wp),mul(iw,iw)));
  const along=add(add(scale(mul(w,h),-1),mul(g,lm)),mul(mul(d,d),mul(h,iw)));
  const rad=mul(mul(g,d),iw);
  const [sa,ca]=trig(add(z,jet(-pi/3)));
  const bm=add(mul(ca,along),mul(sa,rad));
  const t=scale(add(z,jet(-left)),1/(right-left));
  const chi=pow(scale(mul(t,add(jet(1),scale(t,-1))),4),6);
  return {base:l,chi,a:mul(chi,bm),b:mul(chi,lm),lm:lm[0],bm:bm[0]};
}
function rule(x,y,count){if(count%2)throw Error('even Simpson count');const step=(y-x)/count;
  return Array.from({length:count+1},(_,i)=>[x+i*step,step*(i===0||i===count?1:i%2?4:2)/3]);}
function run(count=1024){
  const sites=rule(left,right,count).map(([x,w])=>Object.assign({x,weight:w},shape(x)));
  const average=fun=>sites.reduce((s,q)=>s+q.weight*fun(q),0);
  const ll=average(q=>q.chi[0]*q.lm*q.lm),bl=average(q=>q.chi[0]*q.bm*q.lm),bb=average(q=>q.chi[0]*q.bm*q.bm);
  const gauge=bl/ll;
  for(const q of sites)q.a=add(q.a,scale(q.b,-gauge));
  const from=(q,t,b)=>add(q.base,add(scale(q.a,t),scale(q.b,b)));
  function DW(q,t,b){const v=from(q,t,b),u=q.base,w0=Math.hypot(Math.cos(u[0]),u[1]),w=Math.hypot(Math.cos(v[0]),v[1]);
    const dl=t*q.a[0]+b*q.b[0],dd=t*q.a[1]+b*q.b[1];
    return [(-Math.sin(v[0]+u[0])*Math.sin(dl)+dd*(v[1]+u[1]))/(w+w0),w0,dl,v];}
  function B(t){const length=b=>average(q=>DW(q,t,b)[0]);let lo=-Math.max(1e-10,Math.abs(t)/5),hi=-lo;
    for(let j=0;j<20&&length(lo)*length(hi)>0;j++){lo*=1.6;hi*=1.6}
    if(length(lo)>0||length(hi)<0)throw Error('missing local monotone length root '+t+' '+length(lo)+' '+length(hi));
    for(let i=0;i<64;i++){const mid=(lo+hi)/2;if(length(mid)>0)hi=mid;else lo=mid}
    return (lo+hi)/2;}
  const Rk=rule(0,2*pi,2048);let k=0;
  for(const [x,w] of Rk)k+=w*Math.hypot(Math.cos(A*Math.sin(3*x)),3*A*Math.cos(3*x))/(2*pi);
  const lam=Math.sqrt((k-1)*(k+1)),dmark=[0,0,0];
  for(const [x,wt] of rule(0,2*pi/3,2048)){const a=A*Math.sin(3*x),d=3*A*Math.cos(3*x),w=Math.hypot(Math.cos(a),d),e=[-Math.sin(x)*Math.cos(a),Math.cos(x)*Math.cos(a),Math.sin(a)];e.forEach((v,i)=>dmark[i]+=wt*R/k*w*v);}
  const eh=(1+lam*3*A)/(k*Math.hypot(1,3*A));dmark[0]+=-.01*eh*(-1.5);dmark[1]+=-.01*eh*Math.sqrt(3)/2;
  const drift=(q,t,b)=>{const [dw,w0,dl,l]=DW(q,t,b),mid=(l[0]+q.base[0])/2,dc=-2*Math.sin(mid)*Math.sin(dl/2),ds=2*Math.cos(mid)*Math.sin(dl/2);
    const h=Math.cos(l[0])*dw+w0*dc,z=Math.sin(l[0])*dw+w0*ds;
    return [-Math.sin(q.x)*h,Math.cos(q.x)*h,z];};
  const reports=[];
  for(const t of [1e-5,.001,.003,.005]){const b=B(t),v=[0,1,2].map(j=>R/k*average(q=>drift(q,t,b)[j]));
    const den=Math.hypot(...dmark)+Math.hypot(...v.map((x,i)=>x+dmark[i]));
    const delta=v.reduce((s,x,i)=>s+x*(2*dmark[i]+x),0)/den;
    let beta=0,minDisc=1,minJac=1,maxC=0;
    function observe(l0,l1,l2,l3){
      const c=Math.cos(l0),h=Math.sin(l0),w=Math.hypot(c,l1);
      const U=(c*c+2*l1*l1)*h+c*l2;
      const Up=c*l1*(c*c-2*h*h+2*l1*l1)+3*h*l1*l2+c*l3;
      const dlog=(-c*h*l1+l1*l2)/(w*w),be=-k*U/(lam*w**3),bp=-((k/w)**2)*(Up-3*U*dlog)/(w*w*lam);
      beta=Math.max(beta,Math.abs(be));for(const r of [1,R]){
        const disc=R*R+(1+be*be)*(r*r-R*R);minDisc=Math.min(minDisc,disc);
        if(disc<=0)continue;
        const vr=(r*r-R*R)/(R+Math.sqrt(disc)),jac=R+vr*(1-bp+be*be);
        minJac=Math.min(minJac,jac);maxC=Math.max(maxC,Math.abs(lam*(1+be*be)/jac));}}
    for(const q of sites){const f=from(q,t,b);observe(f[0],f[1],2*f[2],6*f[3]);observe(-f[0],-f[1],-2*f[2],-6*f[3])}
    for(const [x]of Rk){const l=A*Math.sin(3*x),d=3*A*Math.cos(3*x);observe(l,d,-9*l,-9*d)}
    reports.push({parameter:t,root:b,length_residual:average(q=>DW(q,t,b)[0]),relative_marker_translation:v,marker_chord_change:delta,absolute_beta:beta,minimum_discriminant:minDisc,minimum_chart_jacobian:minJac,maximum_principal_curvature:maxC});
  }
  return {simpson_intervals:count,k,lambda:lam,mark_chord:dmark,direction:[bb,bl,ll,gauge],chord_first_derivative:(bb-bl*bl/ll)*R/k,reports};
}
module.exports={run};
if(require.main===module)console.log(JSON.stringify(run(process.argv[2]?Number(process.argv[2]):1024)));
