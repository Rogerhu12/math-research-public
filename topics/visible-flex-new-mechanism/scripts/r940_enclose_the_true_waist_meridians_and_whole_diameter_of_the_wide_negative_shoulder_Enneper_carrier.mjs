// Directed arithmetic for the actual nominal waist and the two unperturbed mirror axes.
// Intervals are pairs of BigInt multiples of 10^-13.
const Q=10000000000000n;
const R=(a,b=1)=>{let x=BigInt(a)*Q,y=BigInt(b);return [fl(x,y),-fl(-x,y)]};
function fl(a,b){if(b<0n)return fl(-a,-b);let q=a/b,r=a%b;return r<0n?q-1n:q}
const min=(...a)=>a.reduce((x,y)=>x<y?x:y),max=(...a)=>a.reduce((x,y)=>x>y?x:y);
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
function mul(a,b){let t=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [fl(min(...t),Q),-fl(-max(...t),Q)]}
function div(a,b){if(b[0]<=0n)throw Error("positive divisor");let c=[fl(Q*Q,b[1]),-fl(-Q*Q,b[0])];return mul(a,c)}
const C=q=>[q,q],zero=R(0),one=R(1),sqr=a=>[a[0]<=0n&&a[1]>=0n?0n:fl(min(a[0]*a[0],a[1]*a[1]),Q),-fl(-max(a[0]*a[0],a[1]*a[1]),Q)];
function pow(a,k){let r=one;for(let i=0;i<k;i++)r=mul(r,a);return r}
function isqrt(a){if(a<0n)throw Error("negative radicand");if(a<2n)return a;let u=1n<<BigInt((a.toString(2).length+1)>>1);for(;;){let v=(u+a/u)>>1n;if(v>=u)return u;u=v}}
const rt=a=>[isqrt(a[0]*Q),isqrt(a[1]*Q)+1n];
const hyp=(...a)=>rt(a.reduce((x,y)=>add(x,sqr(y)),zero));
function trig(t,sine){if(t[0]<0n||t[1]>16n*Q/10n)throw Error("trig range");
    let y=sine?t:one,out=y;
    for(let k=1;k<=8;k++){let j=sine?2*k+1:2*k;y=div(mul(y,sqr(t)),R(j*(j-1)));out=k%2?sub(out,y):add(out,y)}
    // 1.6^18/18! < 10^-12; 10^-10 covers sine and cosine.
    return add(out,[-1000n,1000n])}
const pi=[31415926535897n,31415926535899n],halfpi=div(pi,R(2));
const small=R(31,3000),turn=R(12,100);
const end=sub(halfpi,small),h=sub(end,mul(turn,R(301,600)));
function theta(t){return mul(mul(h,t),sub(one,mul(R(8,100),pow(sub(one,sqr(t)),6))))}
function axis(){let sx=zero,sz=zero,N=2048;
    for(let i=0;i<N;i++){
        const l=theta(R(i,N)),r=theta(R(i+1,N));
        sx=add(sx,[trig(l,1)[0],trig(r,1)[1]]);
        sz=add(sz,[trig(r,0)[0],trig(l,0)[1]])}
    sx=mul(div(h,R(N)),sx);sz=mul(div(h,R(N)),sz);
    sx=add(add(sx,mul(turn,[trig(h,1)[0],trig(end,1)[1]])),mul(R(300),trig(small,1)));
    sz=add(add(sz,mul(turn,[trig(end,0)[0],trig(h,0)[1]])),mul(R(300),sub(one,trig(small,0))));
    return [sx,sz]}
const H=R(1081,1000),radius=R(94,100),eta=R(35,100),B=R(53,100),d=R(4,100),den=R(98,100);
const clamp=u=>[max(0n,min(Q,u[0])),max(0n,min(Q,u[1]))],positive=u=>[max(0n,u[0]),max(0n,u[1])];
function PrimPoint(x){let t=clamp(x);return add(mul(pow(t,4),add(R(5,2),mul(t,add(R(-3),t)))),positive(sub(x,one)))}
function monotone(fn,x){return [fn(C(x[0]))[0],fn(C(x[1]))[1]]}
const ip=x=>monotone(PrimPoint,x);
function sp(x){let t=clamp(x);return monotone(v=>mul(pow(v,3),add(R(10),mul(v,add(R(-15),mul(R(6),v))))),t)}
function march(t,L){
    let back=div(sub(one,t),d);
    let a=sub(one,div(mul(d,ip(div(t,d))),den));
    let ap=neg(div(sp(div(t,d)),den));
    let y=add(H,div(mul(mul(L,d),sub(ip(div(one,d)),ip(back))),den));
    let yp=div(mul(L,sp(back)),den);
    let z=positive(sub(y,H));
    function Wpoint(x){let u=clamp(div(x,d)),tail=positive(sub(x,d));
        return mul(B,add(mul(sqr(d),mul(pow(u,5),add(R(1,2),mul(u,add(R(-1,2),div(u,R(7))))))),
                       add(mul(mul(R(1,2),d),tail),mul(R(1,2),sqr(tail)))))}
    let w=monotone(Wpoint,z),wp=mul(mul(B,d),ip(div(z,d)));
    return {a,ap,y,yp,w,wp}}
