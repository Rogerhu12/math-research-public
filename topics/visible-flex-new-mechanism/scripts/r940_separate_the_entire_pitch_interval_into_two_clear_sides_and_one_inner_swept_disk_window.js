'use strict';
const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {vectorOperations}=require('./r940_enclose_the_physical_volume_swept_by_an_isometric_extension_of_the_two_pole_screw.js');

function checkTime(base,t,F){
 const {Q,zero,add,sub,mul,neg,scale,trig}=base.g,{minus,dot,norm,cross,unit}=vectorOperations(base),E=unit(t.anchor.T),N=t.anchor.N,J=cross(E,N),O=minus(t.anchor.v[0],N),y=[277,4017,2780].map(x=>Q(x,1000)),R=Q(83,100),world=y.map((_,i)=>add(O[i],add(mul(E[i],y[0]),add(mul(N[i],y[1]),mul(J[i],y[2])))));
 let near=Infinity,positive=-Infinity,negative=-Infinity;
 for(let i=315;i<=331;i++){
   const m=(2*i+1)*F/768-.5;if(!Number.isInteger(m))throw Error('material station must be a true midpoint');
   const foot=t.midpoints[m],points=[zero,R,neg(R)].map(r=>foot.v[0].map((x,k)=>add(x,mul(r,foot.N[k]))));
   for(let j=7;j<=28;j++){
     const s=Q(j,50),arg=mul(t.H.om,s),a=trig(arg,true),b=trig(arg,false),dz=mul(t.H.h,s);
     for(let k=0;k<3;k++){
       const [x,y,z]=points[k],v=[sub(mul(a,x),mul(b,y)),add(mul(b,x),mul(a,y)),add(z,dz)],d=norm(minus(v,world));
       if(k===0)near=Math.min(near,d[1]);else if(k===1)positive=Math.max(positive,sub(R,d)[0]);else negative=Math.max(negative,sub(R,d)[0]);
     }
   }
 }
 return {near,positive,negative};
}
function verifyCoverage(start=0,end=14){
 const {base,cfg}=certifiedBase(),{Q}=base.g,F=1152,subdivision=16,B=makeSharedLatitudeTable(base,F,subdivision),phases=[-245,0,300,600,900,923,1100,1152,1250,1350,1420,1470,1510,1540,1557],rows=[];
 for(let j=start;j<end;j++){
   const a=phases[j],b=phases[j+1],row={a,b,visits:0,near:0,positive:0,negative:0,unresolved:0,maxNear:0,minClear:1};
   function visit(k,n){
     const lo=Q(a*n+k*(b-a),1000*n)[0],hi=Q(a*n+(k+1)*(b-a),1000*n)[1],t=relativeTongueTable(B,cfg,lo,hi,F,subdivision,121,192),q=checkTime(base,t,F);
     row.visits++;const best=Math.max(q.positive,q.negative);
     if(b<=923 && q.positive>.161){row.positive++;row.minClear=Math.min(row.minClear,q.positive);return;}
     if(a>=1152 && q.negative>.161){row.negative++;row.minClear=Math.min(row.minClear,q.negative);return;}
     if(a>=923 && b<=1152 && q.near<.182){row.near++;row.maxNear=Math.max(row.maxNear,q.near);return;}
     if(n<4096){visit(2*k,2*n);visit(2*k+1,2*n);return;}
     row.unresolved++;
   }
   visit(0,1);rows.push(row);
 }
 return rows;
}

function initialScrewDiameterAgainstBall(){
 const {base,cfg}=certifiedBase(),{Q,zero,add,sub,mul,trig}=base.g,{minus,dot,norm,cross,unit}=vectorOperations(base);
 const F=768,B=makeSharedLatitudeTable(base,F,16),h=Q(-245,1000),t=relativeTongueTable(B,cfg,...h,F,16,121,192);
 const E=unit(t.anchor.T),N=t.anchor.N,J=cross(E,N),O=minus(t.anchor.v[0],N),y=[277,4017,2780].map(x=>Q(x,1000));
 const world=y.map((_,i)=>add(O[i],add(mul(E[i],y[0]),add(mul(N[i],y[1]),mul(J[i],y[2])))));
 const half=[-t.dt[1]/2,t.dt[1]/2];let diameter=0;
 for(let i=0;i<F;i++){
   const v=t.midpoints[i].v[0].map((x,j)=>add(x,mul(half,t.world[i].T[j]))),wide=i>=311*F/384&&i<348*F/384,n=wide?40:1;
   for(let k=0;k<n;k++){
     const lo=wide?-2+808*k/n:-2,hi=wide?-2+808*(k+1)/n:2,s=[Q(Math.floor(lo),1000)[0],Q(Math.ceil(hi),1000)[1]];
     const angle=mul(t.H.om,s),a=trig(angle,true),b=trig(angle,false),X=[sub(mul(a,v[0]),mul(b,v[1])),add(mul(b,v[0]),mul(a,v[1])),add(v[2],mul(t.H.h,s))];
     diameter=Math.max(diameter,add(norm(minus(X,world)),Q(16,100))[1]);
   }
 }
 return diameter;
}
if(require.main===module){const rows=verifyCoverage(),initial=initialScrewDiameterAgainstBall();console.log(JSON.stringify({rows,initial}));if(rows.some(r=>r.unresolved)||initial>=4.529)throw Error('missing material certificate');}
module.exports={checkTime,verifyCoverage,initialScrewDiameterAgainstBall};
