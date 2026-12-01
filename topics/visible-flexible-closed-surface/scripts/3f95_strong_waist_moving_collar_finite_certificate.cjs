'use strict';
// Directed real intervals. All integer inputs used for rational constants and
// partition endpoints fit exactly in binary64. No transcendental library
// approximations enter a sine or cosine enclosure.
const g=2**-48,tiny=8*Number.MIN_VALUE;
const down=x=>x-Math.abs(x)*g-tiny,up=x=>x+Math.abs(x)*g+tiny;
const pt=x=>[x,x],hull=(x,y)=>[Math.min(x[0],y[0]),Math.max(x[1],y[1])];
const add=(a,b)=>[down(a[0]+b[0]),up(a[1]+b[1])],neg=a=>[-a[1],-a[0]];
const sub=(a,b)=>add(a,neg(b));
function mul(a,b){const v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [down(Math.min(...v)),up(Math.max(...v))]}
function div(a,b){if(b[0]<=0&&b[1]>=0)throw Error('interval denominator crosses zero '+JSON.stringify(b));return mul(a,[down(1/b[1]),up(1/b[0])])}
const rat=(a,b)=>div(pt(a),pt(b));
function sq(a){const x=a[0]*a[0],y=a[1]*a[1];return [a[0]*a[1]<=0?0:down(Math.min(x,y)),up(Math.max(x,y))]}
function sqrt(a){if(a[0]<=0)throw Error('square root domain');let l=down(Math.sqrt(a[0])),h=up(Math.sqrt(a[1]));while(up(l*l)>a[0])l=down(l);while(down(h*h)<a[1])h=up(h);return [l,h]}
function abs(a){return Math.max(-a[0],a[1])}
const sinco=[pt(1)],cosco=[pt(1)];
for(let j=1;j<=18;j++){sinco.push(div(neg(sinco[j-1]),pt((2*j)*(2*j+1))));cosco.push(div(neg(cosco[j-1]),pt((2*j)*(2*j-1))))}
function sincos(a){
  if(abs(a)>3)throw Error('trigonometric Taylor domain');
  const z=sq(a);
  const poly=v=>{let p=v.at(-1);for(let j=v.length-2;j>=0;j--)p=add(mul(p,z),v[j]);return p};
  // 3^37/37! < 4e-26. The next Taylor terms and all rounding are covered.
  return [add(mul(a,poly(sinco)),[-1e-23,1e-23]),add(poly(cosco),[-1e-23,1e-23])];
}
class J{
  constructor(c){this.c=c}
  static x(x,n){return new J([x,pt(1),...Array.from({length:n-1},()=>pt(0))])}
  plus(b){return new J(this.c.map((x,i)=>add(x,b.c[i])))}
  scale(b){return new J(this.c.map(x=>mul(x,b)))}
  shift(b){const a=this.c.slice();a[0]=add(a[0],b);return new J(a)}
  minus(b){return this.plus(b.scale(pt(-1)))}
  times(b){return new J(this.c.map((_,i)=>{let a=pt(0);for(let j=0;j<=i;j++)a=add(a,mul(this.c[j],b.c[i-j]));return a}))}
  over(b){const v=[];for(let i=0;i<this.c.length;i++){let a=this.c[i];for(let j=1;j<=i;j++)a=sub(a,mul(v[i-j],b.c[j]));v.push(div(a,b.c[0]))}return new J(v)}
  root(){const v=[sqrt(this.c[0])];for(let i=1;i<this.c.length;i++){let a=this.c[i];for(let j=1;j<i;j++)a=sub(a,mul(v[j],v[i-j]));v.push(div(a,mul(pt(2),v[0])))}return new J(v)}
  trig(){const [s0,c0]=sincos(this.c[0]),s=[s0],c=[c0];for(let i=1;i<this.c.length;i++){let a=pt(0),b=pt(0);for(let j=1;j<=i;j++){const v=mul(pt(j),this.c[j]);a=add(a,mul(v,c[i-j]));b=sub(b,mul(v,s[i-j]))}s.push(div(a,pt(i)));c.push(div(b,pt(i)))}return [new J(s),new J(c)]}
  diff(){return new J(this.c.slice(1).map((a,j)=>mul(pt(j+1),a)))}
  short(n){return new J(this.c.slice(0,n+1))}
}
const L=rat(1,5),R=rat(41,50),width=sub(R,L),sqrt3=sqrt(pt(3));
function shape(v,order){
  const x=J.x(v,order),[s,c]=x.scale(pt(3)).trig();
  const lat=s.scale(rat(1,64)),d=c.scale(rat(3,64)),dd=lat.scale(pt(-9));
  const [h,k]=lat.trig(),w=k.times(k).plus(d.times(d)).root();
  const wp=d.times(dd.minus(k.times(h))).over(w);
  const lm=k.times(h).plus(dd).scale(pt(-1)).over(w).plus(d.times(wp).over(w.times(w)));
  const [sy,cy]=x.trig();
  const ca=cy.scale(rat(1,2)).plus(sy.scale(div(sqrt3,pt(2))));
  const sa=sy.scale(rat(1,2)).minus(cy.scale(div(sqrt3,pt(2))));
  const bm=ca.times(w.times(h).scale(pt(-1)).plus(k.times(lm)).plus(d.times(d).times(h).over(w))).plus(sa.times(k).times(d).over(w));
  const zz=x.shift(neg(L)).scale(div(pt(1),width));
  const y=zz.times(zz.scale(pt(-1)).shift(pt(1))).scale(pt(4)),y2=y.times(y),chi=y2.times(y2).times(y2);
  return {lat,d,chi,lm,bm,az:ca};
}
function integrate(cells,fun){
  const terms=[];
  for(const a of cells){const m=fun(a.mid),b=fun(a.box),h2=sq(a.h);
    const core=add(m.c[0],mul(div(h2,pt(12)),m.c[2]));
    terms.push(mul(a.h,add(core,mul(div(sq(h2),pt(80)),b.c[4]))));}
  while(terms.length>1){let n=0;for(let i=0;i<terms.length;i+=2)terms[n++]=i+1===terms.length?terms[i]:add(terms[i],terms[i+1]);terms.length=n}
  return terms[0];
}
function make(n){const cells=[];const edge=i=>add(L,mul(width,rat(i,n)));const h=div(width,pt(n));
  for(let i=0;i<n;i++){const x=edge(i),y=edge(i+1);cells.push({h,mid:shape(div(add(x,y),pt(2)),5),box:shape(hull(x,y),5)})}
  const aa=integrate(cells,z=>z.chi.times(z.lm).times(z.lm));
  const ab=integrate(cells,z=>z.chi.times(z.lm).times(z.bm));
  const bb=integrate(cells,z=>z.chi.times(z.bm).times(z.bm));
  const gau=div(ab,aa);
  for(const group of cells){for(const z of [group.mid,group.box]){
    z.p=z.chi.times(z.bm.minus(z.lm.scale(gau)));z.q=z.chi.times(z.lm);
    z.w=z.lat.trig()[1].times(z.lat.trig()[1]).plus(z.d.times(z.d)).root();}}
  return {cells,aa,ab,bb,gau};
}
function form(z,t,b){
  const delta=z.p.scale(t).plus(z.q.scale(b)),dl=delta.short(4),dd=delta.diff();
  const l=z.lat.short(4),d=z.d.short(4),w0=z.w.short(4);
  const ll=l.plus(dl),d1=d.plus(dd),c=ll.trig()[1];
  const w=c.times(c).plus(d1.times(d1)).root();
  const dw=l.scale(pt(2)).plus(dl).trig()[0].times(dl.trig()[0]).scale(pt(-1)).plus(dd.times(d.scale(pt(2)).plus(dd))).over(w.plus(w0));
  return {dl,ll,d1,w,w0,dw};
}
function check(count){
  const {cells,aa,ab,bb,gau}=make(count);
  const t=rat(1,200),tl=hull(pt(0),t);
  const blo=rat(-87,10**7),bhi=rat(-8,10**6);
  const length=b=>integrate(cells,z=>form(z,t,b).dw);
  const ll=length(blo),hh=length(bhi);
  const j=integrate(cells,z=>{const f=form(z,t,hull(blo,bhi)),mid=z.lat.short(4).plus(f.dl.scale(pt(.5)));
    const dc=mid.trig()[0].times(f.dl.scale(pt(.5)).trig()[0]).scale(pt(-2));
    return z.az.short(4).times(f.ll.trig()[1].times(f.dw).plus(f.w0.times(dc)));});
  // All remaining tests concern the whole small path, not just the endpoint.
  const bcap=rat(1,10000),B=hull(neg(bcap),bcap);let db=pt(0),p2=pt(0),wmin=1.,wmax=0.,shapecap=0.;
  for(const a of cells){const z=a.box,del=z.p.scale(tl).plus(z.q.scale(B)),v=z.lat.plus(del);
    const [sn,cs]=sincos(v.c[0]),d=v.c[1],dd=mul(pt(2),v.c[2]);
    const w=sqrt(add(sq(cs),sq(d))),wp=div(mul(d,sub(dd,mul(cs,sn))),w);
    const ell=add(div(neg(add(mul(cs,sn),dd)),w),div(mul(d,wp),sq(w)));
    db=add(db,mul(a.h,mul(ell,z.q.c[0])));
    p2=add(p2,mul(a.h,add(sq(z.p.c[0]),sq(z.p.c[1]))));
    wmin=Math.min(wmin,w[0]);wmax=Math.max(wmax,w[1]);shapecap=Math.max(shapecap,abs(d));}
  // |w_tt| <= 4(p^2+p'^2) on this finite box by the displayed w,d gates.
  const cap=mul(pt(2),mul(sq(t),p2)),minb=mul(db,bcap);
  const k=hull(rat(1000488,1000000),rat(1000489,1000000));
  const chord=div(mul(rat(51,50),j),k);
  const stats={count,aa,ab,bb,gauge:gau,positive_variance:sub(bb,div(sq(ab),aa)),length_at_left:ll,length_at_right:hh,
    endpoint_b:[blo[0],bhi[1]],all_phase_length_b_derivative:db,all_phase_length_at_zero_abs:cap,all_phase_boundary_margin:minb,
    speed:[wmin,wmax],maximum_abs_latitude_derivative:shapecap,endpoint_mark_chord_increase_lower:chord[0]};
  const ok=ll[1]<0&&hh[0]>0&&chord[0]>0&&db[0]>0&&cap[1]<minb[0]&&wmin>.96&&wmax<1.05&&shapecap<.1;
  return Object.assign(stats,{all_checks:ok});
}

