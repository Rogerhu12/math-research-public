'use strict';

const dot=(v,w)=>v[0]*w[0]+v[1]*w[1]+v[2]*w[2];
const cross=(v,w)=>[v[1]*w[2]-v[2]*w[1],v[2]*w[0]-v[0]*w[2],v[0]*w[1]-v[1]*w[0]];

// Three current metric-unit directions span the symmetric two-form data.
// Each direction stays fixed in material coordinates during differentiation.
function coefficients(X,flatFace,strength){
 const V=X.slice(3,6),U=X.slice(6,9),A=X.slice(9,12),B=X.slice(12,15),C=X.slice(15,18);
 const areaVector=cross(V,U),area=Math.hypot(...areaVector),n=areaVector.map(v=>v/area);
 const E=dot(V,V),F=dot(V,U),G=dot(U,U),s=F/E,gap=G-F*s;
 const l=dot(n,A),m=dot(n,B),o=dot(n,C);
 const oo=(o-2*s*m+s*s*l)/gap,mm=(m-s*l)/Math.sqrt(E*gap);
 const theta=.5*Math.atan2(2*mm,l/E-oo);
 return [theta,theta+Math.PI/2,theta+Math.PI/4].map(angle=>{
   const co=Math.cos(angle),si=Math.sin(angle),x=co/Math.sqrt(E)-s*si/Math.sqrt(gap),y=si/Math.sqrt(gap);
   const T=V.map((v,i)=>x*v+y*U[i]),acc=A.map((v,i)=>x*x*v+2*x*y*B[i]+y*y*C[i]);
   const k=dot(n,acc),projected=acc.map((v,i)=>v-k*n[i]);
   const vc=cross(U,projected),uc=cross(projected,V);
   const w=strength*(1+(flatFace?2:0)+3*(Math.abs(k)/2.61)**6);
   return {x,y,k,w,j:n.map((v,i)=>[
     w*(vc[i]/area-2*k*x*T[i]),w*(uc[i]/area-2*k*y*T[i]),
     w*x*x*v,w*2*x*y*v,w*y*y*v])};
 });
}
function system(sites,positions,nc,dimension,strength){
 const n=sites.length,table=new Float64Array(45*n),diag=new Float64Array(dimension);
 for(let p=0;p<n;p++){
   const s=sites[p],r=coefficients(positions[p],s.j===4&&s.t>=1/6,strength);
   for(let a=0;a<3;a++)for(let ray=0;ray<3;ray++)table.set(r[ray].j[a],45*p+15*a+5*ray);
 }
 function visit(p,fn){
   const s=sites[p];
   for(const [i,B,H,F,angular] of s.br)for(let k=0;k<nc;k++){
     const [a,v,d,dd]=(angular??s.az)[k],bv=H*v,bu=B*d,bb=F*v,bc=H*d,cc=B*dd;
     const j=45*p+15*a;
     const row=q=>bv*table[q]+bu*table[q+1]+bb*table[q+2]+bc*table[q+3]+cc*table[q+4];
     fn(i*nc+k,row(j),row(j+5),row(j+10));
   }
 }
 for(let p=0;p<n;p++)visit(p,(j,a,b,c)=>{diag[j]+=a*a+b*b+c*c;});
 function normal(v){
   const out=new Float64Array(dimension);
   for(let p=0;p<n;p++){
     let x=0,y=0,z=0;visit(p,(i,a,b,c)=>{const t=v[i];x+=a*t;y+=b*t;z+=c*t;});
     visit(p,(i,a,b,c)=>{out[i]+=x*a+y*b+z*c;});
   }
   return out;
 }
 return {normal,diag};
}
module.exports={coefficients,system};


if(require.main===module){
 const [dir,tag]=process.argv.slice(2);
 const native=require('./3f95_short_waist_d2_whole_meridian_mark_fit.cjs').readField(dir,tag);
 const F=require('./3f95_short_waist_d2_prefix_finite.cjs'),graph=require('./3f95_short_waist_d2_cooriented_graph.cjs');
 const delta=Array.from({length:18},(_,i)=>Math.sin(.49*i)*.007+Math.cos(.37*i)*.012);
 const eps=2**-15;let error=0;
 for(const [j,t,u] of [[3,.44,.17],[4,.71,.65],[5,.297,2.31]]){
   const X=graph.jets(F.query(native,j,t,u,0,false),j,t,.024,.54,.55,1.196).flat();
   for(const row of coefficients(X,j===4,.07)){
     const {x,y}=row;
     function ray(sign){const Y=X.map((v,i)=>v+sign*eps*delta[i]);
       const V=Y.slice(3,6),U=Y.slice(6,9),area=cross(V,U),n=area.map(z=>z/Math.hypot(...area));
       const T=V.map((z,i)=>x*z+y*U[i]),acc=n.map((_,i)=>x*x*Y[9+i]+2*x*y*Y[12+i]+y*y*Y[15+i]);
       return dot(n,acc)/dot(T,T);
     }
     let predicted=0;for(let a=0;a<3;a++)for(let k=0;k<5;k++)predicted+=delta[3+3*k+a]*row.j[a][k];
     error=Math.max(error,Math.abs(predicted-row.w*(ray(1)-ray(-1))/(2*eps)));
   }
 }
 if(!(error<1e-8))throw Error('physical normal curvature derivative');
 console.log(JSON.stringify({native:tag,real_rays:9,maximum_error:error}));
}
