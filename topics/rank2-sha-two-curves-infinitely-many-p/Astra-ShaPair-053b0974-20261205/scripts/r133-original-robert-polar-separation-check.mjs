// Exact integer certificate for the fixed original polar orbit in supplement 133.
function checkOriginalRobertPolarSeparation(){
const p=120011,d=219;
const m=(x,n=p)=>(x%n+n)%n;
function pow(x,n,M=p){let y=1;for(;n;n=Math.floor(n/2)){if(n%2)y=m(x*y,M);x=m(x*x,M)}return y}
const iv=Array.from({length:p},(_,x)=>x?pow(x,p-2):0);
function add(P,Q){if(!P)return Q;if(!Q)return P;let [x,y]=P,[z,w]=Q;if(x===z&&m(y+w)===0)return null;let b=x===z?m(m(3*x*x-1)*iv[m(2*y)]):m((w-y)*iv[m(z-x)]),h=m(b*b-x-z);return [h,m(b*(x-h)-y)]}
function sc(P,n){let A=null;for(;n;n=Math.floor(n/2)){if(n%2)A=add(A,P);P=add(P,P)}return A}
const P=[7,54608],R=sc(P,4),U=sc(R,219),V=sc(R,137);if(m(P[1]**2-P[0]**3+P[0])||R.join()!=='17070,9821'||U.join()!=='3073,72108'||V.join()!=='109741,7151'||sc(R,30003)||[3,73,137].some(t=>!sc(R,30003/t)))throw Error('wrong point');for(let r=2;r*r<=p;r++)if(!(p%r))throw Error('composite');
function tab(P,n){let a=[null];for(let i=1;i<n;i++)a.push(add(a[i-1],P));return a}
const us=tab(U,137),vs=tab(V,219),leg=Array.from({length:137},(_,n)=>{let h=pow(n,68,137);return h===136?-1:h});
function vi(P,Q){if(!P)return [0,m(-Q[1]*iv[Q[0]])];if(!Q)return [m(P[1]*iv[P[0]]),0];let [x,y]=P,[z,w]=Q,b=iv[m(-x-z)];if(!b)throw Error('coincident');let s=m(-y*b),t=m(w*b),X=m(s*s-t*t-x+z),Y=m(2*s*t),xr=m(s*(x-X)+t*Y-y),yi=m(t*(x-X)-s*Y),di=iv[m(X*X+Y*Y)];if(!di)throw Error('pole');return [m(m(xr*X+yi*Y)*di),m(m(yi*X-xr*Y)*di)]}
let rows=[];for(let c=0;c<d;c++)for(let e=0;e<d;e++){let x2=m(c*c-e*e,d),y2=m(2*c*e,d),x3=m(x2*c-y2*e,d),y3=m(y2*c+x2*e,d);if(!(x2===1&&y2===0||x3===1&&y3===0))continue;let L=us.map(x=>add(x,vs[c])),M=us.map(x=>add(x,vs[e])),x=0,y=0,k=0;for(let a=0;a<137;a++)for(let b=0;b<137;b++){let j=leg[(a*a+b*b)%137];if(!j)continue;k++;let [u,v]=vi(L[a],M[b]);x=m(x+2*j*u);y=m(y+2*j*v)}if(k!==18496)throw Error('term count');rows.push([c,e,x,y])}
const expected=[[1,0,66483,0],[64,0,106425,0],[73,27,62102,113659],[73,192,62102,6352],[74,0,86898,0],[109,99,34705,42728],[109,120,34705,77283],[142,84,68453,89341],[142,135,68453,30670],[145,0,33113,0],[146,27,57909,113659],[146,192,57909,6352],[154,0,44218,0],[187,15,63343,63352],[187,204,63343,56659],[218,0,53528,0]];
if(JSON.stringify(rows)!==JSON.stringify(expected))throw Error("complete polar certificate mismatch");
if(rows.slice(1).some(r=>r[2]===rows[0][2]&&r[3]===rows[0][3]))throw Error("nontrivial stabilizer");
return {prime:p,R,U,V,order:30003,primitiveTermsPerMark:18496,rows,checks:["prime field primality","original rational point and exact odd order","all order-two and order-three stabilizer candidates","all primitive 137 terms at each actual 219 mark","absence of denominator collisions and poles","all 15 nonidentity values distinct from identity"]};}
console.log(JSON.stringify(checkOriginalRobertPolarSeparation(),null,2));
