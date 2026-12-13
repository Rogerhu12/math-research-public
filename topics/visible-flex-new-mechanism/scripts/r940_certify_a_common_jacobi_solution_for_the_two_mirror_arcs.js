'use strict';
// node r940_certify_a_common_jacobi_solution_for_the_two_mirror_arcs.js
// The controls are generated in groups (strong turn rate, weak turn rate, K).
const control=[3.32031361801182,0.5505451776864602,0.0013356945207338776,2.2493343239303045,0.00008200406115379254,0.0002215417263866161,0.0021547179227296353,0.000053729156878957355,0.00014938490940233473,0.0007451032877972477,0.0011262969154143016,0.00006474949739447705,0.00044598601910352,0.0010626015200441304,0.00004752900058391585,0.00030958225480479616,0.0012715409957741537,0.00003924634681494767,0.0002407521016090415,0.0015619285069371673,0.000036787767441488666,0.0002029816956566299,0.0024450478101339206,0.000036076363307662164,0.0001704427687622508,2.6307734479205704,0.00003596970080611778,0.00008094258876475597,3.4211197919875587,0.00011282475241634761,0.00007951977252051894,3.413016898412566,0.00017979040422345303,0.0007777850791364648,0.13112975715953618,0.0014988241960994762,0.0003602548962708167,0.050358078360496175,0.0007186016300165462,0.002945967996653483,0.20574151585321174,0.005685904589036498,2.356934409120942,1.1514893159765358,0.11759387903497708,0.4728245235912836,3.421991785082188,1.028648713612315,0.753521979199774,3.423141362628175,1.5834206324920501,1.4241944474250001,3.4232839267641313,2.952235280604932,2.6588180710505718,3.423122307130443,5.5115061909400485,1.7584870698872148,3.4226008695393126,3.6719799558923585,0.6883426883491954,3.4177692630073095,1.4318710320278218,0.003422515971682987,0.016933159014289257,0.007094130120432912,0.000887543079930438,0.004390691650889862,0.0018331888613902065,0.0005125899284654154,0.002397043331229681,0.0009973082600837405,0.0005695632338642322,0.0012047051838292213,0.0004994750035085669,0.0009205831797922118,0.0013619134362212238,0.000562683313051279,0.0017025875820413693,0.002804337644994141,0.0011546039169744381,0.38207321842346814,1.0875129400855532,0.44816121348003357,3.4224458762356207,3.4228072010101434,1.4630620792280462,3.2076855192782014,3.423427022498143,1.3928503198726845,3.346746588299978,3.423861959842456,1.377154097667783,3.0556495460620217,3.4239558164627666,1.1705441564810322];
const samples=[[0.410473,-0.8112684,-0.2208536,0.5484452,0.8553228],[0.6422162,-1.2345437,-0.5474131,0.0901326,1.119913],[3.4022158,0.4797353,-0.6912795,-1.1897936,-3.4420663],[0.3225656,-0.3995532,-0.2140101,0.2054841,0.8995513],[1.8879119,-1.3665671,-1.0081763,-0.6738128,-0.3633803],[0.3309204,0,-0.0056553,0.8271749,0],[1.8967867,-0.8995466,-1.4543118,-1.2247353,-0.7567629],[3.54163,0.0161626,-0.0134396,-0.0613251,-3.8826211]];
const piv=[0,1,93,59,82,95,43,54,44];
const {abs,max,min,sqrt}=Math;
const h=.057, H=1.3162, M=1/.292, σ=.9964198531148132;
const target=[1.6594923739995948,2.6735475758875973,1.3936807464639165,.660923125966338,H-.33157077479788855,H-.268686201725716,1.0480462546579634,-.2917310118937403,1.0302249167248771];
function assert(p){if(!p)throw Error('check failed')}
const iv=(x,y=x)=>[x-(abs(x)+1)*4e-16,y+(abs(y)+1)*4e-16],point=x=>iv(x),inside=(x,r)=>iv(x-r,x+r);
const add=([a,b],[c,d])=>iv(a+c,b+d),neg=([a,b])=>[-b,-a],sub=(a,b)=>add(a,neg(b));
const mul=([a,b],[c,d])=>iv(min(a*c,a*d,b*c,b*d),max(a*c,a*d,b*c,b*d));
const inv=([a,b])=>{assert(a>0);return iv(1/b,1/a)};
const sc=(a,x)=>mul(a,point(x)),div=(a,b)=>mul(a,inv(b)),sq=a=>mul(a,a),norm=a=>max(abs(a[0]),abs(a[1])),mid=a=>(a[0]+a[1])/2;
const sum=q=>q.reduce(add),dot=(a,b)=>sum(a.map((x,j)=>mul(x,b[j])));
function poly(x,l){
 assert(norm(x)<.04);
 let f=1;for(let j=1;j<=16+l;j++)f*=j;
 let p=inside(1/f,1e-24);
 for(let i=8;i>0;i--){
  let j=2*i+l;f/=j*(j-1);p=sub(point(1/f),mul(x,p));
 }
 return p
}
function evolve(v,s,w,K,Ht){
 let [a,b,x,y,z,t,j,p,dc,cs,ss,cw,sw]=v,H2=sq(Ht),Q=mul(H2,K),C=poly(Q,0),S=mul(Ht,poly(Q,1)),T=mul(H2,poly(Q,2));
 let J=add(mul(C,j),mul(S,p)),P=sub(mul(C,p),mul(mul(S,K),j)),I=add(mul(S,j),mul(T,p));
 function arc(u,v,n){
  let q=mul(n,Ht),q2=sq(q),c=poly(q2,0),r=poly(q2,1),e=mul(r,q),g=mul(Ht,r),f=mul(mul(Ht,q),poly(q2,2));
  return [sub(mul(u,c),mul(v,e)),add(mul(v,c),mul(u,e)),sub(mul(u,g),mul(v,f)),add(mul(v,g),mul(u,f)),q]
 }
 let [A,B,dx,dz,da]=arc(cs,ss,s),[U,V,dy,dt,db]=arc(cw,sw,w);
 return [add(a,da),add(b,db),add(x,dx),add(y,dy),add(z,dz),add(t,dt),J,P,add(dc,mul(I,sub(w,s))),A,B,U,V]
}
function initialState(σbox){return [...Array(7).fill(point(0)),σbox,point(0),point(1),point(0),point(1),point(0)]}
function eq(ctrl){
 let v=initialState(point(σ));
 for(let i=0;i<ctrl.length;i+=3)v=evolve(v,ctrl[i],ctrl[i+1],ctrl[i+2],point(h));
 return v.slice(0,9).map((t,i)=>sub(t,point(target[i])))
}
function matrixInverse(A){
 let n=A.length,X=A.map((r,i)=>[...r,...r.map((_,j)=>+(i===j))]);
 for(let i=0;i<n;i++){
  let j=i;for(let k=i+1;k<n;k++)if(abs(X[k][i])>abs(X[j][i]))j=k;
  [X[i],X[j]]=[X[j],X[i]];
  let d=X[i][i];X[i]=X[i].map(x=>x/d);
  for(let k=0;k<n;k++)if(k!==i){let d=X[k][i];X[k]=X[k].map((x,j)=>x-d*X[i][j])}
 }
 return X.map(q=>q.slice(n).map(point))
}
function linear(){
 const dh=1e-5,e=eq(control.map(point)),f=max(...e.map(norm));
 let J=piv.map(i=>{
  let c=control.map(point);
  function evalAt(t){c[i]=add(point(control[i]),point(t));return eq(c)}
  let a=evalAt(dh),b=evalAt(-dh);return b.map((x,j)=>sc(sub(a[j],x),50000))
 });
 let Y=matrixInverse(J.map((q,j)=>J.map(r=>mid(r[j]))));
 let E=max(...Y.map((r,i)=>J.reduce((v,c,j)=>v+norm(sub(dot(r,c),point(+(i===j)))),0)));
 const A=max(...Y.map(r=>r.reduce((s,x)=>s+norm(x),0)));
 return {f,A,E}
}

