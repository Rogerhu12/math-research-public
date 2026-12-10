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
for(const i of [0,1]){
 const t=i?r(1158,100000):r(15,1000),q=decay(t,10);
 const a=div(prod(r(418,100),i?280:20,decay(mul(1393,t),80)),sub(1,q));
 below(a,i?r(11,1000):r(5,1000000));
 below(mul(a,add(6303,div(mul(3,q),sub(1,q)))),i?66:r(31,1000));
 const p=pow(q,2);
 below(prod(36,p,add(1,p)),mul(2410**2,pow(sub(1,p),3)));
 below(4,mul(196,sub(1,p)));
}
const c=r(242,1000),z0=r(1,1000),u=div(z0,c);
const d=mul(106,u),q=add(mul(2,z0),mul(r(353,100),u));
const e=add(1,div(add(d,mul(6300,u)),sub(1,div(d,2))));
const h=sum(q,mul(d,r(5,1000000)),mul(u,r(31,1000)));
below(d,r(439,1000));below(e,r(349,10));below(h,r(16718,1000000));below(div(e,sub(1,mul(e,h))),84);
const s=381000,m=207;
below(div(add(mul(r(1011,1000),2494),14*6366),c),s);
below(add(2,div(mul(r(353,100),14),c)),m);
const p=add(1,mul(s+m,z0));
for(const [x,y,a,b,t,v] of [
 [s,s,6184,6184,197420,4788000000],
 [s,m,6184,54858,1006524,21287000000],
 [m,m,54858,54858,2007295,790000000],
 [s,0,6184,924,0,352045000],[m,0,54858,924,0,191269]
])below(sum(mul(p,t),x*b,y*a),v);
console.log('R607 bounded output gates',checks);
