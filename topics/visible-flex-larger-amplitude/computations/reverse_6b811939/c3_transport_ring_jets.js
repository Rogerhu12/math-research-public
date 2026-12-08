'use strict';
// Accumulate the same physical trial used by c3_coherent_transport_movie in
// the cylindrical frame at each material angle. On commensurate time and angle
// grids all times share the actual donor samples; the world still has six jets.
const T=require('./c3_coherent_transport_movie'),F=require('./c3_marked_cartesian_collocation');
const tau=2*Math.PI/3,d=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
const zero=()=>Array.from({length:6},()=>[0,0,0]);
function raw(g,s,p){const z=g(s,p);return [6,9,12,17,20,23].map(k=>z.slice(k,k+3));}
function components(b,o,x,s,p,layout){
 const {K,M}=o,{a,b:B,na,nb}=layout,A=zero(),Bf=Array.from({length:M},()=>[zero(),zero()]);
 for(const [i,J] of F.col(s,p,0,b.L,b.mark,K,a))if(x[i])for(let k=0;k<6;k++){const v=T.rot(J[k],-p);for(let c=0;c<3;c++)A[k][c]+=x[i]*v[c];}
 for(const [i,J] of F.col(s,p,0,b.L,b.mark,K,B)){const even=!!B[i][3]===(B[i][1]===2),local=J.map(v=>T.rot(v,-p));
 for(let l=0;l<M;l++){const amp=x[na+l*nb+i];if(!amp)continue;for(let k=0;k<6;k++)for(let c=0;c<3;c++)Bf[l][+even][k][c]+=amp*local[k][c];}}
 return {A,Bf};}
function compose(y,fields,o,h){const c=Math.cos((o.lambda-1)*h),s=Math.sin((o.lambda-1)*h),v=y.map(r=>r.slice()),{A,Bf}=fields;
 for(let k=0;k<6;k++){v[k][0]+=c*A[k][0]-s*A[k][1];v[k][1]+=s*A[k][0]+c*A[k][1];v[k][2]+=A[k][2];}
 for(let l=0;l<o.M;l++){const odd=Math.sin(3*(l+1)*h),even=1-Math.cos(3*(l+1)*h);for(let k=0;k<6;k++)for(let i=0;i<3;i++)v[k][i]+=odd*Bf[l][0][k][i]+even*Bf[l][1][k][i];}
 return v;}
function ring(b,g,o,x,s,Q,offset=0){const layout=T.parts(o.J,o.K,o.M),v=[],f=[],initial=[];
 for(let j=0;j<Q;j++){const p=tau*(j+offset)/Q;v.push(raw(g,s,p));f.push(components(b,o,x,s,p,layout));initial.push(T.form(compose(v[j],f[j],o,0)));}
 return {v,f,initial,angle:j=>tau*(j+offset)/Q,at(j,it,nt){const shift=Q*it/(2*nt);if(!Number.isInteger(shift))throw Error('phase does not land on ring grid');return compose(v[(j+shift)%Q],f[j],o,Math.PI*it/(3*nt));}};}
module.exports={ring,raw,components,compose};