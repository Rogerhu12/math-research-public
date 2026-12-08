'use strict';
const F=require('./weak_focal_cells'),I=require('./weak_verified_strip');
function verify(x,n=256,N=8192){if(N%n)throw Error('nested angles');const t=F.worktable(N),h=N/n;let right=-Infinity,axis=null;
 for(let i=0;i<N;i+=h){const A=F.columnCov(t,i,i+h),H=F.build(A,x,16,12)[0][2],w=F.part(H[0],0),v=F.part(H[1],0).map((b,j)=>I.prod(I.sub(b,w[j]),I.div(I.C(95),I.L))),ph=[t.ph[i][0],t.ph[i+h][1]],rho=[t.rh[i][0],t.rh[i+h][1]];
 const k1=I.neg(I.div(I.add(I.prod(I.monoTrig(ph,false),v[0]),I.prod(I.monoTrig(ph,true),v[1])),rho));if(A.q[1]>=I.P[0]/2)right=Math.max(right,k1[1]);if(i===0)axis={bound:k1,qmax:A.q[1]};}
 if(!(axis.bound[0]>100&&axis.qmax<I.P[0]/2&&right<100))throw Error('unseparated phase signature');return{N,n,right,axis};}module.exports={verify};
if(require.main===module){const x=require('./weak_variable_cylinder_fit').run({steps:24}).shape,hash=require('node:crypto').createHash('sha256').update(JSON.stringify(x)).digest('hex');if(hash!=='eb659704c8a442c240f86c7b9e2122f2b61396028794cd35584ddf5a4df0c4e2')throw Error('Different first24 word');console.log(JSON.stringify(verify(x,256,8192)));}
