// Exact rational upper prices for the two marked half-sectors. Run with node.
import assert from 'node:assert/strict';

function gcd(a,b){ return b===0n ? (a<0n?-a:a) : gcd(b,a%b); }
function q(n,d=1n){
  if(typeof n==='string'){
    const [ip,fp='']=n.split('.');
    return q(BigInt(ip+fp),10n**BigInt(fp.length));
  }
  if(d<0n)return q(-n,-d);
  const g=gcd(n,d);return [n/g,d/g];
}
const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const sub=(a,b)=>q(a[0]*b[1]-b[0]*a[1],a[1]*b[1]);
const mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]);
const div=(a,b)=>q(a[0]*b[1],a[1]*b[0]);
const cmp=(a,b)=>Math.sign(Number(a[0]*b[1]-a[1]*b[0]));
const min=(a,b)=>cmp(a,b)<0?a:b,max=(a,b)=>cmp(a,b)>0?a:b;
const z=q('0'),one=q('1'),two=q('2'),four=q('4'),sq=a=>mul(a,a);
const lt=(a,b)=>assert(cmp(a,b)<0);
function between(value,l,u){lt(sq(l),value);lt(value,sq(u));}
const L=q('1.047198'),Llo=q('1.047197');
const times=(...v)=>v.reduce(mul);
const capV=q('.395'),P=q('.22564'),Q=q('1.1887'),S=q('.391');
function ztop(intV){
  return div(add(q('-.73585'),add(mul(P,L),mul(Q,intV))),two);
}
lt(ztop(div(mul(capV,sq(L)),four)),q('-.1853'));
lt(add(q('.3911669'),z),q('.392'));
lt(sq(mul(q('.391'),q('0.9828'))),sq(q('.3843')));
lt(sub(one,sq(q('.1853'))),sq(q('.9828')));
lt(sub(mul(q('.391'),q('.9828')),mul(q('.72833'),q('.1853'))),q('.250'));
const a=q('.392'),b=q('.250'),cross=div(b,add(a,b));
lt(div(times(L,a,b),add(a,b)),q('.1601'));
// On x=s/(w*ell) from 0 to 1/2 the upper absolute tent is min(ax,b(1-x)).
const tent=add(div(mul(a,sq(cross)),two),
               mul(b,sub(q('.375'),sub(cross,div(sq(cross),two)))));
lt(times(two,sq(L),tent),q('.099'));
lt(ztop(q('.099')),q('-.1909'));
lt(sub(one,sq(q('.1909'))),sq(q('.9817')));
lt(sq(sub(mul(S,q('.9817')),mul(q('.72833'),q('.1909')))),
   times(sq(q('.297')),add(sq(S),sq(q('.72833')))));
// At Delta=.830, old z cos Delta + A sin Delta is already above .3.
const d=q('.830'),sinLo=sub(d,div(times(d,d,d),q('6')));
const sinL=add(sinLo,sub(div(times(d,d,d,d,d),q('120')),
                         div(times(d,d,d,d,d,d,d),q('5040'))));
const sinU=add(sinLo,div(times(d,d,d,d,d),q('120')));
const cosU=add(sub(one,div(sq(d),two)),div(sq(sq(d)),q('24')));
const cosL=sub(cosU,div(times(sq(sq(d)),sq(d)),q('720')));
lt(q('.300'),sub(mul(q('.8679'),sinL),mul(q('.497'),cosU)));
lt(sub(mul(Q,sinU),mul(q('.230'),cosL)),q('.725'));

function sector(c){
  const [h,l,H,v,m,M,D,rlo,rhi,qmLo,qmHi,qpLo,qpHi,
         etaGoal,phaseGoal,derivGoal,heightGoal,dProxy,hProxy]=c.map(qstr=>q(qstr));
  const r2=sub(one,sq(h));
  between(r2,rlo,rhi);
  between(div(sub(one,sq(H)),r2),qmLo,qmHi);
  between(div(sub(one,sq(l)),r2),qpLo,qpHi);
  const sinD=sub(D,div(times(D,D,D),q('6')));
  lt(times(sq(h),sq(v)),times(sq(sinD),r2,sub(one,sq(v))));
  const e=sub(one,div(add(mul(sub(H,h),qpLo),mul(sub(h,l),qmLo)),sub(H,l)));
  lt(mul(L,e),etaGoal);
  lt(times(q('.5'),L,e),phaseGoal);
  lt(times(q('.5'),rhi,h,L,e),dProxy);
  lt(times(q('.25'),rhi,h,sq(L),e),hProxy);
  // Integrate with x=theta/ell, angles divided by ell.
  const shift=div(D,Llo);
  const split=div(sub(M,one),sub(M,m));
  const knee=max(z,min(one,div(sub(sub(one,qmLo),e),sub(qpHi,qmLo))));
  const positive=max(z,sub(mul(m,split),shift));
  const areaLo=add(div(sq(positive),mul(two,m)),
    div(sub(sq(sub(one,shift)),sq(positive)),mul(two,M)));
  const areaHi=add(add(mul(e,knee),div(mul(qpHi,sq(knee)),two)),
    add(mul(sub(one,qmLo),sub(one,knee)),div(mul(qmLo,sub(one,sq(knee))),two)));
  lt(times(q('.5'),rhi,h,sq(L),sub(areaHi,areaLo)),heightGoal);
  const diff=x=>sub(min(add(mul(qpHi,x),e),sub(one,mul(qmLo,sub(one,x)))),
                 max(z,max(sub(mul(m,x),shift),sub(sub(one,shift),mul(M,sub(one,x))))));
  const knots=[z,one,split,knee,div(shift,m),div(add(sub(M,one),shift),M)];
  for(const x of knots)if(cmp(x,z)>=0&&cmp(x,one)<=0)lt(times(rhi,h,L,diff(x)),derivGoal);
}
sector(['.234','.04466','.447418','.269','.608','2.575','.06728',
        '.9722365','.9722367','.9198634','.9198636','1.0275298','1.0275301',
        '.02418','.01210','.0941','.0304','.00276','.00145']);
sector(['.300','0','.725','.1601','.676','1.423','.05104',
        '.9539391','.9539393','.7220048','.7220052','1.0482847','1.0482850',
        '.09083','.04543','.1040','.0349','.01302','.00682']);
console.log('Both half-sector height, slope, longitude, and receiver proxy prices pass.');
