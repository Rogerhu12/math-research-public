"use strict";
const fs=require("node:fs"),opt=JSON.parse(fs.readFileSync(process.argv[2],"utf8"));
const {valuesOnly,box,scalar,minus,plus,times,scale,sym,interval,bd,axisRef,root,divided,trig,St,oneJet}=require(process.cwd()+"/"+opt.deps[3]);
const {abs,min,max,sqrt}=Math;


// A bilinear patch is recorded by its four endpoint jets and an error.
// At interior ruling cuts we use the untapered circle plus an explicit
// positional / normal slack. On a planar connector both slacks vanish.
const sq=A=>times(A,A);
function onCircle(a,b,h){
    if(h===0)return a;
    if(h===1)return b;
    const q=a.q,L=minus(b.s,a.s),l=scale(L,h),s=plus(a.s,l);
    if(!a.k)return {s,T:a.T,V:a.V,N:a.N,x:a.x.map((v,i)=>plus(v,times(l,a.T[i]))),
        q:plus(scale(q,1-h),scale(b.q,h))};
    const p=plus(oneJet,sq(q)),r=times(a.k,l),z=times(sq(r),p);
    const c=trig(z),sinc=trig(z,St),u=divided(times(l,minus(sinc,oneJet)),p);
    const w=scale(times(times(l,r),sq(trig(scale(z,.25),St))),-.5);
    const P=a.T.map((v,i)=>plus(v,times(q,a.V[i])));
    const N=P.map((v,i)=>plus(times(c,a.N[i]),times(v,times(r,sinc))));
    const x=a.x.map((v,i)=>plus(plus(v,times(l,a.T[i])),plus(times(u,P[i]),times(w,a.N[i]))));
    return {s,q,T:a.T,V:a.V,N,x,smoothed:true};
}
function endVertices(p,flip,S){
    let z=[];
    for(let v of [-.24,.24]){
        let x=p.x.map((a,i)=>plus(a,scale(minus(p.V[i],times(p.q,p.T[i])),v)));
        let s=minus(p.s,scale(p.q,v)),N=p.N;
        if(flip){
            s=minus(scale(S,2),s);
            x=x.map((a,i)=>i===2?a:scale(a,-1)); N=N.map((a,i)=>i===2?a:scale(a,-1));
        }
        let r=0,n=0;
        for(let a of x)r+=a[1];for(let a of N)n+=a[1];
        if(r>=1||n>=1||s[1]>=1||sym(s)>=30||!x.every(a=>sym(a)<30)||!N.every(a=>sym(a)<2))throw Error("vertex range");
        z.push({x:x.map(a=>a[0]),N:N.map(a=>a[0]),s:s[0],sr:s[1],r:r+(p.smoothed?.00057:0),n:n+(p.smoothed?.00078:0)});
    }
    return z;
}
function partition(nodes,d,flip,h=0,k=1,depth=0){
    let a=nodes[d],b=nodes[d+1],S=nodes.at(-1).s;
    let A=endVertices(onCircle(a,b,h),flip,S),B=endVertices(onCircle(a,b,k),flip,S);
    let v=A.concat(B),u=[0,0,0],n=[0,0,0],lo=100,hi=-100;
    for(let e of v){
        for(let i=0;i<3;i++){u[i]+=e.x[i]*.25;n[i]+=e.N[i]*.25}
        lo=min(lo,e.s-e.sr);hi=max(hi,e.s+e.sr);
    }
    let l=sym(minus(b.s,a.s))*(k-h);
    let xerr=a.k?1.078*l*l/8:0;
    let nerr=a.k?1.078**2*l*l/8+.00156:0;
    let label=flip?37-d:d,child=null;
    return {u,n,v,lo,hi,label,xerr,nerr,h,k,depth,l,
        split(){return child??= [partition(nodes,d,flip,h,(h+k)/2,depth+1),partition(nodes,d,flip,(h+k)/2,k,depth+1)]}};
}
function patches(nodes){
    return Array.from({length:38},(_,i)=>partition(nodes,i<19?i:37-i,i>=19));
}
function dot(a,b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]}
function unit(x){
    let y=x.map(t=>t*(.9999999999/max(.00000001,sqrt(dot(x,x)))));
    if(!(dot(y,y)<.99999999999))throw Error("direction");
    return y;
}
function delta(a,b,h=0,k=0){
    return [0,1,2].map(i=>a.u[i]-b.u[i]+h*a.n[i]-k*b.n[i]);
}
function pairScore(a,b,h,k,R){
    let w=unit(delta(b,a,k,h)),s=a.xerr+b.xerr+a.nerr*abs(h)+b.nerr*abs(k)+R;
    let low=100,hi=0,top=10;
    for(let x of a.v){
        let dx=dot(w,x.x)+h*dot(w,x.N)+x.r+abs(h)*x.n;
        for(let y of b.v){
            let z=dot(w,y.x)+k*dot(w,y.N)-y.r-abs(k)*y.n-dx-s;
            low=min(low,z);
            let g=y.s+y.sr-x.s+x.sr-2.809999;
            if(g>0)top=min(top,(z-.000004)/g);
            else if(z<.000004)hi=max(hi,(z-.000004)/g);
        }
    }
    if(low>.00001)return low;
    if(hi>=top||hi>=10)return low;
    let m=(hi+top)/2,check=100;
    for(let x of a.v)for(let y of b.v){
        let z=dot(w,y.x)+k*dot(w,y.N)-y.r-abs(k)*y.n-dot(w,x.x)-h*dot(w,x.N)-x.r-abs(h)*x.n-s;
        check=min(check,z-m*(y.s+y.sr-x.s+x.sr-2.809999));
    }
    return max(check,low);
}
function gap(a,b,R){
    if(b.hi-a.lo<2.809999)return 2;
    if(a.lo>b.hi+1e-6)throw Error("patch order");
    let c=pairScore(a,b,0,0,2*R);
    if(c>.000001)return c;
    let u=min(pairScore(a,b,R,0,R),pairScore(a,b,-R,0,R),pairScore(a,b,0,R,R),pairScore(a,b,0,-R,R));
    return max(c,u);
}


