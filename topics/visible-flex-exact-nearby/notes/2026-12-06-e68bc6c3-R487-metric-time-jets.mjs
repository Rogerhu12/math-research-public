/* Analytic floating time derivatives of the R487 exact metric formula.
 * Taylor coefficients are derivatives divided by factorials. This evaluates
 * the defining dyadic charts and flat switches, without finite differencing
 * across narrow joins. It is a numerical design tool, not an interval proof. */
export function makeR487TimeJets(data,{eta=0,lambda=0,logBumpJet=()=>[0,0,0,0,0]}={}){
 const n=4,c=x=>[x,0,0,0,0],X=x=>[x,1,0,0,0],add=(a,b)=>a.map((x,i)=>x+b[i]),scale=(a,x)=>a.map(v=>v*x),
 mul=(a,b)=>a.map((_,i)=>{let v=0;for(let j=0;j<=i;j++)v+=a[j]*b[i-j];return v;}),
 inv=a=>{const b=c(1/a[0]);for(let i=1;i<=n;i++){let v=0;for(let j=1;j<=i;j++)v+=a[j]*b[i-j];b[i]=-v/a[0];}return b;},
 div=(a,b)=>mul(a,inv(b)),exp=a=>{const b=c(Math.exp(a[0]));for(let i=1;i<=n;i++){let v=0;for(let j=1;j<=i;j++)v+=j*a[j]*b[i-j];b[i]=v/i;}return b;},
 sub=(a,b)=>add(a,scale(b,-1));
 const real=s=>{const v=new DataView(new ArrayBuffer(8));v.setBigUint64(0,BigInt("0x"+s),false);return v.getFloat64(0,false);};
 function step(t,l,h){if(t<=l)return c(0);if(t>=h)return c(1);const x=scale(add(X(t),c(-l)),1/(h-l)),v=sub(inv(x),inv(sub(c(1),x))),q=exp(scale(v,v[0]>=0?-1:1));return v[0]>=0?div(q,add(c(1),q)):inv(add(c(1),q));}
 function chart(spec){
  const P=spec.knots.map(row=>row.map(real)),n=P.length-1,seam=spec.seam,left=spec.weakLeft,B=spec.bump.map(real),bs=Math.atanh(Math.sqrt(1-.998*.998));
  const poly=P.slice(0,-1).map((p,i)=>{const[t,a,v]=p,[tt,aa,vv]=P[i+1],H=tt-t,b=v*H,d=3*(aa-a)-2*b-vv*H,e=-2*(aa-a)+b+vv*H;return z=>{const f=scale(add(X(z),c(-t)),1/H);return add(c(a),mul(f,add(c(b),mul(f,add(c(d),scale(f,e))))));};});
  const low=t=>{const ex=exp(scale(sub(c(bs),X(t)),2));return div(sub(ex,c(1)),add(ex,c(1)));};
  const high=t=>{const s=add(X(t),c(-P[n][0])),ex=exp(scale(s,2)),em=inv(ex),ch=scale(add(ex,em),.5),sh=scale(sub(ex,em),.5),y=add(c(.835/2),add(scale(ch,1-.835/2),scale(sh,.75)));return scale(div(add(scale(sh,1-.835/2),scale(ch,.75)),y),-1);};
  function blend(t,l,h,L,U){if(t<=l)return L(t);if(t>=h)return U(t);const a=L(t);return add(a,mul(step(t,l,h),sub(U(t),a)));}
  function value(t){
   if(t<=0)return low(t);if(t>=P[n][0])return high(t);let lo=0,hi=n;while(hi-lo>1){const j=(lo+hi)>>1;if(P[j][0]<=t)lo=j;else hi=j;}const i=lo,a=P[i][0],b=P[i+1][0];let v;
   if(i===seam&&t<a+P[i][3])v=left?blend(t,a+.2*P[i][3],a+P[i][3],poly[i-1],poly[i]):poly[i](t);
   else if(i+1===seam&&t>b-P[i+1][3])v=left?poly[i](t):blend(t,b-P[i+1][3],b-.2*P[i+1][3],poly[i],poly[i+1]);
   else if(t<a+P[i][3])v=i?blend(t,a-P[i][3],a+P[i][3],poly[i-1],poly[i]):blend(t,a,a+P[i][3],low,poly[i]);
   else if(t>b-P[i+1][3])v=i+1<n?blend(t,b-P[i+1][3],b+P[i+1][3],poly[i],poly[i+1]):blend(t,b-P[i+1][3],b,poly[i],high);
   else v=poly[i](t);
   if(t>B[0]&&t<B[1]){const p=scale(add(X(t),c(-B[0])),1/(B[1]-B[0])),bump=exp(sub(c(4),inv(mul(p,sub(c(1),p)))));v=add(v,scale(bump,-B[2]));}
   return v;
  }
  return {value,te:P[n][0],bs};
 }
 const base=chart(data),lo=chart(data.amplitude.minus),hi=chart(data.amplitude.plus),
 ts=Math.acosh(Math.exp(4)/.998)-base.bs;
 function mid(t){
  let u=base.value(t);
  if(t>1/64&&t<17/8){const chi=mul(step(t,1/64,1/16),sub(c(1),step(t,2,17/8))),col=scale(mul(chi,sub(hi.value(t),lo.value(t))),16384);u=add(u,scale(col,eta));}
  if(t>.02632&&t<.02832){const s=scale(add(X(t),c(-.02732)),1000),g=scale(exp(sub(c(1),inv(sub(c(1),mul(s,s))))),1.1e-10);for(let j=0;j<4;j++)u[j]+=(j+1)*g[j+1];}
  if(lambda){const g=logBumpJet(t);for(let j=0;j<4;j++)u[j]+=lambda*g[j+1]/[1,1,2,6][j];}
  return {u:u[0],k:-u[1],kp:-2*u[2],kpp:-6*u[3]};
 }
 return {mid,at:tau=>mid(tau-ts),southJoin:ts};
}
