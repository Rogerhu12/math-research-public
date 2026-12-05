/* Full angular moments at the ruled fourfold rim, in its terminal material label. */
import {readFileSync} from "node:fs";
const base=readFileSync(new URL("./2026-12-06-e68bc6c3-amplitude-exact-annulus.mjs",import.meta.url),"utf8");
const arithmetic=base.slice(0,base.indexOf("function field("))+base.slice(base.indexOf("const decimalPi="),base.indexOf("function yaw("));
const cert=String.raw`
const sq=x=>mul(x,x),E=dec("3.4"),g=sqrt(E),R=dec("1.55"),f=dec(".022"),b=dec(".121");
const mid=dec("1.573517928122735054622103629335035769640541295276263230090942645"),er=rat(1,10n**47n)[1],a=add(mid,I(-er,er));
const A=div(a,E),W=sub(div(b,E),mul(rat(16),f)),B=div(mul(rat(4),sub(b,f)),g);
function at(x){
 need(abs(x)<S/2n,"arctan");
 let p=x,t=x,q=neg(sq(x));for(let j=1;j<22;j++){p=mul(p,q);t=add(t,div(p,rat(2*j+1)));}
 const e=rat(1,45n*(1n<<45n))[1];return add(t,I(-e,e));
}
let N=16384,stats=Array.from({length:3},()=>Array(9).fill(zero));
for(let i=0;i<N;i++){
 let t=hull(div(mul(pi,rat(i)),rat(2*N)),div(mul(pi,rat(i+1)),rat(2*N)));
 const [st,ct]=sc(t),s=mul(rat(2),mul(st,ct)),c=sub(sq(ct),sq(st));
 const D=add(A,mul(W,c)),den=add(sq(D),sq(mul(B,s)));
 const cb=div(D,sqrt(den)),sb=div(mul(B,s),sqrt(den)),cb1=div(sqrt(sub(add(sq(R),sq(cb)),one)),R);
 const ell=mul(g,sub(mul(R,cb1),cb)),psi=add(div(one,g),div(mul(rat(4),mul(B,add(mul(A,c),W))),den)),J=add(cb,mul(ell,psi));
 const n=sqrt(sub(sub(one,div(sq(add(a,mul(b,c))),E)),mul(rat(16),sq(mul(f,s)))));
 const C=div(mul(D,sq(cb1)),mul(n,mul(cb,J))),M=neg(div(mul(C,sb),mul(R,cb1))),jac=div(J,mul(R,cb1));
 const Dp=neg(mul(W,s)),Vp=mul(rat(2),add(mul(D,Dp),mul(sq(B),mul(s,c))));
 const cbp=sub(div(Dp,sqrt(den)),div(mul(cb,Vp),mul(rat(2),den)));
 const cb1p=div(mul(cb,cbp),mul(sq(R),cb1)),elp=mul(g,sub(mul(R,cb1p),cbp));
 const Pp=mul(mul(rat(4),B),sub(div(neg(mul(A,s)),den),div(mul(add(mul(A,c),W),Vp),sq(den))));
 const Jp=add(cbp,add(mul(elp,psi),mul(ell,Pp))),np=div(sub(div(mul(add(a,mul(b,c)),mul(b,s)),E),mul(rat(16),mul(sq(f),mul(s,c)))),n);
 const q=div(one,C),qp=mul(div(mul(rat(4),q),jac),sub(add(div(np,n),add(div(cbp,cb),div(Jp,J))),add(div(Dp,D),div(mul(rat(2),cb1p),cb1))));
 const q3=mul(q,sq(q)),q4=sq(sq(q));
 const al=mul(rat(4),mul(g,at(div(mul(ell,sb),add(g,mul(ell,cb))))));
 const [sa,ca]=sc(al),cs=sub(mul(c,ca),mul(s,sa)),sn=add(mul(s,ca),mul(c,sa));
 let csk=cs,snk=sn;
 for(const vals of stats){
  const v=[mul(M,snk),div(csk,C),div(mul(sq(M),csk),C),div(mul(M,snk),sq(C)),mul(q3,csk),mul(mul(q,sq(qp)),csk),mul(mul(M,q4),snk),mul(mul(mul(M,q3),qp),csk),mul(mul(sq(M),q3),csk)];
  for(let k=0;k<9;k++)vals[k]=add(vals[k],mul(jac,v[k]));
  [csk,snk]=[sub(mul(csk,cs),mul(snk,sn)),add(mul(snk,cs),mul(csk,sn))];
 }
}
stats=stats.map(v=>v.map(z=>div(mul(rat(2),z),rat(N))));
need(stats[0][1][0]>rat(10)[1]&&stats[0][0][0]>dec("-.12")[1]&&stats[0][0][1]<dec("-.09")[0],"fundamental moment");
const actuator=div(mul(rat(2),stats[0][1]),R);
const V=stats.slice(0,2).map((z,j)=>div(mul(rat(-4*(j+1)),z[1]),R)),bracket=stats.slice(0,2).map((z,j)=>sub(add(div(mul(rat(16*(j+1)**2),z[3]),sq(R)),div(mul(rat(2),V[j]),mul(g,R))),mul(rat(2),z[0])));
const determinant=sub(mul(V[0],bracket[1]),mul(V[1],bracket[0]));need(determinant[0]>rat(200)[1],"two-control rank "+show(determinant));
const u=div(one,g),R3=mul(R,sq(R)),bracket2=stats.slice(0,2).map((z,j)=>{
 const m=4*(j+1);let v=mul(rat(-2*m**3,3),z[4]);v=sub(v,mul(rat(2*m),z[5]));v=sub(v,mul(mul(u,rat(m*m)),z[6]));v=sub(v,mul(mul(u,rat(2*m)),z[7]));v=add(v,mul(mul(sq(u),rat(m)),z[4]));
 return add(div(v,R3),div(sub(mul(rat(4*m),z[1]),mul(rat(m),z[8])),R));});
const minor=(a,b,c,d)=>sub(mul(a,d),mul(b,c));
const det3=add(add(mul(neg(R),minor(bracket[0],bracket2[0],bracket[1],bracket2[1])),mul(u,minor(V[0],bracket2[0],V[1],bracket2[1]))),mul(mul(rat(2),R),determinant));
need(det3[1]<rat(-200000)[0],"three-control rank "+show(det3));
console.log(JSON.stringify({J:bracket2.map(show),det3:show(det3),V:V.map(show),bracket:bracket.map(show),determinant:show(determinant),stats:stats.map(v=>v.map(show)),actuator:show(actuator)}));
`;
new Function(arithmetic+cert)();
