"use strict";
console.log(JSON.stringify((function() {
const p=71,m=p**3;
const mod=(a,b=m)=>((a%b)+b)%b;
function invInt(x,h=m){let a=mod(x,h),b=h,s=1,t=0;while(b){let q=Math.floor(a/b);[a,b]=[b,a-q*b];[s,t]=[t,s-q*t]}if(a!==1)throw Error('integer nonunit');return mod(s,h)}
const O=[0,0],one=[1,0],w=[0,1];
const add=([a,b],[c,d])=>[mod(a+c),mod(b+d)],sub=([a,b],[c,d])=>[mod(a-c),mod(b-d)],mul=([a,b],[c,d])=>[mod(a*c-b*d),mod(a*d+b*c-b*d)],scale=([a,b],i)=>[mod(a*mod(i)),mod(b*mod(i))],inv=([a,b])=>scale([a-b,-b],invInt(a*a-a*b+b*b)),same=(a,b)=>a[0]===b[0]&&a[1]===b[1],pow=(x,n)=>{let y=one;while(n){if(n%2)y=mul(x,y);x=mul(x,x);n>>=1}return y};
function psi(x){
 let v={1:one,2:one,3:add(scale(pow(x,4),3),scale(x,12)),4:scale(sub(add(pow(x,6),scale(pow(x,3),20)),[8,0]),2)},v4=scale(pow(add(pow(x,3),one),2),16);
 function rec(j){if(v[j])return v[j];let h=j>>1;if(j%2){let A=mul(rec(h+2),pow(rec(h),3)),B=mul(rec(h-1),pow(rec(h+1),3));v[j]=h%2?sub(A,mul(v4,B)):sub(mul(v4,A),B)}else{v[j]=mul(rec(h),sub(mul(rec(h+2),pow(rec(h-1),2)),mul(rec(h-2),pow(rec(h+1),2))))}return v[j]}
 return rec(72);
}
function lift(x,y){for(const k of [p,p*p]){let f=psi(x),d=sub(psi(add(x,[k,0])),f).map(a=>a/k);if([...f.map(a=>a/k),...d].some(a=>!Number.isInteger(a)))throw Error('precision'); const corr=mul(f.map(a=>a/k),inv(d));x=sub(x,scale(corr,k))}if(!same(psi(x),O))throw Error('division');let rhs=add(pow(x,3),one);for(let i=0;i<3;i++)y=scale(add(y,mul(rhs,inv(y))),invInt(2));if(!same(pow(y,2),rhs))throw Error('square');return [x,y]}
const P=lift([0,3],[40,9]),Q=lift(mul(w,[0,3]),[40,9]);
function plus(P,Q){if(!P)return Q;if(!Q)return P;let [x,y]=P,[u,v]=Q,l;if(same(x,u)){if(same(add(y,v),O))return null;l=mul(scale(pow(x,2),3),inv(scale(y,2)))}else l=mul(sub(v,y),inv(sub(u,x)));const z=sub(sub(pow(l,2),u),x);return [z,sub(mul(l,sub(x,z)),y)]}
const book=new Map();function point(i,j){i=mod(i,72);j=mod(j,72);let k=72*i+j;if(!k)return null;if(k===1)return P;if(k===72)return Q;if(book.has(k))return book.get(k);let h=point(i>>1,j>>1),r=plus(h,h);if(i%2)r=plus(r,Q);if(j%2)r=plus(r,P);book.set(k,r);return r}
function initial(a,b,d){let keys=new Set;for(let i=0;i<12;i++)for(let j=0;j<12;j++)keys.add(72*mod(6*i*a,72)+mod(6*(i*b+j*d),72));if(keys.size!==12)throw Error('kernel');keys.delete(0);let H=[...keys].map(k=>[k/72|0,k%72]);let xs=H.map(([i,j])=>point(i,j)[0]),sx=xs.reduce(add,O),sx2=xs.reduce((a,x)=>add(a,pow(x,2)),O),sx3=xs.reduce((a,x)=>add(a,pow(x,3)),O);let aa=scale(sx2,-15),bb=sub(one,scale(add(scale(sx3,5),[22,0]),7));function im(i,j){return sub(H.reduce((u,[k,l])=>add(u,point(i+k,j+l)[0]),point(i,j)[0]),sx)}
 let e=[im(0,3*d),im(3*a,3*b),im(3*a,3*(b+d))],h=[im(0,2*d),im(2*a,2*b),im(2*a,2*(b+d)),im(2*a,2*(b-d))];
 let d2=scale(mul(mul(sub(e[0],e[1]),sub(e[1],e[2])),sub(e[2],e[0])),4),d3=sub(scale(aa,2),scale(add(mul(h[0],h[1]),mul(h[2],h[3])),3));let de=scale(add(scale(pow(aa,3),4),scale(pow(bb,2),27)),-16);
 if(!same(pow(d2,2),de)||!same(pow(d3,3),de))throw Error('disc');
 return [scale(sx,-invInt(6)),scale(aa,-invInt(108)),scale(bb,invInt(432)),scale(mul(d2,inv(d3)),-invInt(72))];
}
const table=[[12,0,1,one],[3,3,4,[-1,0]],[3,0,4,[-1,0]],[6,1,2,pow(w,2)],[3,1,4,w],[3,2,4,pow(w,2)]],values=table.map(([a,b,d])=>initial(a,b,d));
const word=(i,j,k)=>(i*100+j)*100+k,coeffs=new Map([[0,1]]);function next(P){const N=new Map;function term(i,j,k,c){const key=word(i,j,k);N.set(key,mod((N.get(key)||0)+c))}for(const [key,c]of P){let k=key%100,j=Math.floor(key/100)%100,i=Math.floor(key/10000);term(i+1,j,k,c*(i+4*j+6*k+2)*invInt(12));if(i)term(i-1,j+1,k,-c*i*invInt(12));if(j)term(i,j-1,k+1,-c*j*invInt(3));if(k)term(i,j+2,k-1,-c*k*invInt(2))}return N}let poly=coeffs;for(let n=0;n<p;n++)poly=next(poly);
let sum=O;const contributions=[];
for(let i=0;i<6;i++){let[X,Q,R,F]=values[i],v=O;for(const[key,c]of poly){let k=key%100,j=Math.floor(key/100)%100,h=Math.floor(key/10000);v=add(v,scale(mul(mul(pow(X,h),pow(Q,j)),pow(R,k)),c))}let s=mul(table[i][3],mul(F,v));contributions.push(s);sum=add(sum,s)}
let fac=1;for(let n=1;n<=p+1;n++)if(n!==p)fac=mod(fac*n,p*p);
if(sum.some(x=>x%p))throw Error('divisibility');let H=sum.map(x=>mod((x/p)*invInt(fac,p*p),p*p));const paired=values.map(([z,q,r,f],i)=>mul(mul(table[i][3],f),[z[0]-z[1],-z[1]]).map(a=>mod(a,p)));const frobeniusSum=paired.reduce(add,O).map(a=>mod(a,p));if(!same(H,[2343,0])||!same(sum,[191558,0])||!same(frobeniusSum,[17,0]))throw Error("physical certificate");return {p,initials:values,contributions,sum,factorialOverP:fac,H,paired,frobeniusSum};
})()));