function geometry(count, timebins, rootBound) {
 const {cells}=make(count);
 const k=hull(rat(1000488,1000000),rat(1000489,1000000)),lambda=sqrt(sub(sq(k),pt(1)));
 const range=rat(51,50),Y=sub(pt(1),sq(range));
 let beta=0,dis=1,det=1,maxk=0,ellmax=0,dmax=0,wmin=2,wmax=0;
 function eval_one(l,d,dd,ddd){
  const [h,c]=sincos(l),cs=sq(c),hs=sq(h),ds=sq(d),w=sqrt(add(cs,ds)),w2=sq(w);
  const U=add(mul(add(cs,mul(pt(2),ds)),h),mul(c,dd));
  const Up=add(add(mul(mul(c,d),add(sub(cs,mul(pt(2),hs)),mul(pt(2),ds))),mul(pt(3),mul(mul(h,d),dd))),mul(c,ddd));
  const dlw=div(mul(d,sub(dd,mul(c,h))),w2);
  const be=neg(div(mul(k,U),mul(lambda,mul(w,w2))));
  const bp=neg(div(mul(sq(k),sub(Up,mul(pt(3),mul(U,dlw)))),mul(sq(w2),lambda)));
  const b2=sq(be),den=add(pt(1),b2),D=add(sq(range),mul(den,Y));
  if(D[0]<=0) throw Error('nonpositive ruling discriminant '+D[0]);
  const v=hull(div(Y,add(range,sqrt(D))),pt(0)),J=add(range,mul(v,sub(den,bp)));
  if(J[0]<=0)throw Error('nonpositive ruling Jacobian '+J[0]);
  const K=div(mul(lambda,den),J);
  beta=Math.max(beta,abs(be));dis=Math.min(dis,D[0]);det=Math.min(det,J[0]);maxk=Math.max(maxk,K[1]);ellmax=Math.max(ellmax,abs(l));dmax=Math.max(dmax,abs(d));wmin=Math.min(wmin,w[0]);wmax=Math.max(wmax,w[1]);
 }
 for(const a of cells){
   const z=a.box;
   for(let j=0;j<timebins;j++){
    const t=hull(rat(j,200*timebins),rat(j+1,200*timebins));
    const b=hull(neg(mul(rootBound,sq(t))),mul(rootBound,sq(t)));
    const ell=z.lat.plus(z.p.scale(t)).plus(z.q.scale(b));
    const [l,d,d2,d3]=ell.c,dd=mul(pt(2),d2),ddd=mul(pt(6),d3);
    eval_one(l,d,dd,ddd);eval_one(neg(l),neg(d),neg(dd),neg(ddd));
   }
 }
 // Outside the two supports every base value and its first three derivatives are
 // covered by all quadrant signs for (sin(3xi),cos(3xi)).
 for(let j=0;j<count;j++){
  const phi=hull(rat(1571*j,1000*count),rat(1571*(j+1),1000*count)),[h,c]=sincos(phi);
  for(const sg of [-1,1])for(const tg of [-1,1]){
   const l=mul(rat(sg,64),h),d=mul(rat(3*tg,64),c);
   eval_one(l,d,mul(pt(-9),l),mul(pt(-9),d));
  }
 }
 return {count,timebins,beta,dis,det,max_abs_bare_curvature:maxk,absolute_latitude:ellmax,absolute_first_derivative:dmax,
   speed:[wmin,wmax],root_bound_abs_s_over_t_squared:rootBound[1]};
}


