import * as Q from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function strongTails(Q){
 const {I,U,Z,add,sub,mul,div,scale,sq,sqrt,exp,log,toFloat}=Q;
 const P=(...v)=>v.reduce(mul,U),S=(...v)=>v.reduce(add,Z),lo=(a,b)=>a[1]<b[1]?a:b,up=a=>toFloat(a)[1];
 const r0=log(I('1.01')),r1=log(I('1.04')),k=I('.015625'),n=I(141),L=div(k,n);
 // All new cuts lie within the .039832 physical-x window of R567.
 const rows=[];
 for(const width of ['.005','.00995','.015','.02','.025','.030','.035','.03920']){
  const s=I(width);let sumsq=Z;
  for(const north of [false,true]){
   const c=I(north?'.009734':'.018316'),cmin=I(north?'.009733273':'.01831563');
   const shape=I(north?'2.28524e-7':'1.09716e-7'),r=I(north?'.63470':'.998');
   const cutA=I(north?'9.401417e-11':'7.138424e-11'),cutB=I(north?'1.326e-8':'1.010e-8');
   const shape1=S(P(shape,exp(scale(sub(r1,r0),46))),I('1e-13'));
   const Bwide=S(div(I('.002116'),sq(cmin)),P(r,I('2.12'),S(P(I('.0431'),shape1),I('2.7e-14'),P(I('4e-12'),I('.0431'),I('.00223')))));
   function inter(v0,v1,at){
    if(s[1]<=at[0])return v0;
    return P(v0,exp(P(log(div(v1,v0)),div(sub(s,at),sub(r1,at)))));
   }
   const B=inter(cutB,Bwide,I('.005')),A=lo(div(B,n),inter(cutA,div(Bwide,n),r0));
   const u=I('1.002'),e=exp(mul(u,L)),e2=sq(e);
   const z=P(I('.082'),L,sq(c),A),p=P(c,e,A),a=P(I('.082'),L,c,e,B);
   const owner=I('1.000001');
   const X=P(owner,e2,S(div(P(I(8),add(A,B)),k),mul(u,A)));
   const M=P(owner,e2,B,add(U,P(I('.082'),u,L)));
   const C=P(owner,e2,S(P(I('.082'),k,B),mul(u,A)));
   const pg=mul(owner,p),ag=mul(owner,a);
   const dw=S(scale(z,2),P(pg,S(I('3.084'),pg)),P(ag,S(I('1.790'),ag)));
   const wmin=sub(I('.566'),dw);if(wmin[0]<=I('.55')[1])throw Error('strip positivity');
   const J=div(U,mul(wmin,sqrt(wmin)));
   const dF=S(P(I('17.5'),X),P(I('8.27'),C),mul(X,C),P(I('3.68'),M),sq(M),P(I('5.01'),dw));
   const dr=P(sq(c),e2,owner,J,S(dF,div(P(I('1.5'),I(190),dw),wmin)));
   sumsq=S(sumsq,P(L,sq(dr)));
  }
  rows.push({s,u:P(sqrt(I(2)),sqrt(sumsq))});
 }
 // Enlarging only z_ss on first cells changes only X.  At the widest old strip,
 // W>.3766, |C|<37, e^(46*.07158)<27, w<.0186; total cell length <.023.
 const first=P(sqrt(I(2)),sqrt(I('.023')),sq(I('.0186')),I('1.000001'),I(37),I('1.5e-7'),exp(I('3.29268')),div(U,P(I('.3766'),sqrt(I('.3766')))));
 const real=p=>p.map(v=>up(v));
 const result=[];
 for(const [j,old] of [[256,'5.334e-12'],[512,'7.734e-19'],[1120,'2.553e-23'],[2049,'2.830e-39']]){
  const om=sqrt(add(U,I((3*j)**2)));
  let h=null;let which;
  for(const z of rows){const t=P(z.u,exp(scale(z.s,-j)));if(h===null||t[1]<h[1]){h=t;which=z.s;}}
  const inc=add(h,P(first,exp(scale(I('.07158'),-j))));
  const strong=S(P(om,I(old)),inc);
  // Old R590 weak table is a directed L2-body/omega plus positive polar fee;
  // all relevant exponential profiles have omega^(loss-1) decreasing for j>=256.
  result.push({j,strip:up(which),bodyL2:up(strong),weak:up(div(strong,om)),loss2:up(mul(strong,om)),added:up(inc)});
 }
 const total=S(P(I('8.093e-12'),sqrt(S(sq(I('1.216403')),sq(I('.00980507')),sq(I('.079217'))))),P(I('2.762397e-11'),I('.0021')),I('3.006169e-12'),P(I('2.170102097e-7'),I('2.798161e-6')),I('3.457e-15'),I('8.441e-13'),P(I('2.170102097e-7'),I('.00494'),sq(I('1.725')),sqrt(I('.0142')),div(U,sqrt(I(19882)))),I('1.22e-13'),I('3e-16'));
 return {total:up(total),cutStrips:rows.map(a=>real([a.s,a.u])),first:up(first),tails:result};
}
console.log(JSON.stringify(strongTails(Q)));
