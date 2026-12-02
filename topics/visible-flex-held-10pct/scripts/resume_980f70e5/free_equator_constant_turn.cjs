'use strict';
// The local majorant is evaluated by outward rounding in units of 2^-160.
const D=1n<<160n, floor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b), ceil=(a,b)=>-floor(-a,b);
const min=a=>a.reduce((p,q)=>q<p?q:p),max=a=>a.reduce((p,q)=>q>p?q:p);
const rational=(a,b=1n)=>[floor(BigInt(a)*D,BigInt(b)),ceil(BigInt(a)*D,BigInt(b))];
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[1],a[1]-b[0]];
function mul(a,b){const t=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [floor(min(t),D),ceil(max(t),D)]}
function div(a,b){if(b[0]<=0n)throw Error('Nonpositive denominator');return mul(a,[floor(D*D,b[1]),ceil(D*D,b[0])])}
const sum=z=>z.reduce(add,rational(0)),abs=x=>x<0n?-x:x;
const power=(a,n)=>Array(n).fill(a).reduce(mul,rational(1));
const maxI=(a,b)=>[max([a[0],b[0]]),max([a[1],b[1]])];
function word(s){const m=s.match(/^(-?)0x([0-9a-f]+)(?:\.([0-9a-f]+))?p([+-]?\d+)$/i);if(!m)throw Error('Bad word');
 const f=m[3]||'',n=BigInt('0x'+m[2]+f),k=160+Number(m[4])-4*f.length;
 if(k<0 && n%(1n<<BigInt(-k)))throw Error('Insufficient exact word precision');
 return (m[1]?-1n:1n)*(k<0?n>>BigInt(-k):n<<BigInt(k))}
function num(x){const view=new DataView(new ArrayBuffer(8));view.setFloat64(0,x);const b=view.getBigUint64(0),e=Number(b>>52n)-1023,m=(1n<<52n)+(b&((1n<<52n)-1n));if(x<=0||e-52+160<0)throw Error('Invalid positive physical input');const n=m<<BigInt(e-52+160);return [n,n]}

// The first proof supplies its rational endpoint bounds; no rounded fitted fields enter this propagation.
const {bound:initialBound,equatorProduct:product}=require('./free_equator_first_turn.cjs');
const interval=(lo,hi)=>[lo[0],hi[1]];
const sqrtFloor=z=>{if(z<0n)throw Error('Negative square root');if(z<2n)return z;let a=1n<<BigInt((z.toString(2).length+1)>>1);while(true){let w=(a+z/a)>>1n;if(w>=a)return a;a=w}};
function sqrtI(a){const x=sqrtFloor(a[0]*D),y=sqrtFloor(a[1]*D);return[x,y+(y*y===a[1]*D?0n:1n)]}
function trig(x,cos){if(x[0]<0n||x[1]>=2n*D)throw Error('Angle outside elementary enclosure');
 let t=cos?rational(1):x,total=t,p=cos?0:1;
 for(let j=1;j<=15;j++){t=div(mul(t,power(x,2)),rational((p+2*j-1)*(p+2*j)));total=j%2?sub(total,t):add(total,t)}
 t=div(mul(t,power(x,2)),rational((p+31)*(p+32)));return [total[0],total[1]+t[1]]}
