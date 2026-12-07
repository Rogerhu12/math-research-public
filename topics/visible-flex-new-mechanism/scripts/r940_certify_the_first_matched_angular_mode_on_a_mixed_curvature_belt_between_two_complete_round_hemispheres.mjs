// Exact dyadic interval arithmetic for the two complete hemisphere boundary traces.
// Run with Node. Printed endpoints are integer multiples of 1e-8, rounded outward.
const Q=1n<<160n;
function fl(a,b){if(b<0n)return fl(-a,-b);return a<0n?-((-a+b-1n)/b):a/b}
function ce(a,b){return -fl(-a,b)}
function mn(a,b){return a<b?a:b}
function mx(a,b){return a>b?a:b}
function F(a,b=1){a=BigInt(a);b=BigInt(b);return [fl(a*Q,b),ce(a*Q,b)]}
const Z=F(0),O=F(1),PI=[fl(3141592653589793238462643383279n*Q,10n**30n),ce(3141592653589793238462643383280n*Q,10n**30n)];
function add(a,b){return [a[0]+b[0],a[1]+b[1]]}
function neg(a){return [-a[1],-a[0]]}
function mul(a,b){let t=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [fl(t.reduce(mn),Q),ce(t.reduce(mx),Q)]}
function inv(a){if(a[0]<=0n&&a[1]>=0n)throw Error('zero divisor');return [fl(Q*Q,a[1]),ce(Q*Q,a[0])]}
function sum(...a){return a.reduce(add,Z)}
function prod(...a){return a.reduce(mul,O)}
function hull(a,b){return [mn(a[0],b[0]),mx(a[1],b[1])]}
function inside(a,b){return b[0]<=a[0]&&a[1]<=b[1]}
function mag(a){return mx(-a[0],a[1])}
function enlarge(a,e){return [a[0]-e,a[1]+e]}
const fact=Array.from({length:50},(_,i)=>1n);
for(let i=1;i<50;i++)fact[i]=fact[i-1]*BigInt(i);
const inverseFact=fact.map(a=>F(1,a));
function sincos(a){
    const mid=(a[0]+a[1])/2n,r=mx(a[1]-mid,mid-a[0]),x=[mid,mid];
    if(mag(x)>4n*Q)throw Error('Taylor domain');
    const q=neg(mul(x,x));
    // Two Horner polynomials. Taylor remainders are at most 4^46/46!.
    let s=Z,c=Z;
    for(let i=22;i>=0;i--){s=add(inverseFact[2*i+1],mul(q,s));c=add(inverseFact[2*i],mul(q,c))}
    const rem=ce(Q*(4n**46n),fact[46]);
    return [enlarge(mul(x,s),r+rem),enlarge(c,r+rem)];
}
// Dual numbers carry the derivative with respect to the physical half-length.
function con(x){return [x,Z]}
function plus(a,b){return [add(a[0],b[0]),add(a[1],b[1])]}
function minus(a){return [neg(a[0]),neg(a[1])]}
function times(a,b){return [mul(a[0],b[0]),add(mul(a[0],b[1]),mul(a[1],b[0]))]}
function rec(a){let v=inv(a[0]);return [v,neg(prod(v,v,a[1]))]}
function dsincos(a){let [s,c]=sincos(a[0]);return [[s,mul(c,a[1])],[c,neg(mul(s,a[1]))]]}
const D1=con(O),D2=con(F(2)),DP=con(PI);
function pdt(...a){return a.reduce(times,D1)}
function sm(...a){return a.reduce(plus,con(Z))}
function table(n){
    let rows=[];for(let j=0;j<n;j++){
        let t=mul(PI,F(j,n)),tt=mul(PI,[F(j,n)[0],F(j+1,n)[1]]);
        rows.push([sincos(t),sincos(tt)]);
    }return rows;
}
function prep(L,m,sc){
    const [s,c]=sc.map(con), beta=pdt(L,s,rec(DP)),[sb,cb]=dsincos(beta),sec=rec(cb);
    const pt=minus(times(L,sb)),bt=times(L,c),ptt=minus(pdt(L,cb,bt)),a0=pdt(m,L,c,sec,sec);
    const a0t=times(pdt(m,L,sec,sec),sm(minus(pdt(DP,s)),pdt(D2,c,sb,sec,bt)));
    const b0=pdt(m,L,cb),b0t=minus(pdt(m,L,sb,bt));
    return {pt,ptt,a0,a0t,b0,b0t};
}
function rhs(x,k,second){
    const [p,u,v]=x,i=rec(p),a=times(k.a0,p),b=pdt(k.b0,i,i);
    if(!second)return [k.pt,times(a,v),times(b,u)];
    let at=sm(times(k.a0t,p),times(k.a0,k.pt)),bt=sm(pdt(k.b0t,i,i),minus(pdt(D2,b,i,k.pt)));
    return [k.ptt,sm(times(at,v),pdt(a,b,u)),sm(times(bt,u),pdt(b,a,v))];
}
function axpy(x,w,f){return x.map((q,j)=>q.map((v,k)=>add(v,mul(w,f[j][k]))))}
function run(m,l0,l1,n,grid){
    const h=F(1,n),hh=F(1,2*n*n),slab=[0n,h[1]],L=[[F(l0,1000)[0],F(l1,1000)[1]],O];
    const md=con(F(m));let y=[D1,D1,D1],largest=0;
    for(let j=0;j<n;j++){
        let first=prep(L,md,grid[j][0]),whole=prep(L,md,grid[j][1]);
        let f=rhs(y,first,false),x=y.map((q,k)=>q.map((v,i)=>enlarge(v,ce(2n*h[1]*(Q+mag(f[k][i])),Q))));
        let ok=false;
        for(let k=0;k<6;k++){
            let next=axpy(y,slab,rhs(x,whole,false));
            if(next.every((q,j)=>q.every((v,i)=>inside(v,x[j][i])))){ok=true;largest=Math.max(largest,k);break}
            x=x.map((q,j)=>q.map((v,i)=>enlarge(hull(v,next[j][i]),h[1]/10n+2n)));
        }
        if(!ok)throw Error('whole interval failed');
        y=axpy(axpy(y,h,f),hh,rhs(x,whole,true));
    }
    return y;
}
function decimal(a){return [Number(fl(a[0]*100000000n,Q))/1e8,Number(ce(a[1]*100000000n,Q))/1e8]}
function verifyPi(){
    function atanInv(d){
        const q=F(1,d),sq=mul(q,q);let p=q,a=Z;
        for(let j=0;j<64;j++){a=add(a,mul(j%2?neg(p):p,F(1,2*j+1)));p=mul(p,sq)}
        return enlarge(a,mag(mul(p,F(1,129))));
    }
    const enclosure=add(mul(F(16),atanInv(5)),neg(mul(F(4),atanInv(239))));
    if(!inside(enclosure,PI))throw Error('Machin enclosure');
}
function check(){
    verifyPi();
    const n=512,t=table(n);
    let lines=[];
    for(let l of [600,620]){
        let y=run(3,l,l,n,t);
        if(l===600?y[1][0][0]<=0n:y[1][0][1]>=0n)throw Error('missing endpoint sign');
        lines.push({l:[l,l],u:decimal(y[1][0]),du:decimal(y[1][1])});
    }
    let da=null,ca=null;
    for(let lo=600;lo<620;lo+=2){
        let y=run(3,lo,lo+2,n,t);
        da=da?hull(da,y[1][1]):y[1][1];ca=ca?hull(ca,y[2][0]):y[2][0];
    }
    if(da[1]>=0n||ca[0]<=0n)throw Error('missing transverse zero');
    console.log(JSON.stringify({n,lines,du:decimal(da),v:decimal(ca)}));
}
check();
