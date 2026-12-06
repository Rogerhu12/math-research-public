// Exact reductions of the two fixed Haar coefficients in R109.
// All products in this certificate are exact integers below 2^53.
// Coordinates are affine on y^2=x^3-x and null denotes the origin.
"use strict";

function make(p,ii) {
  function mod(x){return ((x%p)+p)%p}
  function div(a,b){return mod(mod(a)*inv(b))}
  function inv(a){let r=p,s=mod(a),u=0,v=1;while(s){const k=Math.floor(r/s);[r,s]=[s,r-k*s];[u,v]=[v,u-k*v]}if(r!==1)throw Error("inverse 0");return mod(u)}
  function pow(a,n){let v=1;for(a=mod(a);n;n=Math.floor(n/2),a=mod(a*a))if(n%2)v=mod(v*a);return v}
  function root(a){a=mod(a);if(a===0)return 0;if(pow(a,(p-1)/2)!==1)return null;let s=0,q=p-1;while(q%2===0){s++;q/=2}
  let z=2;while(pow(z,(p-1)/2)===1)z++;let m=s,c=pow(z,q),t=pow(a,q),r=pow(a,(q+1)/2);
  while(t!==1){let j=1,v=mod(t*t);while(v!==1){v=mod(v*v);j++}let b=pow(c,2**(m-j-1));m=j;c=mod(b*b);t=mod(t*c);r=mod(r*b)}return Math.min(r,p-r)}
  function neg(P){return P?[P[0],mod(-P[1])]:null}
  function CM(P){return P?[mod(-P[0]),mod(ii*P[1])]:null}
  function add(P,Q,needSlope=false){if(!P||!Q)return needSlope?[P||Q,0]:(P||Q);
  const [x,y]=P,[u,v]=Q;if(x===u&&mod(y+v)===0)return needSlope?[null,null]:null;
  const m=x===u?div(3*mod(x*x)-1,2*y):div(v-y,u-x);
  const X=mod(m*m-x-u),Y=mod(m*(x-X)-y);return needSlope?[[X,Y],m]:[X,Y]}
  function times(n,P){if(n<0)return times(-n,neg(P));let s=null;for(;n;n=Math.floor(n/2),P=add(P,P))if(n%2)s=add(s,P);return s}
  function gauss(a,b,P){return add(times(a,P),times(b,CM(P)))}
  function list(n,P){const v=[null];for(let k=1;k<n;k++)v.push(add(v[k-1],P));return v}
  function primitiveU(P,n){if(n===2)return 0;let V=P,S=0;const bits=(n-1).toString(2);for(const c of bits.slice(1)){
    let [R,d]=add(V,V,true);if(d===null)throw Error("U collision double");S=mod(2*S+d);V=R;
    if(c==='1'){[R,d]=add(V,P,true);if(d===null)throw Error("U collision add");S=mod(S+d);V=R}}
    if(!V||V[0]!==P[0]||mod(P[1]+V[1])!==0)throw Error("U order");return div(-S,n)}
  function h(P){if(!P)return 1;const s=mod(P[0]*P[0]),t=mod(3*mod(s*s));return div(t+1,t-6*s-1)}
  function vel(P){return div(P[1],P[0])}
  function w(T){return div(3*mod(T[1]*mod(1-T[0]*T[0])),16)}
  return {mod,div,pow,root,neg,CM,add,times,gauss,list,primitiveU,h,w,vel}
}
function mark(d,p) {
  let M={137:1644,219:3504}[d]; const pff=make(p,M); // ±M is a square root of -1
  const {mod,div,root,add,CM,times,gauss,list,primitiveU,vel,h,w}=pff;
  let G,X;
  for(let x=2;x<p;x++){const y=root(x*mod(x*x)-x);if(y==null)continue;let P=[x,y];if(times(M,P))throw Error("group exponent");
  // M/(4d) followed by multiplication by 4 / bar((1+i)^3)=-1+i.
  let T=times(M/(4*d),P),g=gauss(-1,1,T);if(times(2, times(d,g))==null)continue;
  let Z=gauss(-2,-2,g); // bar((1+i)^3)=-2-2i
  const a=list(d,Z),b=list(d,CM(Z));
  const distinct=new Set();for (let r of a)for(let s of b)distinct.add(JSON.stringify(add(r,s)));
  if(distinct.size!==d*d)continue;G=g;X=[x,y];break}
  let ticks=null;for(let x=2;x<p;x++){let y=root(x*mod(x*x)-x);if(y==null)continue;let t=times(M/3,[x,y]);if(!t)continue;let D=[];
  for(let a=0;a<3;a++)for(let b=0;b<3;b++)if(a||b) D.push(gauss(a,b,t));
  if(new Set(D.map(t=>JSON.stringify(t))).size===8){ticks=D;break}}
  const hz=ticks.map(T=>[T,mod(w(T)*primitiveU(T,3))]);let oldzero=0,first=0,second=0,tot=0;
  const Z=gauss(-2,-2,G), a=list(d,Z),b=list(d,CM(Z));const T0=[0,0],ord=4*d;
  function chi(x){let r=1;for(const l of d===137?[137]:[3,73]){
    let e=(x%l+l)%l;if(!e)return 0;let v=1;for(let t=(l-1)/2;t;t=Math.floor(t/2),e=e*e%l)if(t%2)v=v*e%l;r*=v===1?1:-1}return r}
  for(let j=0;j<d;j++)for(let k=0;k<d;k++){
    const n=1-2*j+2*k, m=-2*j-2*k, gamma=chi(n*n+m*m);if(!gamma)continue;
    const Y=add(G,add(a[j],b[k])),Y0=add(Y,T0);
    let uy=primitiveU(Y,ord),uy0=primitiveU(Y0,ord);const original=vel(Y);oldzero=mod(oldzero+gamma*original);tot++;
    const v1=mod(h(Y)*uy)-mod(h(Y0)*uy0);second=mod(second+gamma*v1);
    let v2=0;for(const [T,wt]of hz)v2=mod(v2+wt*vel(add(Y,pff.neg(T))));
    first=mod(first-gamma*v2);
  }
  return {d,p,M,X,G,hzsum:mod(hz.reduce((a,v)=>a+v[1],0)),oldzero,tot,first,second,mean:mod(first+second)}
}

function isPrime(n) {
  for (let i=2;i*i<=n;i++) if(n%i===0) return false;
  return n>1;
}
for (const [d,p,expected] of [[137,2702737,1093082],[219,12278017,8667447]]) {
  if(!isPrime(p)) throw Error("reduction characteristic");
  const result=mark(d,p);
  if(result.M*result.M+1!==p || result.hzsum!==1 ||
     result.oldzero!==0 || result.mean!==expected) throw Error("Haar coefficient");
  console.log(result);
}
