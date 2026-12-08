import * as Q from "./2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs";
export function prices(Q) {
 const {I,U,Z,add,sub,mul,div,sq,sqrt,scale,exp,toFloat}=Q;
 const S=(...v)=>v.reduce(add,Z),P=(...v)=>v.reduce(mul,U),up=v=>toFloat(v)[1],lo=v=>toFloat(v)[0],mn=(a,b)=>a[1]<b[1]?a:b;
 const J=[47,64,80,105,129,160,200,257,300,333],field=['.543631323','.073940828','.015703043','.001595813','.000189885624','.000012744167','.000000409890','.000000308748','.000000308748','.000000308748'].map(I);
 const shell=['5.964888e-9','4.381011e-9','3.505248e-9','2.671225e-9','2.174713e-9','1.753859e-9','1.403613e-9','1.092900e-9','9.366383e-10','8.440879e-10'].map(I);
 const h=[['1.223687e-11','3.532460e-14','1.812999e-14','1.158981e-11','1.222194e-17'],['8.714168e-6','6.407019e-9','2.528823e-9','8.860658e-6','9.550069e-12']].map(v=>v.map(I));
 const E=I('2.762397e-11'),Y=I('8.093e-12'),xi=I('2.170102097e-7'),strip=I('.07158'),R=[];
 for (const [k,j] of J.entries()) {
  const om=sqrt(I(1+9*j*j)),z=P(sqrt(I(2)),exp(scale(strip,-j))),der=P(I('13.261'),I('1.454'));
  const eta=mn(I('.00980507'),P(z,scale(S(P(I('1.64'),der),div(S(P(I('1.235'),sqrt(I('11.971')),I(2860)),P(I(454),der)),om)),1,16)));
  const kap=mn(I('.079217'),P(z,div(P(I(66),sqrt(I('11.971'))),om)));
  const each=['.046962387','.209733491','.518211209'].map(v=>mn(I(v),field[k]));
  const trial=t=>S(...each.map((a,i)=>P(a,t[i])),P(eta,t[3]),P(kap,t[4]));
  const full=sqrt(S(sq(field[k]),sq(eta),sq(kap)));
  const known=mn(P(E,full),S(P(Y,full),trial(h[0]),P(xi,trial(h[1])),I('3.457e-15')));
  const rest=S(P(I('4.362e-14'),kap),P(I('.0021'),E),I('8.441e-13'),P(xi,S(shell[k],I('1.17e-11'))),I('1.22e-13'),I('3e-16'));
  R.push(k?mn(R[k-1],S(known,rest)):S(known,rest));
 }
 const tests=[[.322680580,.624034650,2.102459840,2.857651276,4.299795879,7.947527828,12.771908161,13.333748599,11.898020556,8.454599507],[.686063828,1.360223304,2.329285616,2.733069521,4.077078527,6.898809105,12.066377365,11.546696732,11.251996090,8.245966094]];
 const out=tests.map((e,t)=>{
  const a=e.map(x=>I(String(x))),blocks=[];
  for(let i=0;i<e.length;i++){
   blocks.push({n:1,a:e[i],d:Math.max(0,up(R[i])**2-(i+1<R.length?up(R[i+1])**2:0))});
   while(blocks.length>=2){
    const b=blocks.at(-1),p=blocks.at(-2);
    if(p.a*b.d<=b.a*p.d)break;
    blocks.pop();p.n+=b.n;p.a+=b.a;p.d+=b.d;
   }
  }
  const w=blocks.flatMap(b=>Array(b.n).fill(I((1e-12*Math.sqrt(b.a/b.d)).toPrecision(10))));
  if(w.some((v,i)=>v[0]<=0n||(i&&v[0]<w[i-1][0])))throw Error("weights");
  let u=Z,v=Z;
  for(let i=0;i<w.length;i++){u=add(u,div(a[i],w[i]));v=add(v,P(sub(w[i],i?w[i-1]:Z),sq(R[i])));}
  const val=sqrt(P(u,v)),norm=I(t?'7.8353':'8.0386');
  return {absolute:up(val),normalized:up(div(val,norm)),weights:w.map(up)};
 });
 return {radii:R.map(up),probes:out};
}
console.log(JSON.stringify(prices(Q)));
