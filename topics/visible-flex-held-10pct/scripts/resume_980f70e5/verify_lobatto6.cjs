'use strict';
const {lobatto6Cell,denseBubble,c:cn,A:An}=require('./lobatto6_shoulder_cell.cjs');
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){const t=a%b;a=b;b=t;}return a;}
function r(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return [a/g,b/g];}
const ra=(x,y)=>r(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),rm=(x,y)=>r(x[0]*y[0],x[1]*y[1]),rn=x=>[-x[0],x[1]],ri=x=>r(x[1],x[0]);
const Q=(a=0,b=0)=>[Array.isArray(a)?a:r(a),Array.isArray(b)?b:r(b)];
const qa=(x,y)=>[ra(x[0],y[0]),ra(x[1],y[1])],qn=x=>[rn(x[0]),rn(x[1])],qs=(x,y)=>qa(x,qn(y));
const qm=(x,y)=>[ra(rm(x[0],y[0]),rm(r(5),rm(x[1],y[1]))),ra(rm(x[0],y[1]),rm(x[1],y[0]))];
function qi(x){const d=ra(rm(x[0],x[0]),rn(rm(r(5),rm(x[1],x[1]))));return [rm(x[0],ri(d)),rm(rn(x[1]),ri(d))];}
const qd=(x,y)=>qm(x,qi(y)),qe=(x,y)=>x[0][0]===y[0][0]&&x[0][1]===y[0][1]&&x[1][0]===y[1][0]&&x[1][1]===y[1][1];
function qp(x,n){let z=Q(1);for(let k=0;k<n;k++)z=qm(z,x);return z;}
const c=[Q(0),Q(r(1,2),r(-1,10)),Q(r(1,2),r(1,10)),Q(1)];
const A=[
 [Q(),Q(),Q(),Q()],
 [Q(r(11,120),r(1,120)),Q(r(25,120),r(-1,120)),Q(r(25,120),r(-13,120)),Q(r(-1,120),r(1,120))],
 [Q(r(11,120),r(-1,120)),Q(r(25,120),r(13,120)),Q(r(25,120),r(1,120)),Q(r(-1,120),r(-1,120))],
 [Q(r(1,12)),Q(r(5,12)),Q(r(5,12)),Q(r(1,12))]
];
function multiply(p,q){const a=Array.from({length:p.length+q.length-1},()=>Q());for(let i=0;i<p.length;i++)for(let j=0;j<q.length;j++)a[i+j]=qa(a[i+j],qm(p[i],q[j]));return a;}
let lagrangeCount=0;
for(let j=0;j<4;j++){
 let p=[Q(1)],den=Q(1);
 for(let k=0;k<4;k++)if(k!==j){p=multiply(p,[qn(c[k]),Q(1)]);den=qm(den,qs(c[j],c[k]));}
 p=p.map(x=>qd(x,den));
 for(let i=0;i<4;i++){
  let value=Q();for(let k=0;k<p.length;k++)value=qa(value,qd(qm(p[k],qp(c[i],k+1)),Q(k+1)));
  if(!qe(value,A[i][j]))throw Error('Exact Lagrange integral mismatch.');
  lagrangeCount++;
 }
}
for(let k=0;k<=5;k++){
 let b=Q();for(let j=0;j<4;j++)b=qa(b,qm(A[3][j],qp(c[j],k)));
 if(!qe(b,Q(r(1,k+1))))throw Error('Exact moment mismatch.');
}
const leaf={children:[],size:1,gamma:1,key:'[]'},orders=[[],[leaf]],cache=new Map();
function phi(tree){
 if(cache.has(tree.key))return cache.get(tree.key);
 const values=[];
 for(let i=0;i<4;i++){
  let value=Q(1);
  for(const child of tree.children){let sum=Q();const ph=phi(child);for(let j=0;j<4;j++)sum=qa(sum,qm(A[i][j],ph[j]));value=qm(value,sum);}
  values.push(value);
 }
 cache.set(tree.key,values);return values;
}
for(let n=2;n<=6;n++){
 const candidates=orders.flat().sort((a,b)=>a.key.localeCompare(b.key)),trees=[];
 function choose(left,start,list){
  if(left===0){const key='['+list.map(x=>x.key).join(',')+']';trees.push({children:list.slice(),size:n,gamma:n*list.reduce((a,x)=>a*x.gamma,1),key});return;}
  for(let i=start;i<candidates.length;i++)if(candidates[i].size<=left){list.push(candidates[i]);choose(left-candidates[i].size,i,list);list.pop();}
 }
 choose(n-1,0,[]);orders[n]=trees;
}
let rootedCount=0;
for(const tree of orders.flat()){
 const p=phi(tree);let value=Q();for(let i=0;i<4;i++)value=qa(value,qm(A[3][i],p[i]));
 if(!qe(value,Q(r(1,tree.gamma))))throw Error('Exact rooted-tree identity mismatch: '+tree.key);
 rootedCount++;
}
const number=q=>Number(q[0][0])/Number(q[0][1])+Math.sqrt(5)*Number(q[1][0])/Number(q[1][1]);
let machineCoefficientDifference=0;
for(let i=0;i<4;i++){machineCoefficientDifference=Math.max(machineCoefficientDifference,Math.abs(cn[i]-number(c[i])));for(let j=0;j<4;j++)machineCoefficientDifference=Math.max(machineCoefficientDifference,Math.abs(An[i][j]-number(A[i][j])));}
const convergence=[];
for(const n of [2,4,8,16,32]){
 let y=1;
 for(let j=0;j<n;j++){
  const h=1/n,evaluate=x=>({f:Float64Array.of(x[0]),A:Float64Array.of(1)});let end=y*(1+h);
  for(let it=0;it<3;it++){const z=lobatto6Cell({y0:[y],y1:[end],t0:j*h,t1:(j+1)*h,evaluate});end-=z.F[0]/z.hi[0];}
  y=end;
 }
 convergence.push({cells:n,error:Math.abs(y-Math.E)});
}
const evaluate=(x,t,j)=>({f:Float64Array.of(-2*x[0]+x[0]*x[1]+Math.sin(t),x[0]*x[0]-.5*x[1]+Math.cos(t)),A:j?Float64Array.of(-2+x[1],x[0],2*x[0],-.5):null});
const base={y0:[.3,-.2],y1:[.27,-.15],t0:.21,t1:.34,evaluate},z=lobatto6Cell(base);
let derivativeDifference=0;
for(let end=0;end<2;end++)for(let j=0;j<2;j++){
 const ds=[];
 for(const h of [1e-4,5e-5]){
  const p={...base,y0:base.y0.slice(),y1:base.y1.slice(),jacobian:false},m={...base,y0:base.y0.slice(),y1:base.y1.slice(),jacobian:false},key=end?'y1':'y0';
  p[key][j]+=h;m[key][j]-=h;const a=lobatto6Cell(p).F,b=lobatto6Cell(m).F;
  ds.push(Array.from(a,(v,k)=>(v-b[k])/(2*h)));
 }
 for(let i=0;i<2;i++)derivativeDifference=Math.max(derivativeDifference,Math.abs((4*ds[1][i]-ds[0][i])/3-(end?z.hi:z.lo)[i*2+j]));
}
if(derivativeDifference>1e-10)throw Error('Independent nonlinear endpoint variation differs.');
let denseDifference=0;
const left=evaluate(base.y0,base.t0,true),right=evaluate(base.y1,base.t1,true),width=base.t1-base.t0;
for(let j=0;j<2;j++){
 const t=cn[j+1],b=denseBubble(z.bubble,t,width);
 for(let k=0;k<2;k++){
  const H=(1-t)**2*(1+2*t)*base.y0[k]+t*(1-t)**2*width*left.f[k]+t*t*(3-2*t)*base.y1[k]+t*t*(t-1)*width*right.f[k];
  denseDifference=Math.max(denseDifference,Math.abs(H+b[k]-z.stage_y[j][k]));
 }
}
if(denseDifference>1e-14)throw Error('The continuous dense field misses an original internal stage.');
const report={dense_stage_value_difference:denseDifference,exact_lagrange_integrals:lagrangeCount,exact_quadrature_moments:6,exact_tree_counts:orders.slice(1).map(x=>x.length),exact_rooted_tree_identities:rootedCount,machine_coefficient_comparison:machineCoefficientDifference,exponential_refinement:convergence,nonlinear_Schur_derivative_difference:derivativeDifference,nonlinear_stage_residual:z.stage_residual};
if(require.main===module)process.stdout.write(JSON.stringify(report,null,2)+'\n');
module.exports=report;
