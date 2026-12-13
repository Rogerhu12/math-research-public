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
function verifyCoverage(start=0,end=11){
 const {base,cfg}=certifiedBase(),{Q}=base.g,F=1152,subdivision=16,B=makeSharedLatitudeTable(base,F,subdivision),phases=[-245,0,300,600,770,1265,1350,1420,1470,1510,1540,1557],rows=[];
 for(let j=start;j<Math.min(end,phases.length-1);j++){
   const a=phases[j],b=phases[j+1],row={a,b,visits:0,near:0,positive:0,negative:0,unresolved:0,maxNear:0,minClear:1};
   function visit(k,n){
     const lo=Q(a*n+k*(b-a),1000*n)[0],hi=Q(a*n+(k+1)*(b-a),1000*n)[1],t=relativeTongueTable(B,cfg,lo,hi,F,subdivision,121,192),q=checkTime(base,t,F);
     row.visits++;
     if(b<=770 && q.positive>.342){row.positive++;row.minClear=Math.min(row.minClear,q.positive);return;}
     if(a>=1265 && q.negative>.342){row.negative++;row.minClear=Math.min(row.minClear,q.negative);return;}
     if(a>=770 && b<=1265){return;}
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

function slabBoundary(base,t,F,ds){
 const {Q,add,sub,mul,scale,trig}=base.g,{minus,dot,norm,cross,unit}=vectorOperations(base),E=unit(t.anchor.T),N=t.anchor.N,J=cross(E,N),O=minus(t.anchor.v[0],N);
 const y=[277,4017,2780].map(v=>Q(v,1000)),world=y.map((_,i)=>add(O[i],add(mul(E[i],y[0]),add(mul(N[i],y[1]),mul(J[i],y[2])))));
 const knots=[[312,645],[314,660],[316,697],[318,730],[320,768],[322,800],[345,800],[347,790]],R=Q(83,100),w0=312*F/384,w1=347*F/384;
 function top(i){const n=knots.findIndex(([j])=>i<=j*F/384);if(n===0)return Q(645,1000);const [a,x]=knots[n-1],[b,z]=knots[n],d=F*(b-a);return Q(x*d+(384*i-a*F)*(z-x),1000*d);}
 let lateral=Infinity,plus=Infinity,minusLayer=Infinity,count=0;
 const half=scale(t.dt,.5);
 for(let i=w0;i<w1;i++){
   const bounds=[0];if(i===w0)bounds.push(-1);if(i===w1-1)bounds.push(1);
   for(const edge of bounds){
     const height=edge<0?top(i):edge>0?top(i+1):[Math.min(top(i)[0],top(i+1)[0]),Math.max(top(i)[1],top(i+1)[1])];
     const dw=edge?scale(half,edge):[-half[1],half[1]],v=t.midpoints[i].v[0].map((x,j)=>add(x,mul(dw,t.world[i].T[j]))),normal=t.midpoints[i].N.map((x,j)=>add(x,mul(dw,t.world[i].Np[j])));
     for(let k=-2;k<ds;k++){
       const s=k===-2?Q(0,1):k===-1?height:[mul(height,Q(k,ds))[0],mul(height,Q(k+1,ds))[1]],a=mul(t.H.om,s),c=trig(a,true),n=trig(a,false);
       const rotated=[add(mul(c,world[0]),mul(n,world[1])),sub(mul(c,world[1]),mul(n,world[0])),sub(world[2],mul(t.H.h,s))],d=minus(v,rotated);
       if(k<0||edge)lateral=Math.min(lateral,norm(cross(d,normal))[0]);
       else{
         const rn=normal.map(x=>mul(R,x));
         plus=Math.min(plus,norm(d.map((x,j)=>add(x,rn[j])))[0]);
         minusLayer=Math.min(minusLayer,norm(minus(d,rn))[0]);
       }
       count++;
     }
   }
 }
 return {lateral,plus,minusLayer,count};
}
function verifySlab(lo=770,hi=1265,F=768,ds=40,goal=.342){
 const {base,cfg}=certifiedBase(),{Q}=base.g,g=makeSharedLatitudeTable(base,F,16),stats={lo,hi,F,ds,visits:0,leaves:0,lateral:99,plus:99,minusLayer:99,count:0,bad:[]};
 function visit(k,n){
   const l=Q(lo*n+(hi-lo)*k,1000*n)[0],u=Q(lo*n+(hi-lo)*(k+1),1000*n)[1],t=relativeTongueTable(g,cfg,l,u,F,16,121,192),q=slabBoundary(base,t,F,ds);
   stats.visits++;stats.count+=q.count;
   if(Math.min(q.lateral,q.plus,q.minusLayer)<goal&&n<256){visit(2*k,2*n);visit(2*k+1,2*n);return;}
   stats.leaves++;for(let x of ['lateral','plus','minusLayer'])stats[x]=Math.min(stats[x],q[x]);
   if(Math.min(q.lateral,q.plus,q.minusLayer)<goal)stats.bad.push([l,u,q.lateral,q.plus,q.minusLayer]);
 }
 visit(0,1);return stats;
}
if(require.main===module){
 const outside=verifyCoverage(),slab=verifySlab(),diameter=initialScrewDiameterAgainstBall()+.18;
 console.log(JSON.stringify({outside,slab,diameter}));
 if(outside.some(row=>row.unresolved)||slab.bad.length||diameter>=4.71)throw Error('unresolved embedded filling test');
}
module.exports={checkTime,verifyCoverage,slabBoundary,verifySlab,initialScrewDiameterAgainstBall};