function plateScore(a,h,k,R){
    let s=axisRef.sa[0],c=axisRef.ca[0],x=axisRef.x[0];
    if(!(axisRef.sa[1]<1e-8&&axisRef.ca[1]<1e-8&&axisRef.x[1]<1e-8))throw Error("frame");
    let minX=100,maxX=-100,minY=100,maxY=-100;
    let p=[];
    for(let e of a.v){
        let X=e.x[0]+h*e.N[0]-x,H=e.x[2]+h*e.N[2];
        let a0=X*c+H*s,b0=X*s-H*c-k;
        p.push([a0,b0,e.r+abs(h)*e.n]);
        minX=min(minX,a0);maxX=max(maxX,a0);
        minY=min(minY,b0);maxY=max(maxY,b0);
    }
    let best=-100;
    function test(x,y){
        let d=unit([max(0,x),y,0]),low=100;
        for(let v of p)low=min(low,d[0]*v[0]+d[1]*v[1]-v[2]);
        best=max(best,low-R-a.xerr-a.nerr*abs(h));
    }
    test(minX+maxX,minY+maxY);
    if(best<.00002)test(max(0,minX),max(0,minY)+min(0,maxY));
    if(best<.00002)for(let e of p)test(e[0],e[1]);
    return best;
}
function checkPlate(a,R){
    let c=plateScore(a,0,0,2*R);
    if(c>.00001)return c;
    return max(c,min(plateScore(a,-R,0,R),plateScore(a,R,0,R),plateScore(a,0,-R,R),plateScore(a,0,R,R)));
}
function control(p,q,rad,R,maxDepth=3){
    let t=box(null,p,q,rad);
    valuesOnly();
    let P=patches(t.nodes),depth=0,loPlate=100,loPair=100,plate=null,pair=null;
    function wings(a){
        let value=checkPlate(a,R);
        if(value<=.00001&&a.depth<maxDepth){for(let b of a.split())wings(b);return}
        depth=max(depth,a.depth);
        if(!Number.isFinite(value))throw Error("plate score");
        if(value<loPlate){loPlate=value;plate=[a.label,a.h,a.k]}
    }
    function strip(a,b){
        let value=gap(a,b,R);
        if(value<=.00001){
            if((a.l>=b.l||b.depth>=maxDepth)&&a.depth<maxDepth){for(let x of a.split())strip(x,b);return}
            if(b.depth<maxDepth){for(let x of b.split())strip(a,x);return}
        }
        depth=max(depth,a.depth,b.depth);
        if(!Number.isFinite(value))throw Error("strip score");
        if(value<loPair){loPair=value;pair=[a.label,b.label,a.h,a.k,b.h,b.k]}
    }
    for(let j=0;j<P.length;j++){
        let b=P[j];
        if(!(b.hi-b.lo<2.809999))throw Error("single");
        if(j>=2&&j<=35)wings(b);
        for(let i=0;i<j;i++){
            let a=P[i];
            if(!(a.hi-b.lo<2.809999))throw Error("reverse");
            if(b.hi-a.lo>=2.809999)strip(a,b);
        }
    }
    return {depth,loPlate,loPair,plate,pair};
}


function main(){
    const {stats,rad,S}=JSON.parse(fs.readFileSync(opt.sources[0].input,"utf8"));
    if(stats.fail||S.length!==stats.count+1||rad!==.000003)throw Error("closure");
    let reports={};
    for(let R of opt.radii){
        let w={count:0,fail:0,deep:0,plate:1e3,pair:1e3};
        for(let j=1;j<S.length;j++){
            let p=S[j-1],q=S[j],z=control(p,q,rad,R,opt.maxDepth);
            if(!(q.idx>p.idx))throw Error("order");
            w.count++;w.deep=max(w.deep,z.depth);
            if(z.loPair<=.00001||z.loPlate<=.00001)w.fail++;
            if(z.loPair<w.pair){w.pair=z.loPair;w.ij=[j,z.pair]}
            if(z.loPlate<w.plate){w.plate=z.loPlate;w.wing=[j,z.plate]}
        }
        console.log("BALL_TIME "+JSON.stringify({R,w}));reports[R]=w;
        if(w.fail===0)break;
    }
    let out=process.argv[3];fs.mkdirSync(out,{recursive:true});
    const data=JSON.stringify(reports);
    fs.writeFileSync(out+"/annulus.json",data);
    console.log("NORMAL_TEST "+JSON.stringify({reports,sha:require("node:crypto").createHash("sha256").update(data).digest("hex")}));
}
main();
