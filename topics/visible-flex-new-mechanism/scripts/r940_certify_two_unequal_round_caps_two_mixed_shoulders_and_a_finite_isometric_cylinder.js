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
    const C=prod(F(2),L,g,sec,sec),D=prod(F(2),L,cb);
    const Cx=prod(F(2),L,sec,sec,sum(mul(PI,g1),prod(F(2),g,sb,sec,bx)));
    return {C,D,Cx,Dx:neg(prod(F(2),L,sb,bx)),p:neg(mul(L,sb)),pp:neg(prod(L,cb,bx)),z:mul(L,cb),zz:neg(prod(L,sb,bx)),sb,cb,g};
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
function solve(n){
    verifyPi();
    const A=shoulder(n,F(6,5),F(4,5)),B=shoulder(n,F(9,20),Z);
    const [P,U,W,Zn]=A.y,[p,u,w,Zs]=B.y,R=mul(P,inv(p));
    const ell=neg(prod(F(1,2),P,P,add(mul(W,inv(U)),prod(w,inv(R),inv(u)))));
    const up=add(Zn,O),dn=mul(R,add(Zs,O)),offset=mul(F(1,2),add(up,neg(dn)));
    const D=sum(up,dn,ell),half=mul(F(1,2),D);
    let minSupport=P[0],maxCurvature=mx(Q,inv(R)[1]),maxNorm2=0n;
    for(const [S,sgn,scale,Ztotal] of [[A,1,O,Zn],[B,-1,R,Zs]]){
        for(const {P:radius,Z:z,sb,cb,g} of S.boxes){
            const rad=mul(scale,radius),zz=add(mul(F(sgn),sum(mul(F(1,2),ell),mul(scale,add(Ztotal,neg(z))))),neg(offset));
            const support=sum(mul(rad,cb),prod(F(-sgn),zz,sb));
            minSupport=mn(minSupport,support[0]);
            maxCurvature=mx(maxCurvature,mx(mag(mul(g,inv(scale))),mag(mul(cb,inv(rad)))));
            maxNorm2=mx(maxNorm2,add(mul(rad,rad),mul(zz,zz))[1]);
        }
    }
    const capNorth=sum(mul(F(1,2),ell),Zn,neg(offset)),capSouth=sum(mul(F(1,2),ell),mul(R,Zs),offset);
    if(capNorth[0]<=0n||capSouth[0]<=0n||maxNorm2>=mul(half,half)[0])throw Error('pole diameter bound');
    minSupport=mn(minSupport,mn(Q,R[0]));
    maxCurvature=mx(maxCurvature,inv(P)[1]);
    if(minSupport<=F(3,5)[1]||maxCurvature>=F(5,3)[0]||D[1]>=F(7,2)[0]||ell[0]<=0n)throw Error('certificate failed');
    return {north:A.y.map(decimal),south:B.y.map(decimal),southScale:decimal(R),length:decimal(ell),diameter:decimal(D),minSupport:decimal([minSupport,minSupport]),maxCurvature:decimal([maxCurvature,maxCurvature]),n};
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
function price(bin,N,A,saturated=false){
    // sin(2 theta) has a complete period across this angular half-turn.
    const m=2,k=bin%N,quarter=mul(F(1,2),PI),t=mul(quarter,slice(N/4,k%(N/4),k%(N/4)+1));
    let [s,c]=sincos(t);
    const j=Math.floor(4*k/N);
    if(j===1)[s,c]=[c,neg(s)];else if(j===2)[s,c]=[neg(s),neg(c)];else if(j===3)[s,c]=[neg(c),s];
    const P=slice(100000000,70651531,70651782),U=slice(100000000,-100485702,-100423056),W=slice(100000000,413286610,413407064);
    const sj=[s,mul(F(m),c),prod(F(-m*m,2),s),prod(F(-(m**3),6),c)];
    const zd=prod(F(m),A,U,inv(P)),h=sj.map(v=>mul(zd,v)),radSq=jetMul(h,h).map(neg);
    radSq[0]=add(O,neg(sq(h[0])));
    const rad=[root(radSq[0])];
    for(let i=1;i<4;i++){
        let correction=Z;for(let j=1;j<i;j++)correction=add(correction,mul(rad[j],rad[i-j]));
        rad.push(prod(add(radSq[i],neg(correction)),F(1,2),inv(rad[0])));
    }
    const leak=F(1,64), gain=saturated?prod(A,sq(leak),inv(add(sq(leak),sq(A)))):A;
    const d=sj.map(v=>prod(F(-3),gain,W,v));d[1]=add(d[1],O);
    const [sd,cd]=jetTrig(d);
    const [T,T1,D2,D3]=matrixColumns([jetMul(rad,sd).map(neg),jetMul(rad,cd),h]);
    const T2=D2.map(v=>mul(F(2),v)),T3=D3.map(v=>mul(F(6),v));
    const norm2=sum(...T1.map(sq)),norm=root(norm2),invv=inv(norm);
    const det=dot(cross(T,T1),T2),detp=dot(cross(T,T1),T3);
    const q=prod(det,invv,invv,invv);
    const qp=mul(inv(P),sum(prod(detp,invv,invv,invv),neg(prod(F(3),q,dot(T1,T2),inv(norm2)))));
    const ell=[0n,F(27240748,100000000)[1]],J=add(O,neg(mul(ell,qp)));
    const kappa=mul(norm,inv(P));
    const peak=J[0]>0?prod(kappa,add(O,sq(q)),inv(J)):null;
    return {J,peak,kappa,Jexit:add(O,neg(mul(slice(100000000,27145260,27240748),qp)))};
}
function trial(A,n=2048,saturated=false){
    let minJ=10n*Q,maxK=0n,minBare=10n*Q,maxBare=0n,end='';
    try{
        for(let i=0;i<n;i++){
          const v=price(i,n,A,saturated);minJ=mn(minJ,v.J[0]);minBare=mn(minBare,v.kappa[0]);maxBare=mx(maxBare,v.kappa[1]);
          if(v.peak)maxK=mx(maxK,v.peak[1]);else end='singular enclosure';
        }
        return {A:decimal(A),J:decimal([minJ,minJ]),K:end||decimal([maxK,maxK]),boundaryK:decimal([minBare,maxBare])};
    }catch(e){return {A:decimal(A),error:String(e)}}
}

function all(){
  const continuous=[];
  for(const limit of [4,8,12,16]){
    let mJ=10n*Q,MK=0n;
    for(let k=0;k<limit;k++){
      const v=trial(slice(1000,k,k+1),1024);
      if(typeof(v.K)==='string'||v.error)throw Error(JSON.stringify(v));
      mJ=mn(mJ,F(Math.round(1e8*v.J[0]),100000000)[0]);MK=mx(MK,F(Math.round(1e8*v.K[1]),100000000)[1]);
    }
    continuous.push({amplitude:[0,limit/1000],J:decimal([mJ,mJ]),K:decimal([MK,MK])});
  }
  const focal=[];
  for(const al of [20,30,40,60]){
    let best=10n*Q,bi=-1;const n=4096;
    for(let i=0;i<n;i+=8){const v=price(i,n,F(al,1000));if(v.Jexit[1]<best){best=v.Jexit[1];bi=i}}
    focal.push({amplitude:al/1000,bin:bi,n,upperJexit:decimal([best,best])});
  }
  const damped=[];let minj=10,maxk=0;for(let k=0;k<60;k++){const v=trial(slice(1000,k,k+1),512,true);if(v.error||typeof(v.K)==='string')throw Error(JSON.stringify(v));minj=Math.min(minj,v.J[0]);maxk=Math.max(maxk,v.K[1]);if([15,29,44,59].includes(k))damped.push({amax:(k+1)/1000,minj,maxk})}return {initial:solve(2048),continuous,focal,damped};
}
console.log(JSON.stringify(all()));
