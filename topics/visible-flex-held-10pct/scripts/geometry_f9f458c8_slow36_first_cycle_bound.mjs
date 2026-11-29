function outwardFirstCycle(profile,ratio,fullColumn,cells=48) {
 const gcd=(a,b)=>{if(a<0n)a=-a;while(b){const z=a%b;a=b;b=z;}return a;};
 const Q=(n,d=1n)=>{if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return [n/g,d/g];};
 const parse=s=>{const [a,b]=s.split('/');return Q(BigInt(a),BigInt(b||1));};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
 const sub=(a,b)=>add(a,[-b[0],b[1]]);
 const mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]);
 const div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]);
 const cmp=(a,b)=>a[0]*b[1]-b[0]*a[1];
 const pow=(a,k)=>[a[0]**BigInt(k),a[1]**BigInt(k)];
 const one=Q(1n),eta=Q(1n,20n),scale=1000000000n;
 const S=(a,j)=>mul(a,Q(BigInt(j)));
 function primitive(t){
   if(cmp(t,eta)<0n)return div(sub(div(pow(t,4),S(pow(eta,2),4)),div(pow(t,5),S(pow(eta,3),10))),sub(one,eta));
   if(cmp(t,sub(one,eta))<=0n)return div(add(sub(mul(Q(3n,20n),pow(eta,2)),div(mul(eta,t),Q(2n))),div(pow(t,2),Q(2n))),sub(one,eta));
   return add(sub(t,Q(1n,2n)),primitive(sub(one,t)));
 }
 const ceilQ=q=>(q[0]*scale+q[1]-1n)/q[1],floorQ=q=>q[0]*scale/q[1];
 const qUp=x=>(1000001n*x+999999n)/1000000n;
 const max=(a,b)=>a>b?a:b,min=(a,b)=>a<b?a:b;
 const sqrtCeil=x=>{let z=BigInt(Math.ceil(Math.sqrt(Number(x))));while(z>0n&&(z-1n)**2n>=x)z--;while(z*z<x)z++;return z;};
 const groups=profile.multistage_flat,rr=parse(ratio),W=Q(710n,339n),B=mul(W,Q(153n,265n));
 let s=Q(0n),a=one;const boxes=[];
 for(const row of [...groups.up,...groups.down]){const [v0,v1,len]=row.map(parse),l=mul(rr,len);
   for(let k=0;k<cells;k++){
     const x=Q(BigInt(k),BigInt(cells)),y=Q(BigInt(k+1),BigInt(cells));
     const at=t=>add(a,mul(l,add(mul(v0,t),mul(sub(v1,v0),primitive(t)))));
     const ax=at(x),ay=at(y),ar=cmp(ax,ay)>=0n?ax:ay;
     boxes.push([floorQ(add(s,mul(l,x))),ceilQ(add(s,mul(l,y))),ceilQ(mul(W,ar)),ceilQ(mul(B,ar))]);}
   a=add(a,div(mul(l,add(v0,v1)),Q(2n)));s=add(s,l);
 }
 if(cmp(a,one)!==0n)throw Error('Excursion failed to close');
 const col=ceilQ(parse(fullColumn));let worst=0n,at=null;
 for(let j=0;j<boxes.length;j++)for(let i=0;i<=j;i++){
   const [il,ih,iw,ib]=boxes[i],[jl,jh,jw,jb]=boxes[j];
   const ds=qUp(max(jh-il,ih-jl)),hh=min(qUp(ib+jb),qUp(min(iw,jw))+ds),dz=qUp(ih+jh)+col;
   let sq=hh*hh+dz*dz;for(const [z,w]of [[ih,iw],[jh,jw]]){
     const root=sqrtCeil(qUp(w)**2n+(2n*qUp(z)+col)**2n);sq=min(sq,(ds+root)**2n);}
   if(sq>worst){worst=sq;at=[i,j];}
 }
 return {excursion_ratio_upper:ratio,whole_column:fullColumn,radial_boxes:boxes.length,unordered_box_pairs:boxes.length*(boxes.length+1)/2,
   constant_tau:"1000001/1000000",s_end_upper:s[0]+'/'+s[1],diameter_upper_billionths:String(sqrtCeil(worst)),active_pair:at};
}
import fs from 'node:fs';
import {createHash} from 'node:crypto';
const read=name=>fs.readFileSync(new URL(name,import.meta.url));
const old=read("resume_20261128/design/single_gentle_k050_profile_initial.json");
const current=read("geometry_f9f458c8_cap_slow36_profile.json");
if(createHash('sha256').update(old).digest('hex')!=="e86bbebe8ae2c5842541772f8418c791b9ab622ab7ba25abcd9ec3feff2b2dff")
  throw Error("Original profile changed");
if(createHash('sha1').update('blob '+current.length+'\0').update(current).digest('hex')!=="4a09fe12cb6dbfd080d65b6bc8ff21d48067d717")
  throw Error("Slow upper profile changed");
const profile=JSON.parse(current);
const oldref=outwardFirstCycle(JSON.parse(old),"23/20","43/100");
const rows=[["23/20","201/500"],["5/4","201/500"],["4/3","201/500"],["23/20","99/250"]]
  .map(([r,l])=>outwardFirstCycle(profile,r,l));
console.log(JSON.stringify({oldref,rows},null,2));