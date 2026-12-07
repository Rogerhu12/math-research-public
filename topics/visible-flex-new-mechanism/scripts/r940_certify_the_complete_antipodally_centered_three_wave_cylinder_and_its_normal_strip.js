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

function get(n,i,L,a,slab){
    const t=mul(PI,[F(i,n)[0],F(slab?i+1:i,n)[1]]),[s,c]=sincos(t);
    const half=F(1,2),s2=mul(s,s),h=sum(prod(half,s,add(O,c)),prod(a,s2,s));
    const g=sum(prod(half,c,add(O,c)),neg(mul(half,s2)),prod(F(3),a,s2,c));
    const g1=sum(neg(prod(half,s,add(O,mul(F(4),c)))),
        prod(F(3),a,s,add(prod(F(2),c,c),neg(s2))));
    const [sb,cb]=sincos(prod(L,h,inv(PI))),sec=inv(cb),bx=mul(L,g);
    const C=prod(F(3),L,g,sec,sec),D=prod(F(3),L,cb);
    const Cx=prod(F(3),L,sec,sec,sum(mul(PI,g1),prod(F(2),g,sb,sec,bx)));
    return {C,D,Cx,Dx:neg(prod(F(3),L,sb,bx)),p:neg(mul(L,sb)),pp:neg(prod(L,cb,bx)),z:mul(L,cb),zz:neg(prod(L,sb,bx)),sb,cb,g};
}
function ode(y,k,second){
    const [P,U,W]=y,i=inv(P),a=mul(k.C,P),b=prod(k.D,i,i);
    if(!second)return [k.p,mul(a,W),mul(b,U),k.z];
    const ax=add(mul(k.Cx,P),mul(k.C,k.p)),bx=add(prod(k.Dx,i,i),neg(prod(F(2),b,i,k.p)));
    return [k.pp,add(mul(ax,W),prod(a,b,U)),add(mul(bx,U),prod(b,a,W)),k.zz];
}
function step(x,h,d){return x.map((xi,k)=>add(xi,mul(h,d[k])))}
function shoulder(n,L,a){
    const h=F(1,n),hh=F(1,2*n*n),hs=[0n,h[1]];
    const boxes=[];let y=[O,O,O,Z];
    for(let i=0;i<n;i++){
        const k=get(n,i,L,a,false),K=get(n,i,L,a,true),f=ode(y,k,false);
        let Y=y.map((p,j)=>enlarge(p,ce(2n*h[1]*(Q+mag(f[j])),Q)));
        let enclosed=false;
        for(let it=0;it<6;it++){
            const test=step(y,hs,ode(Y,K,false));
            if(test.every((v,j)=>inside(v,Y[j]))){enclosed=true;break}
            Y=Y.map((v,j)=>enlarge(hull(v,test[j]),h[1]/10n+2n));
        }
        if(!enclosed)throw Error('Picard inclusion');
        boxes.push({P:Y[0],Z:Y[3],sb:K.sb,cb:K.cb,g:K.g});
        y=step(step(y,h,f),hh,ode(Y,K,true));
    }
    return {y,boxes};
}

function initial(){
    verifyPi();const A=shoulder(2048,F(19,20),F(3,2)),[P,U,W,Zn]=A.y;
    const ell=neg(prod(F(2,3),P,P,W,inv(U))),half=sum(O,Zn,mul(F(1,2),ell)),D=mul(F(2),half);
    let minSupport=mn(Q,P[0]),maxCurvature=mx(Q,inv(P)[1]),maxNorm=0n;
    for(const t of A.boxes){
        const z=sum(mul(F(1,2),ell),Zn,neg(t.Z));
        minSupport=mn(minSupport,add(mul(t.P,t.cb),neg(mul(z,t.sb)))[0]);
        maxCurvature=mx(maxCurvature,mx(mag(t.g),mag(mul(t.cb,inv(t.P)))));
        maxNorm=mx(maxNorm,add(mul(t.P,t.P),mul(z,z))[1]);
    }
    if(maxNorm>=mul(half,half)[0]||ell[0]<=0n)throw Error('closed reference');
    return {P,U,W,ell,D,minSupport,maxCurvature};
}
function isqrt(n){
    if(n<0n)throw Error('negative square root');
    if(n<2n)return n;
    let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));
    for(;;){let y=(x+n/x)/2n;if(y>=x)return x;x=y}
}
function sq(a){if(a[0]<=0n&&a[1]>=0n)return [0n,ce(mag(a)*mag(a),Q)];return mul(a,a)}
function root(a){return [isqrt(Q*a[0]),isqrt(Q*a[1])+1n]}
function dot(a,b){return sum(...a.map((x,i)=>mul(x,b[i])))}
function cross(a,b){return [[1,2],[2,0],[0,1]].map(([i,j])=>add(mul(a[i],b[j]),neg(mul(a[j],b[i]))))}
function matrixColumns(a){return a[0].map((_,i)=>a.map(t=>t[i]))}
function slice(p,lo,hi){return [F(lo,p)[0],F(hi,p)[1]]}
function jetTrig(x){
    const [s0,c0]=sincos(x[0]),s=[s0],c=[c0];
    for(let i=1;i<4;i++){
        let v=Z,w=Z;for(let j=1;j<=i;j++){
            v=add(v,prod(F(j),x[j],c[i-j]));w=add(w,prod(F(j),x[j],s[i-j]));
        }
        s.push(mul(F(1,i),v));c.push(neg(mul(F(1,i),w)));
    }return [s,c];
}
function jetMul(a,b){return a.map((_,i)=>sum(...a.slice(0,i+1).map((v,j)=>mul(v,b[i-j]))))}

