// A rational jet witness. All arithmetic in F_10007 is exact in JS Number.
const p=10007, n=4, size=(n+1)**2;
const mod=x=>((x%p)+p)%p;
function pow(a,k){let v=1;while(k){if(k%2)v=mod(v*a);a=mod(a*a);k=Math.floor(k/2);}return v}
const div=(a,b)=>{if(!mod(b))throw Error("zero denominator");return mod(mod(a)*pow(mod(b),p-2))};
const zero=()=>Array(size).fill(0), idx=(a,b)=>a*(n+1)+b;
function co(x){let r=zero();r[0]=mod(x);return r}
const add=(a,b)=>a.map((v,i)=>mod(v+b[i])), neg=a=>a.map(v=>mod(-v));
const sub=(a,b)=>add(a,neg(b)), sc=(a,b)=>a.map(v=>mod(v*b));
function mul(a,b){let r=zero();for(let i=0;i<=n;i++)for(let j=0;j<=n-i;j++)for(let k=0;k<=n-i-j;k++)for(let l=0;l<=n-i-j-k;l++){let q=idx(i+k,j+l);r[q]=mod(r[q]+a[idx(i,j)]*b[idx(k,l)]);}return r}
function inv(a){let ia=div(1,a[0]),r=co(1),b=sub(co(1),sc(a,ia)),z=co(1);
    for(let i=1;i<=n;i++){z=mul(z,b);r=add(r,z)}return sc(r,ia)}
function d(a,axis){let r=zero();for(let i=0;i<=n;i++)for(let j=0;j<=n-i;j++){let k=axis?j:i;if(k)r[idx(i-(axis===0),j-(axis===1))]=mod(k*a[idx(i,j)])}return r}
function ip(a,b){return a.map((v,i)=>mul(v,b[i])).reduce(add)}
function cross(a,b){return [0,1,2].map(i=>sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3])))}
let x=co(div(16,125)),z=co(div(12,125));x[idx(1,0)]=1;z[idx(0,1)]=1;
const x2=mul(x,x),z2=mul(z,z),rho0=div(4,25),d2=add(x2,z2);
let rr=sub(sc(d2,div(1,rho0*rho0)),co(1)),term=co(1),rrc=co(1),bin=1;
for(let k=1;k<=n;k++){bin=mod(bin*div(3-2*k,2*k));term=mul(term,rr);rrc=add(rrc,sc(term,bin))}
const rad=sc(rrc,rho0);if(mul(rad,rad).some((v,i)=>v!==d2[i]))throw Error("radius series");
const t=sc(sub(rad,co(div(1,10))),div(50,7)),tt=mul(t,t),t3=mul(tt,t);
const cut=sub(co(1),mul(t3,add(co(10),add(sc(t,-15),sc(tt,6)))));
const F=[sub(x,sc(mul(x,sub(x2,sc(z2,3))),div(1,7500))),
         mul(cut,add(co(div(-13,10000)),sc(sub(x2,z2),div(1,50)))),
         add(z,sc(mul(z,sub(sc(x2,3),z2)),div(1,7500)))];
const du=F.map(a=>d(a,0)),dv=F.map(a=>d(a,1)),N=cross(du,dv);
const E=ip(du,du),V=ip(dv,dv),U=ip(du,dv);
const det=sub(mul(E,V),mul(U,U)),idet=inv(det);
const L=ip(N,du.map(a=>d(a,0))),M=ip(N,du.map(a=>d(a,1))),Z=ip(N,dv.map(a=>d(a,1)));
const K=mul(sub(mul(L,Z),mul(M,M)),mul(idet,idet)),Ku=d(K,0),Kv=d(K,1);
const Q=mul(idet,add(mul(V,mul(Ku,Ku)),add(sc(mul(U,mul(Ku,Kv)),-2),mul(E,mul(Kv,Kv)))));
const Qu=d(Q,0)[0],Qv=d(Q,1)[0],res=mod(Ku[0]*Qv-Kv[0]*Qu);
if(!res)throw Error('no obstruction');
const record={prime:p,rho:rho0,metricDet:det[0],K:K[0],Ku:Ku[0],Kv:Kv[0],gradK2:Q[0],Qu,Qv,wedge:res};
console.log(JSON.stringify(record));
