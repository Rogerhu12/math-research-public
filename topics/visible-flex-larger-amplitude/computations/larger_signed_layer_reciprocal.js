'use strict';
/** Reciprocal hoop curvature R=-1/n and V=R m, where physical II_sq=-m.
 * The planar waist has R=rho(phi) and V=0 exactly at every angle.
 * Reconstruct the physical accelerations as ell=-K R-V^2/R and II_sq=-V/R.
 * The fixed word and small-branch initializer are shared with the ordinary field.
 */
const {nativeV8,physicalWord}=require('./larger_signed_layers.js');
const {initialState,refine}=require('./larger_signed_layer_refine.js');
function reciprocalV8(word,j,ord) {
 const base=nativeV8(word,j,ord),g=base.g,Z=base.Z,S=base.S,N=Z.length,n=2*j+1;
 function field(t,y,p,jac=false){
  const [rad,pr,K]=g.val(t),w=base.waist(p),fac=-g.E/(N*rad);
  const ans=jac?Array.from({length:n},()=>new Float64Array(n)):new Float64Array(n);
  for(let i=0;i<N;i++){
   const c=Z[i],s=S[i],iw=w.iw[i];
   let R=y[0],V=0,Rq=0,Vq=0;
   for(let k=0;k<j;k++){let h=2*(k+1);
    R+=c[k]*y[k+1];V+=s[k]*y[j+k+1];Rq-=h*s[k]*y[k+1];Vq+=h*c[k]*y[j+k+1];}
   const project=(a,b,col)=>{if(jac){ans[0][col]+=a;for(let k=0;k<j;k++){ans[k+1][col]+=2*c[k]*a;ans[j+k+1][col]+=2*s[k]*b;}}else{ans[0]+=a;for(let k=0;k<j;k++){ans[k+1]+=2*c[k]*a;ans[j+k+1]+=2*s[k]*b;}}};
   if(!jac){project(fac*(iw*(R*Vq-V*Rq)+pr*R*(1-V*V-K*R*R)),fac*(-iw*(K*R*Rq+V*Vq)-pr*V*(1+V*V+K*R*R)),-1);continue;}
   for(let l=0;l<n;l++){
    let a=0,b=0,aq=0,bq=0;
    if(l===0)a=1;else if(l<=j){a=c[l-1];aq=-2*l*s[l-1];}else{const k=l-j-1;b=s[k];bq=2*(k+1)*c[k];}
    project(fac*(iw*(a*Vq+R*bq-b*Rq-V*aq)+pr*((1-V*V-3*K*R*R)*a-2*R*V*b)),
     fac*(-iw*(K*(a*Rq+R*aq)+b*Vq+V*bq)-pr*((1+3*V*V+K*R*R)*b+2*K*V*R*a)),l);
   }
  }
  return ans;
 }
 function paramJac(t,y,p){let ans=Array.from({length:n},()=>new Float64Array(p.length));for(let k=0;k<p.length;k++){
  if(k>=j-1&&k<2*j-1)continue;let d=1e-6,a=Float64Array.from(p),b=Float64Array.from(p);a[k]+=d;b[k]-=d;let u=field(t,y,a),v=field(t,y,b);for(let h=0;h<n;h++)ans[h][k]=(u[h]-v[h])/(2*d);}
  return ans;}
 function boundary(p){const cap=base.capAt(p),waist=base.waist(p),y=new Float64Array(n);
  for(let i=0;i<N;i++){const v=cap.trace(1,waist.qs[i]),R=1/v[2],V=v[1]*R;y[0]+=R/N;
   for(let k=0;k<j;k++){y[k+1]+=2*Z[i][k]*R/N;y[j+k+1]+=2*S[i][k]*V/N;}}
  return y;}
 return {...base,reciprocal:true,field,fieldJac:(t,y,p)=>field(t,y,p,true),paramJac,boundary,
 left:(y,p)=>{const a=base.waist(p).co;return y.map((v,i)=>v-(i===0?g.rs:i<=j?a[i-1]:0));},
 right:(y,p)=>{const a=boundary(p);return y.slice(1).map((v,k)=>v-a[k+1]);}};
}
function changeToReciprocal(z){const j=z.j,m=nativeV8(z.word,j,z.order),N=m.Z.length;
 const Y=z.Y.map(row=>{let a=new Float64Array(2*j+1);for(let i=0;i<N;i++){const c=m.Z[i],s=m.S[i];let n=row[0],v=0;
  for(let k=0;k<j;k++){n+=c[k]*row[k+1];v+=s[k]*row[j+k+1];}const R=-1/n,V=R*v;a[0]+=R/N;for(let k=0;k<j;k++){a[k+1]+=2*c[k]*R/N;a[k+j+1]+=2*s[k]*V/N;}
 }return Array.from(a);});return {...z,Y};}

function run(options={},report=console.log){
  let z=changeToReciprocal(initialState());
  for(const spec of (options.levels||'9:8,12:9,16:10').split(',')){
    const [j,order]=spec.split(':').map(Number);
    const a=refine(z,j,order,{model:reciprocalV8,nodes:Number(options.nodes||125),
      step:.65,tol:3e-9,its:9});
    z=a.state;
    const g=physicalWord(z,Number(options.angles||57),Number(options.cells||375),
      Number(options.capCells||126),reciprocalV8);
    report({word:z.word,j,order,nodes:z.x.length,history:a.history,physical:g});
    if(options.state)require('fs').writeFileSync(options.state+'-'+j+'.json',JSON.stringify(z));
  }
  return z;
}
if(require.main===module){
  const args=process.argv.slice(2),options={};
  for(let i=0;i<args.length;i+=2)options[args[i].replace(/^--/,'')]=args[i+1];
  run(options,a=>console.log(JSON.stringify(a)));
}
module.exports={reciprocalV8,changeToReciprocal,run};
