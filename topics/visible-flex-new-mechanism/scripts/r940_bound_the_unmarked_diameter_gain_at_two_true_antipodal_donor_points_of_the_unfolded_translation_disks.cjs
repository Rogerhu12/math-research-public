"use strict";
// Outward-rounded dyadic arithmetic. All material positions and scale factors are rational.
const S=1n<<84n;
const fl=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b);
const ce=(a,b)=>-fl(-a,b);
const mn=(...x)=>x.reduce((a,b)=>a<b?a:b);
const mx=(...x)=>x.reduce((a,b)=>a>b?a:b);
const rat=(a,b=1)=>[fl(BigInt(a)*S,BigInt(b)),ce(BigInt(a)*S,BigInt(b))];
const one=rat(1),two=rat(2),zero=rat(0);
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const sub=(a,b)=>[a[0]-b[1],a[1]-b[0]];
function mul(a,b){
  const v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];
  return [fl(mn(...v),S),ce(mx(...v),S)];
}
function inv(a){if(a[0]<=0n)throw Error("positive denominator required");return [fl(S*S,a[1]),ce(S*S,a[0])];}
const div=(a,b)=>mul(a,inv(b));
function isqrt(x){
  if(x<0n)throw Error("negative square root");if(x<2n)return x;
  let z=1n<<BigInt(Math.ceil(x.toString(2).length/2));
  for(;;){let w=(z+x/z)>>1n;if(w>=z)return z;z=w;}
}
const sqr=(x)=>mul(x,x);
const sqrt=(a)=>{let u=isqrt(a[1]*S);return [isqrt(a[0]*S),u+(u*u<a[1]*S?1n:0n)]};
function power(x,n){let y=one;while(n){if(n%2)y=mul(y,x);x=mul(x,x);n=Math.floor(n/2)}return y}
let fact=1n;for(let i=1n;i<=63n;i++)fact*=i;
const expTail=ce(S*7n**63n*64n,fact*57n);
function expBox(x){if(x[0]<0n||x[1]>7n*S)throw Error("Taylor box exceeded");let t=one,y=one;
  for(let k=1n;k<=62n;k++){t=mul(t,x);t=[fl(t[0],k),ce(t[1],k)];y=add(y,t);}
  y[1]+=expTail;return y;
}
function tangent(p,k,alpha){
  let e=expBox(mul(two,mul(k,p)));let v=mul(alpha,div(sub(e,one),add(e,one)));
  return [sqrt(sub(one,sqr(v))),v];
}
function clipped(x,e,width,span){
  if(span===0)return x;if(span===3)return e;
  let t=div(sub(x,e),width),v=span===1?mul(two,t):sub(mul(two,t),one);
  let p=mul(mul(sqr(v),v),sub(one,mul(rat(1,2),v)));
  let a=span===1?sub(t,mul(rat(3,4),p)):add(sub(rat(1,8),mul(rat(1,2),sub(t,rat(1,2)))),mul(rat(1,4),p));
  return add(e,mul(width,a));
}
function axis(x,e,k,alpha,L){
  const width=rat(1,50),cuts=[zero,e,add(e,rat(1,100)),add(e,width),x];
  let total=[zero,zero],err=zero;
  for(let s=0;s<4;s++){
    let d=sub(cuts[s+1],cuts[s]),n=s===0?4096:s===3?1:32;
    let segment=[zero,zero];
    for(let j=0;j<n;j++){
      let m=add(cuts[s],mul(d,rat(2*j+1,2*n)));let v=tangent(clipped(m,e,width,s),k,alpha);
      for(let h=0;h<2;h++)segment[h]=add(segment[h],v[h]);
    }
    for(let h=0;h<2;h++)total[h]=add(total[h],mul(mul(d,rat(1,n)),segment[h]));
    if(s<3)err=add(err,mul(mul(sqr(d),rat(1,4*n)),L));
  }
  total=total.map(v=>[v[0]-err[1],v[1]+err[1]]);
  return {pos:total,tangent:tangent(e,k,alpha),err};
}
const x=rat(3297,1000),y=rat(98289,100000);
const material=add(power(div(x,rat(33,10)),128),power(y,128));
if(material[1]>=S)throw Error("material point outside hard opening");
const f=axis(x,rat(16,5),rat(99,100),rat(1,50),rat(1,49));
const g=axis(y,rat(17,20),rat(3,10),rat(2,3),rat(21,100));
const A=f.pos[0],B=g.pos[0],Z=add(add(f.pos[1],g.pos[1]),rat(203,200));
const [fx,fz]=f.tangent,[gy,gz]=g.tangent;
const den=sqrt(sub(one,sqr(mul(fz,gz))));
const N=[div(mul(fz,gy),den),div(mul(fx,gz),den),div(mul(fx,gy),den)];
function length(d){
  const r=mul(d,rat(1,10));
  const v=[sub(A,mul(r,N[0])),sub(B,mul(r,N[1])),add(Z,mul(r,N[2]))];
  const rr=sqrt(v.map(sqr).reduce(add));
  return {gap:sub(rr,mul(r,rat(4))),v};
}
function show(a){return [String(fl(a[0]*10n**12n,S)),String(ce(a[1]*10n**12n,S))]}
const rows=[[10,1,1,5000],[994046,100000,2,100],[974,100,9,100],[985,100,5,100]].map(([a,b,c,d])=>{
  const row=length(rat(a,b));if(row.gap[0]<=rat(c,d)[1])throw Error("terminal width objective missing "+a+"/"+b);
  return {initial_diameter_bound:[a,b],half_diameter_gain:show(row.gap),center_half_difference:row.v.map(show)};
});
const result={denominator:"1000000000000",material:show(material),axis_bounds:[A,B,Z].map(show),
             outward_normal_magnitudes:N.map(show),axis_position_errors:[f.err,g.err].map(show),rows};
console.log(JSON.stringify(result));
