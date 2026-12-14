"use strict";
// Certified small intervals for the guide of the second longitudinal strip.
// Ordinary binary64. All trig polynomial arguments are in [-1.58,1.58].
const D=1e-11;
const lo=t=>typeof t==="number"?t:t[0], hi=t=>typeof t==="number"?t:t[1];
function span(a,b){
    if(!(a<=b && Math.abs(a)<100 && Math.abs(b)<100)) throw Error("range");
    return [a-D,b+D];
}
function plus(a,b){return span(lo(a)+lo(b),hi(a)+hi(b));}
function sub(a,b){return span(lo(a)-hi(b),hi(a)-lo(b));}
function prod(a,b){
    const z=[lo(a)*lo(b),lo(a)*hi(b),hi(a)*lo(b),hi(a)*hi(b)];
    return span(Math.min(...z),Math.max(...z));
}
function div(a,b){
    if(!(lo(b)>.01)) throw Error("denominator");
    return prod(a,span(1/hi(b),1/lo(b)));
}
function trig(x,k){
    if(Math.abs(x)>1.58) throw Error("angle");
    let t=k?x:1, f=t;
    for(let i=0;i<12;i++){k+=2;t*= -x*x/(k*(k-1));f+=t;}
    return f;
}
function sin(a){return span(trig(lo(a),1),trig(hi(a),1));}
function cos(a){return span(trig(hi(a),0),trig(lo(a),0));}
const m=(...a)=>a.reduce(prod), s=(...a)=>a.reduce(plus), sq=t=>m(t,t);
const T=span(1.5707963267948966,1.5707963267948966);
const h=1.395, R=1.05, x=5.80, b=1.005, w=1.001, K=sub(3.405,m(h,T));
const stats={};
function need(name,t,z){
    if(!(lo(t)>z)) throw Error([name,lo(t),hi(t),z].join(" "));
    stats[name]=Math.min(stats[name]??100,lo(t));
}
function run(q){
    const r=s(1.19,m(.65,sq(q))), Q=sin(q);
    function f(p){
        const S=sin(s(q,p)), C=cos(s(q,p));
        return s(m(-1,K,Q),div(m(h,sub(S,Q)),C),
            m(r,s(m(sub(T,2),C,sin(p)),m(S,sub(cos(p),1)))),
            m(R,S,sub(sin(p),p)));
    }
    need("bracket",f(.5),0);
    let a=0,z=.5;
    for(let j=0;j<24;j++){
        const p=(a+z)/2,y=f(p);
        if(hi(y)<0)a=p;
        else if(lo(y)>0)z=p;
        else{
            a=Math.max(a,p-hi(y)/.30-D);
            z=Math.min(z,p-lo(y)/.30+D);
        }
    }
    const p=span(a,z), S=sin(s(q,p)), C=cos(s(q,p));
    const B=sub(div(h,C),s(r,m(R,p))), A=sub(x,s(K,m(sub(T,1),r),div(h,C)));
    const M=sub(m(sub(x,A),cos(q)),s(m(r,C,cos(p)),
                     m(S,s(m(r,T,sin(p)),m(R,sub(1,cos(p)))))));
    need("A",A,.51);
    need("B",B,.06);
    need("cos",C,.42);
    need("sin",sub(.91,S),0);
    need("first",m(sub(x,A),cos(q)),3.003);
    need("axis",sub(s(M,w),m(sub(w,m(R,S)),sub(1,cos(p)))),3.003);
    need("root",m(sub(M,w),cos(q)),b);
    const tail=m(C,s(B,m(R,p)));
    const U=Math.max(0,hi(sub(m(sub(w,m(R,S)),p),m(B,S))))/
                       Math.min(lo(tail),h-w);
    const V=Math.max(hi(div(S,C)),hi(div(s(m(s(w,m(R,S)),p),m(B,S)),tail)),
                      hi(div(m(r,S,T),s(m(r,C),w))),hi(div(m(x,Q),s(h,w))));
    need("opposite",sub(1,m(U+D,V+D)),.30);
    const d=sub(w,m(r,C)),g=sub(m(.293,d),div(m(r,C),12));
    const L=sub(m(2,sq(S),w,w),m(4,b,d)),J=sub(sq(d),m(4,sq(S),g,w));
    need("side0",L,.06);
    need("side1",s(L,J),.03);
}
const cells=8192;
for(let i=0;i<cells;i++)run(span(.63*i/cells,.63*(i+1)/cells));
for(let i=0;i<1024;i++){
    const t=m(T,span(i/1024,(i+1)/1024)), v=sin(t),u=sub(1,cos(t));
    // Extra padding also covers the tiny overshoot of [0, pi/2].
    const l=lo(v)-D, j=hi(v)+D, k=hi(u)+D;
    const a=.61+1.61*l;
    const b=Math.max(0,2.002-Math.sqrt(2.46*2.46*k*k+.91*.91*j*j));
    const c=Math.max(0,2*1.395-2.46*k);
    need("samecap",a*a+b*b-1e-9,4.06);
    need("othercap",a*a+c*c-1e-9,4.10);
}
console.log(stats);
