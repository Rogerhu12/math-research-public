// R274. Upward dyadic majorants for the complete first summand of R271 (4).
// All quantities represented here are nonnegative and measured in units 2^-160.
const S = 1n<<160n;
function ceilDiv(a,b){if(a<0n||b<=0n)throw Error("positive division");return (a+b-1n)/b}
function q(n,d=1){return ceilDiv(BigInt(n)*S,BigInt(d))}
function dec(s){let t=String(s).split(".");return q((t[0]||"0")+(t[1]||""),10n**BigInt((t[1]||"").length))}
function mul(a,b){return ceilDiv(a*b,S)}
function prod(...items){return items.reduce(mul,S)}
function max(...items){return items.reduce((a,b)=>a>b?a:b)}
function pow(a,n){let b=S;for(let k=0;k<n;k++)b=mul(b,a);return b}
function root(a){if(a<0n)throw Error("nonnegative square root");if(!a)return 0n;let b=a*S;let x=1n<<BigInt(Math.ceil(b.toString(2).length/2));for(;;){let y=(x+b/x)/2n;if(y>=x)return x*x===b?x:x+1n;x=y}}
function display(a){let p=ceilDiv(a*10n**12n,S).toString().padStart(13,"0");return p.slice(0,-12)+"."+p.slice(-12)}
const one=S, two=q(2), N=388, invN=q(1,N), pi=q(355,113);
// WRA/ASQ16/R252, SNA/IL. These reciprocals are rational upper bounds
// of the indicated *lower* endpoints, so no interval lower is rounded upward.
const p=dec("1.03604"), dp=dec(".265"), ddp=q(28), dddp=q(30000);
const pinv=q(100000,96521), iold=q(10000,9749), iH=q(1000000,984466);
const sx=dec("1.026"), ix=q(1000,1025); // eta*q between 1.025 and 1.026
const t=dec(".03542"), wInv=q(100,21);
const F=[dec(".153033"),dec(".781686"),dec("4.6235")];
const Sr=[dec("159.175153"),dec("5.328872"),dec("28.6361")];
const IP2=dec(".162"), IP3=dec("23.073"), IP4=q(23100);
const H2=dec(".081555"), H3=dec("1.086685"), H4=dec("281.263");
const p1c=mul(iold,H2+prod(IP2,p,p));
const p2c=mul(iold,H3+prod(q(3),IP2,p,dp)+prod(IP3,p,p,p));
const p3c=mul(iold,H4+mul(IP2,prod(q(3),dp,dp)+prod(q(4),p,ddp))+
                   prod(q(6),IP3,p,p,dp)+mul(IP4,pow(p,4)));
if(p1c>dp||p2c>ddp||p3c>dddp)throw Error("inverse phase derivative");
if(mul(q(2),prod(dec(".0000002211"),q(256),q(256)))+dec(".132457")>IP2||
   prod(q(6),dec(".0000002211"),pow(q(256),3))+dec(".813049")>IP3||
   prod(q(24),dec(".0000002211"),pow(q(256),4))+q(300)>IP4)throw Error("IL Cauchy");
const isqrtHmin=root(dec("1.015534")); // 1/sqrt(inf (H^-1)')
const hp2=prod(H2,pow(iH,3)), hp3=prod(H3,pow(iH,4))+prod(q(3),H2,H2,pow(iH,5));
const K=[root(iH),
 mul(invN,prod(iH,root(iH))+prod(q(1,4),hp2,isqrtHmin)),
 mul(pow(invN,2),prod(iH,iH,root(iH))+prod(q(3,4),iH,hp2,isqrtHmin)+prod(q(1,16),hp3,isqrtHmin))];
const af=dec(".839"), g=dec("1.28"), g2=dec(".000754");
const c0=prod(g2,iold,root(iold))+
         prod(g2,invN,IP2,iold,iold,root(iold))+
         prod(g,dec("1.013"),af,pow(invN,2))+
         prod(g,dec(".000053"),invN,one+mul(q(1,4),af));
const small=prod(one+q(192,1024),F[0],q(1,4096));
const r2=mul(c0,ceilDiv(S*S,S-small));
const phase=prod(one+dec(".008119002"),one+dec(".032955845"));
// Norms of value, angle derivative, own transport derivative, and their mixed derivative.
function plus(a,b){return a.map((v,i)=>v+b[i])}
function scale(a,c){return a.map(x=>mul(x,c))}
function times(a,b){return [mul(a[0],b[0]),mul(a[1],b[0])+mul(a[0],b[1]),
 mul(a[2],b[0])+mul(a[0],b[2]),
 mul(a[3],b[0])+mul(a[2],b[1])+mul(a[1],b[2])+mul(a[0],b[3])]}
