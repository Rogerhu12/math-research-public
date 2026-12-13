'use strict';

const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {projectedStrip}=require('./r940_certify_the_two_rolling_sides_and_initial_diameter_of_the_material_strip_crossing_the_missing_disk.js');

const positivePanels=[[82,84,0],[254,262,0],[262,268,12],[268,277,46],[65,82,73],[277,289,69],[48,65,78],[289,302,78],[0,48,82],[302,360,82]];
const negativePanels=[[53,58,-10],[260,265,-10],[48,53,77],[265,273,77],[30,48,83],[273,292,83],[0,30,86],[292,360,86]];
function panelTest(base,negative=false){
 const panels=negative?negativePanels:positivePanels;
 const {I,Q,one,zero,pi,scale,add,sub,neg,div,mul,root,sq,trig}=base.g;
 const dot=(x,y)=>x.map((v,i)=>mul(v,y[i])).reduce(add);
 const cross=(x,y)=>x.map((_,i)=>sub(mul(x[(i+1)%3],y[(i+2)%3]),mul(x[(i+2)%3],y[(i+1)%3])));
 const diff=(x,y)=>x.map((a,i)=>sub(a,y[i])),middle=x=>I((x[0]+x[1])/2);
 const vdeg=n=>{const a=div(scale(pi,n),I(180));return[trig(a,true),trig(a,false)]};
 const norm2=(x,y)=>root(add(sq(x),sq(y)));
 function maximum(p,q,U,V){
  const start=add(mul(p,U[0]),mul(q,U[1])),end=add(mul(p,V[0]),mul(q,V[1]));
  const a=sub(mul(U[0],q),mul(U[1],p)),b=sub(mul(V[1],p),mul(V[0],q));
  return a[1]<0||b[1]<0 ? Math.max(start[1],end[1]) : norm2(p,q)[1];
 }
 const arcs=panels.map(([x,y,u])=>{let A=[];for(let lo=x;lo<y;lo+=85)A.push([vdeg(lo),vdeg(Math.min(lo+85,y))]);return [A,vdeg(u)]});
 const R=Q(87,100),r=add(negative?I(1.23025,1.23027):one,R);
 return function test(t){
  const T=t.anchor.T,N=t.anchor.N,E=T.map(k=>div(k,root(dot(T,T)))),J=cross(E,N),O=diff(t.anchor.v[0],N);
  let min=100,count=0,active=null,byPanel=panels.map(()=>100);
  for(let i=0;i<t.world.length;i++){
   const A=diff(t.midpoints[i].v[2],O),D=diff(t.world[i].T,t.world[i].Np.map(x=>mul(x,R)));
   const nr=div(root(dot(t.world[i].T,t.world[i].T)),Q(92,100))[1];
   const slope=q=>{const x=dot(q,t.world[i].Np);return sub(dot(q,t.world[i].T),mul(R,[Math.max(-nr,x[0]),Math.min(nr,x[1])]));};
   const full=[E,N,J].map(q=>add(dot(q,A),mul(slope(q),scale([-t.dt[1],t.dt[1]],.5))));
   const c=full.map(middle),eps=root(full.map((v,k)=>sq(sub(v,c[k]))).reduce(add));
   const X=sub(c[0],negative?I(-2.225913,-2.225563):I(2)),Y=c[1],Z=negative?c[2]:sub(c[2],I(2));
   const d0=add(add(sq(X),sq(Y)),add(sq(Z),sq(r)));
   const cz=root(add(add(sq(X),sq(Y)),sq(Z)));
   if(sub(sub(cz,r),eps)[0]>1.75){count+=panels.length;continue;}
   for(let k=0;k<arcs.length;k++){
    const [A,U]=arcs[k];
    const h=Math.max(...A.map(([u,v])=>maximum(Y,negative?Z:neg(X),u,v)));
    const support=maximum(I(h),negative?neg(X):Z,U,[zero,one]);
    const val=sub(root(sub(d0,scale(mul(r,I(support)),2))),eps)[0];count++;
    byPanel[k]=Math.min(byPanel[k],val);if(val<min){min=val;active=[i,k];}
   }
  }
  return {min,count,active,byPanel};
 };
}
function runRange(start,end,step,F,subdivision,nb,negative=false){
 const panels=negative?negativePanels:positivePanels;
 const {cfg,base}=certifiedBase(),shared=makeSharedLatitudeTable(base,F,subdivision),test=panelTest(base,negative);
 const cuts=[-245,-100,0,150,300,450,600,750,900,1050,1150,1250,1350,1420,1480,1520,1557];
 const {Q}=base.g;const out={min:100,tests:0,visits:0,rows:[]};
 for(let i=start;i<end;i++){
  let lo=cuts[i],hi=cuts[i+1],N=Math.ceil((hi-lo)/step),row={lo,hi,min:100,failed:[],tests:0,byPanel:panels.map(()=>100)};
  for(let j=0;j<N;j++){
   const a=Q(lo*N+(hi-lo)*j,1000*N),b=Q(lo*N+(hi-lo)*(j+1),1000*N),t=relativeTongueTable(shared,cfg,a[0],b[1],F,subdivision,121,192);
   for(const [part,s] of [t,projectedStrip(t,base.g,F,nb,[311,348,805])].entries()){
    const v=test(s);row.byPanel=row.byPanel.map((a,k)=>Math.min(a,v.byPanel[k]));row.min=Math.min(row.min,v.min);row.tests+=v.count;out.visits++;
    if(v.min<=1.741)row.failed.push([j,N,part,v.min,...(v.active||[])]);
   }
  }
  out.min=Math.min(out.min,row.min);out.tests+=row.tests;out.rows.push(row);
 }
 return out;
}
function verify(negative=false){
 const split=negative?11:9;
 const rows=runRange(0,split,20,768,16,32,negative).rows.concat(runRange(split,16,5,768,20,48,negative).rows);
 if(rows.some(z=>z.failed.length))throw Error('unresolved spherical extension');
 return {side:negative?'negative':'positive',tests:rows.reduce((s,x)=>s+x.tests,0),lower:Math.min(1.75,...rows.map(r=>r.min)),rows};
}
if(require.main===module)console.log(JSON.stringify(verify(process.argv[2]==='negative'),null,2));
module.exports={runRange,verify,positivePanels,negativePanels};
