import {I,U,add,sub,mul,div,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const A=(...x)=>x.map(I).reduce(add),P=(...x)=>x.map(I).reduce(mul),D=(x,y)=>div(I(x),I(y)),sq=x=>P(x,x),up=x=>toFloat(I(x))[1],mn=(x,y)=>x[1]<y[1]?x:y;
const amp=I('1.21582'),X=P(sq(amp),2107),ys=P(amp,2411),yn=P(amp,6544),Y=A(ys,yn),tri=A(D(sq(ys),2),P('.329',ys,yn),P('.052',sq(yn)));
const rho=I('.0028746'),beta=I('.70635'),face=I('.932'),cx=I('1.386e11'),ce=I('2.259e18');
function graphPrice(k){return D(mn(I('19.150133'),A('6.855324',D('2032.919',k))),k);}
function leak(a,k,two){
 const d=t=>sub(P(t,a),P(two?sub(I(2),t):U,k)),ex=d(beta),en=d(face);
 if(ex[0]<=0n||en[0]<=0n)return two?X:Y;
 return mn(two?X:Y,P(two?32:1,A(P(cx,exp(P(-1,rho,ex))),P(ce,exp(P(-1,rho,en))))));
}
function levels(a,two){
 const out=new Set([1]);
 for(let m=3000;m<=26000;m+=128){const b=Math.floor((.70635*a-m)/(two?1.29365:1));if(b>0&&b<a)out.add(b);}
 return [...out].sort((a,b)=>a-b);
}
const cached=new Map();
function inputs(a){
 if(cached.has(a))return cached.get(a);
 const outer=[],opposite=[],ks=levels(a,false),Ls=[],Gs=[];let z=P(130,sq(Y));
 for(let i=0;i<ks.length;i++){
  const k=ks[i],e=leak(a,k,false),eY=P(e,Y),g=graphPrice(k);let li=P(130,eY);
  for(let j=0;j<i;j++)li=mn(li,A(Ls[j],P(Gs[j],eY)));
  Ls.push(li);Gs.push(g);z=mn(z,A(li,P(g,tri)));
 }
 let err=I(0),rk=U;
 for(const k of levels(a,true)){
  const r=D(1,P(3,k));err=A(err,P(sub(rk,r),leak(a,k,true)));rk=r;
  outer.push([r,err,A(P(X,r),err)]);
 }const v={outer,z};cached.set(a,v);return v;
}
export function ordered(high,low){
 const one=(a,b)=>{let v=P(130,sq(Y));
  const src=inputs(a),dst=inputs(b);
  for(const [r,e,h]of src.outer)v=mn(v,A(D(P(r,sq(X)),2),P(X,e),P(h,dst.z)));
  return mn(v,dst.z);
 };return up(P(D(2,3),'1.000003',mn(one(high,low),one(low,high))));
}
const cuts=[16384,18432,24576,32768,49152,65536,131072,262144,524288,1048576,8388608];
console.log(JSON.stringify(cuts.map(k=>[k,ordered(k,k)])));
