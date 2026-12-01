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
function run(n=16){
 const r0=Q(51,50),L=Q(1,10),R=Q(28,25),ep=Q(1,320000),T=Q(33,100);
 const p=power(R,4),v=prod(p,R,Q(1,3)),d=prod(p,Q(3),L),dd=prod(p,Q(96,5),div(o,R),sq(L));
 const c=[z,z,z,sum(mul(Q(10),v),mul(Q(-4),d),div(dd,Q(2))),sum(mul(Q(-15),v),mul(Q(7),d),mul(Q(-1),dd)),sum(mul(Q(6),v),mul(Q(-3),d),div(dd,Q(2)))];
 const q=sc(times(deriv(c),deriv(c)),div(ep,sq(L))),pR=[r0,L],D=sc(integral(q),div(L,Q(2)));
 const g=plus(times(pR,pR),sc(times(c,c),mul(Q(9),ep)));
 // Preserve cancellation analytically: (r+D)^2-G=2rD+D^2-9ep c^2.
 const relplus=plus(plus(sc(times(pR,D),Q(2)),times(D,D)),sc(times(c,c),mul(Q(-9),ep)));
 const e=div(maximum(times(q,q),n,T),Q(4)),pmax=maximum(D,n,T);
 // Every cell uses the positive local lower G>=r(left)^2.
 let gmax=z;
 for(let i=0;i<n;i++){
  const a=mul(T,Q(i,n)),b=mul(T,Q(i+1,n));
  const h=bernstein(relplus,a,b).map(abs).reduce(max,z);
  gmax=max(gmax,div(h,sq(add(r0,mul(L,a)))));
 }
 const upR=sum(r0,mul(L,T),pmax);
 check(max(e,gmax),Q(97,1e8),'relative Gram across enlarged shoulder');
 check(upR,Q(527,500),'physical planar radius');
 return {n,material_radius:'1.053',planar_radius_upper:up(upR),E_relative_upper:up(e),G_relative_upper:up(gmax),
         F_identically_zero:true,Gauss_curvature_of_added_position:0};
}
function enlargedShape(){
 const fs=require('fs'),vm=require('vm'),path=require('path'),crypto=require('crypto');
 const src=fs.readFileSync(path.join(__dirname,'3f95_strong_waist_positive_variable_collar.cjs'),'utf8');
 if(crypto.createHash('sha256').update(src).digest('hex')!=='0e7199bfe2bb18a1131042f5558a0a2263f894d96c18d8beff5974fae242fbac')throw Error('changed R449');
 const s=src.slice(src.indexOf('function geometry('),src.indexOf('function endpoint(')),old='dr=sub(one,sq(r))';
 if(s.split(old).length!==2)throw Error('radial endpoint condition');
 const extra=s.replace('function geometry(','function exteriorGeometry(').replace(old,'dr=sub(sq(rat(527,500)),sq(r))');
 const lib=vm.runInNewContext(src+extra+';({prepareSoft,global,exteriorGeometry})',{require,module:{exports:{}},__dirname});
 const p=lib.prepareSoft(512),v=lib.exteriorGeometry(p,lib.global(p,128).rows);
 if(v.K>=.081||v.Jmin<=.63)throw Error('radial rulings '+JSON.stringify(v));
 return v;
}
module.exports={run,enlargedShape};
if(require.main===module)console.log(JSON.stringify({intrinsic:run(),physical:enlargedShape()}));
