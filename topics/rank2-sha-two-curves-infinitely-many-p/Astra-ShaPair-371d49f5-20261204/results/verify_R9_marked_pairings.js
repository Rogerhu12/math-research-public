// Exact finite-field verification for the two marked R9 shadows.
// Run: node verify_R9_marked_pairings.js
// All arithmetic stays within JavaScript Number's exact integer range.
function check(q,ell) {
 const mod=a=>((a%q)+q)%q;
 const pow=(a,n)=>{let r=1; for(a=mod(a);n;n=Math.floor(n/2),a=mod(a*a))if(n%2)r=mod(r*a);return r;};
 const inv=a=>{if(!mod(a))throw Error("zero inverse");return pow(a,q-2);};
 const ratio=(a,b)=>mod(a*inv(b));
 const tr=a=>{while(a.length>1&&!a.at(-1))a.pop();return a;};
 const add=(a,b)=>tr(Array.from({length:Math.max(a.length,b.length)},(_,i)=>mod((a[i]||0)+(b[i]||0))));
 const neg=a=>a.map(x=>mod(-x));
 const mul=(a,b)=>{let c=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]=mod(c[i+j]+a[i]*b[j]);return tr(c);};
 const div=(a,b)=>{a=a.slice();let c=Array(Math.max(1,a.length-b.length+1)).fill(0),bi=inv(b.at(-1));while(a.length>=b.length&&!(a.length===1&&a[0]===0)){let d=a.length-b.length,z=mod(a.at(-1)*bi);c[d]=z;for(let i=0;i<b.length;i++)a[i+d]=mod(a[i+d]-z*b[i]);tr(a);}return [tr(c),a];};
 const mono=a=>a.map(x=>mod(x*inv(a.at(-1))));
 const rem=(a,b)=>div(a,b)[1];
 const power=(a,n,A)=>{let r=[1];while(n){if(n%2)r=rem(mul(r,a),A);a=rem(mul(a,a),A);n=Math.floor(n/2);}return r;};
 const evalp=(a,x)=>a.reduceRight((v,c)=>mod(v*x+c),0);
 const r=ratio(-3425,3136),s=ratio(-73,48),m=ratio(219,137),xp=ratio(-3136,25),L=pow(ratio(672,5),3),k=ratio(r,s);
 const f=mul(mul([1,mod(2*r)],[1,mod(r-s)]),[1,mod(r+s)]);
 const ft=f.map(z=>ratio(z,m));
 let A=Array.from({length:q},(_,j)=>pow(-r,j));A[q-1]=mod(A[q-1]-k);
 const t=neg(A.slice(1));t[0]=mod(t[0]+r);
 const h=ratio(m*pow(xp,3*(q+1)/2),L);
 let B=rem(mul(mul([0,0,h],power(t,(q-1)/2,A)),power(add(mul(t,t),[mod(-r*r)]),(q+1)/2,A)),A);
 let steps=0;
 while(A.length>2){let [C,err]=div(add(ft,neg(mul(B,B))),A);if(err.some(x=>x))throw Error("nonzero remainder");A=mono(C);B=rem(neg(B),A);steps++;}
 if(A.length!==2)throw Error("bad degree");
 const x=mod(-A[0]),y=B[0],c=f[3],ct=ft[3];
 if(mod(y*y-evalp(ft,x)))throw Error("off twist");
 const SX=mod(m*ct*x),SY=mod(m*ct*y);
 const DX=ratio(c,1-r),DY=ratio(c*ratio(25245,50176),pow(1-r,2));
 let count=1;
 for(let j=0;j<q;j++){const z=evalp(f,j);count+=!z?1:pow(z,(q-1)/2)===1?2:0;}
 if(count!==q+1||pow(m,(q-1)/2)!==q-1)throw Error("character/count");
 const F=(a,b=0)=>[mod(a),mod(b)], eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const fa=(a,b)=>F(a[0]+b[0],a[1]+b[1]), fn=a=>F(-a[0],-a[1]);
 const fm=(a,b)=>F(a[0]*b[0]+m*a[1]*b[1],a[0]*b[1]+a[1]*b[0]);
 const fi=a=>{const d=inv(mod(a[0]*a[0]-m*a[1]*a[1]));return F(a[0]*d,-a[1]*d);};
 const fd=(a,b)=>fm(a,fi(b));
 const fp=(a,n)=>{let z=F(1);while(n){if(n%2)z=fm(z,a);a=fm(a,a);n=Math.floor(n/2);}return z;};
 const a2=F(f[2]),a4=F(c*f[1]),a6=F(c*c*f[0]);
 const ecadd=(P,Q)=>{if(!P)return Q;if(!Q)return P;const [x,y]=P,[u,v]=Q;if(eq(x,u)&&eq(fa(y,v),F(0)))return null;let sl=eq(x,u)?fd(fa(fa(fm(F(3),fm(x,x)),fm(F(2),fm(a2,x))),a4),fm(F(2),y)):fd(fa(v,fn(y)),fa(u,fn(x)));let z=fa(fa(fa(fm(sl,sl),fn(a2)),fn(x)),fn(u));return[z,fa(fm(sl,fa(x,fn(z))),fn(y))];};
 const times=(P,n)=>{let z=null;while(n){if(n%2)z=ecadd(z,P);P=ecadd(P,P);n=Math.floor(n/2);}return z;};
 const order=P=>{let z=P,n=1;while(z){z=ecadd(z,P);n++;if(n>2*(q+1))throw Error("order bound");}return n;};
 const D=[F(DX),F(DY)],S=[F(SX),F(0,SY)],P=times(D,24),Q=times(S,48);
 const on=P=>{let[x,y]=P;return eq(fm(y,y),fa(fa(fa(fm(fm(x,x),x),fm(a2,fm(x,x))),fm(a4,x)),a6));};
 if(!on(D)||!on(S)||!P||!Q||times(P,ell)||times(Q,ell))throw Error("point assertion");
 const chord=(U,V,R)=>{const[x,y]=U,[u,v]=V,[z,w]=R;const W=ecadd(U,V);if(!W)return fa(z,fn(x));let sl=eq(x,u)?fd(fa(fa(fm(F(3),fm(x,x)),fm(F(2),fm(a2,x))),a4),fm(F(2),y)):fd(fa(v,fn(y)),fa(u,fn(x)));return fd(fa(fa(w,fn(y)),fn(fm(sl,fa(z,fn(x))))),fa(z,fn(W[0])));};
 const miller=(U,V)=>{let cur=U,z=F(1);for(let j=1;j<ell;j++){z=fm(z,chord(cur,U,V));cur=ecadd(cur,U);}if(cur!==null)throw Error("miller order");return z;};
 const e=fn(fd(miller(P,Q),miller(Q,P)));
 if(eq(e,F(1))||!eq(fp(e,ell),F(1)))throw Error("not primitive pairing");
 return {q,ell,r,s,m,k,h,twistCubic:ft,final:[A,B],D,S,orders:[order(D),order(S)],P,Q,e,count,steps};
}
const results=[check(167,7),check(263,11)];
const expected=[[61,124],[108,68]];
results.forEach((r,i)=>{if(JSON.stringify(r.e)!==JSON.stringify(expected[i]))throw Error("pairing mismatch");});
console.log(JSON.stringify(results,null,2));