function certificate(count=256,timebins=12){
 const v=check(count),factor=rat(23,10),t=rat(1,200);
 // sin²(z) in [z²-z⁴/3,z²], E cos²=E sin²=1/2, E sin⁴=3/8.
 const A=rat(1,64),A2=sq(A),A4=sq(A2);
 // E v² <= A⁴ E(1+8cos²)^2 = 33 A⁴, v=w²-1 and v>=-A².
 // sqrt(1+v)>=1+v/2-(1001/8000)v² throughout this range.
 const taylorOk=mul(sq(rat(1001,1000)),mul(sq(sub(pt(1),A2)),sub(pt(1),A2)))[0]>1;
 const km=add(pt(1),mul(pt(2),A2));
 const kl=sub(km,mul(rat(33033,8000),A4)),kh=add(km,div(A4,pt(16)));
 const rootOK=v.all_checks && mul(factor,mul(sq(t),v.all_phase_length_b_derivative))[0]>v.all_phase_length_at_zero_abs[1];
 if(!rootOK||!taylorOk||kl[0]<=1.000488||kh[1]>=1.000489)throw Error('root or k guard');
 const geo=geometry(count,timebins,factor);
 const passed=geo.dis>.20&&geo.det>.27&&geo.max_abs_bare_curvature<2.18&&geo.absolute_latitude<.016&&geo.absolute_first_derivative<.047&&geo.speed[0]>.9998&&geo.speed[1]<1.0012&&geo.beta<4.44;
 if(!passed)throw Error('geometry guard '+JSON.stringify(geo));
 return {length_and_chord:v,baseline_mean_speed_bounds:[kl[0],kh[1]],geometry:geo,all_checks:passed};
}
module.exports={check,geometry,certificate};
if(require.main===module)console.log(JSON.stringify(certificate(Number(process.argv[2]||256),Number(process.argv[3]||12))));
