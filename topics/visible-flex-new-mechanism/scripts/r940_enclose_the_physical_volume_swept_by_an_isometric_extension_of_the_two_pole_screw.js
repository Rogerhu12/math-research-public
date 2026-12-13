'use strict';
const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');

function vectorOperations(b){
 const {add,sub,mul,sq,root,one,div,zero}=b.g;
 const minus=(p,q)=>p.map((v,i)=>sub(v,q[i])),dot=(p,q)=>p.reduce((a,z,i)=>add(a,mul(z,q[i])),zero);
 const norm=p=>root(p.map(sq).reduce(add,zero));
 const cross=(p,q)=>p.map((v,i)=>{let j=(i+1)%3,k=(i+2)%3;return sub(mul(p[j],q[k]),mul(p[k],q[j]));});
 const unit=p=>{const r=div(one,norm(p));return p.map(v=>mul(v,r));};
 return {minus,dot,norm,cross,unit};
}

function sweepFaces(b,t,F,hFace,out){
 const {I,Q,one,zero,add,sub,neg,mul,sq,root,scale,trig}=b.g;
 const {minus,dot,norm,cross,unit}=vectorOperations(b);
 const normal=[[548,94,-432],[1302,1845,1571],[-564,404,-45]].map(row=>unit(row.map(z=>I(z))));
 const probe=[277,4017,2780].map(n=>Q(n,1000)),E=unit(t.anchor.T),N=t.anchor.N,J=cross(E,N),O=minus(t.anchor.v[0],N);
 const bound=(n,z)=>dot(n,minus([E,N,J].map(q=>dot(q,minus(z,O))),probe));
 const w0=322*F/384,w1=334*F/384;if(!Number.isInteger(w0)||!Number.isInteger(w1))throw Error('latitude mesh alignment');
 const ds=40,half=scale([-t.dt[1],t.dt[1]],.5),pitch=t.H.h;
 for(let i=w0;i<w1;i++){
   const v=t.midpoints[i].v[0].map((m,j)=>add(m,mul(half,t.world[i].T[j])));
   const wFace=i===w0?-1:i===w1-1?1:0;
   for(let l=-2;l<ds;l++){
     const s=l===-2?Q(205,1000):l===-1?Q(605,1000):[Q(205*ds+400*l,ds*1000)[0],Q(205*ds+400*(l+1),ds*1000)[1]];
     const sFace=l===-2?-1:l===-1?1:0;
     if(!hFace&&!wFace&&!sFace)continue;
     const phase=mul(t.H.om,s),c=trig(phase,true),n=trig(phase,false);
     const P=[sub(mul(c,v[0]),mul(n,v[1])),add(mul(n,v[0]),mul(c,v[1])),add(v[2],mul(s,pitch))];
     for(let j=0;j<3;j++){
       const sign=[hFace,wFace,sFace][j];if(!sign)continue;
       const y=scale(bound(normal[j],P),sign);let k=2*j+Number(sign>0);
       out[k]=Math.min(out[k],y[0]);
     }
   }
 }
 return out;
}

function verifySweep(F=768,subdivision=16,n=100){
 const {base,cfg}=certifiedBase(),table=makeSharedLatitudeTable(base,F,subdivision);
 const {Q}=base.g,out=Array(6).fill(Infinity);
 function test(low,high,face){
   const t=relativeTongueTable(table,cfg,low,high,F,subdivision,121,192);
   sweepFaces(base,t,F,face,out);
 }
 for(const j of [0,n]){
   const h=Q(820*n+430*j,1000*n);
   test(h[0],h[1],j?1:-1);
 }
 for(let j=0;j<n;j++)test(Q(820*n+430*j,1000*n)[0],Q(820*n+430*(j+1),1000*n)[1],0);
 return {F,subdivision,n,mins:out};
}
if(require.main===module){const r=verifySweep();console.log(JSON.stringify(r));if(Math.min(...r.mins)<=.046)throw Error('missing boundary signs');}
module.exports={verifySweep,sweepFaces,vectorOperations};
