// Outward positive rational bounds for the material northern signed second moment.
const scale = 1n << 192n;
const divUp = (x,y) => (x+y-1n)/y;
function val(s) {
  const [whole,frac=""] = String(s).split(".");
  return divUp(BigInt((whole||"0")+frac)*scale,10n**BigInt(frac.length));
}
const mul = (x,y) => divUp(x*y,scale);
const div = (x,y) => divUp(x*scale,y);
const times = (...xx) => xx.reduce(mul,scale);
const pow = (x,n) => times(...Array(n).fill(x));
const ratio = (a,b) => div(val(a),val(b));
const one=scale, two=2n*one;
function sqr(x) {
  const n=x*scale;
  let a=1n<<BigInt((n.toString(2).length+1)>>1);
  for (;;) { const b=(a+n/a)>>1n; if(b>=a) break; a=b; }
  return a*a===n?a:a+1n;
}
function expUpper(x) {
  if(x<0n||x>=scale/10n) throw Error("exponential range");
  let term=one, sum=one;
  for(let a=1n;a<=12n;++a) {term=divUp(mul(term,x),a);sum+=term;}
  return sum+2n*divUp(mul(term,x),13n);
}
function below(label,x,cut) {
  const [a,b=""] = cut.split(".");
  if(x*10n**BigInt(b.length)>=BigInt((a||"0")+b)*scale) throw Error(label);
  console.log(label+" < "+cut);
}
// A decimal used as a positive denominator is rounded DOWN throughout.
function lower(s) {
  const [a,b=""] = s.split(".");
  return BigInt((a||"0")+b)*scale/(10n**BigInt(b.length));
}
const h=val(".0002544"), hS=sqr(h), mu=lower("2.25915337");
const m1=val("95.719262")/2n+1n,m2=divUp(val(".000001"),3n);
if(lower("2.273511263")-mul(m1,val(".0003"))<=mu) throw Error("root slope transfer");
const m3=divUp(val(".00000000000000000000000000000000000000000000003285"),4n);
const t1=div(m1,mu),t2=div(m2,mu),t3=div(m3,mu);
const l=divUp(t1,2n),lp=divUp(t2+pow(t1,2),2n);
const lpp=divUp(t3+3n*mul(t1,t2)+2n*pow(t1,3),2n);
const H=val(".036717406"), H1=val("1.828291861");
const H2=val("72.914599992"), HX=val(".157697888"), H1X=val("10.615454518");
const speed=div(sqr(val("2.274")),lower(".0805"));
const Rc=times(two,speed,expUpper(mul(H,h)),HX);
const v0=l+H;
const kc=lp+H1+times(speed,hS,HX);
const kcc=lpp+H2+times(speed,hS,H1X);
const eta=kc+mul(Rc,hS);
const b1=v0+times(Rc,h,hS), eb=expUpper(mul(b1,h));
const S=times(ratio(2,5),eb,b1), inv=div(one,one-mul(S,h));
const d21=times(ratio(4,45),kcc)+times(ratio(4,35),eta,2n*v0+mul(eta,h))
            +times(ratio(8,315),eb,pow(b1,3));
const d2s=times(ratio(1,10),speed,HX)+divUp(Rc,4n);
const JH=val(".00000112584"), JB=val(".00000193137");
const d2=times(ratio(4,35),lp+H1+pow(v0,2)+JH)+mul(d21,h)+mul(d2s,hS);
const ds1=times(ratio(7,2),d21)+times(ratio(2,5),kcc+mul(kc,2n*v0+mul(kc,h)))+mul(v0,d2);
const ds2=times(ratio(7,2),d2s)+times(ratio(2,5),speed,HX)+mul(Rc,one+mul(S,h));
const ns=times(ratio(5,8),d2s)+times(ratio(1,8),Rc,pow(inv,2),
                                        expUpper(times(ratio(2,5),Rc,h,h,hS)));
const prod=times(ratio(2,5),kc)+d2;
const us=mul(prod,S+times(ratio(2,5),v0));
const nt=times(ratio(5,8),d21)+times(ratio(15,16),us)
         +times(ratio(5,16),4n*one+3n*mul(S,h),pow(S,3),pow(inv,2))
         +divUp(mul(l,lp)+lpp+mul(H,lp)+mul(l,H1+times(speed,hS,HX)),2n);
const pure=val(".031862285")+times(speed,hS,
         mul(val("564"),val(".000002106781"))+mul(val(".728048"),val(".000256105")));
const bdot=val("177.271")+pure;
for (const [name,value,cut] of [
  ["mu first logarithmic slot",l,"10.59239"],["first derivative",lp,"224.39712"],
  ["second derivative",lpp,"9507.600"],["speed / sqrt(t)",speed,"18.73266"],
  ["opposite-leg log derivative coefficient",Rc,"5.90826"],
  ["c change / t",kc,"226.27253"],["c derivative Lipschitz part",kcc,"9583.68611"],
  ["moment sqrt(t)",d2s,"1.77248"],["moment t",d21,"1433.914"],
  ["complete moment",d2,"39.15914"],["moment derivative sqrt(t)",ds2,"13.3000"],
  ["moment derivative constant",ds1,"11197.667"],
  ["numerator sqrt(t)",ns,"1.84794"],["numerator t before B",nt,"7984.74"],
  ["pure B derivative on each smooth piece",pure,".03228"],
  ["all B derivatives on each smooth piece",bdot,"178.0"],
  ["complete numerator t",nt+bdot,"8162.74"],
  ["total envelope at largest material depth",mul(ns,hS)+mul(nt+bdot,h)+divUp(JH,14n)+JB,"2.107"]
]) below(name,value,cut);
