"use strict";
/* Continuous cone-side C2 Hermite bridge bounds, interval by interval.
 * The coefficients are the TRUE original ODE two-jet differences. The input
 * gives full-circle C0 bounds for their explicitly paid angular derivatives.
 * No endpoint radius, Fourier error or physical mean is redefined here.
 */
const {Q}=require("./keep_macro_variable_anisotropy.cjs");
const q=(n,d=1)=>new Q(BigInt(n),BigInt(d)),parse=x=>typeof x==="string"?new Q(...x.split("/")):x;
const O=q(1),Z=q(0),max=(a,b)=>a.cmp(b)>=0?a:b;
function sqrtUp(x){
 x=parse(x);if(x.n<0n)throw Error("Negative square");if(x.n===0n)return Z;
 const den=1n<<160n,num=(x.n*den*den+x.d-1n)/x.d;
 let y=1n<<BigInt(Math.ceil(num.toString(2).length/2));for(;;){const z=(y+num/y)/2n;if(z>=y)break;y=z;}
 return q(y*y<num?y+1n:y,den);
}
function choose(n,k){if(k<0||k>n)return 0n;let a=1n;for(let i=1;i<=k;i++)a=a*BigInt(n-i+1)/BigInt(i);return a;}
const derivative=p=>p.length===1?[Z]:p.slice(1).map((x,i)=>x.mul(q(i+1)));
function affine(p,a,b){
 const r=Array(p.length).fill(Z);
 for(let j=0;j<p.length;j++)for(let k=0;k<=j;k++)r[k]=r[k].add(p[j].mul(q(choose(j,k))).mul(a.pow(j-k)).mul(b.pow(k)));
 return r;
}
function bound(p){
 const n=p.length-1;let b=Z;
 for(let k=0;k<=n;k++){let c=Z;for(let j=0;j<=k;j++)c=c.add(p[j].mul(q(choose(k,j),choose(n,j))));b=max(b,c.abs());}
 return b;
}
function multiplyX(p,left,width){
 const r=Array(p.length+1).fill(Z);
 for(let k=0;k<p.length;k++){r[k]=r[k].add(p[k].mul(left));r[k+1]=r[k+1].add(p[k].mul(width));}return r;
}
function value(p,x){let y=Z;for(let k=p.length-1;k>=0;k--)y=y.mul(x).add(p[k]);return y;}
function kernel(j,special=false){
 if(![0,1,2].includes(j))throw Error("Not a two-jet");
 if(special){
  if(j!==0)throw Error("Only the zero jet has the piecewise cutoff");
  const a=q(1,64),m=O.sub(a),c=a.div(m);
  return [
   {left:Z,right:a,power:[O,Z,Z,c.neg(),c.div(q(2))]},
   {left:a,right:O.sub(a),power:[O.sub(c.div(q(2))),O.sub(a.mul(q(2))).div(m).neg()]},
   {left:O.sub(a),right:O,power:[c.div(q(2)),c.neg(),Z,c,c.div(q(-2))]}
  ];
 }
 const coefficients=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,"1/2","-3/2","3/2","-1/2"]][j].map(x=>typeof x==="string"?parse(x):q(x));
 return [{left:Z,right:O,power:coefficients}];
}
function exactKernelValues(j,x,width,special=false){
 x=parse(x);width=parse(width);if(x.cmp(Z)<0)throw Error("Bridge extends toward increasing s only");
 if(x.cmp(width)>0)return [Z,Z,Z];
 const z=x.div(width),pieces=kernel(j,special),p=pieces.find(p=>z.cmp(p.left)>=0&&z.cmp(p.right)<=0);
 if(!p)throw Error("Kernel coverage gap");
 const span=p.right.sub(p.left),local=z.sub(p.left).div(span),scale=width.mul(span),out=[];let a=p.power;
 for(let d=0;d<=2;d++){out.push(value(a,local).mul(width.pow(j)).div(scale.pow(d)));a=derivative(a);}
 return out;
}
function kernelBounds(term,left,right){
 const h=term.width,mid=left.add(right).div(q(2));
 if(mid.cmp(h)>=0)return {f:Z,df:Z,ddf:Z,xf:Z,xdf:Z};
 const p=term.pieces.find(p=>mid.cmp(h.mul(p.left))>=0&&mid.cmp(h.mul(p.right))<=0);
 if(!p)throw Error("A partition cell crosses an unregistered kernel piece");
 const span=p.right.sub(p.left),scale=h.mul(span),a=left.sub(h.mul(p.left)).div(scale),b=right.sub(left).div(scale);
 if(a.cmp(Z)<0||a.add(b).cmp(O)>0)throw Error("A kernel restriction leaves its piece");
 let coefficients=p.power;const polynomials=[];
 for(let d=0;d<=2;d++){polynomials.push(affine(coefficients,a,b).map(c=>c.mul(h.pow(term.j)).div(scale.pow(d))));coefficients=derivative(coefficients);}
 return {f:bound(polynomials[0]),df:bound(polynomials[1]),ddf:bound(polynomials[2]),xf:bound(multiplyX(polynomials[0],left,right.sub(left))),xdf:bound(multiplyX(polynomials[1],left,right.sub(left)))};
}
function certify(ports,options={}){
 if(!Array.isArray(ports.bounds)||ports.bounds.length!==3||!Array.isArray(ports.normal_derivative_bounds)||ports.normal_derivative_bounds.length!==2)throw Error("Incomplete paid two-jet bounds");
 const n1=parse(ports.normal_derivative_bounds[0]),n2=parse(ports.normal_derivative_bounds[1]);
 const r0=parse(options.radius_lower||"615612741709189/1000000000000000"),baseR=parse(options.base_radius||"685587/500000"),baseS=parse(options.base_support||"154367/125000"),baseK=parse(options.base_curvature||"401/1000"),rs=parse(options.radial_slope_absolute||"1/1");
 const widths=options.widths||[["1/100000","8/25"],["1/100000000","1/100000000"],["1/100000000","1/100000000"]];
 if(widths.length!==3||widths.some(x=>x.length!==2))throw Error("All six exact widths are required");
 if(n1.n<0n||n2.n<0n||baseR.n<0n||baseK.n<0n||r0.n<=0n||rs.n<0n||rs.cmp(O)>0)throw Error("Invalid paid geometric bounds");
 const terms=[];
 for(let j=0;j<3;j++)for(let k=0;k<2;k++){
  const normal=k===0,width=parse(widths[j][k]),name=normal?"normal_scalar":"tangent_vector";
  const norms=ports.bounds[j][name].map(parse);
  if(norms.length!==3||norms.some(x=>x.n<0n)||width.cmp(Z)<=0||width.cmp(q(8,25))>0)throw Error("Unpaid norm or cone-side width");
  terms.push({j,normal,width,norms,pieces:kernel(j,j===0&&!normal)});
 }
 const longest=terms.reduce((m,t)=>max(m,t.width),Z),minimumRadius=parse(options.minimum_cone_radius||"5314247560297185/18014398509481984");
 if(r0.sub(rs.mul(longest)).cmp(minimumRadius)<0)throw Error("The bridge leaves the paid original cone domain");
 const cells=options.subdivisions||24;if(!Number.isInteger(cells)||cells<1||cells>256)throw Error("Invalid verification partition");
 const nodes=new Map([["0/1",Z]]);
 for(const t of terms)for(const p of t.pieces)for(let k=0;k<=cells;k++){
  const x=t.width.mul(p.left.add(p.right.sub(p.left).mul(q(k,cells))));nodes.set(x.toString(),x);
 }
 const partition=[...nodes.values()].sort((a,b)=>a.cmp(b));
 const rows=[];let metric=Z,hessian=Z,differential=Z,position=Z,curvature=Z,radius=Z,support=baseS;
 for(let c=0;c+1<partition.length;c++){
  const left=partition[c],right=partition[c+1],r=r0.sub(rs.mul(right));if(r.cmp(Z)<=0)throw Error("Nonpositive original radius");
  let p=Z,d=Z,H=Z,first=Z;
  const contributions=[];
  for(const t of terms){
   const b=kernelBounds(t,left,right),[a,au,auu]=t.norms;
   const u1=t.normal?sqrtUp(au.pow(2).add(a.mul(n1).pow(2))):au;
   const u2=t.normal?auu.add(au.mul(n1).mul(q(2))).add(a.mul(n2)):auu;
   const dr=b.df.mul(a),dt=b.f.mul(u1),dz=sqrtUp(dr.pow(2).add(dt.div(r).pow(2)));
   const f=t.normal?baseK.mul(sqrtUp(b.xdf.mul(a).pow(2).add(b.xf.mul(au).div(r).pow(2)))).add(b.f.mul(a).mul(n1).div(r)):dz;
   const rr=b.ddf.mul(a),mixed=b.df.mul(u1).div(r).add(rs.mul(dt).div(r.pow(2)));
   const uu=b.f.mul(u2).div(r.pow(2)).add(rs.mul(dr).div(r));
   const hh=max(rr,uu).add(mixed);
   p=p.add(b.f.mul(a));d=d.add(dz);H=H.add(hh);first=first.add(f);
   contributions.push({j:t.j,type:t.normal?"normal":"tangent",first_metric_half:f.toString(),differential:dz.toString(),hessian:hh.toString()});
  }
  const e=first.mul(q(2)).add(d.pow(2));if(e.cmp(O)>=0||d.cmp(O)>=0)throw Error("Bridge loses a positive metric");
  const K=baseK.add(H).div(O.sub(e)),normalChange=d.mul(q(2)).div(O.sub(d)),R=baseR.add(p),sigma=baseS.sub(baseR.mul(normalChange)).sub(p);
  metric=max(metric,e);hessian=max(hessian,H);differential=max(differential,d);position=max(position,p);curvature=max(curvature,K);radius=max(radius,R);support=support.cmp(sigma)<=0?support:sigma;
  rows.push({left:left.toString(),right:right.toString(),radius_lower:r.toString(),metric:e.toString(),curvature:K.toString(),support:sigma.toString(),radius:R.toString(),contributions});
 }
 const quantities={metric,curvature,support,radius,hessian,differential,position};
 return {kind:"HELD10-CONTINUOUS-CONE-SIDE-SEGMENTED-BRIDGE-NORMS-v1",widths:terms.map(t=>({s_derivative:t.j,type:t.normal?"normal":"tangent",width:t.width.toString(),kernel:t.j===0&&!t.normal?"three-piece quartic layer 1/64":"quintic Hermite"})),base:{radius_lower:r0.toString(),radius:baseR.toString(),support:baseS.toString(),curvature:baseK.toString(),radial_slope_absolute:rs.toString()},exact:Object.fromEntries(Object.entries(quantities).map(([k,v])=>[k,v.toString()])),display:Object.fromEntries(Object.entries(quantities).map(([k,v])=>[k,v.num()])),rows,
  metric_budget_met:metric.cmp(q(1,100000000000n))<=0,geometry_budget_met:curvature.cmp(q(33,10))<=0&&support.cmp(q(31,100))>=0&&radius.cmp(q(149,100))<=0,closed_surface_complete:false};
}
module.exports={certify,kernel,exactKernelValues,kernelBounds,affine,bound,derivative,value,sqrtUp,q,parse};
