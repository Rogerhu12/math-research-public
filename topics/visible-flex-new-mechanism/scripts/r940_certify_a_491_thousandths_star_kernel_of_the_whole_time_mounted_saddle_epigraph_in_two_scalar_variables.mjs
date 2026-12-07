function certifyMountedEpigraphSupport() {
  const Q=1n<<54n;
  function divFloor(a,b){const q=a/b,r=a%b;return r<0n?q-1n:q}
  function divCeil(a,b){return -divFloor(-a,b)}
  function low(a){return a.reduce((x,y)=>x<y?x:y)}
  function high(a){return a.reduce((x,y)=>x>y?x:y)}
  function rat(a,b=1){a=BigInt(a);b=BigInt(b);return [divFloor(a*Q,b),divCeil(a*Q,b)]}
  function add(x,y){return [x[0]+y[0],x[1]+y[1]]}
  function neg(x){return [-x[1],-x[0]]}
  function mul(x,y){const z=[x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]];return [divFloor(low(z),Q),divCeil(high(z),Q)]}
  function div(x,y){if(y[0]<=0n)throw Error('positive denominator required');return mul(x,[divFloor(Q*Q,y[1]),divCeil(Q*Q,y[0])])}
  function isqrt(v){if(v<0n)throw Error('negative radicand');if(v<2n)return v;let x=1n<<BigInt(Math.ceil(v.toString(2).length/2));for(;;){const y=(x+v/x)/2n;if(y>=x)return x;x=y}}
  function sqrt(x){let a=isqrt(x[0]*Q),b=isqrt(x[1]*Q);return [a,b*b===x[1]*Q?b:b+1n]}
  function sq(x){const z=mul(x,x);if(x[0]<=0n&&x[1]>=0n)z[0]=0n;return z}
  function max(...v){return [high(v.map(x=>x[0])),high(v.map(x=>x[1]))]}
  const z=rat(0),u=rat(1),two=rat(2),A=rat(3,40),S=rat(23,25),a2=sq(A),H=sqrt(add(u,neg(sq(a2))));
  const O=[rat(8,100),rat(-1965,1000),rat(525,1000)];
  // Archimedes' two rational bounds 223/71 < pi < 22/7 suffice.
  const L=[rat(223,284)[0],rat(11,14)[1]];
  const quadrant=mul(S,L), threshold=rat(491,1000);let least=null,worst=null,leaves=0,visited=0,depth=0;
  const work=[[100000,10000000,-1000000,1000000,0]];const lookup=new Map();
function sine(v){
 if(lookup.has(v))return lookup.get(v);if(v===1000000)return u;if(v===-1000000)return neg(u);
 const arg=mul(two,mul(L,rat(v,1000000)));let term=arg,sum=arg;
 for(let j=1;j<=9;j++){term=neg(div(mul(term,sq(arg)),rat(2*j*(2*j+1))));sum=add(sum,term)}
 // On |arg| <= 11/7 the degree-19 sine remainder is at most (11/7)^21/21! < 2e-15.
 const st=[sum[0]-37n,sum[1]+37n];lookup.set(v,st);return st;
}
  while(work.length) {
    const [lo,hi,sl,sh,lev]=work.pop();visited++;depth=Math.max(depth,lev);
    const m=[rat(lo,1000000)[0],rat(hi,1000000)[1]],p=mul(A,m),q=neg(div(A,m));
    const cp=sqrt(add(u,neg(sq(p)))),cq=sqrt(add(u,neg(sq(q))));
    const tet=[cp,z,p], vee=[z,cq,q], n=[neg(mul(p,cq)),neg(mul(cp,q)),mul(cp,cq)].map(t=>div(t,H));
    const eta=vee.map((c,i)=>div(add(c,mul(a2,tet[i])),H));
    const cx=tet.map((v,i)=>add(add(mul(v,O[0]),mul(eta[i],O[1])),mul(n[i],O[2])));
    
    let factor=u, coef=rat(1,2),mom=rat(1,2),power=sq(q);for(let k=1;k<=10;k++){factor=add(factor,neg(mul(mul(coef,mom),power)));coef=mul(coef,rat(2*k-1,2*k+2));mom=mul(mom,rat(2*k+1,2*k+2));power=mul(power,sq(q))}const maxY=mul(quadrant,factor);const dy=div(q,cq),My=max(mul(dy,cx[1]),neg(mul(dy,add(mul(two,maxY),cx[1]))));
    const v=[rat(sl,1000000)[0],rat(sh,1000000)[1]],sen=[sine(sl)[0],sine(sh)[1]];
    let cc=add(u,neg(sq(sen)));if(cc[0]<0n)cc[0]=0n; if(cc[1]<0n)throw Error('trig');
    const cos=sqrt(cc), ps=mul(p,sen),tx=div(ps,sqrt(add(u,neg(sq(ps)))));
    const diff=mul(L,add(u,neg(v))), integ=[mul(cp,diff)[0],diff[1]];
    const Mx=add(neg(div(mul(S,mul(p,cos)),two)),mul(add(cx[0],mul(S,integ)),tx));
    const den=sqrt(add(u,add(sq(tx),sq(dy))));
    const lower=div(add(cx[2],neg(add(Mx,My))),den);
    if(lower[0]>threshold[1]){
      leaves++;if(least===null||lower[0]<least){least=lower[0];worst=[lo,hi,sl,sh]} continue
    }
    if(hi-lo<2&&sh-sl<2)throw Error('undecided '+lo+' '+hi+' '+sl+' '+sh+' '+lower);
    if((hi-lo)/lo>(sh-sl)/1e6&&hi-lo>1||sh-sl<2){const mid=Math.floor((lo+hi)/2);work.push([lo,mid,sl,sh,lev+1],[mid,hi,sl,sh,lev+1])}
    else{const mid=Math.floor((sl+sh)/2);work.push([lo,hi,sl,mid,lev+1],[lo,hi,mid,sh,lev+1])}
  }
  return {precision_bits:54,leaves,visited,max_depth:depth,worst_mu_micro:worst,lower_numerator:String(least),denominator:String(Q),strict_lower:0.491};
}
console.log(JSON.stringify(certifyMountedEpigraphSupport(),null,2))
