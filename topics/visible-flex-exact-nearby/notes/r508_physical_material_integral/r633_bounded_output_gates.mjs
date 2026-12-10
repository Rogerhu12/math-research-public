// At tau, original material angle in radians. All inequalities use integers.
const F=(n,d=1n)=>[n,d], z=x=>Array.isArray(x)?x:F(BigInt(x));
const add=(x,y)=>{let [a,b]=z(x),[c,d]=z(y);return [a*d+b*c,b*d]};
const mul=(x,y)=>{let [a,b]=z(x),[c,d]=z(y);return [a*c,b*d]};
const div=(x,y)=>{let [a,b]=z(x),[c,d]=z(y);if(c<=0n)throw Error('nonpositive divisor');return [a*d,b*c]};
const pow=(x,i)=>{let [a,b]=z(x);return [a**BigInt(i),b**BigInt(i)]};
const sub=(x,y)=>add(x,mul(-1,y)),sum=(...xs)=>xs.reduce(add),prod=(...xs)=>xs.reduce(mul);
const r=(n,d)=>div(n,d);
let checks=0;
function below(x,y){const [s,t]=sub(x,y);if(s>=0n||t<=0n)throw Error('gate '+checks);checks++}
function decay(t,n){let s=1,a=1;for(let j=1;j<=n;j++){a=div(mul(a,t),j);s=add(s,a)} return div(1,s)}
const R=r(13,10),A=r(431,1000),sigma=r(342,100000);
below(div(sub(R,A),sub(1,mul(R,A))),2);
below(div(1,sub(1,mul(R,A))),3);
below(3*3*196,43**2);
const y=div(1,sub(1,sigma));
below(div(y,R),r(78,100));
below(pow(y,1451),150);
below(mul(1484,pow(y,1482)),500**2);
const tail0=div(2n*43n*150n*(2n**196n),pow(R,742));
const tail=div(tail0,r(22,100));
const dtail=mul(tail,add(4353,div(3,r(22,100))));
below(tail,r(1,10n**19n));below(dtail,r(1,10n**15n));
below(mul(280,add(mul(5040,tail),mul(30,dtail))),r(1,10n**9n));
below(prod(280,30,tail),r(1,10n**9n));
for(const i of [0,1]){
 const t=i?r(1158,100000):r(15,1000),q=decay(t,10);
 const a=div(prod(r(418,100),i?280*501:20,decay(mul(2151,t),80)),sub(1,q));
 below(a,i?r(1,1000):r(1,1000000));
 below(mul(a,add(10803,div(mul(3,q),sub(1,q)))),i?9:r(1,1000));
 const p=pow(q,2);
 below(prod(36,p,add(1,p)),mul(2410**2,pow(sub(1,p),3)));
 below(4,mul(196,sub(1,p)));
}
const c=r(242,1000),z0=r(1,1000),u=div(z0,r(388,1000));
const d=mul(106,div(z0,c)),q=add(mul(2,z0),mul(r(353,100),u));
const e=add(1,div(add(d,mul(10800,u)),sub(1,div(d,2))));
const h=sum(q,mul(d,r(5,1000000)),mul(u,r(31,1000)));
below(d,r(439,1000));below(e,r(373,10));below(h,r(112,10000));below(div(e,sub(1,mul(e,h))),64);
const s=381000,m=207;
below(div(15,mul(2,c)),31);
below(div(2410,mul(2,c)),4980);
below(add(mul(r(1011,1000),5166),31*10866),s);
below(add(2,div(mul(r(353,100),14),c)),m);
const p=add(1,mul(s+m,z0));
for(const [x,y,a,b,t,v] of [
 [s,s,6184,6184,197420,4788000000],
 [s,m,6184,54858,1006524,21287000000],
 [m,m,54858,54858,2007295,790000000],
 [s,0,6184,924,0,352045000],[m,0,54858,924,0,191269]
])below(sum(mul(p,t),x*b,y*a),v);
console.log('R607 bounded output gates',checks);
