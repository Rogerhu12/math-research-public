"use strict";
// node r940_seven_rigid_marks.js
// Units of 1e-9. Each pair consists of the initial and final positions.
// Rigid transformations, with translations eliminated by variance.
const pairs = [
  [[1688873106,3212176933,-2336824285],[2814244571,3212176933,626951037]],
  [[-2807834454,3212176933,655061667],[-1712156517,3212176933,-2319818995]],
  [[-1811359952,2910099495,-2722415266],[1784045686,2910099495,-2740392444]],
  [[2807834454,-3212176933,655061667],[1712156517,-3212176933,-2319818995]],
  [[-1688873106,-3212176933,-2336824285],[-2814244571,-3212176933,626951037]],
  [[27972,-2910099495,-42041],[-27550,-2910099495,-42319]],
  [[1811359952,-2910099495,-2722415266],[-1784045686,-2910099495,-2740392444]]
];
function forms(orientation){
  return pairs.map(([U,Q])=>{
    const P=[U[0]*orientation,U[1],U[2]];
    const D=P.map((x,i)=>x-Q[i]),R=P.map((x,i)=>x+Q[i]);
    // q P - Q q with q in scalar-first order
    return [[0,...D.map(x=>-x)],[D[0],0,R[2],-R[1]],
               [D[1],-R[2],0,R[0]],[D[2],R[1],-R[0],0]];
  });
}
// Floating Frank-Wolfe steps choose trial weights only.
const propose = (M,q,steps=10)=>{let b=M.map(r=>r.map(v=>v[0]*q[0]+v[1]*q[1]+v[2]*q[2]+v[3]*q[3])),m=b[0].slice(),a=b.map((c,i)=>+(i===0)),r=0
for(let h=0;h<steps;h++){let j=0,s=-1
for(let k=0;k<b.length;k++){let d=0;for(let p=0;p<4;p++)d+=(b[k][p]-m[p])**2;if(d>s){s=d;j=k}}
if(s-r<1e-11||h==steps-1)return {r:Math.sqrt(r),hi:Math.sqrt(s),a}
let t=(s-r)/(2*s);for(let i=0;i<4;i++)m[i]+=t*(b[j][i]-m[i]);for(let i=0;i<b.length;i++)a[i]*=1-t;a[j]+=t;r+=s*t*t}};
function check(orientation,price){
 const scale=1000000000;
 const integer=forms(orientation);
 const M=integer.map(r=>r.map(row=>row.map(v=>v/scale)));
 const Z=integer.map(r=>r.map(row=>row.map(x=>BigInt(x))));
 const total=1048576, W=BigInt(total);
 const target=BigInt(price)*1000000n; // thousandths of world length
 function dot(x,y){let s=0n;for(let i=0;i<4;i++)s+=x[i]*y[i];return s}
 function verify(q,basis,weights){
   const sum=[0n,0n,0n,0n],mean=[0n,0n,0n,0n];
   const center=q.map(BigInt), ww=weights.map(BigInt);
   if(ww.reduce((u,v)=>u+v)!==W||ww.some(w=>w<0n))throw Error("weights");
   let images=Z.map(r=>r.map(v=>dot(v,center)));
   for(let i=0;i<Z.length;i++)for(let k=0;k<4;k++)mean[k]+=ww[i]*images[i][k];
   for(let i=0;i<Z.length;i++)if(ww[i])
      for(let k=0;k<4;k++){
          let c=ww[i]*(W*images[i][k]-mean[k]);
          for(let h=0;h<4;h++)sum[h]+=c*Z[i][k][h]
      }
   const norm=dot(sum,center)*W*W*target*target;
   if(norm<=0n)return false;
   for(let mask=0;mask<8;mask++){
      const x=center.slice();
      for(let j=0;j<3;j++)x[basis[j]]+=mask&(1<<j)?1n:-1n;
      const t=dot(sum,x);
      if(t<=0n||t*t<=dot(x,x)*norm)return false;
   }
   return true
 }
 let tested=0,accepted=0,maxlevel=0;
 function cover(q,axes,depth){
   tested++;maxlevel=Math.max(maxlevel,depth)
   const p=propose(M,q,depth<4?24:depth<7?90:860);
   if(p.r>Math.hypot(...q)*price*.001){
     let weights=p.a.map(x=>Math.floor(total*x));
     weights[p.a.indexOf(Math.max(...p.a))]+=total-weights.reduce((a,b)=>a+b);
     if(verify(q,axes,weights)){accepted++;return}
   }
   if(depth>=16)throw Error(JSON.stringify({q,depth,price,r:p.r/Math.hypot(...q),upper:p.hi/Math.hypot(...q)}))
   for(let i=0;i<8;i++){
     const x=q.map(v=>2*v);
     for(let h=0;h<3;h++)x[axes[h]]+=i&(1<<h)?1:-1;
     cover(x,axes,depth+1)
   }
 }
 for(let i=0;i<4;i++){
   let a=[0,1,2,3];a.splice(i,1);
   cover([0,1,2,3].map(j=>+(j==i)),a,0)
 }
 return {orientation,price,tested,accepted,maxlevel}
}

for(const s of [1,-1]) console.log(check(s,s===1?3032:3070));
