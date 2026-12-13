"use strict";
// Rational checks for the reversed plates on both long radial arms.
// No transcendental functions. Units are 10^(-14) with truncation toward zero.
const W = 100000000000000n, mm = u => BigInt(u)*(W/1000n);
const pi = 314159265358979n;
const b = mm(1005), H = mm(2400), h=H-b, c=H+b, L=mm(6300);
const abs = x => x < 0n ? -x : x;
function trig(x,n){
    let t = n ? x : W, a = t;
    for(let k=1n;k<=15n;k++){
        n+=2n;
        t= -t*x*x/(W*W*n*(n-1n));
        a+=t;
    }
    return a;
}
const sn = x => trig(x,1n), cs = x => trig(x,0n);
const U = sn(mm(1260)), V = cs(mm(1260));
function point(x,y,u,T) {
    const J=[], D=[];
    for(let i=0;i<=36;i++){
        const a=pi*BigInt(i-18)/36n, v=y*cs(a)/W;
        const g=T===undefined?0n:abs(pi/2n-abs(T-a));
        J.push(v+(x-2n*b)*sn(a)/W+g-sn(g));
        D.push(v+(x-c)*sn(a)/W+h*a/W);
    }
    return {x,y,u,J,D};
}
const M=[], F=[], I=[], O=[], meridian=[];
for(let i=0;i<=64;i++){
    const T=pi*BigInt(i<8?i-8:i>56?i-56:0)/16n;
    const x=b+(i<8?0n:i>56?L:L*BigInt(i-8)/48n)+b*sn(T)/W;
    meridian.push(point(x,H+b*cs(T)/W,0n,T));
}
for(let i=0;i<64;i++) M.push([meridian[i],meridian[i+1]]);
function parts(dest,lo,hi,cross){
    for(let x=lo;x<hi;x+=550){
        dest.push([x,Math.min(hi,x+550)].flatMap(t=>cross(mm(t))));
    }
}
parts(F,3415,6595,x=>[0,-800].map(u=>point(x,c,mm(u),0n)));
parts(I,4200,6600,x=>[point(x,h,-mm(800)),point(x,h,mm(61)),point(x,h+mm(2),mm(61))]);
const arc=[[c,0n]];
for(let j=1;j<=12;j++){
    const a=pi*BigInt(2*j-1)/24n, r=W*b/cs(pi/24n);
    arc.push([H+r*cs(a)/W,r*sn(a)/W]);
}
arc.push([h,0n]);
for(let j=0;j<=12;j++)
    parts(O,5900,8310,x=>arc.slice(j,j+2).map(([y,u])=>point(x,y,u)));
function isSlot(row){return row===O || row===I;}
function passes(A,B,slotA,slotB,margin){
    const pairs=[];
    for(const p of A) for(const q of B){
        if(slotA && (p.u<0n || q.u<0n)) continue;
        const d=(p.y+q.y)**2n+p.x*p.x+q.x*q.x+p.u*p.u+q.u*q.u
            +2n*((q.x*p.u+p.x*q.u)*U-(p.x*q.x-p.u*q.u)*V)/W;
        pairs.push([p,q, d-(slotA?(p.u+q.u)**2n:0n)]);
    }
    for(let i=slotA?18:0;i<=36;i++){
        for(let j=Math.max(slotB?18:0,36-i);j<=36;j++){
            let ok=true;
            for(const [p,q,d] of pairs){
                const L=(slotA?p.D:p.J)[i]+(slotB&&i>=18?q.D:q.J)[j]-margin;
                if(L<=0n || L*L<=d){ok=false;break;}
            }
            if(ok) return true;
        }
    }
    return false;
}
const families={M,F,I,O};
const tests={MF:25,FF:17,MI:73,FI:286,MO:63,FO:75,II:204,IO:66,OO:73};
let total=0;
for(const name of Object.keys(tests)){
    const rows=families[name[0]],cols=families[name[1]];
    let n=0;
    for(let i=0;i<rows.length;i++) for(let j=rows===cols?i:0;j<cols.length;j++){
        if(!passes(rows[i],cols[j],isSlot(rows),isSlot(cols),mm(tests[name])))
            throw Error([name,i,j].join(" "));
        n++;
    }
    total+=n;
    console.log(name,n,tests[name]);
}
console.log("total",total);
