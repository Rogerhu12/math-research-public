#!/usr/bin/env node
'use strict';
// All scalar coordinates are enclosures of the rational design. Arithmetic is
// outward on a 10^-14 grid. The 512-panel sums use monotone turning profiles.
const D=10n**14n, ONE=[D,D],ZERO=[0n,0n];
function fl(a,b){const z=a/b;return a<0n&&a%b?z-1n:z;}
function ce(a,b){return -fl(-a,b);}
function num(s){s=String(s);const neg=s.startsWith('-');if(neg)s=s.slice(1);const [a,b='']=s.split('.'),t=BigInt(a||'0')*D+BigInt((b+'0'.repeat(14)).slice(0,14));return neg?[-t,-t]:[t,t];}
function add(a,b){return [a[0]+b[0],a[1]+b[1]];}function neg(a){return [-a[1],-a[0]];}function sub(a,b){return add(a,neg(b));}
function mul(a,b){let p=a.flatMap(x=>b.map(y=>x*y));return [fl(p.reduce((x,y)=>x<y?x:y),D),ce(p.reduce((x,y)=>x>y?x:y),D)];}
function rat(a,p,q){p=BigInt(p);q=BigInt(q);return p<0n?neg(rat(a,-p,q)):[fl(a[0]*p,q),ce(a[1]*p,q)];}
function abs(a){return a[0]>=0n?a:a[1]<=0n?neg(a):[0n,a[1]>-a[0]?a[1]:-a[0]];}
function sq(a){a=abs(a);return mul(a,a);}
function isqrt(x){if(x<0n)throw Error('Negative root');if(x<2n)return x;let q=1n<<BigInt(Math.ceil(x.toString(2).length/2));for(;;){const p=(q+x/q)/2n;if(p>=q)return q;q=p;}}
function norm(...a){const s=a.reduce((v,z)=>add(v,sq(z)),ZERO);return [isqrt(s[0]*D),isqrt(s[1]*D)+1n];}
function trig(x,sin){const xx=neg(sq(x));let t=sin?x:ONE,s=t;for(let j=1;j<=14;j++){let n=2*j+(sin?1:0);t=rat(mul(t,xx),1,n*(n-1));s=add(s,t);}if(abs(x)[1]>2n*D)throw Error('Trigonometric bound exceeded');return [s[0]-1n,s[1]+1n];}
const co=x=>trig(x,false),sn=x=>trig(x,true),S=x=>mul(mul(mul(x,x),x),add(num(10),mul(x,add(num(-15),rat(x,6,1)))));
function theta(q){const w=num('.39'),e=num('.08'),a=num('.55'),k=rat(ONE,55,31);if(q[1]<=0n)return ZERO;if(q[0]>=w[1])return a;
 if(q[0]>=e[1]&&q[1]<=sub(w,e)[0])return mul(k,sub(q,rat(e,1,2)));
 const last=q[0]>sub(w,e)[0],x=rat(last?sub(w,q):q,100,8),p=mul(sq(sq(x)),add(num('2.5'),mul(x,add(num(-3),x)))),v=mul(mul(k,e),p);return last?sub(a,v):v;}
function mono(fn,N,increasing){let lo=0n,hi=0n,a=fn(ZERO);
 for(let j=1;j<=N;j++){const b=fn(rat(ONE,j,N));lo+=(increasing?a:b)[0];hi+=(increasing?b:a)[1];a=b;}return [fl(lo,BigInt(N)),ce(hi,BigInt(N))];}
function layout(){
 const N=512,pi2=[157079632679489n,157079632679490n],width=num('.39'),sa=sn(num('.55')),ca=co(num('.55')),p=num('.60'),sp=sn(p),cp=co(p),ell=num('.415'),
 C=mul(width,mono(t=>co(theta(mul(t,width))),N,false)),Zm=mul(width,mono(t=>sn(theta(mul(t,width))),N,true)),
 z0=add(num('.44'),mul(num('.84'),mono(t=>sn(mul(pi2,S(t))),N,true))),edge=sub(add(num('.025'),C),mul(ell,ca)),zmid=add(sub(z0,Zm),mul(ell,sa)),r0=num('1.045'),tube=num('.22'),rho=num('2.06'),z=num('1.00');
 function place(k,x,y,h,t){const v=rat(sp,t,1),a=sub(mul(x,cp),mul(y,v)),w=add(mul(x,v),mul(y,cp));return [add(rat(edge,k,1),add(mul(ca,a),rat(mul(sa,h),k,1))),w,add(zmid,sub(mul(ca,h),rat(mul(sa,a),k,1)))];}
 const poles=(s,t)=>{let x=rat(r0,s,1),[v,w,h]=s>0?['.58','-2.62','2.57'].map(num):['-.30','2.96','2.56'].map(num);return [place(s,x,ZERO,ZERO,t),place(s,x,ZERO,h,t),place(s,add(x,v),w,h,t)];},
 all=poles(1,-1).concat(poles(-1,-1)),end=poles(-1,1)[2],other=poles(1,1)[2],diff=(p,q)=>p.map((v,i)=>sub(v,q[i]));let upper=rat(norm(rho,z),2,1)[1];
 for(let a of all){const m=add(norm(add(norm(a[0],a[1]),rho),add(abs(a[2]),z)),tube)[1];if(m>upper)upper=m;for(let b of all){const n=add(norm(...diff(a,b)),rat(tube,2,1))[1];if(n>upper)upper=n;}}
 const final=norm(...diff(end,other))[0],dx=sub(end[0],edge),dz=sub(end[2],zmid),x=sub(mul(ca,dx),mul(sa,dz)),h=add(mul(sa,dx),mul(ca,dz)),ang=num('-1.2'),rx=sub(mul(x,co(ang)),mul(end[1],sn(ang))),ry=add(mul(x,sn(ang)),mul(end[1],co(ang))),held=[add(edge,add(mul(ca,rx),mul(sa,h))),ry,add(zmid,sub(mul(ca,h),mul(sa,rx)))],
 box=sub(norm(...held.slice(0,2)),rho)[0],sup=all.reduce((a,p)=>{let v=sub(p[1],p[2])[1];return a>v?a:v;},-10n*D),two=norm(ONE,ONE),proj=fl((sub(held[1],held[2])[0]-sup)*D,two[1])-tube[1],hold=box<proj?box:proj,
 grip=norm(...diff(all[2],all[0]))[0]-num('.44')[1],pad=sub(mul(r0,cp),num('.44'))[0],
 ok=pad>ell[1]&&add(r0,num('.44'))[1]<num('1.5')[0]&&upper<num('7.26')[0]&&final>num('8.08')[1]&&hold>num('1.93')[1]&&grip>upper/5n;
 if(!ok)throw Error('Conditional layout inequalities failed');
 const out=x=>Number(x)/Number(D);return {stationaryMotherCylinder:[2.06,1],armHullRadius:.22,upperDiameter:out(upper),distalDistanceLower:out(final),heldTipToMotherLower:out(box),heldTipToBothArmHullsLower:out(proj),gripDiameterLower:out(grip),windowClearance:out(pad-ell[1]),holdRatioLower:out(fl(hold*D,upper)),euclideanRatioLower:out(fl((final-upper)*D,2n*upper)),conditionalOnly:true};}
if(typeof module!=='undefined')module.exports={layout};

if(require.main===module)console.log(JSON.stringify(layout()));
