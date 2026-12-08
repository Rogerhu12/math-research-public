import * as Q from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function prices(Q) {
 const {I,U,Z,add,sub,mul,div,sq,sqrt,scale,exp,toFloat}=Q;
 const S=(...v)=>v.reduce(add,Z),P=(...v)=>v.reduce(mul,U),up=v=>toFloat(v)[1],lo=v=>toFloat(v)[0],mn=(a,b)=>a[1]<b[1]?a:b;
 const J=[47,64,80,105,129,160,200,257,300,333],field=['.543631323','.073940828','.015703043','.001595813','.000189885624','.000012744167','.000000409890','.000000308748','.000000308748','.000000308748'].map(I);
 const shell=['5.964888e-9','4.381011e-9','3.505248e-9','2.671225e-9','2.174713e-9','1.753859e-9','1.403613e-9','1.092900e-9','9.366383e-10','8.440879e-10'].map(I);
 const h=[['1.223687e-11','3.532460e-14','1.812999e-14','1.158981e-11','1.222194e-17'],['8.714168e-6','6.407019e-9','2.528823e-9','8.860658e-6','9.550069e-12']].map(v=>v.map(I));
 const E=I('2.230184e-11'),Y=I('3.263534e-12'),xi=I('1.8463060e-7'),strip=I('.07158'),R=[];
 const H=S(I('1.223687e-11'),P(I('8.714168e-6'),xi),Y,I('6e-14')),Eta=I('1.030581e-12');
 const tail=div(P(sqrt(I(2)),exp(scale(strip,-355)),I('.088138895'),sqrt(I('10.438858742'))),sqrt(I(1+9*355**2)));
 const fb=sqrt(S(sq(tail),sq(I('1.505905e-14'))));
 const radialByJ={257:'3.026382e-15',300:'1.988963e-15',333:'1.194590e-15'};
 for (const [k,j] of J.entries()) {
  const om=sqrt(I(1+9*j*j)),z=P(sqrt(I(2)),exp(scale(strip,-j))),der=P(I('13.261'),I('1.454'));
  const eta=mn(I('.00980507'),P(z,scale(S(P(I('1.64'),der),div(S(P(I('1.235'),sqrt(I('11.971')),I(2860)),P(I(454),der)),om)),1,16)));
  const kap=mn(I('.079217'),P(z,div(P(I(66),sqrt(I('11.971'))),om)));
  const each=['.046962387','.209733491','.518211209'].map(v=>mn(I(v),field[k]));
  const trial=t=>S(...each.map((a,i)=>P(a,t[i])),P(eta,t[3]),P(kap,t[4]));
  const full=sqrt(S(sq(field[k]),sq(eta),sq(kap)));
  const known=mn(P(E,full),S(P(Y,full),trial(h[0]),P(xi,trial(h[1])),I('3.457e-15')));
  const rest=S(P(I('4.362e-14'),kap),P(I('9.72e-6'),H),P(I('1.72e-6'),I(16),Eta),div(S(P(I('.02504'),H),P(I('.4962'),Eta),P(I('9.651983e-6'),S(P(I('14.2'),I('2.02'),H),P(I(82),Eta)))),om),(radialByJ[j]?sqrt(S(sq(tail),sq(I(radialByJ[j])))):fb),P(xi,S(shell[k],I('1.17e-11'))),P(S(P(I('.14'),I('1.22e-13')),I('1.8e-15')),sqrt(div(sqrt(I(1+9*47**2)),om))),I('3e-16'));
  R.push(k?mn(R[k-1],S(known,rest)):S(known,rest));
 }
 return {referenceBody:up(fb),outerFourierTail:up(tail),radii:R.map(up)};
}
console.log(JSON.stringify(prices(Q)));
