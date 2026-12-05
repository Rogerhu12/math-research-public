/** Cubic angular-speed proxies on the complete guarded field, with real slab errors.
 * Both output polynomials are binary trials. The radius in p is charged by the
 * existing R409 parameter derivative, apart from the central time interpolation.
 */
import { writeFileSync } from 'node:fs';
import { metric, ivMetric, rootTable, radialDrift, warpJetBudget } from './2026-12-05-a95a6ced-threecycle-clock-field.mjs';
const J=Number(process.argv[2]), path=process.argv[3];
if (!(Number.isInteger(J)&&J>=1024&&path)) throw Error('expected J and the output path');
const c=2/3-.0000993993685275221,h=Math.PI/(2*J);
const upper=x=>Math.abs(x)*(1+3e-12)+1e-16, out=[];
const rho=(t)=>{const m=metric(t,c);return [m[0],m[0]*m[4]];};
const [co]=rootTable(128);
for(let j=0;j<J;j++){
 const t=j*h,v=[0,1/3,2/3,1].map(z=>rho(t+h*z));
 const p=[0,1].map(k=>{
  const a=v[0][k],b=v[1][k],d=v[2][k],e=v[3][k],q=b-a,w=d-2*b+a,r=e-3*d+3*b-a;
  return [a,3*q-1.5*w+r,4.5*(w-r),4.5*r];});
 const mx=[0,0],jb=warpJetBudget(t,h,c),dr=radialDrift(t-4e-15,t+h+4e-15,c);
 if(jb.complex>2)throw Error('guarded time proxy too large');
 for(let i=0;i<=64;i++){
  const z=i===64?1:(1-co[i])/2,mt=t+h*z;
  const rt=ivMetric(mt-5e-15,mt+5e-15,c),a=rt.coef[0],n=rt.n;
  const pair=[a,[Math.min(a[0]*n[0],a[0]*n[1],a[1]*n[0],a[1]*n[1])-2e-14,
   Math.max(a[0]*n[0],a[0]*n[1],a[1]*n[0],a[1]*n[1])+2e-14]];
  for(let k=0;k<2;k++){
   let P=((p[k][3]*z+p[k][2])*z+p[k][1])*z+p[k][0];
   const round=3e-13*(1+p[k].reduce((x,y)=>x+Math.abs(y),0));
   mx[k]=Math.max(mx[k],Math.abs(P-pair[k][0])+round,Math.abs(P-pair[k][1])+round);}}
 const errs=mx.map((x,k)=>{
  const w=upper((k?100:6)*jb.ray);
  const entire=upper((k?200:12)+p[k].reduce((sum,y,l)=>sum+Math.abs(y)*1.125**l,0));
  const tail=upper(entire*2**-45);
  return upper((x+w+tail)/(1-.5*(46*Math.PI/128)**2)+tail+w+(k?dr[4]:dr[0]));});
 out.push(...p[0],...p[1],...errs);
}
const x=Float64Array.from(out);writeFileSync(path,Buffer.from(x.buffer));
console.log(JSON.stringify({J,bytes:x.byteLength,maximal:[0,1].map(k=>{let a=0;for(let j=0;j<J;j++)a=Math.max(a,out[10*j+8+k]);return a;})}));
