'use strict';
const patch=require('./3f95_short_waist_d2_full_complement.cjs');
const pos=require('./3f95_short_waist_d2_closed_position_steps.cjs');
const obs=require('./3f95_r262_d2_planar_band_observe.cjs');
function report(body,c,o) {
 const r=o.radius, axes=[.82,.85,.8625,.875,.89,.90,.92,.94,.96];
 const groups=axes.map(a=>({axis:a,smallestOffsetSupport:Infinity,where:null,smallestBaseSupport:Infinity}));
 let minimumRho=Infinity,diameter=0,maxK=0,worst=null,count=0;
 const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
 function register(p,n,site) {
   minimumRho=Math.min(minimumRho,Math.hypot(p[0],p[1]));diameter=Math.max(diameter,2*Math.hypot(...p));count++;
   const pn=dot(p,n),v=p[0]*n[0]+p[1]*n[1],nn=n[0]**2+n[1]**2;
   const j=p[0]*n[1]-p[1]*n[0],p2=p[0]**2+p[1]**2;
   for(const rec of groups){
      const a=rec.axis,roots=[-r,r,0];
      // Minima of C(l)=pn+l-a(v+l*nn)/rho(l) are among endpoints
      // and stationary points rho(l)^3=a*j^2.
      const t=(a*j*j)**(2/3),disc=v*v-nn*(p2-t);
      if(nn>0&&disc>=0){const q=Math.sqrt(disc);for(const k of [(-v-q)/nn,(-v+q)/nn])if(k>=-r&&k<=r)roots.push(k);}
      for(const k of roots){const rho=Math.hypot(p[0]+k*n[0],p[1]+k*n[1]);
        const w=pn+k-a*(v+k*nn)/rho;
        if(k===0)rec.smallestBaseSupport=Math.min(rec.smallestBaseSupport,w);
        if(w<rec.smallestOffsetSupport){rec.smallestOffsetSupport=w;rec.where=[site,k];}}
   }
 }
 const x=patch.full({...o,fixedBand:body,delta:body.knots.at(-1)-1});
 const mesh=pos.prepare(x,o.m,o.kr,o.angles,o.offset);
 for(const site of mesh.data){
    const z=pos.sample(site,c,o.phase);register(z.p,z.nn,[site.chart,site.v,site.n]);
    if(z.K>maxK){maxK=z.K;worst=[site.chart,site.v,site.n];}
 }
 const num=o.angles;
 for(let i=0;i<body.rows.length-1;i++)for(const t of (i===0?[0,.5,1]:[.5,1])){
   const [P,V,U,A,B,C]=obs.radialSix(body,i,t,num,2*Math.PI*o.offset/num);
   for(let j=0;j<num;j++){
      const vec=z=>[z[0][j],z[1][j],z[2][j]],v=vec(V),u=vec(U),p=vec(P);
      const w=u.map((_,h)=>u[(h+1)%3]*v[(h+2)%3]-u[(h+2)%3]*v[(h+1)%3]);
      const ar=Math.hypot(...w),n=w.map(z=>z/ar),L=dot(n,vec(A)),M=dot(n,vec(B)),N=dot(n,vec(C));
      const E=dot(v,v),F=dot(v,u),G=dot(u,u),tr=(L*G+N*E-2*M*F)/(ar*ar),kg=(L*N-M*M)/(ar*ar);
      const k=(Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-4*kg)))/2;
      register(p,n,['band',i,t,j]);
      if(k>maxK){maxK=k;worst=['band',i,t,j];}
   }
 }
 return {count,minimumRho,diameter,maxK,worst,offsets:groups};
}
module.exports={report};