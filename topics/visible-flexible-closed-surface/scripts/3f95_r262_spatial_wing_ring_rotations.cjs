"use strict";
// Literal degrees of freedom for a real transverse-isometric change of the R416 sphere.
const controls=[[73356833,314355422,176795909,274634175,-244147348,325456202,6541285,178175509,28686338],[74111731,178926230,30945031,291096052,-274522567,368785588,-11013631,161280501,26848206],[11942171,32899993,46616898,173056854,-180820553,172604720,27364523,75440867,29681877],[3244760,79494880,-84891374,189603517,-210869363,241096571,17512551,-10066137,82436],[362926,4433296,87599403,72709029,-59705276,211808177,43637057,2014829,148822],[-5982919,90706316,21131226,83322107,52055548,4010624,204835383,34443639,17110854],[-65938,-785960,-7845518,-13537571,-10084228,-7352246,-861694,-20065,-651],[37533968,-3504215,20872948,6858299,-31151800,-5595672,-22246,-1,0],[11130881,-13894593,-34381482,-52124957,-120878599,-66832196,-34885305,-20233504,-5211244]],scale=2**40,spans=10,L=.309;
function at(x,t){
 if(Math.abs(x)<=.111||Math.abs(x)>=.42)return [0,0,0];
 if(!(t>=0&&t<=Math.PI))throw Error("phase");
 const v=8*t/Math.PI,j=Math.min(7,Math.floor(v)),v0=v-j,w=v0**3*(10+v0*(-15+6*v0));
 let c=[0,0,0,...controls[j].map((z,i)=>(z+w*(controls[j+1][i]-z))/scale),0,0,0],
 k=[...Array(6).fill(0),...Array.from({length:spans-1},(_,i)=>(i+1)/spans),...Array(6).fill(1)],d=5;
 const s=(Math.abs(x)-.111)/L,sg=x<0?-1:1,res=[];
 for(let a=0;a<3;a++){const h=k.findIndex(z=>z>s)-1,z=c.slice(h-d,h+1);
  for(let l=1;l<=d;l++)for(let i=d;i>=l;i--){const b=h-d+i,q=(s-k[b])/(k[b+d+1-l]-k[b]);z[i]=(1-q)*z[i-1]+q*z[i];}res.push(z[d]*(a===1?1:sg));
  c=c.slice(1).map((z,i)=>(z-c[i])*d/(k[i+d+1]-k[i+1])/L);k=k.slice(1,-1);d--;}
 return res;
}
function rotate(x,t,jets){
 const [P,V,U,A,B,C]=jets,[b,v,a]=at(x,t),c=Math.cos(b),s=Math.sin(b),R=w=>[c*w[0]+s*w[2],w[1],c*w[2]-s*w[0]],J=w=>[w[2],0,-w[0]],
  pre=[P[0]-x,0,P[2]],vel=[V[0]-1,V[1],V[2]],q=J(pre),r=J(q),l=J(vel),m=J(U);
 const pos=R(pre),vv=R(vel.map((z,i)=>z+v*q[i])),aa=R(A.map((z,i)=>z+2*v*l[i]+a*q[i]+v*v*r[i]));
 return [[x+pos[0],P[1],pos[2]],[1+vv[0],vv[1],vv[2]],R(U),aa,R(B.map((z,i)=>z+v*m[i])),R(C)];
}
function create(request){const parent=require("./3f95_r262_spatial_wing_jet_table.cjs").create({...request,held:false});
 return {register:parent.register,ring(x){const row=parent.ring(x);row.jets=row.jets.map((z,j)=>z.map(vec=>{
 let vs=rotate(x,request.phases[j],vec);if(!request.held)return vs;
 const g=parent.register[j],c=Math.cos(g.angle),s=Math.sin(g.angle);return vs.map((v,i)=>{const y=v[1]-(i?0:g.grip[1]),z=v[2]-(i?0:g.grip[2]);
 return [v[0],(i?0:.005)+c*y+s*z,-s*y+c*z];});}));return row;}};}
module.exports={at,rotate,create,controls};
