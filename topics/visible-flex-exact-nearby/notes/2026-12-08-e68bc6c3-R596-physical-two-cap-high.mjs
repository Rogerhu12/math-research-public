import {I,add,sub,neg,mul,div,sqrt,log,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {comparePhysicalGraphs} from './2026-12-08-e68bc6c3-R594-layered-comparison.mjs';
import {offBand} from './2026-12-08-e68bc6c3-R596-optical-cap-frequency-gap.mjs';

const A=(...values)=>values.map(I).reduce(add);
const P=(...values)=>values.map(I).reduce(mul);
const D=(x,y)=>div(I(x),I(y));
const upper=value=>toFloat(value)[1];

function smallC(j){
 const a=(...x)=>x.map(I).reduce(add),p=(...x)=>x.map(I).reduce(mul),d=(x,y)=>div(I(x),I(y)),m=(x,y)=>sub(I(x),I(y)),s=x=>sqrt(I(x)),sq=x=>p(x,x);
 const pi=[I('3.14159265358979323846264338327950288419')[0],I('3.14159265358979323846264338327950288420')[1]];
 const absAlpha=d(m(1114,p(3,s(3))),1693),omega=d(3,absAlpha),mu=p(j,absAlpha),q=a(sq(mu),d(5,36));
 function gamma(x){x=I(x);const z=a(x,10);let L=a(p(m(z,'.5'),log(z)),neg(z),p('.5',log(p(2,pi))),d(1,p(12,z))); for(let t=0;t<10;t++)L=m(L,log(a(x,t)));return exp([m(L,d(1,p(360,z,z,z)))[0],L[1]]);}
 const aa=d(1,6),bb=d(5,6),rc=d(p(3,exp(p(d(-2,3),log(I(2)))),gamma(d(2,3))),gamma(d(1,3))),rs=d(p(rc,gamma(a(mu,bb))),gamma(a(mu,aa)));
 function son(z){let u=d(m(mu,z),2),v=d(a(mu,z),2),c=d(gamma(a(z,'.5')),s(pi)),f=d(p(c,gamma(a(u,'.5'))),gamma(a(v,'.5'))),fp=d(p(2,c,gamma(a(u,1))),gamma(v));return a(sq(f),d(sq(fp),q));}
 return toFloat(d(p(3,Math.max(1,j),a(d(son(aa),rs),p(rs,son(bb)))),p(2,omega)))[1];
}

function capProducts(J,wholeCap,rep){
const cacheV=new Map(), norm=a=>a>=1024?'.9':a>=4?'1.8':'2.1';
 const wave=(a,b)=>{const l=Math.min(a,b),h=Math.max(a,b),k=l+','+h;if(!cacheV.has(k))cacheV.set(k,P(2,norm(l),norm(h),A(3200,P('1.5',rep(l,h)))));return cacheV.get(k);};
 const capPorts=J.map(j=>{
 const k0=j>=131072?Math.max(65536,Math.floor(j/2)):16384;
 const bins=j>=131072?[0]:[0,1,8,32,128,512,1024,2048,4096,8192,12288,14336,15360,15872,16128,16256,16384];
 if(k0>16384)bins.push(k0);
 return bins.map((k,r)=>{
   const k1=bins[r+1]??Infinity;
   if(!Number.isFinite(k1)){const b=wholeCap(k);return {k,k1,s:b,n:b};}
   const t=offBand(j,k1-1);
   return {k,k1,s:I(t.S),n:I(t.N)};
 });
 });
 const waveBin=(a,b)=>{
   if(a.k>=1048576 && 8*b.k1<=a.k||b.k>=1048576 && 8*a.k1<=b.k)return I('1e-10');
   return wave(a.k,b.k);
 };
 const external=(i,j,side)=>{
   let v=I(0);for (const b of capPorts[j]){
      const a={k:J[i],k1:Infinity}, u=Math.floor(a.k/8),g=b[side];
      if(a.k>=1048576&&b.k<u&&u<b.k1){
         v=A(v,P(g,A(D('1e-10',Math.max(1,b.k)),D(wave(a.k,u),u))));
      }else v=A(v,D(P(waveBin(a,b),g),Math.max(1,b.k)));
   }return v;
 };
 return (i,j)=>{
    let v=P('.817',A(external(i,j,'s'),external(j,i,'n')));
    for(const b of capPorts[i])for(const c of capPorts[j]){
       const pair=P(b.n,c.s), d=Math.max(1,b.k),f=Math.max(1,c.k);
       if(b.k<c.k1&&c.k<b.k1)v=A(v,D(P(3,pair),Math.max(d,f)));
       v=A(v,D(P(pair,waveBin(b,c)),P(d,f)));
    }return v;
 };
 
}

export function physicalHigh(){
 const J=[34816,35840,36864,38912,40960,45056,65536,131072,262144,524288,1048576,2097152,8388608,67108864,536870912,2**42];
 const T=[8000,4600,2600,1700,1200,1000,1079,777,777,777,1552,800,88,60,60];
 const norms=[0,1,2,3].map(smallC);
 if(norms.some(x=>x>=4.301))throw Error('finite midpoint gamma gate');
 const result=comparePhysicalGraphs({J,T,heads:[0,7,10,12],fs:[20480,1048576,8388608]},'1.007',capProducts);
 if(result.inverse>=2.138781||result.margin<=.48202643||result.total!==47763)throw Error('full polar graph gate');
 return {midpointSquaredUpper:norms,...result};
}
if(process.argv[1]?.endsWith('R596-physical-two-cap-high.mjs'))console.log(JSON.stringify(physicalHigh()));