function power4(a,n){let v=[one,0n,0n,0n];for(let k=0;k<n;k++)v=times(v,a);return v}
const logSlope=[p,dp,mul(sx,dp),mul(sx,ddp)];
const lagSlope=[t,dp,mul(sx,dp),mul(sx,ddp)];
const a0=plus(times(logSlope,logSlope),times(lagSlope,lagSlope));
const b0=scale(times(logSlope,lagSlope),two);
const dw=mul(sx,p),dw1=mul(sx,dp);
const iw=[wInv,prod(wInv,wInv,t),prod(wInv,wInv,dw),
 prod(wInv,wInv,dw1)+prod(two,pow(wInv,3),t,dw)];
const vf=[F[0],mul(F[1],p),prod(F[2],p,p)+mul(F[1],dp)];
const GG=[dec("1.015545"),dec(".079595"),dec(".463657")];
const qnorm=[dec("2.102"),dec("12.601"),dec("91.013")].map(v=>prod(pi,q(1,6),root(q(3,4)),v));
// pi/sqrt(48) = pi sqrt(3/4)/6.
const fv=[mul(p,vf[0])+qnorm[0]+mul(q(37),GG[0]),
 mul(dp,vf[0])+mul(p,vf[1])+qnorm[1]+mul(q(37),GG[1]),
 mul(ddp,vf[0])+prod(two,dp,vf[1])+mul(p,vf[2])+qnorm[2]+mul(q(37),GG[2])];
const g0=mul(p,fv[0])+dp;
const g1=mul(dp,fv[0])+mul(p,fv[1])+ddp;
const g2w=mul(ddp,fv[0])+prod(two,dp,fv[1])+mul(p,fv[2])+dddp;
// Average of own and opposite G_tau=p_tau*F_tau+p_tau'-p_tau*S_(-tau,tau);
// own transport kills the first two on its own branch, and gives -2*c times
// the angular derivative on the other branch. Both retain S_r.
const normalized=[g0,g1,mul(sx,g1)+mul(p,Sr[0]),
 mul(sx,g2w)+mul(dp,Sr[0])+mul(p,Sr[1])];
const order=8, u=[one],v=[one];
for(let h=1;h<=order+2;h++){u.push(prod(u[h-1],q((6*h-5)*(6*h-3)*(6*h-1),(2*h-1)*216*h)));v.push(mul(u[h],q(6*h+1,6*h-1)))}
const first=plus(normalized,times(iw,plus(scale(a0,u[1]),scale(b0,v[1]))));
function post(gh){let l0=mul(gh[0],pinv),l1=mul(gh[1],pinv)+prod(gh[0],dp,pinv,pinv);
 let l2=mul(gh[2],pinv),l3=mul(gh[3],pinv)+prod(gh[2],dp,pinv,pinv);
 return mul(sx,mul(K[0],l0)+mul(K[1],l1))+mul(K[1],l2)+mul(K[2],l3)}
let fixed=0n;const byDegree=[];
for(let h=0;h<order;h++){
 let x=times(power4(iw,h+1),scale(first,u[h+1]+v[h+1]));
 if(h+2<=order)x=plus(x,times(power4(iw,h+2),plus(scale(a0,u[h+2]),scale(b0,v[h+2]))));
 if(h===0)x=plus(x,[fv[1],fv[2],0n,0n]);
 const up=mul(pow(invN,h),post(x));byDegree.push(display(up));fixed+=up;
}
const s0=mul(Sr[0],pinv);
const s1=prod(two,Sr[1],pinv)+prod(Sr[0],dp,pinv,pinv);
const s2=mul(Sr[2],pinv)+prod(Sr[1],dp,pinv,pinv);
const seam=mul(K[0],s0)+mul(K[1],s1)+mul(K[2],s2);
const zInv=mul(wInv,invN), top=max(u[order],v[order]);
const R=mul(q(4),max(u[order+1],v[order+1])+mul(max(u[order+2],v[order+2]),zInv));
const R1=mul(two+mul(q(1,6),zInv),R)+mul(q(order+1),top);
const R2=mul(two+mul(q(1,6),zInv),R1)+prod(q(1,6),R,zInv,zInv)+prod(q((order+1)**2),top,zInv);
function rem(n){let a=prod(pow(q(N),n),pow(zInv,order+1));return scale([R,prod(R1,q(N),t),prod(R1,q(N),dw),
 prod(R2,pow(q(N),2),t,dw)+prod(R1,q(N),dw1)],a)}
const gt=plus(times(plus(a0,b0),rem(2)),times(scale(first,two),rem(1)));
const tail=mul(post(gt),root(q(2*97**2,96)));
const total=prod(r2,phase,ix,mul(root(pinv),fixed+seam)+tail);
const record={complete:display(total),right:display(r2),selected_primitive_reads:K.map(display),fixed_one_phase:display(fixed),full_Sr_one_phase:display(seam),omission_one_phase:display(tail),order_fees:byDegree,derivatives:[p1c,p2c,p3c].map(display),root_TF:display(small)};
console.log(JSON.stringify(record));
