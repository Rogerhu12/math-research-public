'use strict';
const w=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const physical={"J":2674,"B":1483,"width":0,"h0":-245,"h1":1557,"C":-50,"C3":3,"D":117,"D2":30,"tilt":0,"L1":655,"L7":874,"LC":123,"LS":353};
function checkMother(){const {cfg}=w.certifiedBase();for(const [key,value] of Object.entries(physical))if(cfg[key]!==value)throw Error('unexpected physical coefficient '+key);}

function attachToBothPoles(b,t){
 const {I,Q,zero,one,add,sub,mul,div,scale,sq,root}=b.g;
 const dot=(x,y)=>x.reduce((s,v,i)=>add(s,mul(v,y[i])),zero),minus=(x,y)=>x.map((v,i)=>sub(v,y[i])),mult=(x,y)=>x.map(v=>mul(v,y)),unit=x=>mult(x,div(one,root(dot(x,x)))),cross=(x,y)=>x.map((v,i)=>sub(mul(x[(i+1)%3],y[(i+2)%3]),mul(x[(i+2)%3],y[(i+1)%3]))),meet=(x,y)=>x.map((v,i)=>{const r=[Math.max(v[0],y[i][0]),Math.min(v[1],y[i][1])];if(r[0]>r[1])throw Error('peak');return r});
 const p=t.anchor,e=unit(p.T),N=p.N,J=cross(e,N),O=minus(p.v[0],N),k=t.world.length/768;
 if(!Number.isInteger(k))throw Error('station');
 const q=t.world[k],r=t.world[k-1],P=meet(q.v[0],r.v[0]),n=meet(q.N,r.N),v=minus(minus(P,mult(n,Q(88,100))),O);
 const x=dot(v,e),y=dot(v,N),z=dot(v,J),d=sub(I(2),z),radius=root(add(sq(y),sq(z)))[0];
 // Interval distance to C(t)=(2 sin t,0,2-2cos t) over 24 cells.
 const dist=gap=>root(add(sq(y),add(sq(gap[0]),sq(gap[1]))))[0];let arc=Infinity;
 for(let m=0;m<24;m++){
   const angle=mul(b.g.pi,[Q(m,48)[0],Q(m+1,48)[1]]),sn=b.g.trig(angle,false),cs=b.g.trig(angle,true);
   arc=Math.min(arc,dist([sub(x,scale(sn,2)),sub(d,scale(cs,2))]));
 }
 return {radius,arc,x,y,z};
}
function polarCover(first=-245,last=1557){
 checkMother();const {cfg,base}=w.certifiedBase(),F=768,n=8,B=w.makeSharedLatitudeTable(base,F,n);
 let minR=Infinity,minA=Infinity,L=0,visits=0;
 function visit(i,j,d){
  const lo=B.g.Q(i,1000*2**d)[0],hi=B.g.Q(j,1000*2**d)[1];
  const t=relativeTongueTable(B,cfg,lo,hi,F,n,121,192),p=attachToBothPoles(B,t);
  visits++;
  if(p.radius>4&&p.arc>3.74){minR=Math.min(minR,p.radius);minA=Math.min(minA,p.arc);L++;return}
  if(d>=9)throw Error('mixed contacts '+JSON.stringify([i,j,d,p]));
  visit(2*i,i+j,d+1);visit(i+j,2*j,d+1);
 }
 for(let i=first;i<last;i+=80)visit(i,Math.min(last,i+80),0);
 const initial=attachToBothPoles(B,relativeTongueTable(B,cfg,...B.g.Q(-245,1000),F,n,121,192));
 return {first,last,minR,minA,visits,L,initial};
}
if(require.main===module)console.log(JSON.stringify(polarCover()));
