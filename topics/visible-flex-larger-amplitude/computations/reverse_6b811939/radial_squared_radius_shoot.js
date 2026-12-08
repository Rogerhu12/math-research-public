'use strict';
// r,p,r''=−Kr and X partials refer to the OLD proper material (s,q).
// See meter() for the matching positive-radius row format. Keep s and w fixed.
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
function moments(rows,o=[0,0,0]){
  return rows.map(({s,r,p,K,points})=>{
    const m=Array(8).fill(0);let W=0;
    for(const {X,U,V,A,B,C,weight=1} of points){
      const y=X.map((x,i)=>x-o[i]),u=dot(y,U),v=r*dot(y,V),a=dot(U,U)+dot(y,A)-1;
      const b=r*(dot(U,V)+dot(y,B)),c=r*r*(dot(V,V)+dot(y,C));
      const fields=[dot(y,y)-u*u,b*b-a*c,b*v,v*v,a*u,a,u,c];
      W+=weight;fields.forEach((x,i)=>m[i]+=weight*x);
    }
    return {s,r,p,K,m:m.map(x=>x/W)};
  });
}
function bubble(x,L,b) {
  const z=x*(1-x),g=1-2*x,w=64*z**3,d=192*z*z*g,e=384*z*g*g-384*z*z;
  const a=b[0]+b[1]*(2*x-1),ap=2*b[1];
  return [w*a,(d*a+w*ap)/L,(e*a+2*d*ap)/(L*L)];
}
function transfer(profile,b=[0,0],nsub=6) {
  if(profile.length<2||!Number.isInteger(nsub)||nsub<1)throw Error('two or more stations; positive substeps');
  const first=profile[0],last=profile.at(-1),L=last.s-first.s;
  if(!L)throw Error('same endpoint');
  let y=[first.r,first.p],low=Infinity;
  for(let i=0;i<profile.length-1;i++){
    const a=profile[i],z=profile[i+1],step=(z.s-a.s)/nsub;
    if(step/L<=0)throw Error('stations must be monotone');
    function rhs(f,Y) {
      const [r,p]=Y,s=a.s+f*(z.s-a.s),m=a.m.map((u,j)=>u+f*(z.m[j]-u));
      const [v,ds,ss]=bubble((s-first.s)/L,L,b);
      const H=m[0]+2*v-2*ds*m[6]-ds*ds-m[3]/(r*r);
      low=Math.min(low,H);
      if(!(r>0&&H>0))throw Error('lost positive radius or mean support at s='+s+' r='+r+' meanH='+H);
      const h=p/r,num=m[1]-ss*m[7]-2*h*m[2]+h*h*m[3]-
        r*p*(m[4]+ds*m[5]+ss*(m[6]+ds))+r*r*(m[5]+ss);
      return [p,num/(r*H)];
    }
    const inc=(a,b,f)=>a.map((x,k)=>x+f*b[k]);
    for(let j=0;j<nsub;j++){
      const f=j/nsub,d=.5/nsub,A=rhs(f,y),B=rhs(f+d,inc(y,A,step/2)),C=rhs(f+d,inc(y,B,step/2)),D=rhs(f+2*d,inc(y,C,step));
      y=y.map((x,k)=>x+step*(A[k]+2*B[k]+2*C[k]+D[k])/6);
    }
  }
  return {start:[first.s,first.r,first.p],end:[last.s,last.r,last.p],r:y[0],p:y[1],
    difference:[y[0]-last.r,y[1]-last.p],minimumMeanSupportSquared:low,radialSubsteps:nsub};
}
function tangent(profile,b=[0,0],eps=1e-5,nsub=6){
  const cols=[0,1].map(k=>{
    const a=b.slice(),z=b.slice();a[k]-=eps;z[k]+=eps;
    const lo=transfer(profile,a,nsub).difference,hi=transfer(profile,z,nsub).difference;
    return hi.map((w,j)=>(w-lo[j])/(2*eps));
  });
  return {columns:cols,det:cols[0][0]*cols[1][1]-cols[1][0]*cols[0][1]};
}
module.exports={moments,transfer,tangent};
