// Exact fixed-point bounds throughout two rational charts of midpoint/half-difference angle.
const S=1n<<50n, I=x=>[BigInt(x)*S,BigInt(x)*S], one=I(1),zero=I(0);
const fl=(x,y)=>x>=0n?x/y:-((-x+y-1n)/y),ce=(x,y)=>-fl(-x,y);
const rat=(a,b)=>[fl(BigInt(a)*S,BigInt(b)),ce(BigInt(a)*S,BigInt(b))];
const small=(xs)=>xs.reduce((x,y)=>x<y?x:y),large=(xs)=>xs.reduce((x,y)=>x>y?x:y);
const plus=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],minus=(a,b)=>plus(a,neg(b));
const mul=(a,b)=>{let v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [fl(small(v),S),ce(large(v),S)]};
const sq=(a)=>[a[0]<=0n&&a[1]>=0n?0n:fl(small([a[0]**2n,a[1]**2n]),S),ce(large([a[0]**2n,a[1]**2n]),S)];
const div=(a,b)=>{if(b[0]<=0n)throw Error('denominator sign');return mul(a,[fl(S*S,b[1]),ce(S*S,b[0])])};
const pos=a=>[a[0]>0n?a[0]:0n,a[1]>0n?a[1]:0n];
function isq(x){if(x<2n)return x;let a=1n<<BigInt(Math.ceil(x.toString(2).length/2));while(true){const b=(a+x/a)>>1n;if(b>=a)return a;a=b}}
const rt=a=>[isq(a[0]*S),isq(a[1]*S)+1n];
const q=rat(43,40),q2=sq(q),q3=mul(q2,q),rr=rat(4299,10000),T=rat(3,250),w=plus(one,q2);
const dot=(a,b)=>a.map((x,i)=>mul(x,b[i])).reduce(plus,zero);
const sincos=(a)=>{let v=plus(one,sq(a));return [div(minus(one,sq(a)),v),div(plus(a,a),v)]};
const rot=([x,y],k)=>k===0?[x,y]:k===1?[neg(y),x]:k===2?[neg(x),neg(y)]:[y,neg(x)];
const product=([x,y],[a,b])=>[minus(mul(x,a),mul(y,b)),plus(mul(x,b),mul(y,a))];
function terms(pair){
    let [c,s]=pair;const [c2,s2]=product(pair,pair),[c3,s3]=product(pair,[c2,s2]);
    const X=[minus(mul(q,c),div(mul(q3,c3),I(3))),plus(mul(q,s),div(mul(q3,s3),I(3))),mul(q2,c2)];
    const N=[neg(div(mul(plus(q,q),c),w)),div(mul(plus(q,q),s),w),div(minus(one,q2),w)];
    const V=[div(minus(c,mul(q2,c3)),w),div(plus(s,mul(q2,s3)),w),div(mul(plus(q,q),c2),w)];
    return [X,N,V]
}
function verify(u,v,k){
    if(50n*v[1]<=7n*S)return [1,0n]; // 4atan(.14)<.56, within the proved .58 material-neighbor window
    const M=rot(sincos(u),k),D=sincos(v);
    const [Xa,Na,Sa]=terms(product(M,[D[0],neg(D[1])])),[Xb,Nb,Sb]=terms(product(M,D));
    const chord=Xb.map((x,i)=>minus(x,Xa[i])),norm2=chord.map(sq).reduce(plus,zero);
    if(norm2[0]<=sq(plus(rr,rr))[1])return [0,0n];
    const e=plus(sq(dot(chord,Na)),sq(pos(neg(dot(chord,Sa)))));
    const f=plus(sq(dot(chord,Nb)),sq(pos(dot(chord,Sb))));
    const left=mul(mul(rat(19,120),rr),plus(mul(e,rt(e)),mul(f,rt(f))));
    const B=mul(mul(rat(8,3),sq(q2)),sq(sq(D[1])));
    const right=mul(mul(plus(T,T),B),norm2);
    return left[0]>right[1]?[2,left[0]-right[1]]:[0,0n]
}
function run(){
    let total=0,close=0,direct=0,mind=null,deep=0,pending=0;
    const stack=[0,1,2,3].map(k=>[0n,S,0n,S,k,0]);
    while(stack.length){
        const [a,b,c,d,k,g]=stack.pop();total++;deep=Math.max(deep,g);
        const [ok,slack]=verify([a,b],[c,d],k);
        if(ok===1){close++;continue}if(ok===2){direct++;mind=mind===null||slack<mind?slack:mind;continue}
        if(g>=36){pending++;if(pending<3)console.log('unresolved',a.toString(),b.toString(),c.toString(),d.toString(),k);continue}
        if(g%2===0){const m=(a+b)>>1n;stack.push([a,m,c,d,k,g+1],[m,b,c,d,k,g+1])}
        else{const m=(c+d)>>1n;stack.push([a,b,c,m,k,g+1],[a,b,m,d,k,g+1])}
    }
    if(pending)throw Error('incomplete exact enclosure: '+pending);
    return {total,close,direct,deep,positive_minimum_lattice:mind.toString(),denominator:S.toString(),time:'3/250',unresolved:pending}
}
console.log(JSON.stringify(run()));