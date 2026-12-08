'use strict';
function build({L,metric,n,m,C,J=7,nd=256,nq=n.length}){
 if(!(C>0&&L>0&&n.length===m.length&&n.length>4*J&&nq>4*J))throw Error('unresolved radial input');
 const rb=metric(L).r,D=2*Math.PI/n.length,k=Array.from({length:J+1},(_,j)=>2*j),boundary=k.map(v=>n.reduce((a,b,i)=>a+D*rb*rb*(b*Math.cos(v*i*D)+m[i]*Math.sin(v*i*D)),0)),rows=[],dr=L/nd,dq=2*Math.PI/nq;
 let tau=0;
 for(let i=nd-1;i>=0;i--){let a=metric((i+.5)*dr),dt=dr/a.r;if(!(a.r>0&&a.K>0&&a.K<=C*C))throw Error('cap sign/curvature budget fails at d='+((i+.5)*dr));
 const b=k.map(v=>(a.p+v)*Math.exp(-v*(tau+dt/2))),lo=2*Math.sqrt(a.K),hi=C+a.K/C;
 rows.push({b,lo,hi,wt:dr*dq*a.r});tau+=dt;}
 const cs=Array.from({length:nq},(_,i)=>k.map(v=>Math.cos(v*(i+.5)*dq)));
 function check(c){if(c.length!==k.length)throw Error('coefficient count');let low=0,high=0,target=boundary.reduce((s,v,i)=>s+c[i]*v,0);
 for(let p of rows){const b=p.b.map((x,j)=>x*c[j]);for(let w of cs){let E=b.reduce((v,x,j)=>v+x*w[j],0);low+=p.wt*E*(E<0?p.hi:p.lo);high+=p.wt*E*(E<0?p.lo:p.hi);}}
 return {c,target,low,high,deficit:Math.max(low-target,target-high)};}
 return {boundary,check};
}
module.exports={build};