// Exact finite-field certificate for R30. Node.js; BigInt only, no dependencies.
console.log(JSON.stringify((function(){

function certificate(d) {
const D=BigInt(d),[p,i,tt,aa]=d===137?[120121601n,10960n,[33804004n,45579677n],[[40375670n,24317714n],[108055961n,46923358n]]]:[76737601n,8760n,[53235133n,69139083n],[[61968270n,72625560n],[32940978n,18249118n]]];
const R=x=>(x%p+p)%p;
function I(x){let a=p,b=R(x),v=0n,w=1n;if(!b)throw Error("inv0");while(b){let q=a/b;[a,b,v,w]=[b,a-q*b,w,v-q*w];}return R(v);}
const neg=P=>P&&[P[0],R(-P[1]),R(-P[2])],rot=P=>P&&[R(-P[0]),R(i*P[1]),R(-i*P[2])];
function add(P,Q){if(!P)return Q;if(!Q)return P;let[x,y,v]=P,[u,w,k]=Q,s;if(x===u){if(!R(y+w))return null;s=R((3n*x*x-1n)*I(2n*y));}else s=R((y-w)*I(x-u));const X=R(s*s-x-u);return[X,R(s*(x-X)-y),R(v+k+s)];}
function mul(P,n){let Q=null;for(n=BigInt(n);n;n>>=1n,P=add(P,P))if(n&1n)Q=add(Q,P);return Q;}
function leg(a,l){a%=l;if(!a)return 0;let t=1;for(let j=0;j<(l-1)/2;j++)t=t*a%l;return t===1?1:-1;}
const chi=n=>d===137?leg(n,137):leg(n,3)*leg(n,73),T=[...tt,0n],Q=[i,R(1n-i),0n],A=aa.map(([x,y])=>[x,y,0n]);
let count=0;function ck(n,b){if(!b)throw Error(n);count++;}
for(let q=2n;q*q<=p;q++)if(p%q===0n)throw Error("composite");ck("prime",true);ck("i",R(i*i+1n)===0n);
for(const P of [T,Q,...A])ck("curve",R(P[1]**2n-P[0]**3n+P[0])===0n);
let V=mul(T,(D-1n)/2n),dbl=add(V,V);ck("d-torsion",dbl[0]===T[0]&&dbl[1]===neg(T)[1]);T[2]=R(-dbl[2]*I(D));
const gau=(P,a,b)=>add(mul(P,a),b<0?neg(mul(rot(P),-b)):mul(rot(P),b));
if(d===137)ck("both 137 components",!!gau(T,11,4)&&!!gau(T,11,-4));
else {ck("3 component",!!mul(T,73));const P=mul(T,3);ck("both 73 components",!!gau(P,8,3)&&!!gau(P,8,-3));}
Q[2]=R(-(3n*Q[0]**2n-1n)*I(4n*Q[1]));const Q2=add(Q,Q);ck("2Q=T0",Q2[0]===0n&&Q2[1]===0n);
const es=[];
for(const P of A){const B=add(P,P),J=rot(P);ck("5 axis",B[0]===J[0]&&mul(P,5)===null);const e=B[1]===J[1]?R(-i):i;P[2]=R((3n*P[0]**2n-1n)*I(2n*P[1])*I(e-2n));es.push(e);}
ck("different axes",es[0]!==es[1]);
const axes=[...A,...A.map(P=>add(P,P))],hp=axes.map(P=>R(P[1]*I(P[0]))),table=[null,T];for(let j=2;j<d;j++)table[j]=add(table[j-1],T);
const h=(P,B)=>{const V=add(P,B);return R(V[1]*I(V[0]));};
const out=[];
for(const q of [Q,rot(Q)]){let cc=axes.map(()=>0n),ff=axes.map(()=>0n),units=0;
for(let a=0;a<d;a++)for(let b=0;b<d;b++){const e=chi(a*a+b*b);if(!e)continue;units++;const B=add(q,add(table[a],rot(table[b]))),Bm=neg(B),s=2n*BigInt(e);
for(let j=0;j<4;j++){cc[j]=R(cc[j]+s*(h(axes[j],B)+h(axes[j],Bm))*B[2]);ff[j]=R(ff[j]+2n*s*B[1]*I(axes[j][0]-B[0]));}}
ck("all units counted",units===(d===137?136**2:8*72**2));cc=cc.map((v,j)=>R((v+ff[j]*(2n*axes[j][2]+hp[j]))*I(hp[j])));
ck("c nonzero all phases",[0,2].every(j=>[1,3].every(k=>R(cc[j]**2n+cc[k]**2n)!==0n)));out.push(cc.map(String));}
const want=d===137?[["50874562","46340500","95877468","82018417"],["6716268","68211564","19272322","102370629"]]:[["33920378","75134672","63383652","67479880"],["32489316","62729304","62217393","75414658"]];
ck("exact table",JSON.stringify(want)===JSON.stringify(out));
const mu=out[0].map((v,j)=>R(BigInt(v)+i*BigInt(out[1][j])));ck("mu4 constants nonzero",[0,2].every(j=>[1,3].every(k=>R(mu[j]**2n+mu[k]**2n)!==0n)));
return {d,p:String(p),checks:count,table:out,mu4:mu.map(String)};}
return [certificate(137),certificate(219)];

})(), null, 2));
