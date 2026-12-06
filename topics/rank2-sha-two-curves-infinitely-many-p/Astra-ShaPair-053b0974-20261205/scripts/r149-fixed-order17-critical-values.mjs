import assert from 'node:assert/strict';
const q=7806809,n=548,norm=137;
const mod=(a,m=q)=>((a%m)+m)%m;
function pow(a,e,m=q){let r=1;for(;e>0;e=Math.floor(e/2),a=a*a%m)if(e%2)r=r*a%m;return r}
const inv=a=>{assert.notEqual(a,0);let r=q,s=a,u=0,v=1;while(s){const k=Math.floor(r/s);[r,s]=[s,r-k*s];[u,v]=[v,u-k*v]}return mod(u)};
for(let d=2;d*d<=q;d++)assert.notEqual(q%d,0);
assert.equal(q,547**2+2740**2);assert.equal(q%17,1);
function genRoot(order){for(let g=2;g<q;g++){const y=pow(g,(q-1)/order);if(y!==1&&(order!==4||y*y%q===q-1))return y;}throw Error('root missing')}
const i=genRoot(4),zeta=genRoot(17);
function sqrt(a){if(!a)return 0;if(pow(a,(q-1)/2)!==1)return null;let e=q-1,s=0;while(!(e%2)){e/=2;s++}let z=2;while(pow(z,(q-1)/2)===1)z++;let y=pow(z,e),r=pow(a,(e+1)/2),t=pow(a,e);while(t!==1){let k=1,tt=t*t%q;while(tt!==1){tt=tt*tt%q;k++}const b=pow(y,2**(s-k-1));r=r*b%q;y=b*b%q;t=t*y%q;s=k}return r}
const neg=P=>P&&[P[0],mod(-P[1])];const rot=P=>P&&[mod(-P[0]),P[1]*i%q];
function plus(P,Q){if(!P)return[Q,0];if(!Q)return[P,0];const [x,y]=P,[u,v]=Q;if(x===u&&mod(y+v)===0)return[null,0];const m=x===u?mod(3*(x*x%q)-1)*inv(mod(2*y))%q:mod(v-y)*inv(mod(u-x))%q;const z=mod(m*m-x-u);return[[z,mod(m*mod(x-z)-y)],m]}
function mul(a,P){if(a<0)return neg(mul(-a,P));let Q=null;for(;a;a=Math.floor(a/2),P=plus(P,P)[0])if(a%2)Q=plus(Q,P)[0];return Q}
const cm=(a,b,P)=>plus(mul(a,P),mul(b,rot(P)))[0];
function genT(){for(let x=2;x<1000;x++){const y=sqrt(mod((x*x%q)*x-x));if(y===null)continue;for(const s of [5,-5]){const T=cm(-1,s,[x,y]);if(T&&mul(n,T)===null&&cm(274,-274,T)&&cm(44,16,T)&&cm(44,-16,T))return T}}throw Error('generator missing')}
const T=genT();
function torsionU(P){let Q=P,b=0;for(const bit of (n-1).toString(2).slice(1)){let m;[Q,m]=plus(Q,Q);assert.ok(Q);b=mod(2*b+m);if(bit==='1'){[Q,m]=plus(Q,P);assert.ok(Q);b=mod(b+m)}}assert.deepEqual(Q,neg(P));return mod(-b*inv(n))}
function multiples(P){const out=[null];for(let a=1;a<n;a++)out.push(plus(out[a-1],P)[0]);return out}
const X=multiples(T),Y=multiples(rot(T));const logs=Array(norm).fill(-1);for(let j=0,v=1;j<136;j++,v=3*v%137){assert.equal(logs[v],-1);logs[v]=j}
const ga=Array(17).fill(0),gb=Array(17).fill(0);let count=0;
for(let a=1;a<n;a+=2)for(let b=0;b<n;b+=2){if((a+b)%4!==1)continue;const j=logs[mod(a+37*b,137)],k=logs[mod(a-37*b,137)];if(j<0||k<0)continue;const t=mod(j-k,17),eps=(j+k)%2?-1:1,P=plus(X[a],Y[b])[0],v=torsionU(P);ga[t]=mod(ga[t]+v);gb[t]=mod(gb[t]+eps*v);count++}
const evalAt=(c,k)=>c.reduce((s,x,a)=>mod(s+x*pow(zeta,k*a%17)),0);const out={prime:q,i,zeta,T,count,E1:[],E137:[]};for(let k=1;k<=16;k++){out.E1.push(evalAt(ga,k));out.E137.push(evalAt(gb,k))}
assert.deepEqual([i,zeta,T],[3125573,1358620,[3414301,6384875]]);assert.equal(count,2*136**2);assert.deepEqual(out.E1,[3142689,7005125,1551322,7130591,2843308,1917863,7503328,1197949,4525884,5312619,6367343,7290191,6016788,3215744,2365547,1558474]);assert.deepEqual(out.E137,[6844754,6974379,3520546,5344491,2753246,1492858,7783547,2453987,232143,1965313,5154842,2405957,1617097,698328,2690263,1142035]);assert.ok([...out.E1,...out.E137].every(x=>x!==0));console.log(JSON.stringify(out));
