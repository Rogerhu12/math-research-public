'use strict';
// Complete reciprocal capsule of 3f95_strong_tilted_capsule.py; exact interval arithmetic over x and c=cos(2u).
function certify(aDen,n,m) {
  const D=1n<<70n;
  const fl=(a,b)=>{if(b<0n)return fl(-a,-b);const q=a/b;return q-(a<0n&&a%b!==0n?1n:0n);};
  const ce=(a,b)=>-fl(-a,b),min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
  const rat=(a,b=1)=>[fl(BigInt(a)*D,BigInt(b)),ce(BigInt(a)*D,BigInt(b))];
  const hull=(a,b)=>[min(a[0],b[0]),max(a[1],b[1])],pt=x=>[x,x],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],
    neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b)),low=(a,b)=>[min(a[0],b[0]),min(a[1],b[1])];
  function mul(a,b){const p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [fl(p.reduce(min),D),ce(p.reduce(max),D)];}
  function div(a,b){if(b[0]<=0n)throw Error('denominator');return mul(a,[fl(D*D,b[1]),ce(D*D,b[0])]);}
  const sq=a=>{let z=mul(a,a);if(z[0]<0n)z[0]=0n;return z;};
  const abs=a=>a[0]>=0n?a:a[1]<=0n?neg(a):[0n,max(-a[0],a[1])];
  function isqrt(x){if(x<2n)return x;let v=1n<<BigInt((x.toString(2).length+1)>>1);for(;;){let w=(v+x/v)>>1n;if(w>=v)return v;v=w;}}
  const root=a=>[isqrt(max(0n,a[0])*D),isqrt(max(0n,a[1])*D)+1n];
  const one=rat(1),two=rat(2),half=rat(1,2),ell=rat(7,6),B=rat(21,400),a=rat(1,aDen),eps=rat(1,20),e=rat(1,5),cut=rat(3,25);
  const clamp=a=>[max(0n,min(D,a[0])),max(0n,min(D,a[1]))];
  function ramp(v){ // monotone, exact endpoints, C1 symmetric linear trapezoid primitive.
    if(v[0]>D/2n)return sub(one,ramp(sub(one,v)));
    if(v[1]>D/2n)return hull(ramp([v[0],D/2n]),sub(one,ramp([D-v[1],D/2n])));
    if(v[1]<=eps[0])return div(sq(v),mul(two,mul(eps,sub(one,eps))));
    if(v[0]>=eps[1])return div(sub(v,div(eps,two)),sub(one,eps));
    const va=div(sq(v),mul(two,mul(eps,sub(one,eps))));
    const vb=div(sub(v,div(eps,two)),sub(one,eps));return hull(va,vb);
  }
  function speed(x){
    const t=clamp(div(low(x,sub(one,x)),e));
    return div(hull(ramp(pt(t[0])),ramp(pt(t[1]))),sub(one,e));
  }
  function shape(x){
    const v=clamp(div(low(x,sub(one,x)),cut));
    const S=t=>mul(mul(sq(t),t),add(rat(10),mul(t,add(rat(-15),mul(rat(6),t)))));
    const W=hull(S(pt(v[0])),S(pt(v[1])));
    const df=t=>mul(rat(30),sq(mul(t,sub(one,t))));
    let wp=hull(df(pt(v[0])),df(pt(v[1])));
    if(v[0]<=D/2n&&v[1]>=D/2n)wp=hull(wp,rat(15,8));
    wp=div(wp,cut);
    if(x[0]>=D/2n)wp=neg(wp);else if(x[1]>D/2n)wp=hull(wp,neg(wp));
    const t=sub(x,half);
    return [mul(t,W),add(W,mul(t,wp))];
  }
  function expm1(t){
    if(abs(t)[1]>rat(1,100)[0])throw Error('exp range');
    let v=rat(1,120);
    for(const [q,f] of [[1,24],[1,6],[1,2],[1,1]])v=add(rat(q,f),mul(t,v));
    const rad=ce(2n*D,720n*100n**6n);
    return add(mul(t,v),[-rad,rad]);
  }
  function table(x,c,st){
    const [f,df,mu]=st,F=mul(a,f),A=mul(F,c),ax=mul(mul(a,df),c);
    const d=expm1(mul(mul(two,ell),A)),sc=add(one,d),g=add(one,mu);
    const w=div(mul(B,speed(add(x,A))),ell),lam=div(mul(sq(w),sub(one,c)),two);
    const pp=add(one,ax),ppd=mul(ax,add(two,ax)),sm=add(one,lam);
    const E=div(sub(add(d,mul(sc,add(ppd,mul(lam,sq(pp))))),mu),g);
    const s2=[max(0n,D-sq(c)[1]),max(0n,D-sq(c)[0])];
    const k2=mul(sq(mul(mul(two,ell),F)),s2);
    const G=add(d,mul(sc,mul(sm,k2)));
    const F2=div(mul(sq(mul(sc,mul(sm,pp))),k2),g);
    return div(add(abs(add(E,G)),root(add(sq(sub(E,G)),mul(rat(4),F2)))),two);
  }
  const setup=x=>{const sh=shape(x);return [...sh,div(sq(div(mul(B,speed(x)),ell)),two)];};
  let upper=0n,lower=0n,det=D,site=null;
  for(let i=0;i<n;i++){
    const x=hull(rat(i,n),rat(i+1,n)),state=setup(x),xc=rat(2*i+1,2*n),ss=setup(xc);
    const det0=sub(one,abs(mul(a,state[1])))[0];det=min(det,det0);
    for(let j=0;j<m;j++){
      const c=hull(rat(2*j-m,m),rat(2*j+2-m,m));
      upper=max(upper,table(x,c,state)[1]);
    }
    for(const cc of [-1,1]){
      const l=table(xc,rat(cc),ss)[0];if(l>lower){lower=l;site=[i,cc];}
    }
  }
  if(det<=0n)throw Error('chart determinant');
  return {amplitude:'1/'+aDen,radial:n,cosine:m,upper_num:''+upper,lower_num:''+lower,
    denominator:''+D,radial_derivative_lower_num:''+det,true_point:site,
    approx_upper:Number(upper)/Number(D),approx_lower:Number(lower)/Number(D)};
}
if(typeof module!=='undefined'&&module.exports) {
 module.exports={certify};
 if(require.main===module){const [d,n,m]=process.argv.slice(2).map(Number);console.log(JSON.stringify(certify(d||12500,n||800,m||192)));}
}
