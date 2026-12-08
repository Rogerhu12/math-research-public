'use strict';
function segment(a,b,h){
 const [x,v,e]=a,[y,w,f]=b,b1=h*v,c=.5*h*h*e,A=y-x-b1-c,B=h*w-b1-2*c,C=h*h*f-2*c;
 return [x,b1,c,10*A-4*B+C/2,-15*A+7*B-C,6*A-3*B+C/2];
}
function jet(p,u,h){let x=0,v=0,e=0;for(let i=p.length-1;i>=0;i--){e=e*u+2*v;v=v*u+x;x=x*u+p[i];}return [x,v/h,e/(h*h)];}
function mirror(t,q){return t===1?Math.sin(q):Math.cos(q);}
function make(data){
 const Q=data.Q,N=Q/4;if(!Number.isInteger(N))throw Error('full D2 grid required');
 const modes=Array.from({length:3},(_,c)=>Array.from({length:N+(c===2?1:0)},(_,j)=>2*j+(c===2?0:1)));
 const trig=modes.map((v,c)=>v.map(k=>Array.from({length:N+1},(_,n)=>{const w=n===0||n===N?.5:1,d=2*Math.PI*n/Q;return (k===0||k===Q/2?4:8)*w*mirror(c,k*d)/Q;})));
 const rs=data.gs.map(row=>{const ring=row.pts.map((pt,i)=>{const q=2*Math.PI*i/Q,u=Math.cos(q),v=Math.sin(q);return [0,1,3].map(j=>{const a=pt.base[j];return [u*a[0]-v*a[1],v*a[0]+u*a[1],a[2]];});});
  return {s:row.s,f:trig.map((v,c)=>v.map(w=>[0,1,2].map(j=>w.reduce((sum,g,i)=>sum+g*ring[i][j][c],0))))};});
 const cells=rs.slice(1).map((b,i)=>rs[i].f.map((v,c)=>v.map((a,k)=>segment(a,b.f[c][k],b.s-rs[i].s))));
 function prepare(t){if(t<rs[0].s-1e-12||t>rs.at(-1).s+1e-12)throw Error('outside reconstructed strip');let lo=0,hi=rs.length-1;while(hi>lo+1){const mid=(lo+hi)>>1;if(rs[mid].s<=t)lo=mid;else hi=mid;}const h=rs[lo+1].s-rs[lo].s;
 const rr=cells[lo].map(v=>v.map(p=>jet(p,(t-rs[lo].s)/h,h)));return (q,si,qi)=>rr.map((v,c)=>v.reduce((s,row,j)=>{const k=modes[c][j];return s+row[si]*k**qi*mirror(c,k*q+qi*Math.PI/2);},0));}
 return {prepare,lo:rs[0].s,hi:rs.at(-1).s};
}
module.exports={make,segment,jet};