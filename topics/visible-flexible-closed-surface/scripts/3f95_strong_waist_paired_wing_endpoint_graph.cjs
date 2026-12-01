'use strict';
const V=require('./3f95_strong_waist_paired_wing_terminal_volume.cjs');
const A=require('./3f95_strong_waist_paired_wing_volume_angular.cjs');
const I=require('./3f95_strong_waist_paired_wing_volume_intervals.cjs');
const {p,q,a,s,m,k,n,d,rt,sq,pi}=I,zero=p(0),one=p(1),core=q(39,40);
const sum=v=>v.reduce(a,zero);
function bodies(field,donors,t,beta,mode=null){
 let data;
 if(mode===null)data=donors.map(z=>A.donor(z,t));
 else{
  if(!Number.isInteger(mode)||mode<0||mode>8)throw Error('bad exact temporal mode');
  const stride=33*9*55;data=donors.map(z=>Array.from(z.subarray(mode*stride,(mode+1)*stride),p));
  const modal=new Float64Array(field.length);if(mode<4)modal.set(field.subarray(405*mode,405*(mode+1)));
  field=modal;t=0;
 }
 return Array.from({length:55},(_,j)=>{
  const f=Array.from({length:55},()=>[zero,zero]);f[j][0]=one;
  if(j>0){const w=Math.ceil(j/2);f[j%2?j+1:j-1][1]=p(j%2?w:-w);}
  const constant=mode===null||mode===0,er=[0,1].map(i=>constant?[f[1][i],f[2][i],zero]:[zero,zero,zero]),Z=[[zero,zero,constant?f[0][0]:zero],[zero,zero,zero]];
  const rows=data.map(z=>A.angular(z,f));
  for(let i=0;i<2;i++)for(let l=0;l<3;l++){
   rows[1][0][0][i][l]=rows[0][0][0][i][l];rows[1][0][1][i][l]=n(rows[0][0][1][i][l]);
   rows[1][0][2][i][l]=a(rows[0][0][2][i][l],m(q(800,391),rows[1][0][1][i][l]));}
  return A.anchor(rows,A.weights(field,t,f),zero,p(beta),{er,Z});
 });
}
function sectorTables(m0,splits,keep){
 return Array.from({length:splits+1},(_,l)=>{const M=m0*2**l;
 return Array.from({length:M},(_,j)=>{const mid=m(pi,q(2*j+1,M)),f=A.frequencies(mid,(keep-1)/2),c=f.map(v=>(v[0][0]+v[0][1])/2);
  const rad=Math.max(...f.map((v,i)=>I.abs(s(v[0],p(c[i]))))),du=I.d(pi,p(M))[1];
  return {c,du,rad,co:I.R(c[1]-du-rad,c[1]+du+rad),si:I.R(c[2]-du-rad,c[2]+du+rad)};
 });});
}
function moments(bodies,cell,keep){
 const z=bodies.map(b=>V.physical(b,cell).flat());
 return Array.from({length:9},(_,d0)=>{
  const mid=[],errors=[],tail=[],slope=[],mass=[];
  for(let k0=0;k0<55;k0++){
   const v=z[k0][d0],b=(v[0]+v[1])/2;mid.push(b);
   errors.push(p(I.abs(s(v,p(b)))));const av=p(Math.abs(b));mass.push(av);
   if(k0>=keep)tail.push(av);else slope.push(k(Math.ceil(k0/2),av));}
  return {mid,base:sum(errors.concat(tail)),slope:sum(slope),sum:sum(mass)};
 });
}
function evaluate(M,sec,cell,keep){
 const bounds=M.map(z=>{
  let v=0;for(let i=0;i<keep;i++)v+=z.mid[i]*sec.c[i];
  // The retained dot has at most 2*55 rounded operations. Its
  // absolute forward error is less than 1e-13*(1+sum |coefficient|).
  const err=a(a(z.base,m(p(sec.du),z.slope)),m(p(sec.rad+2e-13),a(one,z.sum)))[1];
  return I.R(v-err,v+err);
 });
 const [x,y,h,v1,v2,v3,u1,u2,u3]=bounds,r=rt(a(sq(x),sq(y)));if(r[0]<=0)return null;
 const N=[s(m(v2,u3),m(v3,u2)),s(m(v3,u1),m(v1,u3)),s(m(v1,u2),m(v2,u1))];
 const W=n(a(m(s(one,d(core,r)),a(m(x,N[0]),m(y,N[1]))),m(h,N[2])));
 const phi=a(m(x,sec.co),m(y,sec.si)),psi=a(m(s(r,core),s(cell.g.r[0],core)),m(h,cell.g.z[0]));
 return [W[0],r[0],phi[0],psi[0]];
}
function check(field,donors,beta,t,N=800,first=0,last=6*N,m0=64,splits=3,keep=23){
 const mesh=V.mesh(N,p(beta)),b=bodies(field,donors,t,beta),table=sectorTables(m0,splits,keep);
 const done=Array(splits+1).fill(0),minimum=[Infinity,Infinity,Infinity,Infinity];let failed=0,opened=0,weight=0,example=null;
 for(let i=first;i<last;i++){const cell=mesh[i],mom=moments(b,cell,keep);
 function box(l,j){const v=evaluate(mom,table[l][j],cell,keep);
  if(v&&v.every(x=>x>0)){done[l]++;weight+=2**(splits-l);for(let q=0;q<4;q++)minimum[q]=Math.min(minimum[q],v[q]);return;}
  if(l===splits){failed++;if(example===null)example={i,l,j,v};return;}
  opened++;box(l+1,2*j);box(l+1,2*j+1);}
 for(let j=0;j<m0;j++)box(0,j);
 }
 const expected=(last-first)*m0*2**splits;
 if(weight+failed!==expected)throw Error('angular partition lost mass');
 return {t,N,first,last,m0,splits,keep,done,opened,failed,minimum,example,weight,expected};
}
module.exports={check,bodies,sectorTables,moments,evaluate};