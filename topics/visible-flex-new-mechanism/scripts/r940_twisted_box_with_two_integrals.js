"use strict";
// Validated continuation for the two integral constraints on a twisted box.
// All elementary interval operations use binary64 with explicit padding.
// No functions of the host libm are trusted for transcendental enclosures.
function requireTrue(v,label) { if (!v) throw Error(label); }
function padded(l,r) {
    requireTrue(l<=r && l>-1e20 && r<1e20,"finite arithmetic");
    const d=(1+Math.max(Math.abs(l),Math.abs(r)))*2**(-48);
    return [l-d,r+d];
}
const point=x=>[x,x], dec=x=>padded(x,x);
const add=([a,b],[c,d])=>padded(a+c,b+d);
const neg=([a,b])=>[-b,-a];
function times([a,b],[c,d]) {
    const u=a*c,v=b*d,w=a*d,z=b*c;
    return padded(Math.min(u,v,w,z),Math.max(u,v,w,z));
}
const sub=(x,y)=>add(x,neg(y));
const div=(x,[a,b])=>{requireTrue(a>0,"denominator");return times(x,padded(1/b,1/a));};
const sq=x=>times(x,x),scale=(t,x)=>times(point(t),x);
const norm=([a,b])=>Math.max(Math.abs(a),Math.abs(b));
const mid=([a,b])=>(a+b)*.5;
function root(x){
    const l=Math.sqrt(x[0])-1e-12,r=Math.sqrt(x[1])+1e-12;
    requireTrue(l>0 && sq(point(l))[1]<x[0] && sq(point(r))[0]>x[1],"root enclosure");
    return [l,r];
}
const pi=[3.14159265358979,3.14159265358980],one=point(1),H=dec(2.54),b=dec(1.01);
const P=scale(4,H),deg=29;
let L=[],T=[],S=[],bin=one,central=one;
for(let j=0;j<=deg;j++){
    const q=point(2*j+1);
    L.push(div(bin,q));T.push(div(point((-1)**j),q));S.push(div(central,q));
    bin=div(scale(1-2*j,bin),point(2*j+2));
    central=div(scale(2*j+1,central),point(2*j+2));
}
function series(c,x){
    requireTrue(norm(x)<.24,"series radius");
    let y=c[deg];for(let j=deg-1;j>=0;j--)y=add(c[j],times(x,y));
    return add(y,[-1e-17,1e-17]);
}
function evaluate(r,a,k){
    const B=add(b,k),R=sq(r);
    function g(x){
        let v=times(R,sq(x));
        return {x,f:root(add(one,v)),I:times(x,series(L,v)),h:times(times(R,x),series(T,v))};
    }
    const A=g(a),Z=g(B),U=g(neg(b));
    const area=add(scale(4,times(a,k)),times(P,add(scale(2,A.I),add(Z.I,U.I))));
    let J=times(scale(2,pi),add(scale(2,a),k)),Ja=scale(4,pi),Jk=scale(2,pi);
    for (const z of [U,Z]) {
        const D=root(add(one,times(R,add(sq(a),sq(z.x)))));
        const t=div(times(R,times(a,z.x)),times(A.f,z.f));
        const angle=add(scale(.5,pi),times(t,series(S,sq(t))));
        J=add(J,times(P,sub(times(D,angle),add(times(z.x,A.h),times(a,z.h)))));
        const v=div(times(R,angle),D);
        Ja=add(Ja,times(P,sub(times(a,v),z.h)));
        if(z===Z)Jk=add(Jk,times(P,sub(times(z.x,v),A.h)));
    }
    return {F:[area,J],M:[[add(scale(4,k),scale(2,times(P,A.f))),add(scale(4,a),times(P,Z.f))],[Ja,Jk]]};
}
const target=evaluate(dec(.19),dec(2.22),dec(1.1)).F;
const dot=(x,y)=>add(times(x[0],y[0]),times(x[1],y[1]));
function inverse(M) {
    const [[a,b],[c,d]]=M.map(v=>v.map(mid));
    const det=a*d-b*c;
    return [[d/det,-b/det],[-c/det,a/det]].map(r=>r.map(point));
}
const residual=v=>v.map((x,i)=>sub(x,target[i]));
function predict(r){
    let u=[2.22,1.10];
    for(let i=0;i<6;i++) {
        const z=evaluate(point(mid(r)),point(u[0]),point(u[1]));
        const y=residual(z.F);
        u=inverse(z.M).map((v,j)=>u[j]-mid(dot(v,y)));
    }
    return u;
}
let maxL=0,maxShift=0,detLo=1e8,da=0,dh=0;
function check(r,u,delta){
    const q=evaluate(r,point(u[0]),point(u[1]));
    const y=residual(q.F),C=inverse(q.M);
    requireTrue(sub(times(C[0][0],C[1][1]),times(C[0][1],C[1][0]))[1]<0,"inverse");
    const box=u.map(z=>add(point(z),[-delta,delta]));
    const M=evaluate(r,box[0],box[1]).M;
    const det=sub(times(M[0][1],M[1][0]),times(M[0][0],M[1][1]));
    requireTrue(det[0]>95,"negative derivative determinant");
    detLo=Math.min(detLo,det[0]);
    for(let i=0;i<2;i++){
        let t=point(0);
        for(let j=0;j<2;j++){
            const a=dot(C[i],[M[0][j],M[1][j]]);
            t=add(t,point(norm(sub(point(i===j?1:0),a))));
        }
        let v=norm(dot(C[i],y));
        maxL=Math.max(maxL,t[1]);maxShift=Math.max(maxShift,v);
        requireTrue(t[1]<.25 && add(point(v),times(t,point(delta)))[1]<delta*.47,"contraction");
    }
    return box;
}
const n=4096,delta=1/128;
let prev;
for(let j=0;j<n;j++){
    const r=div(times(dec(.19),[j,j+1]),point(n)),u=predict(r);
    const [a,k]=check(r,u,delta);
    requireTrue(a[0]>2.21 && a[1]<2.77 && k[0]>.54 && k[1]<1.11,"parameter range");
    requireTrue(times(a,r)[1]<.426,"angle margin");
    if(prev)for(let i=0;i<2;i++)
        requireTrue(norm(sub(point(u[i]),point(prev[i])))<delta/3,"continued");
    if(j===n-1)requireTrue(norm(sub(dec(2.22),point(u[0])))<delta/2 && norm(sub(dec(1.10),point(u[1])))<delta/2,"start");
    prev=u;
}
for(let r of [0,.185,.19]){
    const R=dec(r),u=predict(R),x=check(R,u,1/10000000);
    const j=Math.min(n-1,Math.floor(n*r/.19)),I=div(times(dec(.19),[j,j+1]),point(n));
    requireTrue(I[0]<=R[0] && I[1]>=R[1],"parameter inclusion");
    const v=predict(I);
    requireTrue(x.every((z,i)=>norm(sub(z,point(v[i])))<delta),"point branch");
    console.log("point",r,x);
}
console.log("verified",n,{maxL,maxShift,detLo});
