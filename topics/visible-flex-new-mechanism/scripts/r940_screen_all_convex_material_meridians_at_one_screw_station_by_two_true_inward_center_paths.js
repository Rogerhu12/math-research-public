'use strict';
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');

function price(first=1557,last=1557,F=3072,subdivision=24){
 const {base,cfg}=certifiedBase();
 const b=makeSharedLatitudeTable(base,F,subdivision),g=b.g;
 const {Q,I,zero,add,sub,mul,div,sq,root}=g;
 const R=Q(87,100),t=relativeTongueTable(b,cfg,Q(first,1000)[0],Q(last,1000)[1],F,subdivision,106,192);
 const minus=(x,y)=>x.map((a,i)=>sub(a,y[i])),dot=(x,y)=>x.map((a,i)=>mul(a,y[i])).reduce(add),norm=x=>root(x.map(sq).reduce(add)),unit=x=>x.map(a=>div(a,norm(x)));
 const cross=(x,y)=>x.map((_,i)=>sub(mul(x[(i+1)%3],y[(i+2)%3]),mul(x[(i+2)%3],y[(i+1)%3])));
 const anchor=t.anchor.v[2],N=t.anchor.N,V=unit(t.anchor.T),U=cross(V,N),legs=[365,462];
 if(F%768)throw Error('stations must be present on the physical grid');
 // Entire connecting families of original inward centers lie inside the open two-radius slab, in every candidate plane.
 let slabUpper=0;
 for(let i=legs[0]*F/768;i<=legs[1]*F/768;i++){
   const d=minus(t.world[i].v[2],anchor);
   slabUpper=Math.max(slabUpper,Math.min(norm(d)[1],root(add(sq(dot(d,V)),sq(dot(d,U))))[1]));
 }
 const M=[zero,zero,zero],heights=[];
 for(let j=0;j<2;j++){
   const delta=minus(t.midpoints[legs[j]*F/768].v[2],anchor),p=dot(delta,N),x=dot(delta,V),y=dot(delta,U),w=j?Q(41,100):Q(59,100);
   const k=mul(p,sub(mul(I(4),R),p)),terms=[sub(sq(x),k),mul(x,y),sub(sq(y),k)];
   for(let l=0;l<3;l++)M[l]=add(M[l],mul(w,terms[l]));
   heights.push(p);
 }
 const shift=Q(1,20),firstDiagonal=add(M[0],shift),secondDiagonal=add(M[2],shift),det=sub(mul(firstDiagonal,secondDiagonal),sq(M[1]));
 if(slabUpper>=mul(I(2),R)[0]||heights.some(p=>p[0]<=0||p[1]>=mul(I(2),R)[0])||firstDiagonal[1]>=0||det[0]<=0)throw Error('no complete obstruction: '+JSON.stringify({slabUpper,heights,M,firstDiagonal,det}));
 return {pitch:[first,last,1000],F,subdivision,anchorFraction:[106,192],originalInwardCenterCells:legs.map(i=>i*F/768),weights:[59,41],slabUpper,heights,quadraticForm:M,negativeShift:shift[0],shiftedDeterminant:det};
}
if(require.main===module)console.log(JSON.stringify([price(1555,1556),price(1556,1557)],null,2));
module.exports={price};