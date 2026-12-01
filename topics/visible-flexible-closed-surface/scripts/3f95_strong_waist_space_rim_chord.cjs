'use strict';
/* Uniform rational enclosures for the nonplanar R395/b11c three-wave equator.
   cos(3u) is the only independent angular variable. */
const S=10n**32n;
function floor(x,y){let q=x/y;if(x%y!==0n&&x<0n)--q;return q}
function ceil(x,y){return -floor(-x,y)}
function lo(a){return a.reduce((m,x)=>x<m?x:m)}
function hi(a){return a.reduce((m,x)=>x>m?x:m)}
function root(n){if(n<0n)throw Error('sqrt');if(n<2n)return n;
  let a=1n<<BigInt(Math.ceil(n.toString(2).length/2));
  for(;;){const b=(a+n/a)/2n;if(b>=a)return a;a=b}}
class B{
  constructor(l,h){this.l=l;this.h=h;if(l>h)throw Error('reversed bounds')}
  plus(b){return new B(this.l+b.l,this.h+b.h)}
  minus(b){return new B(this.l-b.h,this.h-b.l)}
  times(b){let v=[this.l*b.l,this.l*b.h,this.h*b.l,this.h*b.h];
    return new B(floor(lo(v),S),ceil(hi(v),S))}
  over(b){if(b.l<=0n)throw Error('positive divisor');return this.times(new B(floor(S*S,b.h),ceil(S*S,b.l)))}
  sq(){const l=this.l<=0n&&0n<=this.h?0n:lo([this.l*this.l,this.h*this.h]);
    return new B(floor(l,S),ceil(hi([this.l*this.l,this.h*this.h]),S))}
  sqrt(){const l=root(this.l*S),h=root(this.h*S);
    return new B(l,h*h===this.h*S?h:h+1n)}
}
function q(a,b=1){a=BigInt(a);b=BigInt(b);return new B(floor(a*S,b),ceil(a*S,b))}
function bounds(a,b){return new B(a.l,b.h)}
function lower(a){return new B(a.l,a.l)}
function upper(a){return new B(a.h,a.h)}
function decimal(a){const neg=a<0n;const t=(neg?-a:a).toString().padStart(33,'0');
  return (neg?'-':'')+t.slice(0,-32)+'.'+t.slice(-32)}
function interval(a){return [decimal(a.l),decimal(a.h)]}

// The endpoint packets enclose the exact negative R395 shooting root and equator
// data in R459. p and q below already include epsilon*(28/25)^4.
function absolute(a){return new B(a.l<=0n&&a.h>=0n?0n:lo([a.l<0n?-a.l:a.l,a.h<0n?-a.h:a.h]),hi([a.l<0n?-a.l:a.l,a.h<0n?-a.h:a.h]));}
function sym(a){return new B(-a.h,a.h);}
function geometry(v,root){
 const one=q(1),two=q(2),w=two.minus(v.sq()).sqrt();
 const y=v.times(w),dy=two.times(one.minus(v.sq())).over(w);
 const ddy=q(-4).times(v).over(w).plus(two.times(v).times(one.minus(v.sq())).over(w.sq().times(w)));
 const y2=y.sq(),y4=y2.sq(),y5=y4.times(y),y6=y5.times(y);
 const ry=q(3,4).plus(q(6).times(root).times(y5));
 const r=q(28,25).plus(q(3,4).times(y)).plus(root.times(y6)),
       rv=ry.times(dy),rvv=ry.times(ddy).plus(q(30).times(root).times(y4).times(dy.sq()));
 const d=q(9,200),f=v.sq().minus(d.times(v)).plus(q(2,7).times(d.sq())),fp=two.times(v).minus(d);
 const mu=q(8).times(rv.times(two).times(f).over(fp.sq()).minus(rvv.times(f).over(fp))).over(r);
 return {r,rv,f,fp,mu,nu:fp.over(f),br:f.over(fp)};
}
function certify(count=4000){
 if(!Number.isSafeInteger(count)||count%100!==0||count<200)throw Error('invalid protected subdivision');
 const root=bounds(q(-3883029695n,10n**10n),q(-3883029692n,10n**10n)),
       r=bounds(q(14816970305n,10n**10n),q(14816970308n,10n**10n)),
       rh=bounds(q(15858100,10n**7n),q(15858113,10n**7n));
 const b=r.minus(rh).over(q(3)),height=q(5,4),sigma=q(99959715n,10n**8n),amp=q(1,50);
 const f1=geometry(q(1),root).f,h=q(1,count);
 let p=q(0),bar=q(0).minus(b).over(height.times(f1)),length=q(0),rows=[];
 const targets=new Set([40,50,65,80,85,88,90,92,94,96,98].map(i=>count*i/100));
 for(let i=count-1;i>=count*40/100;i--){
  const x=q(i,count),y=q(i+1,count),z=geometry(bounds(x,y),root);
  const a=absolute(z.mu),c=absolute(z.nu),M=hi([a.h,q(2).times(c).h]);
  const size=new B(0n,hi([absolute(p).h,absolute(bar).h])).over(q(1).minus(h.times(new B(M,M))));
  const pp=p.plus(sym(h.times(a).times(size))),qq=bar.plus(sym(q(2).times(h).times(c).times(size)));
  const Bv=height.times(z.fp).times(pp),Cv=q(3).times(z.rv).times(pp);
  const E=z.rv.sq().plus(height.times(z.fp).sq()).plus(q(1,2).times(q(10).times(Bv.sq()).plus(Cv.sq())));
  length=length.plus(h.times(E.sqrt()));
  p=p.minus(h.times(z.mu).times(qq));
  bar=bar.minus(h.times(z.nu).times(pp.minus(qq)));
  if(targets.has(i)){
   const t=geometry(x,root);
   const col=t.r.times(p).plus(q(8).times(t.rv).times(t.br).times(bar)).over(q(3));
   const dz=sigma.times(amp).plus(height.times(f1.minus(t.f))).plus(col);
   const eps=lower(dz).over(upper(length)).sq().minus(q(1));
   rows.push({latitude:i/count,meridian_length_upper:decimal(length.h),vertical_span_lower:decimal(dz.l),metric_relative_error_lower:decimal(eps.l)});
  }
 }
 return {target:'b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db',
  conditions:'two prescribed labels only, at u=h=pi/3 on the lower native exterior and the R459 explicit space equator',
  cells:count-count*40/100,rows};
}
if(typeof module!=='undefined'&&module.exports){module.exports={certify};if(require.main===module)console.log(JSON.stringify(certify()));}
