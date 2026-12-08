"use strict";
console.log(JSON.stringify((function() {
const p=71,m=p*p,n=p+2,nn=(n-1).toString(2).length;
const mod=(x,h)=>((x%h)+h)%h, ip=(a,h)=>{a=mod(a,h);let b=h,s=1,t=0;while(b){let k=Math.floor(a/b);[a,b]=[b,a-k*b];[s,t]=[t,s-k*t]}if(a!==1)throw Error("nonunit "+a);return mod(s,h)};
const ka=(x,y,h)=>[mod(x[0]+y[0],h),mod(x[1]+y[1],h)],ks=(x,y,h)=>[mod(x[0]-y[0],h),mod(x[1]-y[1],h)],km=([a,b],[c,d],h)=>[mod(a*c-b*d,h),mod(a*d+b*c-b*d,h)],sc=([a,b],k,h)=>[mod(k*a,h),mod(k*b,h)],ki=([a,b],h)=>sc([a-b,-b],ip(a*a-a*b+b*b,h),h),eqk=(x,y)=>x[0]===y[0]&&x[1]===y[1];
function kaP(P,Q){if(!P)return Q;if(!Q)return P;let [x,y]=P,[u,v]=Q,l;if(eqk(x,u)){if(eqk(ka(y,v,p),[0,0]))return null;l=km(sc(km(x,x,p),3,p),ki(sc(y,2,p),p),p)}else l=km(ks(v,y,p),ki(ks(u,x,p),p),p);let X=ks(ks(km(l,l,p),x,p),u,p);return [X,ks(km(l,ks(x,X,p),p),y,p)]}
function kP(P,k){let R=null;while(k){if(k%2)R=kaP(R,P);P=kaP(P,P);k>>=1}return R}
function basis(){let sq=new Map();for(let i=0;i<p;i++)for(let j=0;j<p;j++)sq.set(km([i,j],[i,j],p).join(),[i,j]);for(let i=0;i<p;i++)for(let j=0;j<p;j++){let x=[i,j],y=sq.get(ka(km(km(x,x,p),x,p),[1,0],p).join());if(!y)continue;let P=[x,y],U=kP(P,24);if(U&&!eqk(U[0],[0,0])&&kP(P,36)){if(kP(P,72))throw Error("72");return P}}}
class S{
 constructor(a=0,b=0){this.a=typeof a==='number'?new Float64Array(n):a;this.b=typeof b==='number'?new Float64Array(n):b;if(typeof a==='number')this.a[0]=mod(a,m);if(typeof b==='number')this.b[0]=mod(b,m)}
 add(x){if(typeof x==='number')x=new S(x);let z=new S();for(let i=0;i<n;i++){z.a[i]=mod(this.a[i]+x.a[i],m);z.b[i]=mod(this.b[i]+x.b[i],m)}return z}
 mul(x){let z=new S();if(typeof x==='number'){for(let i=0;i<n;i++){z.a[i]=mod(this.a[i]*x,m);z.b[i]=mod(this.b[i]*x,m)}return z}for(let i=0;i<n;i++){let a=this.a[i],b=this.b[i];if(!a&&!b)continue;for(let j=0;i+j<n;j++){let c=x.a[j],d=x.b[j];z.a[i+j]+=a*c-b*d;z.b[i+j]+=a*d+b*c-b*d}}for(let i=0;i<n;i++){z.a[i]=mod(z.a[i],m);z.b[i]=mod(z.b[i],m)}return z}
 sub(x){return this.add(typeof x==='number'?-x:x.mul(-1))}
 pow(k){let z=one,x=this;while(k){if(k%2)z=z.mul(x);k>>=1;if(k)x=x.mul(x)}return z}
 inv(){let z=new S(...ki(this.c(0),m));for(let i=0;i<nn;i++)z=z.mul(this.mul(z).mul(-1).add(2));return z}
 div(x){return this.mul(x.inv())}
 c(i){return [this.a[i],this.b[i]]}
 eq(x){if(typeof x==='number')x=new S(x);return this.a.every((v,i)=>v===x.a[i]&&this.b[i]===x.b[i])}
 sl(i,j=n){let z=new S();z.a.set(this.a.slice(i,j));z.b.set(this.b.slice(i,j));return z}
 sh(k){let z=new S();z.a.set(this.a.slice(0,n-k),k);z.b.set(this.b.slice(0,n-k),k);return z}
 der(){let z=new S();for(let i=1;i<n;i++){z.a[i-1]=mod(i*this.a[i],m);z.b[i-1]=mod(i*this.b[i],m)}return z}
}
const one=new S(1),t=one.sh(1),zero=new S(),w=new S(0,1);
function psi72(x,T){let x2=x.mul(x),x3=x2.mul(x),TT=T.mul(T);let v={1:one,2:one,3:x2.mul(x2).mul(3).add(T.mul(x2).mul(6)).add(x.mul(12)).sub(TT),4:x3.mul(x3).add(T.mul(x2).mul(x2).mul(5)).add(x3.mul(20)).sub(TT.mul(x2).mul(5)).sub(T.mul(x).mul(4)).sub(8).sub(TT.mul(T)).mul(2)};
let v4=x3.add(T.mul(x)).add(1).pow(2).mul(16);
function f(k){if(v[k])return v[k];let h=k>>1; if(k%2){let A=f(h+2).mul(f(h).pow(3)),B=f(h-1).mul(f(h+1).pow(3));v[k]=h%2?A.sub(v4.mul(B)):v4.mul(A).sub(B)}else v[k]=f(h).mul(f(h+2).mul(f(h-1).pow(2)).sub(f(h-2).mul(f(h+1).pow(2))));return v[k]}return f(72)}
function lift(P){let x=new S(...P[0]),val=psi72(x,zero),diff=psi72(x.add(p),zero).sub(val).c(0);let h=km(val.c(0).map(x=>x/p),ki(diff.map(x=>x/p),p),p);x=x.sub(new S(...sc(h,p,m)));if(!psi72(x,zero).eq(0))throw Error("lift0");
for(let k=1;k<n;k*=2){let y=psi72(x,t),f=psi72(x.add(one.sh(k)),t).sub(y).sl(k);let dx=y.sl(k).div(f).sl(0,Math.min(k,n-k));x=x.sub(dx.sh(k))}if(!psi72(x,t).eq(0))throw Error("liftx");let rhs=x.pow(3).add(t.mul(x)).add(1),y=new S(...P[1]);for(let i=0;i<10;i++)y=y.add(rhs.div(y)).mul(ip(2,m));if(!y.pow(2).eq(rhs))throw Error("lifty");return[x,y]}
let P0=basis(), Q0=[km([0,1],P0[0],p),P0[1]];let P=lift(P0),Q=lift(Q0);
function add(R,T){if(!R)return T;if(!T)return R;let[x,y]=R,[u,v]=T,l;if(eqk(x.c(0),u.c(0))){if(v.add(y).eq(0))return null;if(!x.eq(u)||!y.eq(v))throw Error("point equality");l=x.pow(2).mul(3).add(t).div(y.mul(2))}else l=v.sub(y).div(u.sub(x));let X=l.pow(2).sub(x).sub(u);return [X,l.mul(x.sub(X)).sub(y)]}
let cache=new Map();function point(i,j){i=mod(i,72);j=mod(j,72);let key=i*72+j;if(cache.has(key))return cache.get(key);if(!key)return null;if(i===0&&j===1)return P;if(i===1&&j===0)return Q;let d=point(i>>1,j>>1),z=add(d,d);if(i%2)z=add(z,Q);if(j%2)z=add(z,P);cache.set(key,z);return z}
function branch(a,b,d){let S0=new Set();for(let k=0;k<12;k++)for(let l=0;l<12;l++)S0.add(mod(6*k*a,72)*72+mod(6*(k*b+l*d),72));if(S0.size!==12)throw Error("H");S0.delete(0);let H=[...S0].map(x=>[Math.floor(x/72),x%72]);let xs=H.map(([i,j])=>point(i,j)[0]),xp=xs.reduce((a,b)=>a.add(b),zero);
function xc(i,j){return H.reduce((a,[k,l])=>a.add(point(i+k,j+l)[0]),point(i,j)[0]).sub(xp)}
let aa=t.sub(xs.reduce((s,x)=>s.add(x.pow(2).mul(3).add(t)),zero).mul(5)),bb=one.sub(xs.reduce((s,x)=>s.add(x.pow(3).mul(5).add(t.mul(x).mul(3)).add(2)),zero).mul(7));let de=aa.pow(3).mul(4).add(bb.pow(2).mul(27)).mul(-16),c4=aa.mul(-48),c6=bb.mul(-864);
let e=[xc(0,3*d),xc(3*a,3*b),xc(3*a,3*(b+d))],h=[xc(0,2*d),xc(2*a,2*b),xc(2*a,2*(b+d)),xc(2*a,2*(b-d))];let D2=e[0].sub(e[1]).mul(e[1].sub(e[2])).mul(e[2].sub(e[0])).mul(4),D3=aa.mul(2).sub(h[0].mul(h[1]).add(h[2].mul(h[3])).mul(3));if(!D2.pow(2).eq(de)||!D3.pow(3).eq(de))throw Error("root div "+[a,b,d]);let X=c4.div(D3),Y=c6.div(D2);if(!Y.pow(2).eq(X.pow(3).sub(1728)))throw Error("cubic");let g=Y.c(0).some(x=>x%p)?X.der().mul(-3).div(Y):Y.der().mul(-2).div(X.pow(2));return [g,X.pow(3).c(0)]}
let G=zero,Js=[],amps=[[12,0,1,one],[3,3,4,one.mul(-1)],[3,0,4,one.mul(-1)],[6,1,2,w.pow(2)],[3,1,4,w],[3,2,4,w.pow(2)]];for(const [a,b,d,c] of amps){let[g,j]=branch(a,b,d);G=G.add(c.mul(g));Js.push(j)}
let A=new S(1),B=new S(1);function gcd(a,b){while(b){[a,b]=[b,a%b]}return a<0n?-a:a}for(const [s,Z] of [[0,A],[1,B]]){let u=1n,v=1n;for(let i=s;i+3-s<p;i+=3){u*=BigInt(-(4*i+1)*(4*i+7));v*=BigInt(108*(i+3)*(i+2));let g=gcd(u,v);u/=g;v/=g;Z.a[i+3-s]=mod(Number(u%BigInt(m))*ip(Number(v%BigInt(m)),m),m)}}
let V=G.mul(A.div(B).pow(p+1)).mul(ip(p+1,m)).c(p);
const expectedJs=[[4868,0],[1603,568],[1035,4473],[1728,0],[2249,3479],[3811,1562]];
if(!eqk(P0[0],[0,3])||!eqk(P0[1],[40,9])||!Js.every((v,i)=>eqk(v,expectedJs[i])))throw Error("six-branch center or basis");
let nu=71n,de=1n;for(let i=0;i<=p+1-3;i+=3){nu*=BigInt(-(4*i+1)*(4*i+7));de*=BigInt(108*(i+3)*(i+2));let g=gcd(nu,de);nu/=g;de/=g}
let lambda=mod(Number(nu%71n)*ip(Number(de%71n),p),p),residue=mod(-V[0]/p*ip(lambda,p),p);
if(lambda!==62||residue!==51)throw Error("Picard-Fuchs residue");
if(!eqk(V,[33*p,0]))throw Error("six-branch raw coefficient");
return {p,P0,Js,V,lambda,residue}

})()));
