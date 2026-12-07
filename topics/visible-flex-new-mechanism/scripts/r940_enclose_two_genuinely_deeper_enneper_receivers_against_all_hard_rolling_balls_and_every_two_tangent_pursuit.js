'use strict';
// Endpoints are signed integer multiples of 2^-70. No transcendental values are used.
const sc=1n<<70n;
function floor(a,b){if(b<=0n)throw Error('den');return a>=0n?a/b:-((-a+b-1n)/b)}
const ceil=(a,b)=>-floor(-a,b),mn=(a,b)=>a<b?a:b,mx=(a,b)=>a>b?a:b;
function rat(a,b=1){a=BigInt(a)*sc;b=BigInt(b);return [floor(a,b),ceil(a,b)]}
function isqrt(n){if(n<0n)throw Error('sqrt');if(n<2n)return n;let v=1n<<BigInt((n.toString(2).length+1)>>1);for(;;){let w=(v+n/v)>>1n;if(w>=v)return v;v=w}}
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
function mul(a,b){let x=a[0]*b[0],y=a[1]*b[0],z=a[0]*b[1],w=a[1]*b[1];return [floor(mn(mn(x,y),mn(z,w)),sc),ceil(mx(mx(x,y),mx(z,w)),sc)]}
function sq(a){let t=mx(a[0]*a[0],a[1]*a[1]);return [a[0]<=0n&&a[1]>=0n?0n:floor(mn(a[0]*a[0],a[1]*a[1]),sc),ceil(t,sc)]}
const rt=a=>[isqrt(mx(0n,a[0])*sc),isqrt(mx(0n,a[1])*sc)+1n];
function inv(a){if(a[0]<=0n)throw Error('inverse');return [floor(sc*sc,a[1]),ceil(sc*sc,a[0])]}
const sum=a=>a.reduce(add,rat(0)),dot=(a,b)=>sum(a.map((v,i)=>mul(v,b[i]))),len=a=>rt(sum(a.map(sq)));
const cut=a=>[mx(0n,a[0]),mx(0n,a[1])],mvec=(c,v)=>v.map(x=>mul(c,x)),vadd=(a,b)=>a.map((x,i)=>add(x,b[i])),vsub=(a,b)=>a.map((x,i)=>sub(x,b[i]));
const cross=(a,b)=>[0,1,2].map(i=>sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3])));
const z=rat(0),one=rat(1),two=rat(2),r=rat(49,100),a=rat(3,25),q=rat(23,20);
const poses=[
 {id:'coaxial',L:[z,z,rat(-27,10)],e:[z,z,one]},
 {id:'offset-and-tilted',L:[rat(3,25),z,rat(-27,10)],e:[rat(-20,101),z,rat(99,101)]},
 {id:'remote-side-and-tilted',L:[rat(9,10),z,rat(-61,25)],e:[rat(-8,17),z,rat(15,17)]}
];
const octs=[[1,0],[0,1],[-1,0],[0,-1]];
function field(p,t,quad){
    const s=t[0]===0n&&t[1]===0n?z:mul(two,mul(t,inv(add(one,sq(t))))),c=mul(sub(one,sq(t)),inv(add(one,sq(t))));
    let co,si;if(quad===0){co=c;si=s}else if(quad===1){co=neg(s);si=c}else if(quad===2){co=neg(c);si=neg(s)}else{co=s;si=neg(c)}
    const p2=sq(p),p3=mul(mul(p,p2),rat(1,3)),c3=mul(co,sub(mul(rat(4),sq(co)),rat(3))),s3=mul(si,sub(rat(3),mul(rat(4),sq(si))));
    const vi=inv(add(one,p2));return [[sub(mul(p,co),mul(p3,c3)),add(mul(p,si),mul(p3,s3)),mul(p2,sub(sq(co),sq(si)))],
      [neg(mul(mul(two,mul(p,co)),vi)),mul(mul(two,mul(p,si)),vi),mul(sub(one,p2),vi)]]
}
function bounds(p,t,quad,pose){
    const [F,N]=field(p,t,quad),D0=vsub(F,pose.L);
    let ball=10n*sc,far=0n,free=-sc,bare=0n;
    for(const i of [-1,0,1]){
        const D=vadd(D0,mvec(mul(r,rat(i)),N)),ez=dot(D,pose.e),eR=len(cross(D,pose.e)),h2=sq(cut(sub(eR,a))),f2=sq(add(eR,a));
        for(const j of [-1,0,1]){
            const vv=sq(add(ez,mul(r,rat(j)))),near=rt(add(h2,vv))[0];
            if((i===0)!==(j===0)||i*j===-1)ball=mn(ball,near-BigInt(Math.abs(i)+Math.abs(j))*r[1]);
            if(!i&&!j)bare=near;
            if(i&&j)free=mx(free,near-4n*r[1]);
            if(i===-1&&j===-1)far=rt(add(f2,vv))[1]+2n*r[1];
        }}
    return [ball,free,bare,far]
}
function certify(pose){
    const target=[rat(1,5)[1],rat(3,50)[1],rat(13,10)[1],rat(121,25)[0]];let hull=[12n*sc,12n*sc,12n*sc,0n],checks=0,leaves=0;
    const todo=octs.map((_,i)=>[[0n,q[1]],[0n,sc],i,0]);
    while(todo.length){
        const [p,t,idx,dep]=todo.pop();const g=bounds(p,t,idx,pose);checks++;
        if(g[0]>target[0]&&g[1]>target[1]&&g[2]>target[2]&&g[3]<target[3]){
            leaves++;for(let i=0;i<3;i++)hull[i]=mn(hull[i],g[i]);hull[3]=mx(hull[3],g[3]);continue}
        if(dep>45)throw Error('target unresolved in '+pose.id+' '+g.map(x=>Number(x)/Number(sc)));
        const dim=dep%2,v=dim?t:p,m=(v[0]+v[1])>>1n;
        for(const v0 of [[v[0],m],[m,v[1]]])todo.push([dim?p:v0,dim?v0:t,idx,dep+1]);
    }
    return {pose:pose.id,checks,leaves,all_four_quadrants:true,integer_bounds:hull.map(String),scale:String(sc),decimal:hull.map(x=>Number(x)/Number(sc))}
}
const pick=typeof process==='undefined'?[]:process.argv.slice(2);const report=poses.filter(p=>pick.length===0||pick.includes(p.id)).map(certify);console.log(JSON.stringify(report,null,2));
