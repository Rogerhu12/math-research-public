// All enclosures use pairs of outward-rounded finite binary64 endpoints.
// The only transcendental library values enter proposals subsequently enclosed by arithmetic.
const widen = x => (Math.abs(x)+1)*2**-47;
const lower = x => x-widen(x);
const upper = x => x+widen(x);
const I = (x,y=x) => [x,y];
const neg = a => [-a[1],-a[0]];
const add = (a,b) => [lower(a[0]+b[0]),upper(a[1]+b[1])];
const sub = (a,b) => add(a,neg(b));
function mul(a,b) {
    const v=[a[0]*b[0],a[1]*b[0],a[0]*b[1],a[1]*b[1]];
    return [lower(Math.min(...v)),upper(Math.max(...v))];
}
function div(a,b) {
    if (b[0]<=0 && b[1]>=0) throw Error("A denominator contains zero");
    return mul(a,[lower(1/b[1]),upper(1/b[0])]);
}
function sq(a) {
    const v=mul(a,a);
    if (a[0]<=0 && a[1]>=0) v[0]=0;
    return v;
}
function root(a) {
    if (a[0]<0) throw Error("Negative square root");
    let lo=Math.max(0,lower(Math.sqrt(a[0]))),hi=upper(Math.sqrt(a[1]));
    while(lo>0 && sq(I(lo))[1]>a[0]) lo=Math.max(0,lo-(1+lo)*2**-41);
    while(sq(I(hi))[0]<a[1]) hi+=(1+hi)*2**-41;
    return [lo,hi];
}
const pi=I(3.14159265358978,3.14159265358981);
const rat=(i,n)=>div(I(i),I(n));
const scale=(n,a)=>mul(I(n),a);
const absmax=a=>Math.max(Math.abs(a[0]),Math.abs(a[1]));
const hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])];
const inflate=(a,d)=>add(a,[-d,d]);
function sincos(a) {
    const x=(a[0]+a[1])/2,q=Math.round(x/(Math.PI/2));
    const z=sub(I(x),scale(q/2,pi));
    if (absmax(z)>.8) throw Error("Trigonometric reduction failed");
    const nz2=neg(sq(z));let s=z,c=I(1),vs=z,vc=I(1);
    for(let k=1;k<=6;k++) {
        vs=div(mul(vs,nz2),I(2*k*(2*k+1)));
        vc=div(mul(vc,nz2),I(2*k*(2*k-1)));
        s=add(s,vs);c=add(c,vc);
    }
    // Taylor through 13/12, next nonzero powers 15/14 on |z|<.8.
    const error=upper(1e-11+absmax(sub(a,I(x))));
    s=inflate(s,error);c=inflate(c,error);
    const values=[s,c,neg(s),neg(c)],j=(q%4+4)%4;
    return [values[j],values[(j+1)%4]].map(v=>[Math.max(-1,v[0]),Math.min(1,v[1])]);
}
function removable(y) {
    if(absmax(y)>1) throw Error("Trigonometric tail domain");
    const z2=sq(scale(.5,y)),y2=sq(y);
    function even(t,c) {
        let v=rat(c.at(-1)[0],c.at(-1)[1]);
        for(let j=c.length-2;j>=0;j--) v=add(rat(c[j][0],c[j][1]),mul(t,v));
        return v;
    }
    return [inflate(even(z2,[[1,1],[-1,6],[1,120],[-1,5040]]),1/362880+1e-12),
            inflate(even(y2,[[-1,6],[1,120],[-1,5040],[1,362880]]),1/39916800+1e-12)];
}
const mean=rat(9,10);
function floatMean(c,e) {
    let sum=0;
    for(let j=0;j<128;j++) {
        const t=2*Math.PI*(j+.5)/128;
        sum+=Math.hypot(Math.sin(c+e*Math.cos(2*t)),2*e*Math.sin(2*t));
    }
    return sum/128;
}
export function proposeAngle(e) {
    let lo=.75,hi=1.25;
    for(let i=0;i<48;i++) {const c=(lo+hi)/2;if(floatMean(c,e)<.9)lo=c;else hi=c;}
    return (lo+hi)/2;
}
function angleBox(e,n,table) {
    const center=proposeAngle((e[0]+e[1])/2);
    function integral(c) {
        const range=add(I(c),mul(e,I(-1,1)));
        if(!(range[0]>.5 && range[1]<1.56 && e[0]>=-1e-12 && e[1]<.301))
            throw Error("Invalid chart or derivative bound");
        let sum=I(0);
        for(const [sn,cs] of table) {
            const s=sincos(add(I(c),mul(e,cs)))[0];
            sum=add(sum,root(add(sq(s),sq(scale(2,mul(e,sn))))));
        }
        // V=|(sin(theta),theta')|, |V''|<=|w''|+|w'|^2/min V<13.
        const error=div(scale(13,sq(div(scale(2,pi),I(n)))),I(24))[1];
        return inflate(div(sum,I(n)),error);
    }
    for(const w of [.005,.01,.018,.028]) {
        const c=[center-w,center+w];
        if(integral(c[0])[1]<mean[0] && integral(c[1])[0]>mean[1])return c;
    }
    throw Error("The implicit circumference was not bracketed");
}
function chordRatio(c,e,s,d) {
    const [S,C]=sincos(scale(2,s)),[D,A]=sincos(d);
    const L=scale(-2,mul(e,add(mul(S,A),mul(C,D))));
    const P=scale(-2,mul(e,S)), y=mul(L,D),plus=add(I(1),A);
    const B=scale(-2,mul(e,sub(mul(plus,C),mul(D,S))));
    const theta=add(c,mul(e,C)),[st,ct]=sincos(theta);
    const next=add(theta,y);
    const [ss]=sincos(next),cm=sincos(add(theta,scale(.5,y)))[1];
    const [f,h]=removable(y);
    const first=sub(add(B,mul(mul(mul(mul(sq(L),L),D),plus),h)),mul(ct,ss));
    const num=sub(mul(st,first),mul(mul(mul(mul(P,L),plus),cm),f));
    const angular=add(mul(st,ss),scale(.5,mul(mul(sq(L),plus),sq(f))));
    if(angular[0]<=0)return Infinity;
    return absmax(div(num,mul(root(add(sq(st),sq(P))),angular)));
}
export function certificate({timeCells=40,angleCells=12,deltaCells=32,quadrature=128,limit=2.35}={}) {
    const ceilRatio=lower(limit), table=Array.from({length:quadrature},(_,j)=>
        sincos(mul(pi,rat(4*j+2,quadrature))));
    const phases=[],timeEdge=i=>rat(3*i,10*timeCells);let maximum=0,count=0,depth=0;
    function cell(c,e,s,d,level) {
        const ratio=chordRatio(c,e,s,d);
        if(ratio<ceilRatio){maximum=Math.max(maximum,ratio);count++;depth=Math.max(depth,level);return;}
        if(level>=13) throw Error("Unresolved normal-ball cell "+JSON.stringify({c,e,s,d,ratio}));
        if(s[1]-s[0]>(d[1]-d[0])*.55) {
            const mid=(s[0]+s[1])/2;
            cell(c,e,[s[0],mid],d,level+1);cell(c,e,[mid,s[1]],d,level+1);
        } else {
            const mid=(d[0]+d[1])/2;
            cell(c,e,s,[d[0],mid],level+1);cell(c,e,s,[mid,d[1]],level+1);
        }
    }
    for(let i=0;i<timeCells;i++){
        const e=hull(timeEdge(i),timeEdge(i+1)), c=angleBox(e,quadrature,table);
        phases.push({e,c});
        for(let j=0;j<angleCells;j++)for(let k=0;k<deltaCells;k++){
            const s=mul(pi,hull(rat(j,2*angleCells),rat(j+1,2*angleCells)));
            const d=mul(pi,hull(rat(2*k-deltaCells,deltaCells),rat(2*k+2-deltaCells,deltaCells)));
            cell(c,e,s,d,0);
        }
    }
    const endpoint=angleBox(rat(3,10),quadrature,table);
    const mark=mul(rat(61,50),mul(sincos(endpoint)[0],sincos(rat(3,10))[0]));
    return {spherical_length_over_two_pi:"9/10",e_range:["0","3/10"],rho_range:["49/50","61/50"],
        timeCells,quadrature,leaves:count,subdivision_depth:depth,ratio_upper:maximum,
        internal_radius_lower:div(rat(49,50),I(maximum))[0],endpoint_c: endpoint,
        outer_four_mark_lower:mark[0],phase_boxes:phases};
}
