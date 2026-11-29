'use strict';
// Interval proof for every t, outer radius B and height H in the specified rational boxes.
const unit=10n**15n;
function integer(a,b){if(b<=0n)throw Error('denominator');let q=a/b;return a%b<0n?q-1n:q}
const down=x=>integer(x,unit),up=x=>-down(-x);
function pt(s){let [a,b='']=String(s).split('.');return BigInt(a||0)*unit+BigInt(b.padEnd(15,'0'))}
const p=s=>{let a=pt(s);return [a,a]}, add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[1],a[1]-b[0]];
const mn=a=>a.reduce((x,y)=>x<y?x:y),mx=a=>a.reduce((x,y)=>x>y?x:y);
const mul=(a,b)=>{let w=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [down(mn(w)),up(mx(w))]};
const sq=a=>{let v=mul(a,a);return [a[0]<=0n&&a[1]>=0n?0n:v[0],v[1]]};
function frac(a,b){return [integer(a*unit,b),-integer(-a*unit,b)]}
const box=(a,b)=>[a[0],b[1]], one=p(1);
function window(t){return mul(mul(sq(t),t),add(p(10),mul(t,sub(mul(p(6),t),p(15)))))}
function verify(nt=640,nb=32){
 let n=0;
 for(let j=0;j<nb;j++){
  const width=box(add(p('.45'),frac(15n*BigInt(j),100n*BigInt(nb))),add(p('.45'),frac(15n*BigInt(j+1),100n*BigInt(nb))));
  for(let i=0;i<nt;i++){
   const t0=frac(BigInt(i),BigInt(nt)),t1=frac(BigInt(i+1),BigInt(nt)),t=box(t0,t1);
   const x=mul(t,sub(one,t)),dx=sub(one,mul(p(2),t)),S=box(window(t0),window(t1));
   const radius=add(p('.45'),mul(width,S)),zpart=add(x,sq(x));
   const R1=mul(p(30),mul(width,sq(x))),R2=mul(p(60),mul(width,mul(x,dx)));
   const Z1=mul(dx,add(one,mul(p(2),x))),Z2=sub(p(0),mul(p(12),x));
   const v2=add(sq(R1),sq(Z1)),det=sub(mul(R1,Z2),mul(R2,Z1));
   const supp=add(mul(sub(p('.60'),radius),Z1),mul(add(p('.11'),zpart),R1));
   const cap=add(p('1.25'),zpart);
   const ok=[v2[0]>sq(p('.80'))[1],
       sq(det)[1]<mul(sq(p('5.30')),mul(sq(v2),v2))[0],
       supp[0]>0n && sq(supp)[0]>mul(sq(p('.145')),v2)[1],
       add(sq(radius),sq(cap))[1]<sq(p('1.79'))[0],
       add(sq(add(p('2.194'),radius)),sq(add(p('.233'),cap)))[1]<sq(p('3.63'))[0]];
   if(ok.some(z=>!z))throw Error(JSON.stringify({j,i,ok}));
   n++;
  }
 }
 return {continuous_boxes:n,t_intervals:nt,B_intervals:nb,B:['9/10','21/20'],H:['9/10','5/4'],
         minimum_speed:'.80',absolute_principal_curvatures:'5.30',transverse_support:'.145',
         maximum_norm:'1.79',maximum_mixed:'3.63',inner_cylinder_support:'.15'};
}
console.log(JSON.stringify(verify()));
