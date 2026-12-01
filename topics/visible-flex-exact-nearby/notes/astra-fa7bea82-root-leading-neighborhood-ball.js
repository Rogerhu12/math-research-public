// Exact positive reception of R328's new metric weight and mean floor.
function receive() {
  const gcd=(a,b)=>{a=a<0n?-a:a;while(b){const z=a%b;a=b;b=z;}return a;};
  const R=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return [n/g,d/g];};
  const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
  const sub=(a,b)=>R(a[0]*b[1]-b[0]*a[1],a[1]*b[1]);
  const mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]);
  const div=(a,b)=>{if(!b[0])throw Error("zero divisor");return R(a[0]*b[1],a[1]*b[0]);};
  const sq=a=>mul(a,a),one=R(1),two=R(2);
  const lt=(a,b)=>a[0]*b[1]<b[0]*a[1];
  const ceil=(a,k=15)=>{const s=10n**BigInt(k);const n=(a[0]*s+a[1]-1n)/a[1];const t=n.toString().padStart(k+1,"0");return t.slice(0,-k)+"."+t.slice(-k);};
  const expUpper=x=>{
    if(!lt(R(0),x)||!lt(x,one))throw Error("exp domain");
    let term=one,sum=one;
    for(let i=1;i<=20;i++){term=div(mul(term,x),R(i));sum=add(sum,term);}
    const next=div(mul(term,x),R(21));
    return add(sum,div(next,sub(one,div(x,R(22)))));
  };
  const A=R(52529924,1000000000),m=R(10687195775n,10000000000n);
  const M=R(70000000018n,10000000000n),e=R(1,10000),old=R(1374329,1000000);
  const relative=div(e,m),rate=mul(A,add(mul(mul(two,M),e),sq(e)));
  const exponent=add(mul(R(13,6),relative),rate);
  const amplitude=mul(old,expUpper(exponent)),floor=sub(m,e);
  const dlog=add(div(R(13,6),floor),mul(mul(two,A),add(M,e)));
  const d2log=add(div(R(13,6),sq(floor)),mul(two,A));
  const d1=mul(amplitude,dlog),d2=mul(amplitude,add(sq(dlog),d2log));
  for(const [a,b] of [[relative,R(1,10000)],[amplitude,R(1375,1000)],[d1,R(381,100)],[d2,R(134,10)]])if(!lt(a,b))throw Error("gate");
  return {radius:"0.0001",metric_weight_upper:ceil(A),mean_floor:"1.0687195775",state_ceiling:"7.0000000018",relative_mean_upper:ceil(relative),log_rate_difference_upper:ceil(rate),log_ratio_upper:ceil(exponent),leading_inverse_upper:ceil(amplitude),first_derivative_upper:ceil(d1),second_derivative_upper:ceil(d2)};
}
console.log(JSON.stringify(receive()));
