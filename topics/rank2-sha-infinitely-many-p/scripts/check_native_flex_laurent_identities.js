"use strict";
// Independent full-function checks in F_p[x,x^-1,y,u]/(y^2-x^3-1).
// Run: node scripts/check_native_flex_laurent_identities.js
function verifyNativeLaurent(p){
 const mod=n=>((n%p)+p)%p, inv=n=>{let a=mod(n),b=p,x=1,y=0;while(b){let q=Math.floor(a/b);[a,b]=[b,a-q*b];[x,y]=[y,x-q*y];}if(a!==1)throw Error("inv");return mod(x);};
 const poly=o=>new Map(Object.entries(o).map(([k,v])=>[Number(k),mod(v)]).filter(([k,v])=>v));
 const pa=(a,b)=>{let c=new Map(a);for(const[k,v]of b){const w=mod((c.get(k)||0)+v);if(w)c.set(k,w);else c.delete(k);}return c;};
 const ps=(a,s)=>new Map([...a].map(([k,v])=>[k,mod(v*s)]).filter(([k,v])=>v));
 const pm=(a,b)=>{let c=new Map();for(const[i,v]of a)for(const[j,w]of b){const z=mod((c.get(i+j)||0)+v*w);if(z)c.set(i+j,z);else c.delete(i+j);}return c;};
 const pd=a=>new Map([...a].map(([k,v])=>[k-1,mod(k*v)]).filter(([k,v])=>v));
 const z=()=>[new Map(),new Map()], f=o=>[poly(o),new Map()], X=f({1:1}),one=f({0:1});
 const add=(a,b)=>[pa(a[0],b[0]),pa(a[1],b[1])];
 const scale=(a,n)=>[ps(a[0],n),ps(a[1],n)];
 const mul=(a,b)=>[pa(pm(a[0],b[0]),pm(pm(a[1],b[1]),poly({3:1,0:1}))),pa(pm(a[0],b[1]),pm(a[1],b[0]))];
 const der=a=>[pa(pm(poly({2:3}),a[1]),ps(pm(poly({3:1,0:1}),pd(a[1])),2)),ps(pd(a[0]),2)];
 const power=(a,n)=>{let r=one;while(n){if(n&1)r=mul(r,a);a=mul(a,a);n>>=1;}return r;};
 const ud=a=>a.map((v,i)=>add(der(v),i+1<a.length?scale(mul(X,a[i+1]),-(i+1)):z()));
 const empty=a=>a.every(v=>v.size===0);
 let original=[z(),z(),f({"-1":1})];for(let n=0;n<p-1;n++)original=ud(original);
 const N=(p-2)/3;
 if(!Number.isInteger(N))throw Error("not inert");
 const T=[poly({0:1,"-3":2}),poly({"-3":-2})],Ti=[poly({0:1,"-3":2}),poly({"-3":2})];
 let fourN=1;for(let n=0;n<N;n++)fourN=mod(4*fourN);
 let I=z(),J=z(),J1=0,K=0,choose=1;
 for(let k=0;k<=2*N;k++){if(k)choose=mod(choose*(2*N-k+1)*inv(k));const coefficient=mod(choose*(k%2?-1:1)*inv(fourN));const n=k-N;if(!n){K=coefficient;continue;}
  const arg=power(n>0?T:Ti,Math.abs(n)),c1=mod(coefficient*inv(n)),c2=mod(c1*inv(n));I=add(I,scale(arg,c1));J=add(J,scale(arg,c2));J1=mod(J1+c2);
 }
 const scalar=add(scale(mul(f({[p]:1}),mul(I,I)),-inv(36)),scale(mul(f({[p]:1}),add(J,f({0:-J1}))),-K*inv(18)));
 const expected=[scalar,scale(I,-inv(3)),f({[-p]:-1})];
 const residual=original.map((a,i)=>add(a,scale(expected[i],-1)));
 if(!residual.every(empty))throw Error("mismatch p="+p+" "+JSON.stringify(residual.map(v=>v.map(x=>[...x]))));
 let rg=f({1:1});for(let n=0;n<p-2;n++)rg=der(rg);
 let g=f({"-1":1}),gpminus2=g;for(let n=0;n<p-2;n++)gpminus2=der(gpminus2);
 const C=mod(-inv(K));const rres=add(gpminus2,scale(mul(rg,f({[-p]:1})),C));
 if(!empty(rres))throw Error("first primitive mismatch "+p);
 let jet=[g,f({0:-1}),X];for(let n=0;n<p-2;n++){const d=jet.map(der);jet=[d[0],add(d[1],scale(mul(X,d[0]),-1)),add(add(d[2],scale(mul(X,d[1]),-1)),mul(mul(X,X),d[0]))];}
 if(!empty(jet[2]))throw Error("second family coefficient nonzero "+p);
 if(!empty(add(jet[1],scale(I,inv(6)))))throw Error("first family coefficient mismatch "+p);
 return {p,N,K,C,whole_second_source:true,first_cartier_primitive:true,relative_second_coefficient_zero:true};
}
console.log(JSON.stringify([11,17,23,29,41,47,59].map(verifyNativeLaurent),null,2));
