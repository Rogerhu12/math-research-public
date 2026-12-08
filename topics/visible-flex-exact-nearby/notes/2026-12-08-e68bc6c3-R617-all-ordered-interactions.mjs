import {I,U,add,sub,mul,div,sqrt,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const A=(...x)=>x.map(I).reduce(add),P=(...x)=>x.map(I).reduce(mul),D=(a,b)=>div(I(a),I(b)),diff=(a,b)=>sub(I(a),I(b));
const root=x=>sqrt(I(x)),hi=x=>toFloat(I(x))[1],lo=x=>toFloat(I(x))[0];
const gain=exp(I('.259')),w=I('.00003'),gstrip=I('.00014');
const rad=D(gstrip,'.000487'),r2=P(rad,rad),psi=D(P('1.682',r2),diff(1,r2));
const psimin=diff('.90156111',psi),gdot=D(P('1.682',gain,gain),psimin);
const rmax=D(gain,P('.9195',psimin)),material=P('.921','1.682',gain,'12.42',w);
const secondMaterial=mul(material,gain);
if(hi(secondMaterial)>=.00235||hi(P(gdot,w))>=lo(gstrip)||hi(material)>=.00235||hi(rmax)>=1.90)throw Error('tube bootstrap');
const tile=I('.000008'),small=I('.0000008');
const even=(b,v)=>{const y=D(v,w),sq=P(y,y);return D(P(b,sq),diff(1,sq));};
const cast=diff(D(1,'1.37009'),even(rmax,tile)),gi=diff(D('.8139352','1.37009'),even(gdot,small)),gu=A(D('1.37009','.8139352'),even(gdot,small));
if(lo(cast)<=.57||lo(gi)<=.58||hi(gu)>=1.70)throw Error('contour slopes');
const X=P('1.21582','1.21582',2762),Y=P('1.21582',14090);
const tilt=D(A(D(P('1.515','1.142'),'.386'),'.515'),root('.630')),wt=P(tilt,root(D('7.526',P('.630',root('.630')))));
const gp=P(D('.395062',P(3,root('.8139352'))),'6.646966','1.000519681','6.088851','1.000396004',root('1.3700900'),A(1,P(D(P('1.726',root('16.012')),3),wt)));
if(hi(gp)>=406)throw Error('weighted primitive');
const list=[];
for(const p of [29,30,32,36,40,42,46,48,62]){
 const J=2n**BigInt(p),K=J/8n,rr=D(1,P(3,K));
 const exponent=P(-1,small,diff(P('.58',J),P('1.70',K)));
 // Q160 exp returns the full enclosure but its absolute rounding floor is 2^-160.
 // Once the true exponent is below -140, divide into eight equal exponents
 // and multiply its prefactor into the first factor before the final product.
 let factor=exp(D(exponent,8));
 let edge=I('1e48');
 for(let i=0;i<8;i++)edge=mul(edge,factor);
 const z=A(P('96.086',Y,edge),D(P(gp,Y,Y),P(2,K)));
 const h=A(P(rr,X),edge);
 const price=P(D(2,3),'1.000003',A(D(P(rr,X,X),2),P(X,edge),P(h,z)));
 list.push([p,hi(edge),hi(price)]);
}
console.log(JSON.stringify({psiLower:lo(psimin),oppositeUpper:hi(gdot),firstPhysicalTube:hi(material),secondPhysicalTube:hi(secondMaterial),halfwidth:lo(cast),primitive:hi(gp),list}));