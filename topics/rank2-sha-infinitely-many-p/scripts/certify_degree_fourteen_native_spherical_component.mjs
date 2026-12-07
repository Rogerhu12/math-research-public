// Arithmetic in Q(sqrt(-3)). A tuple [a,b,c] represents (a+b*delta)/c.
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b];}return a;}
function K(a,b=0,c=1){a=BigInt(a);b=BigInt(b);c=BigInt(c);if(!c)throw Error("zero denominator");if(c<0n){a=-a;b=-b;c=-c;}const d=gcd(gcd(a,b),c);return [a/d,b/d,c/d];}
const kadd=([a,b,c],[d,e,f])=>K(a*f+d*c,b*f+e*c,c*f);
const kneg=([a,b,c])=>K(-a,-b,c);
const ksub=(x,y)=>kadd(x,kneg(y));
const kmul=([a,b,c],[d,e,f])=>K(a*d-3n*b*e,a*e+b*d,c*f);
const kinv=([a,b,c])=>K(c*a,-c*b,a*a+3n*b*b);
const kdiv=(x,y)=>kmul(x,kinv(y));
const kconj=([a,b,c])=>K(a,-b,c);
const kz=k=>k[0]===0n&&k[1]===0n;
const keq=(a,b)=>kz(ksub(a,b));
const kpow=(x,n)=>n===0?K(1):kmul(x,kpow(x,n-1));
const ksum=xs=>xs.reduce(kadd,K(0));
const ks=x=>"("+x[0]+"+"+x[1]+"d)/"+x[2];
const addp=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>kadd(a[i]||K(0),b[i]||K(0)));
const scalep=(a,s)=>a.map(x=>kmul(x,s));
function mulp(a,b){if(!a.length||!b.length)return [];const p=Array.from({length:a.length+b.length-1},()=>K(0));for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)p[i+j]=kadd(p[i+j],kmul(a[i],b[j]));return p;}
function trim(p){while(p.length&&kz(p[p.length-1]))p.pop();return p;}
function divp(a,b){let r=trim(a.slice());const den=trim(b.slice());if(!den.length)throw Error("divide by zero");const q=Array.from({length:Math.max(0,r.length-den.length+1)},()=>K(0));while(r.length>=den.length){const j=r.length-den.length,c=kdiv(r.at(-1),den.at(-1));q[j]=c;for(let i=0;i<den.length;i++)r[i+j]=ksub(r[i+j],kmul(c,den[i]));trim(r);}return [trim(q),r];}
const rem=(a,b)=>divp(a,b)[1];
function invp(a,f){let u=trim(a.slice()),v=f,s=[K(1)],t=[];while(v.length){const [q,r]=divp(u,v);[u,v]=[v,r];[s,t]=[t,addp(s,scalep(mulp(q,t),K(-1)))];}if(u.length!==1)throw Error("not invertible");return rem(scalep(s,kinv(u[0])),f);}
function trace(a,f){const deriv=f.slice(1).map((c,i)=>kmul(c,K(i+1)));const r=rem(mulp(rem(a,f),deriv),f);return r[f.length-2]||K(0);}
const one=K(1),zero=K(0),d=K(0,1),lambda=K(2,1),bar=kconj(lambda),L=kmul(lambda,lambda),a=K(2,6,7),aa=kconj(a);
function N(a){return [kadd(kmul(K(7),kmul(a,a)),kmul(K(24),a)),kadd(kmul(K(28),a),K(12)),one];}
function lift(p){let v=Array.from({length:3*(p.length-1)+1},()=>zero);p.forEach((e,i)=>v[3*i]=e);return v;}
const V=[kneg(a),zero,zero,one],W=[kneg(aa),zero,zero,one],NX=lift(N(a)),NB=lift(N(aa));
const f=addp([zero,...NX],scalep(mulp(V,V),kneg(L))); // x_target=1
function frac(n,den){return rem(mulp(n,invp(den,f)),f);}
const m1=kmul(kdiv(bar,lambda),trace(frac(W,V),f));
const m20=trace(frac(NB,NX),f);
const m22=trace(scalep(mulp(frac(W,V),frac(W,V)),kpow(kdiv(bar,lambda),2)),f);
function verify(x,y){if(!keq(x,y))throw Error(ks(x)+" versus "+ks(y));}
for(const v of [m1,m20,m22])verify(kmul(v,kconj(v)),K(7));

const matA=[[-14805,-2304,432,-720,495,41310],[-84672,-24417,5796,-4050,-9252,479043],[10296,-137538,46782,-5085,-23517,1114299],[-285642,-161334,46710,-1071,40698,3550365],[275265,-50634,-2817,8775,-18999,1398420],[-450,378,-90,72,162,12510]],matB=[[-13165,1840,-514,250,275,-91970],[-149792,35315,-6608,2300,424,77843],[-321646,81046,-20680,10435,9737,1752343],[349454,-57650,23714,-3377,23234,2345473],[139873,-23554,6469,1157,2107,-718828],[-3370,262,2,40,-118,-200]];
const M=matA.map((r,i)=>r.map((x,j)=>K(x,matB[i][j],13122)));
const apply=v=>M.map(r=>ksum(r.map((t,i)=>kmul(t,v[i]))));
const g=K(7,1,2),w=K(-1,1,2);
function proj(v){const m1=apply(v),m2=apply(m1),m3=apply(m2),u=addp(m3,scalep(v,kmul(kpow(w,2),kpow(g,3))));return scalep(addp(addp(apply(apply(u)),scalep(apply(u),kneg(g))),scalep(u,kpow(g,2))),kinv(K(522,-1803)));}
const common=[K(-8),K(-7),one],source=[K(-2),K(-5),K(-3),K(-53),K(28),zero];
function coords(z){return Array.from({length:6},(_,j)=>kmul(z[j]||zero,K(4**j)));}
function native(t,L){const f=mulp([kneg(t),one],[kneg(t),one]),p=scalep(N(t),kinv(L)),F=mulp(common,scalep(f,L)),Fsign=mulp(common,scalep(addp(scalep(f,K(2)),p),kdiv(L,K(3))));
 const vv=proj(coords(F)),vsign=proj(coords(Fsign)),c=kdiv(vv[0],source[0]);for(let i=0;i<6;i++){verify(vv[i],vsign[i]);verify(vv[i],kmul(c,source[i]));}return c;}
const cL=native(a,L),cB=native(aa,kconj(L)),c=kmul(m1,K(1,0,7)),b=K(7);
const chi=kdiv(lambda,K(5,1,2));
for(const t of [chi,kinv(chi)]){const u=kdiv(ksub(kmul(b,t),one),kmul(b,ksub(b,t)));const out=kadd(kdiv(cB,b),kmul(kmul(u,c),cL));if(kz(out))throw Error("zero transfer");console.log("Satake quotient "+ks(t)+" normalized native coefficient "+ks(out));}
console.log("Unary raw returns: "+[m1,m20,m22].map(ks).join(", ")+"; two endpoint projections "+[cL,cB].map(ks).join(", "));
