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
function expPlus(x){let t=rational(1),s=t;for(let j=1;j<=96;j++){t=div(mul(t,x),rational(j));s=add(s,t)}return add(s,div(div(mul(t,x),rational(97)),sub(rational(1),div(x,rational(98)))))}
function equatorProduct(eq,trace){const c=eq.core_coefficients_hex.map(word);
 if(c.length!==32||eq.core_frequencies.some((m,i)=>m!==2*i+2)||trace.M_even.some(x=>word(x)!==0n))throw Error('Unexpected frequencies or M');
 const J=[D,...c.map((x,i)=>x*BigInt(1-(2*i+2)**2))],v=trace.N_even.map(word),denN=2n*D*D;
 const n=[-denN-v.reduce((s,x,i)=>s+x*(J[i+1]||0n),0n),...v.map(x=>2n*D*x)];
 const b=Array(J.length+n.length-1).fill(0n),den=2n*D*denN;
 for(let i=0;i<J.length;i++)for(let j=0;j<n.length;j++){const z=J[i]*n[j];b[i+j]+=z;b[Math.abs(i-j)]+=z}
 if(b[0]!==-den)throw Error('Physical mean mismatch');return {b,den,J,c,n,denN}}
function bound(eq,trace,meta){const {b,den,J,c}=equatorProduct(eq,trace),one=rational(1),B=rational(23,100),sigma=rational(3,20),speed=rational(69,20),T=rational(4,125);
 const exp=Array.from({length:b.length},(_,i)=>expPlus(mul(sigma,rational(2*i))));
 const weighted=(a,denom)=>a.slice(1).map((v,i)=>mul(rational(abs(v),denom),exp[i+1]));
 const dj=weighted(J,D),sb=weighted(b,den), derivative=a=>sum(a.map((x,i)=>mul(x,rational(2*i+2))));
 const xi=sum(dj),rhoLog=div(derivative(dj),sub(one,xi)),S=sum(sb),S1=derivative(sb),S0=sum(b.slice(1).map(x=>rational(abs(x),den)));
 const eta=sum(b.slice(1).map((x,i)=>rational(abs(x),den*BigInt(2*i+2))));
 const Jreal=sum(J.slice(1).map(x=>rational(abs(x),D))),A=div(one,sub(one,S)),Areal=div(one,sub(one,S0));
 const rho=mul(add(one,xi),A),H=add(mul(rhoLog,A),mul(S1,power(A,2)));
 const rhi=mul(add(one,Jreal),Areal),rlo=div(sub(one,Jreal),add(one,S0));
 const beat=num(.1),cap=num(meta.turn_caps[0]),ell=div(mul(beat,num(meta.frozen_peak)),mul(cap,sub(one,beat))),acc=div(cap,ell),rs=add(one,div(mul(acc,power(T,3)),rational(6))),rp=mul(rational(31),power(T,2)),qs=rational(308,5),q=mul(qs,T);
 if(ell[1]>=T[0]||acc[1]>=rational(62)[0]||mul(rs,acc)[1]>=qs[0])throw Error('Physical profile acceleration assumption failed');
 const u=sub(one,B),adv=mul(A,maxI(add(one,div(mul(rational(2),B),u)),div(add(q,power(B,2)),power(u,2))));
 const strip=sub(sigma,mul(speed,T)),src=add(H,mul(power(rho,2),mul(rs,rp)));
 const aa=div(mul(src,qs),mul(rational(2),u)),bb=add(div(mul(src,power(B,2)),u),mul(rp,add(one,B))),E=add(mul(aa,power(T,2)),mul(bb,T));
 const integralM=add(div(mul(aa,power(T,3)),rational(3)),div(mul(bb,power(T,2)),rational(2)));
 const v=sum([div(mul(Areal,integralM),mul(rational(27,10),strip)),mul(div(mul(mul(power(rhi,2),rs),rational(31)),u),add(div(mul(qs,power(T,4)),rational(4)),div(mul(power(B,2),power(T,3)),rational(3)))),div(mul(mul(rational(31),add(one,B)),power(T,3)),rational(3))]);
 const L=div(mul(rhi,maxI(q,power(E,2))),sub(one,v)),N=div(add(one,v),rlo),K=add(maxI(L,N),E);
 const cc=c.map(x=>rational(abs(x),D)),g0=add(one,sum(cc.map((x,i)=>mul(x,rational(2*i+3))))),dGamma=mul(rational(11,7),eta),hmin=sub(sub(sub(one,sum(cc)),dGamma),mul(g0,eta)),gmax=add(g0,dGamma);
 const tilt=mul(T,L),td=mul(T,E),horizontal=mul(T,tilt),rad=add(gmax,horizontal);
 const polar=sub(sub(hmin,horizontal),mul(gmax,td)),jac=sub(mul(polar,sub(one,div(power(tilt,2),rational(2)))),mul(rad,mul(tilt,td))),support=sub(sub(hmin,T),mul(mul(gmax,T),add(L,E)));
 if(adv[1]>=speed[0]||E[1]>=B[0]||K[1]>=rational(333,100)[0]||min([jac[0],polar[0],support[0],strip[0]])<=0n)throw Error('Bootstrap or shape gate failed');
 const P=10n**14n,up=x=>ceil(x[1]*P,D).toString(),down=x=>floor(x[0]*P,D).toString();
 return {order:trace.order,rounded_integer_denominator:P.toString(),upper:Object.fromEntries(Object.entries({ell,S,S1,S0,eta,xi,rhoLog,A,H,adv,E,v,L,N,K,aa,bb}).map(([k,x])=>[k,up(x)])),lower:Object.fromEntries(Object.entries({strip,polar,jac,support,rlo}).map(([k,x])=>[k,down(x)]))}}
if(require.main===module){const fs=require('node:fs'),crypto=require('node:crypto');let [sp,wp,mp]=process.argv.slice(2);const data=[sp,wp,mp].map(p=>fs.readFileSync(p)),sha=x=>crypto.createHash('sha256').update(x).digest('hex'),sources=data.map(sha),[eq,tr,meta]=data.map(x=>JSON.parse(x));if(tr.support_sha256!==sources[0])throw Error('Reference support mismatch');console.log(JSON.stringify({source:sha(fs.readFileSync(__filename)),inputs:sources,...bound(eq,tr,meta)},null,2))}
module.exports={bound,equatorProduct};
