'use strict';
// Exact rational arithmetic. All entries used for norm bounds are nonnegative.
function gcd(a,b) { a=a<0n?-a:a; b=b<0n?-b:b; while (b) [a,b]=[b,a%b]; return a||1n; }
function Q(a,b=1n) { a=BigInt(a);b=BigInt(b); if (b<0n){a=-a;b=-b;} if (!b) throw Error('zero denominator'); const d=gcd(a,b);return [a/d,b/d]; }
const add=(x,y)=>Q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
const sub=(x,y)=>Q(x[0]*y[1]-y[0]*x[1],x[1]*y[1]);
const mul=(x,y)=>Q(x[0]*y[0],x[1]*y[1]);
const div=(x,y)=>Q(x[0]*y[1],x[1]*y[0]);
const sq=x=>mul(x,x),cu=x=>mul(x,sq(x)),abs=x=>Q(x[0]<0n?-x[0]:x[0],x[1]);
const lt=(x,y)=>x[0]*y[1]<x[1]*y[0],max=(x,y)=>lt(x,y)?y:x;
const sum=(...xs)=>xs.reduce(add,Q(0)),prod=(...xs)=>xs.reduce(mul,Q(1));
function check(x,y,name) {if (!lt(x,y)) throw Error(name);}
function up(x) {const scale=10n**15n,n=(x[0]*scale+x[1]-1n)/x[1];return Number(n)/1e15;}

