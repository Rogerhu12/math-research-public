// Exact rational arithmetic for the two distinguished axes of the d=.18 waist.
function gcd(a,b){a=a<0n?-a:a;while(b){const z=a%b;a=b;b=z}return a}
function r(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<=0n)throw Error("invalid denominator");const k=gcd(a,b);return [a/k,b/k]}
const add=(a,b)=>r(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),
      sub=(a,b)=>r(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),
      mul=(a,b)=>r(a[0]*b[0],a[1]*b[1]),
      div=(a,b)=>r(a[0]*b[1],a[1]*b[0]),
      pow=(a,n)=>r(a[0]**BigInt(n),a[1]**BigInt(n)),
      less=(a,b)=>a[0]*b[1]<b[0]*a[1];
const one=r(1),d=r(9,50),W=r(3,10),x=mul(d,W),A=mul(r(23),d);
const sh=div(x,sub(one,div(pow(x,2),r(6))));
const ch=add(one,div(pow(x,2),mul(r(2),sub(one,div(pow(x,2),r(12))))));
const cmax=r(17,4),P=r(501,500),delta=r(29,500);
function check(x,label){if(!x)throw Error(label)}
check(less(ch,P),"cosh upper");
check(less(pow(A,2),mul(pow(cmax,2),sub(one,mul(pow(A,2),pow(sh,2))))),"global foot speed");
const H=mul(cmax,W);
const clockAt=sub(mul(r(23),delta),mul(r(704,3),pow(delta,3)));
check(less(H,clockAt),"strong foot cone");
const small=mul(d,sub(r(23),mul(r(704),pow(delta,2))));
const far=div(mul(small,W),P),th=div(far,r(23)),z=mul(r(32),pow(th,2));
const source=mul(d,add(one,div(r(22),add(add(one,z),div(pow(z,2),r(2))))));
const globalP=mul(cmax,P);
const growth=div(sub(globalP,A),add(one,mul(globalP,A)));
check(less(mul(source,growth),one),"finite tangent addition");
const pW=div(add(source,growth),sub(one,mul(source,growth)));
const C=div(cmax,sub(r(23),mul(r(704,3),pow(delta,2))));
const ip=sub(mul(A,W),div(mul(mul(mul(d,r(704)),pow(C,2)),pow(W,3)),r(3)));
const ang=mul(d,ip);
check(less(mul(mul(d,globalP),W),one),"sine is increasing");
const strong=div(mul(d,sub(ang,div(pow(ang,3),r(6)))),pW);
const ca=r(181,1000),localA=mul(d,add(one,mul(r(22),pow(mul(ca,W),64))));
check(less(pow(localA,2),mul(pow(ca,2),sub(one,mul(pow(localA,2),pow(sh,2))))),"local weak cone speed");
const pm=r(1803,10000);
check(less(mul(pow(localA,2),pow(ch,2)),mul(pow(pm,2),sub(one,mul(pow(localA,2),pow(sh,2))))),"weak p");
const weak=mul(mul(d,pm),W);
check(less(r(97478,10000000),strong),"strong axis");
check(less(weak,r(97363,10000000)),"weak axis");
const jmax=r(453,1000),weakSpeed=r(181,1000);
const xj=mul(d,jmax);
const shj=div(xj,sub(one,div(pow(xj,2),r(6))));
const chj=add(one,div(pow(xj,2),mul(r(2),sub(one,div(pow(xj,2),r(12))))));
const Aw=mul(d,add(one,mul(r(22),pow(mul(weakSpeed,jmax),64))));
check(less(mul(pow(Aw,2),pow(chj,2)),mul(pow(weakSpeed,2),sub(one,mul(pow(Aw,2),pow(shj,2))))),"all initial weak meridian");
const length=mul(r(26,25),add(one,pow(mul(mul(d,weakSpeed),jmax),2)));
check(less(length,r(104023,100000)),"initial material path");
const halfA=mul(r(12),d),halfSpeed=r(218,100),halfP=r(219,100);
check(less(pow(halfA,2),mul(pow(halfSpeed,2),sub(one,mul(pow(halfA,2),pow(sh,2))))),"half-time characteristic velocity");
check(less(mul(halfSpeed,ch),halfP),"half-time field bound");
const halfangle=r(8,100),eta=r(16,95);
check(less(add(eta,mul(halfSpeed,W)),sub(mul(r(12),halfangle),mul(r(352,3),pow(halfangle,3)))),"half-time weak mark in strong cone");
const nmin=mul(pow(d,2),sub(r(12),mul(r(352),pow(halfangle,2))));
const vmax=sub(one,div(pow(mul(mul(d,halfP),W),2),r(2)));
const nymin=sub(mul(nmin,vmax),mul(pow(d,2),W));
check(less(r(3,10),nymin),"half-time normal height rate");
const yhalf=sub(W,div(mul(pow(r(3,10),2),pow(W,3)),r(6)));
const Lshift=sub(r(134,100),yhalf),rhs=mul(pow(length,2),r(1000001,999999));
check(less(rhs,pow(Lshift,2)),"one part per million metric contradiction");
const result={strong_lower:"0.0097478",weak_upper:"0.0097363",initial_path_upper:"1.04023",middle_vertical_lower:"1.040405",checks:16};console.log(JSON.stringify(result));
