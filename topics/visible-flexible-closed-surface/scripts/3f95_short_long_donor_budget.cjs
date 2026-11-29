/* Exact integer interval check for the two complete W585 long sleeves.
 * Arithmetic in units of 2^-90 follows 3f95_strong_monotone_mu_tube.cjs.
 * Print the scalar receipt with node scripts/3f95_short_long_donor_budget.cjs.
 */
"use strict";

function calculate() {
  const S=1n<<90n;
  const fd=(x,y)=>x>=0n?x/y:-((-x+y-1n)/y);
  const cd=(x,y)=>-fd(-x,y);
  const min=(a,b)=>a<b?a:b, max=(a,b)=>a>b?a:b;
  const frac=(a,b=1)=>[fd(BigInt(a)*S,BigInt(b)),cd(BigInt(a)*S,BigInt(b))];
  const add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
  const sub=(a,b)=>[a[0]-b[1],a[1]-b[0]];
  function mul(a,b) {
    const p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];
    return [fd(p.reduce(min),S),cd(p.reduce(max),S)];
  }
  function div(a,b) {
    if(b[0]<=0n)throw Error("Positive divisor required");
    return mul(a,[fd(S*S,b[1]),cd(S*S,b[0])]);
  }
  function rootInt(x) {
    if(x<0n)throw Error("Negative square root");
    if(!x)return 0n;
    let r=1n<<BigInt((x.toString(2).length+1)>>1);
    for(;;){const y=(r+x/r)>>1n;if(y>=r)return r;r=y;}
  }
  const sqrt=a=>[rootInt(a[0]*S),rootInt(a[1]*S)+1n];
  const sq=a=>mul(a,a),one=frac(1);

  function dec(s) {
    const [a,b=""]=s.split(".");
    return frac(BigInt(a+b),10n**BigInt(b.length));
  }
  const zero=frac(0),two=frac(2);
  const over=(x,y)=>x[0]>y[1],under=(x,y)=>x[1]<y[0];
  const norm=(x,y)=>sqrt(add(sq(x),sq(y)));
  const pi=[dec("3.141592653589793238462643383279")[0],dec("3.141592653589793238462643383280")[1]];
  function need(x,name){if(!x)throw Error(name);}
  function trig(t,odd){
    need(t[0]>=0n&&under(t,dec("2.4")),"trig argument");
    const tt=sq(t);let c=odd?t:one,sum=c;
    for(let j=1;j<=13;j++){
      c=div(mul(c,tt),frac(odd?2*j*(2*j+1):(2*j-1)*2*j));
      sum=j%2?sub(sum,c):add(sum,c);
    }
    const rem=div(mul(c,tt),frac(odd?28*29:27*28));
    return [sum[0],sum[1]+rem[1]];
  }
  const cos=t=>trig(t,false),sin=t=>trig(t,true);
  const a=dec(".4"),d=dec(".006"),Y=dec(".375"),k=dec(".63");
  const f0=dec("1.000256"),p0=dec(".00256"),c0=dec(".0192"),A=dec("1.44");
  const j=div(sub(A,c0),d);
  function quartic(x){
    return [add(one,mul(dec(".01"),sq(sq(x)))),mul(dec(".04"),mul(x,sq(x))),mul(dec(".12"),sq(x))];
  }
  function ramp(y){
    let c=add(c0,mul(j,y));
    let f=add(f0,add(mul(p0,y),add(div(mul(c0,sq(y)),two),div(mul(j,mul(y,sq(y))),frac(6)))));
    let p=add(p0,add(mul(c0,y),div(mul(j,sq(y)),two)));
    return [f,p,c];
  }
  const [f1,p1]=ramp(d),mu=sqrt(div(A,f1));
  function coast(y){
    const t=mul(mu,y),tt=sq(t);
    need(t[0]>=0n&&under(t,dec(".5")),"hyperbolic argument");
    let ch=one,sh=t,ct=one,st=t;
    for(let j=1;j<=12;j++){
      ct=div(mul(ct,tt),frac((2*j-1)*2*j));
      st=div(mul(st,tt),frac(2*j*(2*j+1)));
      ch=add(ch,ct);sh=add(sh,st);
    }
    // Both positive tails after degrees 24/25 are below 2*.5^26/26! < 2^-90.
    ch[1]+=1n;sh[1]+=1n;
    const f=add(mul(f1,ch),mul(div(p1,mu),sh));
    return [f,add(mul(p1,ch),mul(mul(mu,f1),sh)),mul(sq(mu),f)];
  }
  function travel(fn,w){
    let ans=zero;
    for(let i=0;i<512;i++){
      const x=mul(w,frac(i,512)),xx=mul(w,frac(i+1,512));
      function density(x){let [f,p,c]=fn(x);return div(sqrt(div(c,f)),sqrt(sub(sq(k),sq(p))));}
      ans=add(ans,[density(x)[0],density(xx)[1]]);
    }
    return div(mul(w,ans),frac(512));
  }
  need(over(mul(j,f0),mul(A,p1)),"monotone cubic ratio");
  const opt=add(travel(quartic,a),add(travel(ramp,d),travel(coast,Y)));
  need(over(opt,div(dec(".585"),k)),"travel over true half arc");
  const [f,p]=coast(Y),K=dec("6.25"),M=div(f,sqrt(sub(sq(k),sq(p))));
  need(under(mul(sq(mu),M),K)&&under(f,dec("1.106")),"global principal curvature");
  const eold=dec(".020985"),zold=dec(".00000331"),delta=dec(".2301");
  function offset(y) {
    const [f,v]=coast(y);
    const h=add(zold,mul(d,sub(one,sqrt(sub(one,sq(div(p1,k)))))));
    const integ=div(mul(y,add(sq(v),add(mul(v,p1),sq(p1)))),frac(3));
    const ez=add(h,div(integ,mul(sq(k),add(one,sqrt(sub(one,sq(div(v,k))))))));
    return [div(sub(f,one),k),ez];
  }
  const [dr,dz]=offset(Y),U=div(pi,frac(3)),P=mul(two,U);
  need(under(dr,dec(".16816"))&&under(dz,dec(".07101")),"global displacement");
  const Aaxis=[dec(".90295047326479")[0],dec(".90295047327581")[1]];
  const Baxis=div(U,sin(U)),R=norm(Aaxis,div(sub(Baxis,div(Aaxis,two)),sin(U)));
  const rmin=dec(".16"),h0=mul(dec(".9029"),cos(div(pi,frac(6)))),J=dec("1.11");
  need(under(R,dec("1.26"))&&over(h0,dec(".781")),"bare radius bounds");
  need(under(sub(div(one,k),h0),J)&&under(sub(R,rmin),J),"support second derivative");
  const V=dec(".585"),hV=mul(sub(div(one,k),Aaxis),sin(V)),hp=div(add(hV,mul(J,sub(U,V))),two);
  need(under(hV,hp)&&under(hp,dec(".448")),"bare support derivative");
  const dmax=add(delta,mul(two,dr));
  need(over(mul(mul(two,h0),sin(dec(".374"))),dmax),"polar half angle");
  need(over(div(sin(dec(".522")),cos(dec(".522"))),div(hp,h0)),"radius-normal angle");
  const theta=dec("1.792"),turn=mul(P,sub(one,k));
  need(under(theta,P),"minor arc fits curvature period");
  let bound=div(dmax,cos(div(theta,two)));
  let alpha=div(add(mul(k,bound),turn),two);
  bound=div(dmax,cos(alpha)); alpha=div(add(mul(k,bound),turn),two);
  const s0=dec(".675");
  function projection(s,angle){return add(mul(s,cos(angle)),div(mul(two,sub(sin(angle),mul(angle,cos(angle)))),K));}
  need(under(div(mul(two,alpha),K),s0)&&over(projection(s0,alpha),dmax),"minor length barrier");
  alpha=div(add(mul(k,s0),turn),two);
  const stretch=dec("1.17");
  need(under(div(mul(two,alpha),K),s0)&&over(div(projection(s0,alpha),s0),div(one,stretch)),"bare arc/chord ratio");
  const L=mul(stretch,f),same=add(mul(L,delta),norm(dz,mul(mul(two,L),dr)));
  need(under(same,dec(".740"))&&over(mul(two,sin(div(mul(K,dec(".740")),two))),mul(K,delta)),"two-sided length branch");
  need(over(dec(".740"),div(pi,K))&&under(dec(".740"),div(mul(two,pi),K)),"sine decreasing branch");

  const g=dec("1.098166"),zcut=dec(".65"),ycut=sub(sub(zcut,a),d);
  need(over(sub(sub(zcut,offset(ycut)[1]),a),delta)&&under(coast(ycut)[0],g),"mixed height confinement");
  const cap=dec(".252"),u=div(mul(K,cap),two);
  // concavity of sin on [0,1.17u] gives sin(1.17 t)>=t for every t<=u.
  need(over(sin(mul(stretch,u)),u)&&under(mul(stretch,u),div(pi,two)),"short arc inverse sine");
  let peak=0n;
  for(let i=0;i<50;i++){
    const s0=add(a,mul(sub(zcut,a),frac(i,50))),s1=add(a,mul(sub(zcut,a),frac(i+1,50)));
    const y=sub(sub(s1,a),d),[er,ez]=offset([max(y[0],0n),max(y[1],0n)]);
    for(let j=0;j<50;j++){
      const z0=mul(delta,frac(j,50)),z1=mul(delta,frac(j+1,50));
      if(under(z1,sub(sub(s0,ez),a)))continue;
      const dh=sqrt(sub(sq(delta),sq(z0)));
      const bare=add(dh,add(eold,er));
      need(under(bare,cap),"mixed bare chord");
      const length=mul(g,norm(mul(stretch,bare),add(z1,add(ez,zold))));
      peak=max(peak,length[1]);
    }
  }
  need(peak<dec(".350")[0]&&under(dec(".350"),div(pi,dec("8.65"))),"mixed full mother trial");
  const rho=add(R,dr),z=add(a,add(d,Y));
  need(under(norm(rho,z),dec("1.915"))&&under(norm(add(rho,dec("2.194")),add(z,dec(".233"))),dec("3.830")),"diameter budget");
  // Pay the true full exterior's horizontal support for the closed-offset glue.
  // H=harmonic(w+,w-) <= Q*(1-|B|), B=(w+-w-)/(w++w-).
  const phiSin=div(p,k),phiCos=sqrt(sub(one,sq(phiSin)));
  const lateQ=div(f1,sqrt(sub(sq(k),sq(p1))));
  need(over(mul(mu,lateQ),one),"no excess angular turn past the ramp");
  const smallTurn=div(mul(sqrt(dec(".12")),sq(a)),two);
  const extra=add(smallTurn,mul(mu,d));
  const frameTurn=mul(div(sub(M,rmin),add(M,rmin)),add(smallTurn,mul(mu,add(d,Y))));
  const nBare=sub(mul(phiCos,cos(extra)),mul(phiSin,sin(extra)));
  const BLower=div(add(div(sin(V),k),mul(rmin,sub(sin(U),sin(V)))),sin(U));
  const hLower=sub(BLower,mul(hp,sub(U,V)));
  need(under(hLower,Aaxis),"lower support on the exact circular interval");
  const horizontal=sub(mul(hLower,nBare),mul(hp,sin(frameTurn)));
  need(over(sub(sq(phiCos),extra),zero),"all meridional displacement has positive horizontal support");
  need(over(horizontal,dec(".15")),"full W585 horizontal support");
  // Duhamel deficit at the low symmetry axis. The inward speed is that of
  // the circle minus (mu/f)*delta_other on the actual characteristic.
  const smin=dec(".02"),[fs,ps,cs]=quartic(smin);
  const muMin=sqrt(div(cs,fs)),weight=sqrt(div(muMin,mu));
  const Ts=div(mul(sqrt(dec(".12")),sq(smin)),mul(two,sqrt(sub(sq(k),sq(ps)))));
  const [,ppA,cA]=quartic(a),muA=sqrt(div(cA,f0));
  const dquart=sub(div(one,mul(two,a)),div(ppA,mul(frac(4),f0)));
  const dramp=div(sub(div(j,A),div(p1,f0)),frac(4));
  const lossLimit=frac(174);
  need(over(weight,dec(".075"))&&under(Ts,dec(".000111")),"early characteristic");
  need(under(div(muA,mul(weight,dquart)),lossLimit),"quartic weighted speed");
  need(under(div(mu,mul(weight,dramp)),lossLimit),"ramp weighted speed");
  need(under(div(mu,p1),lossLimit),"coast weighted speed");
  const gap=dec(".000025"),patch=dec(".0005");
  const foot= sub(sub(opt,mul(two,Ts)),mul(lossLimit,gap));
  need(over(foot,div(add(V,patch),k))&&under(add(opt,Ts),U),"earliest widened feet");
  const tt=div(patch,dec(".008")),ss=mul(mul(sq(tt),tt),add(frac(10),mul(tt,sub(mul(frac(6),tt),frac(15)))));
  const after=sub(div(one,k),mul(sub(div(one,k),rmin),ss));
  const upper=dec("1.585"),slopeMax=div(one,upper);
  need(under(after,upper)&&under(add(rmin,dec(".2744")),upper),"true incoming subarc");
  const Qs=div(fs,sqrt(sub(sq(k),sq(ps))));
  const Ws=div(fs,sqrt(sub(sq(slopeMax),sq(ps))));
  need(over(mul(weight,sub(Qs,Ws)),gap),"low-axis quantitative curvature defect");
  function display(x){let sc=10n**12n;return [fd(x[0]*sc,S),cd(x[1]*sc,S)].map(String);}
  let entries={mu,f,p,opt,threshold:div(V,k),M,negativeCurvature:mul(sq(mu),M),dr,dz,R,hp,
    initialWidenedFoot:foot,lowAxisDeficit:gap,horizontalSupport:horizontal,normalAngleExcess:extra,inletSupportLower:hLower,angularFrameTurn:frameTurn,upperTrial:same,mixedTrialUpper:[peak,peak],bareArcChordRatio:stretch};
  return Object.fromEntries(Object.entries(entries).map(([key,x])=>[key,display(x)]));
}
if(typeof module!=="undefined")module.exports={calculate};
if(typeof require!=="undefined"&&require.main===module)process.stdout.write(JSON.stringify(calculate(),null,2)+"\n");