function constantTurn(eq,tr,meta,first=initialBound(eq,tr,meta),panels=256){
 const B=BigInt(first.rounded_integer_denominator),U=k=>rational(BigInt(first.upper[k]),B),lo=k=>rational(BigInt(first.lower[k]),B),one=rational(1),zero=rational(0);
 const {c,J}=product(eq,tr),cc=c.map(w=>rational(abs(w),D));
 const beta=num(.1),p=num(meta.frozen_peak),k=num(meta.turn_caps[0]),ell=div(mul(beta,p),mul(k,sub(one,beta))),end=div(p,k),duration=sub(end,ell),dt=div(duration,rational(panels)),theta=div(mul(k,ell),rational(2)),cs=trig(theta,true),sn=trig(theta,false),acc=div(k,ell);
 const r1=interval(one,add(one,div(mul(acc,power(ell,3)),rational(6)))),a1=sqrtI(mul(mul(r1,k),cs));
 const R=div(add(one,sum(J.slice(1).map(x=>rational(abs(x),D)))),sub(one,U('S0')));
 const upper=div(mul(add(a1,U('E')),R),sub(one,U('v'))),lower=div(mul(sub(a1,U('E')),lo('rlo')),add(one,U('v')));
 if(power(add(mul(U('aa'),ell),U('bb')),2)[1]*ell[1]>=mul(acc,cs)[0]*D)throw Error('First turn L positivity lost');
 let iu=mul(ell,U('L')),it=mul(ell,U('E')),inn=mul(ell,sqrtI(add(power(U('L'),2),power(U('E'),2))));
 let Kmax=U('K'),zmax=upper,zmin=lower,pos=one,baseD=one;
 for(let i=0;i<panels;i++){
   const t=interval(mul(rational(i),dt),mul(rational(i+1),dt)),arg=add(theta,mul(k,t));
   const si=trig(arg,false),co=trig(arg,true),r=add(r1,div(sub(cs,co),k));
   // sin and radius increase; interval dependency at t=0 is harmless.
   r[0]=max([r1[0],r[0]]);const a=sqrtI(mul(mul(r,k),co));
   const signProof=sub(rational(3),div(mul(k,r),co));pos=[min([pos[0],signProof[0]]),min([pos[1],signProof[1]])];
   const bracket=sub(div(cs,mul(r1,power(upper,2))),div(sub(power(si,2),power(sn,2)),k));
   baseD=[min([baseD[0],bracket[0]]),min([baseD[1],bracket[1]])];if(bracket[0]<=0n)throw Error('Characteristic amplitude bootstrap failed');
   const Z=div(one,sqrtI(mul(div(r,co),bracket))),z=mul(lower,mul(power(div(r1,r),2),div(co,cs)));
   const L=mul(a,Z),M=mul(a,div(sub(Z,z),add(Z,z))),N=div(a,z);
   zmax=maxI(zmax,Z);zmin=[min([zmin[0],z[0]]),min([zmin[1],z[1]])];
   iu=add(iu,mul(dt,L));it=add(it,mul(dt,div(M,r)));inn=add(inn,mul(dt,sqrtI(add(power(L,2),power(div(M,r),2)))));
   Kmax=maxI(Kmax,add(maxI(L,div(N,power(r,2))),div(M,r)));
 }
 if(inn[1]>=rational(3,2)[0])throw Error('Normal angle bound lost');
 // trigonometric interval squares only use positive arguments below pi/2.
 const cN=trig([inn[1],inn[1]],true),cT=trig([it[1],it[1]],true),sN=trig([inn[1],inn[1]],false);
 const refH=sub(one,sum(cc)),refD=sum(cc.map((z,i)=>mul(z,rational(2*i+2)))),refR=add(one,sum(cc.map((z,i)=>mul(z,rational(2*i+3)))));
 const shift=mul(add(rational(11,7),refR),U('eta')),hmin=sub(refH,shift),hp=add(refD,shift);
 const sector=sub(power(cN,2),power(it,2)),jn=sub(mul(hmin,cN),mul(hp,it));
 const polar=sub(mul(hmin,cT),mul(add(hp,mul(end,mul(iu,it))),it));
 const support=sub(jn,mul(end,sN));
 if(min([sector[0],jn[0],polar[0],support[0],pos[0]])<=0n)throw Error('Embedding or characteristic sign not enclosed');
 const P=10n**12n,up=x=>ceil(x[1]*P,D).toString(),down=x=>floor(x[0]*P,D).toString();
 return {order:tr.order,panels,rounded_integer_denominator:P.toString(),upper:Object.fromEntries(Object.entries({end,initialMax:upper,maxXY:zmax,integralL:iu,integralM_over_r:it,normal_turn:inn,absolute_curvature:Kmax}).map(([k,v])=>[k,up(v)])),lower:Object.fromEntries(Object.entries({end,initialMin:lower,minXY:zmin,three_minus_kr_over_cos:pos,comparison_bracket:baseD,horizontal_normal_sector:sector,horizontal_support:jn,angle_numerator:polar,radial_support:support}).map(([k,v])=>[k,down(v)]))}}
if(require.main===module){const fs=require('node:fs'),crypto=require('node:crypto'),dig=x=>crypto.createHash('sha256').update(x).digest('hex');
 const data=process.argv.slice(2,5).map(x=>fs.readFileSync(x)),inputs=data.map(dig),[eq,tr,g]=data.map(x=>JSON.parse(x));if(inputs[0]!==tr.support_sha256)throw Error('Reference support changed');
 console.log(JSON.stringify({source:dig(fs.readFileSync(__filename)),first_turn_source:dig(fs.readFileSync(require.resolve('./free_equator_first_turn.cjs'))),inputs,...constantTurn(eq,tr,g)},null,2))}
module.exports={constantTurn};