function price(i,N,H,ref){
    const {P,ell}=ref,quarter=mul(F(1,2),PI),t=mul(quarter,slice(N/4,i%(N/4),i%(N/4)+1));
    let [s,c]=sincos(t);const j=Math.floor(4*i/N);
    if(j===1)[s,c]=[c,neg(s)];else if(j===2)[s,c]=[neg(s),neg(c)];else if(j===3)[s,c]=[neg(c),s];
    const sb=[s,mul(F(3),c),prod(F(-9,2),s),prod(F(-27,6),c)];
    const h=sb.map(v=>prod(F(-3),H,v,inv(P))),a2=jetMul(h,h).map(neg);a2[0]=add(O,neg(sq(h[0])));
    const rad=[root(a2[0])];
    for(let i=1;i<4;i++){
        let correction=Z;for(let j=1;j<i;j++)correction=add(correction,mul(rad[j],rad[i-j]));
        rad.push(prod(add(a2[i],neg(correction)),F(1,2),inv(rad[0])));
    }
    const [sT,cT]=[[Z,O,Z,F(-1,6)],[O,Z,F(-1,2),Z]];
    const [T,T1,D2,D3]=matrixColumns([jetMul(rad,sT).map(neg),jetMul(rad,cT),h]);
    const T2=D2.map(v=>mul(F(2),v)),T3=D3.map(v=>mul(F(6),v));
    const norm2=sum(...T1.map(sq)),norm=root(norm2),iv=inv(norm);
    const det=dot(cross(T,T1),T2),dp=dot(cross(T,T1),T3);
    const q=prod(det,iv,iv,iv);
    const qp=mul(inv(P),sum(prod(dp,iv,iv,iv),neg(prod(F(3),q,dot(T1,T2),inv(norm2)))));
    const span=mul(F(1,2),ell),J=add(O,neg(mul([-span[1],span[1]],qp))),k=mul(norm,inv(P));
    if(J[0]<=0n)return {J,K:null,q,a:rad[0]};
    return {J,K:prod(k,add(O,sq(q)),inv(J)),q,a:rad[0]};
}
function all(){
    const ref=initial(),N=1024,rows=[];let kk=0n,jj=Q,qq=0n,aa=Q;
    for(let y=0;y<32;y+=1){
        const H=slice(1000,y,y+1);
        for(let i=0;i<N;i++){
            const v=price(i,N,H,ref);
            kk=mx(kk,v.K?v.K[1]:100n*Q);jj=mn(jj,v.J[0]);qq=mx(qq,mag(v.q));aa=mn(aa,v.a[0]);
        }
        if([20,22,24,26,28,30,32].includes(y+1)){
            // For |theta1-theta2|>=1.65, projection on the middle angular
            // tangent gives the lower chord 2 p a_min sin(.825). The two
            // endpoint ruling shifts cost at most ell sqrt(1+qmax^2).
            const sine=sincos(F(33,40))[0],far=add(prod(F(2),ref.P,[aa,aa],sine),neg(mul(ref.ell,root(add(O,sq([qq,qq]))))));
            const du=add(mul(ref.P,F(33,20)),mul(ref.ell,[qq,qq])),near=root(add(sq(du),sq(ref.ell)));
            rows.push({H:(y+1)/1000,J:decimal([jj,jj]),B:decimal([kk,kk]),q:decimal([qq,qq]),a:decimal([aa,aa]),
                farChord:decimal(far),nearLength:decimal(near),nearProduct:decimal(mul(near,[kk,kk]))});
        }
    }
    const {P,U,W,ell,D,minSupport,maxCurvature}=ref;
    const ok=rows.find(q=>q.H===.028);
    if(ok.B[1]>2.58||ok.J[0]<.9059||ok.farChord[0]<.9919||ok.nearProduct[1]>3.281||minSupport<=F(41,100)[1]||maxCurvature>=F(100,41)[0]||D[1]>=F(384,100)[0])throw Error('reference or whole-strip gate');
    return {P:decimal(P),U:decimal(U),W:decimal(W),ell:decimal(ell),D:decimal(D),
       initialSupport:decimal([minSupport,minSupport]),initialB:decimal([maxCurvature,maxCurvature]),rows};
}
console.log(JSON.stringify(all()));
