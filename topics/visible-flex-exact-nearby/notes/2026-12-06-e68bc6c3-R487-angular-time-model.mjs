/* Real cosine/sine Taylor models. Full angular products are retained.
 * Arithmetic pads each elementary binary64 operation by 8 ulps relative
 * (plus a subnormal guard); omitted time powers are charged coefficientwise.
 */
import {I,Z,add,sub,mul,div,scale,toFloat,abs} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const EPS=2**-50,TINY=1e-300;
const pad=x=>EPS*Math.abs(x)+TINY,lo=x=>x-pad(x),hi=x=>x+pad(x),upadd=(a,b)=>a===0?b:b===0?a:hi(a+b),upmul=(a,b)=>!a||!b?0:hi(a*b);
function bin(n,k){let a=1;for(let j=1;j<=k;j++)a=a*(n+1-j)/j;return a;}
export function bernsteinTimePowers(b){
 const n=b.length-1,d=b.map(x=>[x[0]<<32n,x[1]<<32n]),p=[];
 for(let j=0;j<=n;j++){p.push(scale(d[0],bin(n,j)));for(let k=0;k<n-j;k++)d[k]=sub(d[k+1],d[k]);}
 return Array.from({length:n+1},(_,k)=>{let z=Z;for(let j=k;j<=n;j++)z=add(z,scale(p[j],bin(j,k),2**j));return z;});
}
export function angularTaylor(order=6){
 const make=(degree,parity=0)=>({degree,parity,l:Array.from({length:order+1},()=>new Float64Array(degree+1)),h:Array.from({length:order+1},()=>new Float64Array(degree+1)),error:new Float64Array(degree+1)});
 function insert(a,k,n,L,H){if(L===0&&H===0)return;if(!a.l[k][n]&&!a.h[k][n]){a.l[k][n]=L;a.h[k][n]=H;}else{a.l[k][n]=lo(a.l[k][n]+L);a.h[k][n]=hi(a.h[k][n]+H);}}
 function freeze(a){
  const bounds=new Float64Array(a.degree+1);for(let n=0;n<=a.degree;n++)for(let k=0;k<=order;k++){const v=Math.max(Math.abs(a.l[k][n]),Math.abs(a.h[k][n]));if(v&&v<1e-26){a.error[n]=upadd(a.error[n],v);a.l[k][n]=a.h[k][n]=0;}else bounds[n]=upadd(bounds[n],v);}if(a.parity){a.error[0]=0;for(let k=0;k<=order;k++)a.l[k][0]=a.h[k][0]=0;bounds[0]=0;}a.bounds=bounds;return a;
 }
 function fromPowers(rows,parity=0,fees=null){
  const a=make(rows.length-1,parity);for(let n=0;n<rows.length;n++){for(let k=0;k<rows[n].length;k++){const q=rows[n][k];if(q[0]===0n&&q[1]===0n)continue;const v=toFloat(q);if(k<=order){a.l[k][n]=v[0];a.h[k][n]=v[1];}else a.error[n]=upadd(a.error[n],Math.max(Math.abs(v[0]),Math.abs(v[1])));}if(fees?.[n])a.error[n]=upadd(a.error[n],toFloat(fees[n])[1]);}return freeze(a);
 }
 const constant=x=>fromPowers([[I(x)]]),fromBernstein=b=>fromPowers(b.map(bernsteinTimePowers));
 function addModels(a,b,sign=1){
  if(a.parity!==b.parity)throw Error('angular parity mismatch');const z=make(Math.max(a.degree,b.degree),a.parity);
  for(let n=0;n<=z.degree;n++){for(let k=0;k<=order;k++){const al=a.l[k][n]||0,ah=a.h[k][n]||0,bl=b.l[k][n]||0,bh=b.h[k][n]||0;insert(z,k,n,al,ah);insert(z,k,n,sign>0?bl:-bh,sign>0?bh:-bl);}z.error[n]=upadd(a.error[n]||0,b.error[n]||0);}return freeze(z);
 }
 function targets(a,b,i,j){
  if(!a.parity&&!b.parity)return[[i+j,.5],[Math.abs(i-j),.5]];
  if(a.parity&&b.parity)return[[Math.abs(i-j),.5],[i+j,-.5]];
  const s=a.parity?i:j,c=a.parity?j:i,v=[[s+c,.5]];if(s!==c)v.push([Math.abs(s-c),s>c?.5:-.5]);return v;
 }
 function product(a,b){
  const z=make(a.degree+b.degree,a.parity^b.parity),startA=a.parity?1:0,startB=b.parity?1:0;
  for(let i=startA;i<=a.degree;i++)for(let j=startB;j<=b.degree;j++){
   const aa=a.bounds[i],bb=b.bounds[j],ae=a.error[i],be=b.error[j];if(!(aa||ae)||!(bb||be))continue;
   const ts=targets(a,b,i,j),all=upmul(upadd(aa,ae),upadd(bb,be));
   if(all<1e-27){for(const[n,f]of ts)z.error[n]=upadd(z.error[n],upmul(Math.abs(f),all));continue;}
   const fee=upadd(upadd(upmul(aa,be),upmul(bb,ae)),upmul(ae,be));
   for(const[n,f]of ts)z.error[n]=upadd(z.error[n],upmul(Math.abs(f),fee));
   for(let k=0;k<=order;k++){const al=a.l[k][i],ah=a.h[k][i];if(!al&&!ah)continue;for(let m=0;m<=order;m++){
    const bl=b.l[m][j],bh=b.h[m][j];if(!bl&&!bh)continue;
    const v=[al*bl,al*bh,ah*bl,ah*bh],L=lo(Math.min(...v)),H=hi(Math.max(...v)),radius=Math.max(Math.abs(L),Math.abs(H));
    if(k+m>order||radius<1e-29){for(const[n,f]of ts)z.error[n]=upadd(z.error[n],upmul(Math.abs(f),radius));continue;}
    for(const[n,f]of ts)insert(z,k+m,n,f>0?lo(f*L):lo(f*H),f>0?hi(f*H):hi(f*L));
   }}
  }return freeze(z);
 }
 function derivative(a){
  const z=make(a.degree,1-a.parity),sg=a.parity?1:-1;
  for(let n=1;n<=a.degree;n++){for(let k=0;k<=order;k++){const L=a.l[k][n],H=a.h[k][n];if(!L&&!H)continue;z.l[k][n]=lo(sg>0?n*L:-n*H);z.h[k][n]=hi(sg>0?n*H:-n*L);}z.error[n]=upmul(n,a.error[n]);}return freeze(z);
 }
 function coefficients(a){return Array.from(a.bounds,(v,n)=>upadd(v,a.error[n]));}
 function summary(a){const b=coefficients(a),moments=[];for(let s=0;s<=6;s++){let v=0;for(let n=0;n<b.length;n++)v=upadd(v,upmul((1+n)**s,b[n]));moments.push(v);}return {moments,coefficients:b};}
 return{order,fromPowers,fromBernstein,constant,add:addModels,subtract:(a,b)=>addModels(a,b,-1),product,derivative,coefficients,summary};
}