const z=Q(0),o=Q(1);
const sc=(p,a)=>p.map(x=>mul(x,a));
const plus=(p,q)=>Array.from({length:Math.max(p.length,q.length)},(_,i)=>add(p[i]||z,q[i]||z));
const times=(p,q)=>{let r=Array(p.length+q.length-1).fill(z);for(let i=0;i<p.length;i++)for(let j=0;j<q.length;j++)r[i+j]=add(r[i+j],mul(p[i],q[j]));return r;};
const integral=p=>[z,...p.map((x,i)=>div(x,Q(i+1)))];
const deriv=p=>p.slice(1).map((x,i)=>mul(x,Q(i+1)));
const power=(x,i)=>Q(x[0]**BigInt(i),x[1]**BigInt(i));
const choose=(n,k)=>{let v=1n;for(let i=1;i<=k;i++)v=v*BigInt(n-i+1)/BigInt(i);return v;};
function bernstein(p,a,b){
 const n=p.length-1,h=sub(b,a),t=Array(n+1).fill(z);
 for(let i=0;i<=n;i++)for(let j=0;j<=i;j++)
   t[j]=add(t[j],prod(p[i],Q(choose(i,j)),power(a,i-j),power(h,j)));
 return t.map((_,i)=>sum(...t.slice(0,i+1).map((x,j)=>prod(x,Q(choose(i,j),choose(n,j))))));
}
function maximum(p,intervals,T){
 let h=Q(0);
 for(let i=0;i<intervals;i++){
  const co=bernstein(p,mul(T,Q(i,intervals)),mul(T,Q(i+1,intervals)));
  for(const x of co)h=max(h,abs(x));
 }
 return h;
}
function modifiedGeometry(src){
 const start=src.indexOf('function geometry('),end=src.indexOf('function endpoint(');
 if(start<0||end<start)throw Error('R449 source boundary');
 function replace(s,a,b){if(s.split(a).length!==2)throw Error('unexpected R449 source '+a);return s.replace(a,b);}
 let body=src.slice(start,end);
 body=replace(body,'function geometry(','function extensionLimits(');
 body=replace(body,'let K=0,Jmin=1','let gradS=0,jmax=0,mtt=1,K=0,Jmin=1');
 body=replace(body,'dr=sub(one,sq(r))','dr=sub(sq(rat(527,500)),sq(r))');
 body=replace(body,'span.push(',"\n   const ab=x=>pt(abs(x));\n   const bnum=q.keep.times(q.beta0).plus(q.gate0.times(q.s3).scale(row.b));\n   const cJet=q.gate0.scale(sub(row.f,one)).shift(one);\n   const beta1=mul(d,w);\n   const beta2=div(sub(sub(mul(pt(2),bnum.c[2]),mul(pt(2),mul(cJet.c[2],beta))),mul(pt(2),mul(cJet.c[1],beta1))),C);\n   const buu=div(sub(beta2,mul(d,q.rho.c[1])),sq(w));\n   const A=sub(den,d), aa=div(sqrt(den),Z), ss=add(one,mul(mul(ab(v),ab(beta)),aa));\n   const dz=add(mul(ab(A),ss),mul(ab(v),mul(aa,add(mul(pt(2),mul(ab(beta),ab(d))),ab(buu)))));\n   const dl=div(mul(pre.lam,ab(cJet.c[1])),w), dg=mul(add(ab(d),sqrt(den)),aa);\n   const ds=add(mul(den,add(div(mul(dl,aa),Z),div(mul(lambda,dz),sq(Z)))),mul(pt(2),mul(div(lambda,Z),mul(sqrt(den),dg))));\n   gradS=Math.max(gradS,ds[1]);jmax=Math.max(jmax,Z[1]);\n   // M_tt=(lambda/J)*(R+s(1+beta^2))^2/G. G<1.12 on the new interval.\n   mtt=Math.min(mtt,div(mul(lambda,sq(r)),mul(Z,rat(28,25)))[0]);\n"+'   span.push(');
 return replace(body,'return {K,Jmin,disc,maxb,omega}','return {K,Jmin,disc,maxb,omega,gradS,jmax,mtt}');
}
function setup(n=128){
 const r0=Q(51,50),L=Q(1,10),R=Q(28,25),ep=Q(1,320000),T=Q(33,100);
 const p=power(R,4),v=prod(p,R,Q(1,3)),d=prod(p,Q(3),L),dd=prod(p,Q(96,5),div(o,R),sq(L));
 const c=[z,z,z,sum(mul(Q(10),v),mul(Q(-4),d),div(dd,Q(2))),sum(mul(Q(-15),v),mul(Q(7),d),mul(Q(-1),dd)),sum(mul(Q(6),v),mul(Q(-3),d),div(dd,Q(2)))];

 const q=sc(times(deriv(c),deriv(c)),div(ep,sq(L))),radius=[r0,L],G=plus(times(radius,radius),sc(times(c,c),mul(Q(9),ep)));
 const H=[z,z,z,prod(Q(13,100),power(L,3))],hp=sc(deriv(H),div(o,L)),u=plus(q,sc(times(hp,hp),Q(-1)));
 const D=sc(integral(u),div(L,Q(2))),rho=plus(radius,D),drho=sc(deriv(rho),div(o,L)),ddrho=sc(deriv(drho),div(o,L));
 const oldD=sc(integral(q),div(L,Q(2))),oldR=plus(radius,oldD);
 const defect=plus(plus(sc(times(radius,D),Q(2)),times(D,D)),sc(times(c,c),Q(-9,320000)));
 const val=(p,x)=>p.reduce((a,c,i)=>add(a,mul(c,power(x,i))),z);
 const oldL=sub(div(sq(val(oldR,T)),val(G,T)),o),U=Q(908,1e9);
 // Values rounded away from the actual 65,536 angle/parameter cells in extensionLimits.
 const kmax=Q(806,10000),mtt=Q(2034,1e6),mrr=Q(807,1e4);
 const min=(x,y)=>lt(x,y)?x:y,range=(p,a,b)=>{const c=bernstein(p,a,b);return [c.reduce(min),c.reduce(max)];};
 let gradmax=z,hmax=z,rppmax=z,rpmin=o,rpmax=o,thetaGain=o,lowerMargin=o;
 for(let i=0;i<n;i++){
  const a=mul(T,Q(i,n)),b=mul(T,Q(i+1,n)),Ga=range(G,a,b),Da=range(defect,a,b),ha=range(H,a,b),pd=range(drho,a,b);
  const mlow=range(rho,a,b)[0],mhigh=range(rho,a,b)[1];
  check(mhigh,Q(527,500),'outer radius');check(Ga[1],Q(28,25),'target G bound');
  if(lt(mlow,r0))throw Error('radial lower endpoint');
  const g=max(div(Da[1],Ga[0]),div(Da[1],Ga[1])),g0=min(div(Da[0],Ga[0]),div(Da[0],Ga[1]));
  const e=div(sq(range(u,a,b).map(abs).reduce(max)),Q(4));
  const amax=mul(Q(2),ha[1]),amin=mul(ha[0],sub(Q(2),mul(ha[1],kmax)));
  const Dnorm2=max(sq(pd[1]),div(sq(mhigh),Ga[0]));
  check(Dnorm2,Q(1001,1000),'D0 magnitude');check(mul(kmax,Dnorm2),mrr,'rank-one spectral bound');
  const lo=add(min(z,g0),sub(U,mul(amax,mrr)));
  lowerMargin=min(lowerMargin,lo);check(z,lo,'negative signed constraint');
  const s=sub(U,e);check(z,s,'radial upper constraint');
  const gain=div(prod(amin,mtt,s),add(s,mul(amax,mrr)));
  const slack=add(sub(U,g),gain);
  thetaGain=min(thetaGain,slack);check(z,slack,'positive signed Schur');
  gradmax=max(gradmax,div(val(hp,b),pd[0]));hmax=max(hmax,ha[1]);rppmax=max(rppmax,range(ddrho,a,b).map(abs).reduce(max));rpmin=min(rpmin,pd[0]);rpmax=max(rpmax,pd[1]);
 }
 check(U,oldL,'separation from true old rim Gram');check(gradmax,Q(426,1e6),'height slope');check(hmax,Q(47,1e7),'height');
 check(Q(999,1000),rpmin,'rho derivative lower');check(rpmax,Q(1001,1000),'rho derivative upper');check(rppmax,Q(1,10),'rho curvature');
 // H_ss/H_s = 2/[(r-R)*rhoprime] - rho''/rhoprime^2; s here is planar radius rho.
 const minRatio=sub(div(Q(2),prod(L,T,rpmax)),div(rppmax,sq(rpmin)));check(Q(2),minRatio,'radial Hessian coorientation');
 const newSlope=div(gradmax,sub(o,mul(hmax,kmax)));
 const debt=div(add(mul(Q(2),mul(gradmax,kmax)),mul(hmax,Q(16))),sub(o,mul(hmax,kmax)));
 check(debt,Q(1,1000),'signed Hessian lower after dividing by nonzero height slope');
 return {n,strict_upper:up(U),old_rim_lower_in_1e18:String(oldL[0]*10n**18n/oldL[1]),upper_schur_margin_lower_1e18:String(thetaGain[0]*10n**18n/thetaGain[1]),negative_margin_lower_1e18:String(lowerMargin[0]*10n**18n/lowerMargin[1]),rprime:[Number(rpmin[0])/Number(rpmin[1]),up(rpmax)],rsecond:up(rppmax),h:up(hmax),h_rho:up(gradmax),normal_graph_slope:up(newSlope),hess_relative_debt:up(debt)};
}
function angular(){
 const fs=require('fs'),vm=require('vm'),path=require('path'),crypto=require('crypto'),src=fs.readFileSync(path.join(__dirname,'3f95_strong_waist_positive_variable_collar.cjs'),'utf8');
 if(crypto.createHash('sha256').update(src).digest('hex')!=='0e7199bfe2bb18a1131042f5558a0a2263f894d96c18d8beff5974fae242fbac')throw Error('changed R449');
 const lib=vm.runInNewContext(src+modifiedGeometry(src)+';({prepareSoft,global,extensionLimits})',{require,module:{exports:{}},__dirname});
 const p=lib.prepareSoft(512),s=lib.extensionLimits(p,lib.global(p,128).rows);
 if(s.K>=.0806||s.Jmin<=.647||s.gradS>=16||s.mtt<=.002034)throw Error('true shape bound changed');
 return s;
}
module.exports={setup,angular};
if(require.main===module)console.log(JSON.stringify({shape:angular(),gram:setup()}));