// Exact integer side tests for every supporting triple of the two nominal hulls.
function halfspaces(t){
 let V=samples.flatMap(([z,a,b,x,y])=>[1,-1].map(s=>[z,s*(t?-b:a),s*(t?x:y)].map(c=>BigInt(Math.round(c*1e7)))));
 const sub=(x,y)=>x.map((v,k)=>v-y[k]),dot=(x,y)=>x.reduce((v,q,i)=>v+q*y[i],0n);
 let faces=[];
 for(let i=0;i<V.length;i++)for(let j=0;j<i;j++)for(let k=0;k<j;k++){
  let a=sub(V[j],V[i]),b=sub(V[k],V[i]),n=a.map((_,m)=>a[(m+1)%3]*b[(m+2)%3]-a[(m+2)%3]*b[(m+1)%3]);
  if(dot(n,n)===0n)continue;
  let C=dot(n,V[i]),D=V.map(q=>dot(n,q)-C),left=D.some(v=>v<0n),right=D.some(v=>v>0n);
  assert(left||right);
  if(left&&right)continue;
  let z=(left?1:-1)/sqrt(Number(dot(n,n)));
  faces.push([...n.map(v=>Number(v)*z),Number(C)*z/1e7]);
 }
 return faces
}
function pressure(v,t,k){
 let n=v[10+2*t],c=v[9+2*t],r=v[2+t],h=v[4+t],j=sc(v[6],1/σ),p=sc(v[7],1/σ);
 let W=add(mul(mul(j,k),n),mul(p,c)),U=sub(mul(p,n),mul(mul(j,k),c)),G=sub(sub(j,mul(W,r)),mul(U,h));
 let x=sub(r,sc(n,.292)),z=sub(sub(point(H),h),sc(c,.292)),R2=add(sq(x),sq(z));
 return {r:R2[1],V:[W,U,G]}
}
function verify(){
 const {f,A,E}=linear();assert(f<3e-12&&A<1140&&E<.001);
 let facets=[0,1].map(halfspaces),m=1e4,rad=0,jlo=1,jhi=0,total=0,ends=[];
 const row=control.map((x,i)=>piv.includes(i)?inside(x,.00004):point(x));
 const fixed=control.map(point);
 let v=initialState(point(σ)),steps=512,goal=.292;
 function check(V,t){
  for(let q of facets[t]){
   let s=q[3]-1e-11;
   for(let i=0;i<3;i++)s-=q[i]*V[i][+(q[i]>0)];
   m=min(m,s)
  }
 }
 for(let i=0;i<control.length;i+=3){
  let [s,w,K]=fixed.slice(i,i+3),[a,b,c]=row.slice(i,i+3),ks=div(K,s),kw=div(K,w);
  for(let j=0;j<2;j++){
   let n=j?b:a,k=j?kw:ks;
   assert(n[0]>0&&n[1]<M-1e-6&&c[0]>0&&div(c,n)[1]<M-1e-6);
   assert(norm(sub(div(c,n),k))<1.65*.00004);
  }
  total+=h*K[1];
  for(let r=0;r<=steps;r++){
   let u=evolve(v,s,w,K,point(h*r/steps));
   if(i||r)jlo=min(jlo,u[6][0]);jhi=max(jhi,u[6][1]);
   for(let t=0;t<2;t++){
    let z=pressure(u,t,t?kw:ks);check(z.V,t);rad=max(rad,z.r)
   }
  }
  v=evolve(v,s,w,K,point(h));
 }
 for(let t=0;t<2;t++)check(pressure(v,t,t?iv(.26038,.26041):iv(3.13005,3.13013)).V,t);
 assert(total<1.265&&jlo>.0001&&jhi<1.08&&sqrt(rad)<1.16146);
 return {f,A,E,m,R:sqrt(rad),total,jlo,jhi,facets:facets.map(q=>q.length)}
}
const result=verify();
assert(result.m>.00425);
console.log(JSON.stringify(result));
