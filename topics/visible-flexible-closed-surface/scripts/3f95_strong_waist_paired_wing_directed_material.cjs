'use strict';
const E=require('./3f95_strong_waist_paired_wing_endpoint_graph.cjs');
const V=require('./3f95_strong_waist_paired_wing_terminal_volume.cjs');
const A=require('./3f95_strong_waist_paired_wing_volume_angular.cjs');
const I=require('./3f95_strong_waist_paired_wing_volume_intervals.cjs');
const {p,q,s,a,k,m,d,sq,rt,pi}=I,zero=p(0);
function witness(field,donors,beta){
 const magnitudes=[];
 for(const t of [0,1]){const b=E.bodies(field,donors,t,beta),cell={g:A.nativeChart(0,p(0),false,p(beta)),donor:true,
   side:0,cell:0,local:p(0),sign:-1,wave:A.frequencies(p(0),4),wx:p(0)};
  const fourier=b.map(z=>V.physical(z,cell)[0]),v=[zero,zero,zero];
  const labels=Array.from({length:4},(_,j)=>A.frequencies(m(pi,q(2*j+1,4)),27));
  for(let j=0;j<3;j++)for(let u=0;u<4;u++){
   let value=zero;for(let f=0;f<55;f++)value=a(value,m(labels[u][f][0],fourier[f][j]));
   v[j]=a(v[j],k((u%2?-1:1)/4,value));
  }
  magnitudes.push(rt(v.map(sq).reduce(a,zero)));
 }
 if(magnitudes.flat().some(x=>!Number.isFinite(x)))throw Error('nonfinite endpoint witness');
 const diff=s(magnitudes[1],magnitudes[0]);return {magnitudes,lower:Math.max(diff[0],-diff[1])};
}
function surface(field,donors,beta,N=800,nu=64,keep=23){
 const b=E.bodies(field,donors,0,beta),mesh=V.mesh(N,p(beta)),tab=E.sectorTables(nu,0,keep)[0],groups=[];
 if(nu%4||N%20)throw Error('grid grouping');
 const size=6*20*4;
 for(let i=0;i<mesh.length;i++){const cell=mesh[i],v=E.moments(b,cell,keep),err=[0,0,0];
  for(let j=0;j<3;j++){
   const U=v[6+j];let bound=k(27,U.base);
   for(let l=0;l<55;l++)bound=a(bound,p(Math.ceil(l/2)*Math.abs(U.mid[l])));
   // Pointwise linear interpolation on each true angular segment.
   const eta=m(k(.5,sq(d(pi,p(nu)))),bound);
   err[j]=a(a(v[j].base,eta),m(p(tab[0].rad+5e-13),a(p(1),v[j].sum)))[1];
  }
  for(let j=0;j<nu;j++){const id=Math.floor(i/20)*(nu/4)+Math.floor(j/4),idx=6*(4*(i%20)+j%4),g=groups[id]||
    (groups[id]={box:[Infinity,-Infinity,Infinity,-Infinity,Infinity,-Infinity],nodes:new Float64Array(size)});
   const tt=tab[j],off=tt.rad-tab[0].rad;
   for(let w=0;w<3;w++){let c=0;for(let l=0;l<keep;l++)c+=v[w].mid[l]*tt.c[l];
    const rad=err[w]+Math.max(0,off)*(1+v[w].sum[1])+1e-13,L=I.R(c-rad,c+rad);
    if(Math.max(Math.abs(L[0]),Math.abs(L[1]))>=4)throw Error('dot arithmetic range exceeded');
    g.nodes[idx+2*w]=L[0];g.nodes[idx+2*w+1]=L[1];
    g.box[2*w]=Math.min(g.box[2*w],L[0]);g.box[2*w+1]=Math.max(g.box[2*w+1],L[1]);}
  }
 }return groups;
}
function width(groups,dir){
 const [x,y,z]=dir,sx=x<0?0:1,sy=y<0?2:3,sz=z<0?4:5,B=2e-12;let top=-Infinity,low=Infinity;
 for(const g of groups){const b=g.box,U=x*b[sx]+y*b[sy]+z*b[sz]+B,L=x*b[sx^1]+y*b[sy^1]+z*b[sz^1]-B;
  if(U<=top&&L>=low)continue;
  for(let j=0;j<g.nodes.length;j+=6){const a=g.nodes;
   if(U>top)top=Math.max(top,x*a[j+sx]+y*a[j+sy]+z*a[j+sz]+B);
   if(L<low)low=Math.min(low,x*a[j+(sx^1)]+y*a[j+(sy^1)]+z*a[j+(sz^1)]-B);}
 }
 return d(s(p(top),p(low)),rt(p(x*x+y*y+z*z)))[1];
}
function check(field,donors,beta,N=800,nu=64,M=6){
 if(M>12||M<2)throw Error('cube amplitude outside rounding analysis');
 const g=surface(field,donors,beta,N,nu),material=witness(field,donors,beta);let best=0,at;
 for(let f=0;f<3;f++)for(let i=-M;i<=M;i++)for(let j=-M;j<=M;j++){
  const u=[0,0,0];u[f]=M;u[(f+1)%3]=i;u[(f+2)%3]=j;
  const w=width(g,u);if(w>best){best=w;at=u;}
 }
 const D=d(p(best),s(p(1),q(1,4*M*M)))[1];
 if(!Number.isFinite(D)||!(D>0&&material.lower>0))throw Error('nonfinite diameter or material');
 return {N,nu,M,angular_points:N*6*nu,direction_count:3*(2*M+1)**2,groups:g.length,max_width:best,max_direction:at,
   diameter_upper:D,material,ratio_lower:d(p(material.lower),p(D))[0]};
}
module.exports={surface,width,witness,check};