'use strict';

// Fixed-point interval arithmetic. All displayed integer endpoints have
// denominator 2^48. Square roots are bracketed by integer square roots.
const scale = 1n << 48n;
function floor(a, b) {
  if (b <= 0n) throw new RangeError('floor needs positive denominator');
  return a < 0n ? -((-a + b - 1n) / b) : a / b;
}
function ceil(a, b) { return -floor(-a, b); }
function isqrt(n) {
  if (n < 0n) throw new RangeError('negative radicand');
  if (n < 2n) return n;
  let a = 1n << BigInt(Math.ceil(n.toString(2).length / 2));
  for (;;) {
    const b = (a + n / a) / 2n;
    if (b >= a) return a;
    a = b;
  }
}
function frac(x, y = 1) {
  const a=BigInt(x)*scale,b=BigInt(y);
  return [floor(a,b),ceil(a,b)];
}
function hull(a,b){ return [a[0],b[1]]; }
function add(a,b){ return [a[0]+b[0],a[1]+b[1]]; }
function sub(a,b){ return [a[0]-b[1],a[1]-b[0]]; }
function mul(a,b){
  const p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];
  return [floor(p.reduce((x,y)=>x<y?x:y),scale),ceil(p.reduce((x,y)=>x>y?x:y),scale)];
}
function div(a,b){
  if(b[0]<=0n)throw new RangeError('strictly positive denominator required');
  return mul(a,[floor(scale*scale,b[1]),ceil(scale*scale,b[0])]);
}
function sqr(a){
  const q=mul(a,a);
  if(a[0]<=0n&&a[1]>=0n)q[0]=0n;
  return q;
}
function sqrt(a){const u=isqrt(a[1]*scale);return [isqrt(a[0]*scale),u*u===a[1]*scale?u:u+1n];}
function times(n,a){return mul(frac(n),a);}
function power(a,n){let out=frac(1);for(let i=0;i<n;++i)out=mul(out,a);return out;}
function band(v) {
  const one=frac(1),two=frac(2), R=frac(28,25), p=power(R,4), c=frac(5,4), d=frac(9,200);
  const a=frac(3,4), b=hull(frac(-3883029695,10000000000),frac(-3883029692,10000000000));
  const P=hull(frac(-17),frac(17)), bar=P;
  const w=sqrt(sub(two,sqr(v))),y=mul(v,w), t=sub(one,sqr(v));
  const yv=div(times(2,t),w),yvv=sub(div(times(2,mul(v,t)),power(w,3)),div(times(4,v),w));
  const r=add(add(R,mul(a,y)),mul(b,power(y,6))), ry=add(a,times(6,mul(b,power(y,5))));
  const rv=mul(ry,yv),rw=add(mul(ry,yvv),times(30,mul(mul(b,power(y,4)),sqr(yv))));
  const F=add(sub(sqr(v),mul(d,v)),mul(frac(2,7),sqr(d))), Fv=sub(times(2,v),d);
  const be=div(F,Fv),al=div(times(2,F),sqr(Fv));
  const pv=div(times(8,mul(sub(mul(rv,al),mul(rw,be)),bar)),r);
  const B=times(-1,mul(mul(c,p),mul(F,bar)));
  const Bv=times(-1,mul(mul(c,p),mul(Fv,P)));
  const Bw=times(-1,mul(mul(c,p),add(times(2,P),mul(Fv,pv))));
  const C=mul(div(p,frac(3)),add(mul(r,P),times(8,mul(mul(rv,be),bar))));
  const Cv=times(3,mul(p,mul(rv,P))),Cw=times(3,mul(p,add(mul(rw,P),mul(rv,pv))));
  const zv=times(-1,mul(c,Fv)),zw=times(-2,c),ep=frac(1,320000);
  const E=add(add(sqr(rv),sqr(zv)),mul(ep,add(times(10,sqr(Bv)),sqr(Cv))));
  const G=add(sqr(r),mul(ep,add(times(64,sqr(B)),times(9,sqr(C)))));
  const Et=times(2,add(add(mul(rv,rw),mul(zv,zw)),mul(ep,add(times(10,mul(Bv,Bw)),mul(Cv,Cw)))));
  const Gt=times(2,add(mul(r,rv),mul(ep,add(times(64,mul(B,Bv)),times(9,mul(C,Cv))))));
  const Gtt=times(2,add(add(sqr(rv),mul(r,rw)),mul(ep,add(times(64,add(sqr(Bv),mul(B,Bw))),times(9,add(sqr(Cv),mul(C,Cw)))))));
  const term=add(sub(div(sqr(Gt),times(2,mul(E,G))),div(Gtt,times(2,E))),div(mul(Et,Gt),times(4,sqr(E))));
  return {E,G,term,fp:div(Gt,times(2,sqrt(mul(E,G))))};
}
function certify(n=128) {
  if(!Number.isSafeInteger(n)||n<1||n>100000)throw new Error('cell count');
  let edge=frac(52,100),top=null,g=null, emin=null, gmin=null, bottom=null, fpabs=0n;
  for(let j=1;j<=n;++j) {
    const next=frac(52*n+5*j,100*n);
    const val=band(hull(edge,next));
    if(top===null||val.term[1]>top)top=val.term[1];
    if(bottom===null||val.term[0]<bottom)bottom=val.term[0];
    if(g===null||val.G[1]>g)g=val.G[1];
    if(emin===null || val.E[0]<emin)emin=val.E[0];
    if(gmin===null || val.G[0]<gmin)gmin=val.G[0];
    fpabs=[fpabs,-val.fp[0],val.fp[1]].reduce((a,b)=>a>b?a:b);
    edge=next;
  }
  if(bottom<=frac(29,10)[1]||top>=frac(4412,1000)[0]||g>=frac(263,100)[0]||emin<=frac(169,100)[1]||gmin<=frac(5,2)[1]||fpabs>=frac(3,8)[0])throw new Error('fixed collar estimates failed');
  return {meridian:'R395 original outer',v_interval:['13/25','57/100'],cells:n,scale:String(scale),min_fprime_squared_plus_K_f_squared:String(bottom),max_fprime_squared_plus_K_f_squared:String(top),min_E:String(emin),min_f_squared:String(gmin),max_f_squared:String(g),max_abs_fprime:String(fpabs),minimum_moment_ratio_derivative_for_k3:String(floor((9n*scale-top)*scale,g))};
}
function auxiliary(n=128){
  const radial=certify(n);
  const one=frac(1),eta=frac(5756,10000000000), fp=frac(3,8);
  const fmin=frac(158,100),fmax=frac(163,100),gmin=frac(5,2),gmax=frac(263,100);
  // Directed real R433 opening bounds from c5f7a31ad59f23adac1bc490a3362fc45798217f8330f6723e86f544034c9bba.
  const w=div(frac(5372665,10000000000000),fmin);
  const tangent=div(add(add(frac(3868954,10000000000000),frac(9600707,1000000000000000)),mul(fp,w)),fmin);
  const hq=times(2,mul(sqrt(add(one,eta)),sqrt(add(sqr(frac(2054491,1000000000000)),sqr(tangent)))));
  const hu=times(330,eta),huu=times(330,hu),hqu=times(330,hq);
  const eq=hq,eu=hu, fq=add(mul(fp,eta),mul(fmax,hq)),fu=mul(fmax,hu);
  const gq=add(times(2,mul(mul(fmax,fp),add(one,eta))),mul(gmax,hq));
  const gu=mul(gmax,hu),fqu=add(mul(fp,hu),mul(fmax,hqu));
  // G''=4 f'^2-2(f'^2+K f^2); the signed radial bounds in certify imply |G''|<9.
  const gqq=add(mul(frac(9),add(one,eta)),times(4,mul(mul(fmax,fp),hq)));
  const norm=(x,y)=>sqrt(add(sqr(x),sqr(y))),half=x=>div(x,frac(2));
  const u11=norm(half(eq),add(fq,half(eu)));
  const u12=norm(half(eu),half(gq)),u22=norm(add(fu,half(gq)),half(gu));
  const christ=div(add(sqr(u12),mul(u11,u22)),sub(one,eta));
  const pre=add(add(fqu,half(add(huu,gqq))),christ);
  const actual=mul(mul(sqr(frac(100,37)),gmax),sqr(add(one,eta)));
  const S=div(times(2,add(pre,actual)),gmin);
  const peak=add(eta,add(mul(mul(frac(1,50),frac(27,64)),hq),mul(mul(frac(54,3125),sqr(frac(1,2000))),S)));
  if(pre[1]>=frac(492,100)[0]||actual[1]>=frac(1924,100)[0]||S[1]>=frac(20)[0]||peak[1]>=frac(7,10000000)[0])throw new Error('unpaid boundary metric budget');
  const upper=x=>String(x[1]);
  return {fixed_metric:radial,front:'47883f0db8a8f90b9e303420b9a5cfc98cab0d9d58f7a3acf0579a3b6df4f596',
    lengths:['1/50','1/2000'],scale:String(scale),hq:upper(hq),R_pre:upper(pre),R_true:upper(actual),S:upper(S),normalized_auxiliary_error:upper(peak)};
}

if(require.main===module){
  const args=process.argv.slice(2), aux=args[0]==='--auxiliary';
  const n=Number(args[aux?1:0]??128);
  console.log(JSON.stringify(aux?auxiliary(n):certify(n)));
}
module.exports={certify,auxiliary};