const [A,b]=axis(),ax=sub(A,radius),bz=sub(b,radius);
function price(L,N=2048){
    let total=[zero,zero],mx=0n;
    for(let j=0;j<N;j++){let t=[R(j,N)[0],R(j+1,N)[1]],p=march(t,L);
        let rx=add(mul(ax,p.a),mul(eta,p.w)),rz=add(mul(bz,p.a),p.w);
        mx=max(mx,hyp(rx,rz,p.y)[1]);
        for(let k=0;k<2;k++){let xx=k?bz:ax,e=k?one:eta;total[k]=add(total[k],hyp(add(mul(xx,p.ap),mul(e,mul(p.wp,p.yp))),p.yp))}}
    let top=march(one,L).w,base=add(H,mul(radius,halfpi));
    let ls=add(base,add(div(total[0],R(N)),mul(eta,top))),lw=add(base,add(div(total[1],R(N)),top));
    return {D:mul(R(2),add(radius,[0n,mx])),delta:sub(lw,ls),ls,lw}}
const dec=x=>x.map(i=>Number(i)/Number(Q));
const low=price(R(21,10)),high=price(R(23,10));
const moved=mul(R(123,100000),add(high.ls,high.lw));
const lowMoved=mul(R(123,100000),add(low.ls,low.lw));
const result={A:dec(A),b:dec(b),at210:dec(low.delta),at230:dec(high.delta),
    transformedLo:dec(add(low.delta,[-lowMoved[1],lowMoved[1]])),
    transformedHi:dec(add(high.delta,[-moved[1],moved[1]])),
    diameter230:dec(high.D),lengths230:[dec(high.ls),dec(high.lw)]};
if(result.transformedLo[1]>=0||result.transformedHi[0]<=0||result.diameter230[1]>9.26)throw Error(JSON.stringify(result));

const sqsum=mul(R(435,100),add(sqr(R(3,100)),add(mul(R(2*21875,10000),div(pow(R(3,100),3),mul(R(3),R(15,1000)))),mul(R(8),div(pow(R(3,100),4),mul(R(12),sqr(R(15,1000))))))));
const dd=mul(R(435,100),div(pow(R(3,100),4),R(12)));
const Djoin=add(high.D,add(R(6,100),mul(R(2),dd)));
Object.assign(result,{join_support_YY:dec(sqsum),join_support:dec(dd),new_bare_D_bound:dec(Djoin)});
const B0=R(466,100),A0=R(1,25000),C0=div(sqr(A0),R(3)),P0=div(R(1875,1000),R(1919,1000)),Q0=div(R(578,100),sqr(R(1919,1000)));
const m0=add(mul(C0,pow(B0,3)),mul(A0,sqr(B0)));
const u0=add(mul(C0,add(mul(R(3),sqr(B0)),mul(P0,pow(B0,3)))),mul(A0,add(mul(R(2),B0),mul(P0,sqr(B0)))));
const v0=add(mul(C0,add(mul(R(6),B0),add(mul(mul(R(6),P0),sqr(B0)),mul(Q0,pow(B0,3))))),mul(A0,add(R(2),add(mul(mul(R(4),P0),B0),mul(Q0,sqr(B0))))));
const deformation=(r,u,v)=>div(mul(r,sqr(sub(one,u))),add(one,add(u,mul(r,v))));
const rnew=deformation(deformation(radius,u0,v0),R(148,1000000),R(1449,1000000));
const dnew=add(Djoin,mul(R(2),add(m0,R(2,100000))));
Object.assign(result,{actual_r_final:dec(rnew),initial_D_bound:dec(dnew),ambient_u:dec(u0),ambient_v:dec(v0),ambient_displacement:dec(m0)});
if(rnew[0]<9329000000000n||dnew[1]>93160000000000n)throw Error('new actual D/r');
console.log(JSON.stringify(result));