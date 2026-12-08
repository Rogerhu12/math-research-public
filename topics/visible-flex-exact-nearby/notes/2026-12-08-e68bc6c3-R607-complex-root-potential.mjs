import {readFileSync} from 'node:fs';
import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const read=p=>JSON.parse(readFileSync(p,'utf8'));
const abs=z=>[0n,z[1]>-z[0]?z[1]:-z[0]],up=z=>[z[1],z[1]],mag=z=>up(abs(z));
const hull=([l,r])=>[I(l)[0],I(r)[1]],sum=a=>a.reduce(add,Z);
const choose=(n,k)=>{let x=1;for(let i=1;i<=k;i++)x=x*(n+1-i)/i;return x;};
const warp=I(.43),base=div(scale(add(U,sq(warp)),3),sub(U,sq(warp))),swing=div(scale(warp,3),sub(U,sq(warp)));
function deriv(c,odd){
 const s=Array(c.length+1).fill(Z);
 for(let j=0;j<c.length;j++){
  const a=scale(c[j],odd?j:-j);
  s[j]=add(s[j],mul(base,a));
  if(!odd&&j===0)continue;
  const v=mul(swing,a);s[j+1]=add(s[j+1],v);
  if(odd||j!==1)s[Math.abs(j-1)]=add(s[Math.abs(j-1)],v);
 }
 return s;
}
function series(c,n){const out=[c];for(let j=0;j<n;j++)out.push(deriv(out[j],Boolean(j%2)));return out;}
function square(c,odd){
 const z=Array(2*c.length-1).fill(Z);
 for(let i=0;i<c.length;i++)for(let j=0;j<=i;j++){
  const v=scale(mul(c[i],c[j]),1,i===j?2:1);
  z[i-j]=add(z[i-j],v);z[i+j]=odd?sub(z[i+j],v):add(z[i+j],v);
 }
 return z;
}
const constants=[
 {w:['1.0019709582247','1.0019709582270'],um:'.046',q:'1.007004244',W:'2.05',floorW:'.52',floorB:'.449'},
 {w:['1.5927925183477','1.5927925183532'],um:'.391',q:'.919527398',W:'2.14',floorW:'.93',floorB:'.400'}
];
function physical(sl,field,c){
 const w=hull(c.w),w2=sq(w),ub=I(c.um),u=[-ub[1],ub[1]],q=I(c.q),Wmax=I(c.W),Wmin=I(c.floorW),bmin=I(c.floorB);
 const v=sl.v.map(hull),p=sl.p.map(hull),vs=series(v,4),ps=series(p,3);
 const squareP=square(p,false),squareA=square(vs[1],true);
 const W=squareA.map((x,j)=>sub(scale(v[j]??Z,2),div(add(x,squareP[j]??Z),w2)));
 const b=vs[2].map((x,j)=>sub(j===0?U:Z,div(add(x,mul(u,p[j]??Z)),w2)));
 const Ws=series(W,3),bs=series(b,2);
 const speed=div(mul(q,sqrt(Wmax)),mul(w,bmin)),f=div(sq(q),scale(mul(w2,sq(bmin)),2));
 const rows=[];
 for(const micro of [250,500,750,1000,1250,1500,1750,2000,2100,2250,2500,2750,3000,3200]){
  const x=scale(I(micro),1,1000000),theta=scale(mul(speed,x),1,3);
  if(theta[1]>=I('.00236')[0])continue;
  // X=3 theta and y_X=(1+r^2+2r cos(y))/(1-r^2) stays below 2.6
  // up to |Im y|=.02. The closed first-exit estimate gives |Im y|<=7.8 theta.
  const y=scale(theta,78,10);
  if(y[1]>=I('.02')[0])throw Error('Möbius strip');
  const norms=[];for(let j=0;j<200;j++){const e=exp(scale(y,j));norms.push(up(scale(add(e,div(U,e)),1,2)));}
  const norm=cs=>sum(cs.map((coef,j)=>mul(mag(coef),norms[j])));
  const pv=ps.map(norm),av=vs.slice(1).map(norm),growth=exp(scale(theta,1062));
  const ev=field.rows.v.map(a=>mul(I(a),growth)),ep=field.rows.p.map(a=>mul(I(a),growth));
  const A=ev.slice(1);
  const perturbW=k=>{
   let s=Z;
   for(let j=0;j<=k;j++)s=add(s,scale(sum([scale(mul(pv[j],ep[k-j]),2),mul(ep[j],ep[k-j]),scale(mul(av[j],A[k-j]),2),mul(A[j],A[k-j])]),choose(k,j)));
   return add(scale(ev[k],2),div(s,w2));
  };
  const Wj=Ws.map((p,k)=>add(norm(p),perturbW(k)));
  const bj=bs.map((p,k)=>add(norm(p),div(add(ev[k+2],mul(ub,ep[k])),w2)));
  const l1=div(bj[1],bmin),l2=add(div(bj[2],bmin),sq(l1)),u1=div(Wj[1],Wmin);
  const h=sum([Wj[2],mul(u1,Wj[1]),mul(l1,Wj[1])]);
  const dh=sum([Wj[3],scale(mul(Wj[2],u1),2),mul(Wj[1],sq(u1)),mul(l2,Wj[1]),mul(l1,Wj[2])]);
  const potential=mul(f,h),derivative=scale(mul(mul(speed,f),add(dh,scale(mul(l1,h),2))),1,3);
  rows.push({micros:micro,physical:toFloat(theta)[1],potentialQ160:String(potential[1]),derivativeQ160:String(derivative[1]),potential:toFloat(potential)[1],derivative:toFloat(derivative)[1]});
 }
 return rows;
}
const slices=read(process.argv[2]),field=read(process.argv[3]);
if(String(field.eta)!=='0.0000000000008449'||slices[0].panel!==741||slices[1].panel!==3688)throw Error('R612 stored input');
console.log(JSON.stringify(constants.map((c,i)=>physical(slices[i],field.items[i],c))));
