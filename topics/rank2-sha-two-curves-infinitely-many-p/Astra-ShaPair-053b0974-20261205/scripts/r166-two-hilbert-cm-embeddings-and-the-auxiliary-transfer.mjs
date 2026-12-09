// R166. Two dyadic toric projectors and the true full split-torus transfer.
function mod(a, n) {
  return ((a % n) + n) % n;
}
function times(r, s) {
  const [a,b,c,d] = r, [e,f,g,h] = s;
  return [a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
          a*g+c*e+d*f-b*h, a*h+d*e+b*g-c*f];
}
const bar = g => [g[0], -g[1], -g[2], -g[3]];
function assert(ok, name) {
  if (!ok) throw Error(name);
}
const hu=[];
for(let i=0;i<4;i++) for(const a of [-1,1]) {
  const h=[0,0,0,0]; h[i]=a;hu.push(h);
}
for(let s=0;s<16;s++) hu.push([0,1,2,3].map(i=>(s>>i)&1 ? 0.5 : -0.5));
const deltas=[[1,-1,0],[1,1,0],[0,1,-1],[0,1,1],[-1,0,1],[1,0,1]];
function inHurwitz(v) {
  return v.every(Number.isInteger) || v.every(x=>Number.isInteger(x-0.5));
}
function basisValue(v,D) {
  const ans=new Set();
  for(const u of hu) {
    let z=times(bar(u),v); z[0]-=1; z=z.map(x=>x/2);
    if(!inHurwitz(z)) continue;
    const trace=-D.reduce((sum,x,j)=>sum+x*z[j+1],0);
    assert(Number.isInteger(trace),'integral trace');
    ans.add((-1)**mod(trace,2));
  }
  assert(ans.size===1,'independent Hurwitz unit lift');
  return [...ans][0];
}

function oldVector(mark, active) {
  const om=[0.5,...mark.map(x=>x/2)];
  const tor=[];
  for(let a=0;a<4;a++) for(let b=0;b<4;b++) if(a%2||b%2) {
    const v=om.map(x=>b*x); v[0]+=a; tor.push(v);
  }
  const sums=deltas.map(D=>tor.reduce((total,v)=>total+basisValue(v,D),0));
  assert(sums.every((v,j)=>v===(active.includes(j)?12:0)), 'dyadic projector');
  const f=v=>active.reduce((sum,j)=>sum+basisValue(v,deltas[j]),0);
  const vals=[];
  for(let i=0;i<2;i++) for(let j=0;j<2;j++) for(let k=0;k<2;k++) {
    const v=[1+k,2*i+k,2*j+k,k]; vals.push(f(v));
    assert(tor.every(a=>f(times(v,a))===f(v)), 'invariant on each mark');
  }
  return vals;
}
const oldR=oldVector([1,-1,-1],[1,2,5]),oldS=oldVector([-5,5,-13],[1,3,4]);
const inner=(f,g)=>f.reduce((sum,x,j)=>sum+x*g[j],0);
assert(3*inner(oldR,oldS)===inner(oldS,oldS),'one third');

function checkPrime(q,m) {
  const d=219,red=x=>mod(x,q),pow=(a,n)=>{let r=1;for(a=red(a);n>0;n=Math.floor(n/2),a=red(a*a))if(n%2)r=red(r*a);return r;};
  const inv=x=>{assert(red(x)!==0,'invertible');return pow(x,q-2);};
  const leg=x=>{const v=pow(x,(q-1)/2);return v===q-1?-1:v;};
  assert(q%24===13&&leg(73)===-1&&(q-1)%m===0,'original ray');
  const residues=Array.from({length:q},(_,i)=>i);
  const root=a=>residues.find(x=>red(x*x-a)===0);
  const rho=root(-3);
  // W_s(z)=z_1^2+d z_2^2; tr(rs)=-6 and r^2=-3.
  const c=residues.find(c=>c!==0&&root(-3-c*(d*c-6))!==undefined);
  const b=red(d*c-6),a=root(-3-b*c);
  const E=(a,b=0)=>[red(a),red(b)],plus=(x,y)=>E(x[0]+y[0],x[1]+y[1]);
  const scale=(c,x)=>E(c*x[0],c*x[1]),mul=(x,y)=>E(x[0]*y[0]-d*x[1]*y[1],x[0]*y[1]+x[1]*y[0]);
  const norm=x=>red(x[0]*x[0]+d*x[1]*x[1]),div=(x,y)=>scale(inv(norm(y)),mul(x,E(y[0],-y[1])));
  const eq=(x,y)=>x[0]===y[0]&&x[1]===y[1];
  const Wr=(x,y)=>plus(plus(scale(c,mul(x,x)),scale(-2*a,mul(x,y))),scale(-b,mul(y,y)));
  const Ws=(x,y)=>plus(mul(x,x),scale(d,mul(y,y)));
  const generator=residues.find(x=>x>1&&new Set(Array.from({length:q-1},(_,j)=>pow(x,j))).size===q-1);
  const J=new Map(Array.from({length:q-1},(_,j)=>[pow(generator,j),j%m]));
  const S=Array(m).fill(0),S2=Array(m).fill(0),open=Array(m).fill(0);
  const products=Array.from({length:q},()=>E(1)),counts=Array(q).fill(0);
  let rawProd=1,axes=0;
  function handle(x,y,rational) {
    const wr=Wr(x,y),ws=Ws(x,y);
    if(norm(ws)===0) {axes++;return;}
    if(norm(wr)===0)return;
    const ff=div(wr,ws);
    S2[J.get(norm(ff))]++;
    open[J.get(red(-73*norm(ff)))]++;
    if(rational) {assert(ff[1]===0,'rational function');S[J.get(ff[0])]++;rawProd=red(rawProd*ff[0]);}
    // z=(tau(kappa-1),kappa+1) up to a scalar.
    const ty=mul(E(0,1),y);
    const kk=norm(div(plus(ty,x),plus(ty,scale(-1,x))));
    assert(kk!==0,'non-axis'); counts[kk]++;products[kk]=mul(products[kk],ff);
  }
  for(const w of residues)for(const v of residues)handle(E(w,v),E(1),v===0);
  handle(E(1),E(0),true);
  assert(axes===2&&rawProd===red(-18*inv(73)),'old poles and rational product');
  for(let k=1;k<q;k++) {
    const expected=k===1?red(-18*inv(73)):red(red(18*inv(73*73))*red((k-1)**2)*inv(k));
    assert(eq(products[k],E(expected))&&counts[k]===(k===1?q-1:q+1),'all small torus orbits');
  }
  const answer=Array(m).fill(2*(q*q-1)/m);answer[0]-=2*q;
  for(let j=0;j<m;j++)for(let k=0;k<m;k++)answer[(j+k+J.get(red(73)))%m]-=S[j]*S[k];
  assert(open.every((v,k)=>v===answer[k]),'complete cyclic transfer, every coefficient');
  const coeff=t=>mod(open.reduce((v,n,j)=>v+n*(t===0?1:t===1?j:j*(j-1)/2),0),m);
  assert(coeff(0)===mod(-2,m)&&coeff(1)===0&&coeff(2)===mod(-(J.get(red(18*inv(73)))**2),m),'first three Taylor coefficients');
  return {q,m,rMatrix:[a,b,c],rho,rawProd,jet:[coeff(0),coeff(1),coeff(2)],full:open};
}
console.log(JSON.stringify({dyadic:[oldR,oldS],transfer:checkPrime(157,13)}));
