"use strict";
const {abs,sqrt,max,min,cos,sin}=Math;
const rows=(n,f)=>Array.from({length:n},(_,i)=>f(i));
function mirror(x){return [...x.slice(0,9),...x.slice(0,9).reverse(),...x.slice(9),...x.slice(9).reverse()]}
function half(x){return [...x.slice(0,9),...x.slice(18,27)]}
const fs=require("node:fs");
const opt=JSON.parse(fs.readFileSync(process.argv[2],"utf8"));
const {closeHalf}=require(process.cwd()+"/"+opt.deps[0]);
const {exactParts,truePosition}=require(process.cwd()+"/"+opt.deps[1]);
function halfResidual(cfg,t,x){
    let z=exactParts(cfg,t,mirror(x),true),m=z.parts.find(p=>p.j===-10),V=m.f;
    let v=V.X.map((a,i)=>a+V.T[i]*m.len/2-(z.first.X[i]+z.last.X[i])*.5);
    let a=truePosition(cfg,cfg.right)[2]/2;
    return {r:[v[1],v[0]*cos(a)+v[2]*sin(a),V.N[1],V.N[0]*cos(a)+V.N[2]*sin(a)]};
}

// Components are the value, four transverse derivatives, Ds and Dss.
// All square-root proposals are checked. Trigonometry is by series.
let dim=7;
const epsBall=3e-14,tinyBall=1e-275;
function scalar(c,r=0){
    let v=Array(14).fill(0);
    v[0]=c;v[1]=(r+epsBall*abs(c))*(1+epsBall)+tinyBall;
    return v;
}
function sym(A,i=0){return (abs(A[i])+A[i+1])*(1+epsBall)+tinyBall}
function bd(A){return (A[0]-A[1])-epsBall*sym(A)-tinyBall}
function interval(c,d){return scalar((c+d)*.5,abs(c-d)*.5+epsBall*(abs(c)+abs(d)))}
function entry(A,i,B){A[i]=B[0];A[i+1]=B[1];return A}
function plus(A,B,sign=1){
    let v=Array(14).fill(0);
    for(let i=0;i<dim*2;i+=2){
        let x=A[i]+sign*B[i];
        v[i]=x;
        v[i+1]=(A[i+1]+B[i+1]+abs(x)*epsBall)*(1+epsBall)+tinyBall;
    }
    return v;
}
const minus=(A,B)=>plus(A,B,-1);
function times(A,B){
    const u=Array(14).fill(0);
    const a=A[0],b=B[0],r=A[1],s=B[1];
    let z=a*b;
    u[0]=z;
    u[1]=(abs(a)*s+r*(abs(b)+s)+abs(z)*epsBall)*(1+epsBall)+tinyBall;
    for(let i=2;i<dim*2;i+=2){
        let x=A[i]*b,y=a*B[i],t=i===12?2*A[10]*B[10]:0;
        let w=abs(A[i])*s+A[i+1]*(abs(b)+s)+abs(B[i])*r+B[i+1]*(abs(a)+r);
        if(i===12)w+=2*(abs(A[10])*B[11]+A[11]*(abs(B[10])+B[11]));
        u[i]=x+y+t;
        u[i+1]=(w+epsBall*(abs(x)+abs(y)+abs(t)))*(1+epsBall)+tinyBall;
    }
    return u;
}
const sqr=A=>times(A,A);
const scale=(A,s)=>times(A,scalar(s));
function inv(A){
    let b=A[0],r=A[1];
    if(!(abs(b)>r*1.00001+tinyBall))throw Error("denominator");
    let c=1/b;
    let y=scalar(c,abs(c)*r/(abs(b)-r)*(1+epsBall));
    if(dim===1)return y;
    let h=scale(sqr(y),-1),g=scale(times(h,y),-2);
    return apply(A,y,h,g);
}
function apply(A,y,h,g){
    for(let i=2;i<dim*2;i+=2){
        let a=A[i]*h[0],c=0;
        let r=abs(A[i])*h[1]+A[i+1]*(abs(h[0])+h[1]);
        if(i===12){
            c=g[0]*A[10]*A[10];
            r+=g[1]*A[10]*A[10]+(abs(g[0])+g[1])*A[11]*(2*abs(A[10])+A[11]);
        }
        y[i]=a+c;
        y[i+1]=(r+epsBall*(abs(a)+abs(c)))*(1+epsBall)+tinyBall;
    }
    return y;
}
function root(A){
    let a=A[0],r=A[1],lo=sqrt(a-r)*(1-5*epsBall),hi=sqrt(a+r)*(1+5*epsBall);
    if(!(lo>0&&lo*lo<bd(A)&&hi*hi>sym(A)))throw Error("sqrt test");
    let v=interval(lo,hi);
    if(dim===1)return v;
    let t=inv(v);
    return apply(A,v,scale(t,.5),scale(times(sqr(t),t),-.25));
}
const oneJet=scalar(1);
const divided=(A,B)=>times(A,inv(B));
function trigCoeffs(s){
    let c=1,H=[scalar(1)];
    for(let m=1;m<=15;m++){
        c=-c/((2*m+s)*(2*m+s-1));H.push(scalar(c));
    }
    return H;
}
const Ct=trigCoeffs(0),St=trigCoeffs(1);
function trig(A,table=Ct){
    if(!(sym(A)<3))throw Error("trig range");
    let y=table[15];
    for(let j=14;j>=0;j--)y=plus(times(A,y),table[j]);
    y[1]+=1.e-23;
    for(let j=2;j<dim*2;j+=2)
        y[j+1]+=1.e-23*(1+sym(A,j)+(j===12?sym(A,10)**2:0));
    return y;
}
function axisStart(){
    let old=dim;dim=1;
    let l=scalar(3.88/18),b=scale(l,7*.9995),a=plus(b,scale(l,.18));
    let sa=times(a,trig(sqr(a),St)),sb=times(b,trig(sqr(b),St)),ca=trig(sqr(a));
    let x=plus(plus(scale(sb,1/.9995),scale(minus(sa,sb),1/.18)),times(ca,minus(scalar(4.11),scale(l,8))));
    x[1]+=1.e-9;
    dim=old;
    return {x,sa,ca};
}
const axisRef=axisStart();
function stepArea(z){return z*z*z*z*(2.5-3*z+z*z)}
function measureTurn(Z,L){
    const e=.00072;
    let size=minus(L,scalar(2*e)),i=inv(minus(L,scalar(e)));
    let W=trig(times(Z,sqr(scale(times(size,i),.5))),St);
    let sum=times(size,W);
    let n=dim===1?16:1;
    for(let j=0;j<n;j++){
        let H=interval(stepArea(j/n),stepArea((j+1)/n));
        let s=minus(scalar(.5),scale(times(i,H),e));
        sum=plus(sum,scale(trig(times(Z,sqr(s))),2*e/n));
    }
    return sum;
}
function circuit(t,x){
    let a=sqr(t),c=trig(a),s=times(t,trig(a,St)),tan=divided(s,c);
    let q0=scale(tan,-1),G=[];
    let L=minus(scalar(21),scale(inv(c),8.22));
    for(let j=0;j<=9;j++){
        let k=j===0?q0:x[j+8],w=j===9?k:x[j+9];
        let f=plus(scale(root(plus(scalar(.0016),sqr(j===9?scalar(0):minus(w,k)))),.24),scalar(.002));
        G.push(f);
        L=minus(L,scale(f,j===9?1:2));
    }
    L=scale(L,1/18);
    if(!(bd(L)>.3))throw Error("length");
    let {x:X0,sa,ca}=axisRef;
    let X=[X0,scale(tan,4.11)],T=[times(c,ca),s],V=[scale(times(s,ca),-1),c],N=[sa,scalar(0)];
    let bound=0,mid=scalar(0),P0=[];X.push(scalar(0)); T.push(times(c,sa)); V.push(scale(times(s,sa),-1)); N.push(scale(ca,-1));
    for(let j=0;j<9;j++){
        let k=x[j],q=x[j+9],p=plus(oneJet,sqr(q)),d=times(k,L),z=times(p,sqr(d)),recip=inv(p);
        bound=max(bound,sym(divided(times(p,d),minus(L,scalar(.00072)))));
        let ca=minus(trig(z),oneJet),sinc=times(trig(z,St),d);
        let h=measureTurn(z,L),m=scale(z,.25);
        let e=times(minus(times(h,trig(m)),L),recip),w=scale(times(times(d,h),trig(m,St)),.5);
        P0.push({s:mid,x:X.slice(),T:T.slice(),V:V.slice(),N:N.slice(),q:j===0?q0:x[j+8]});mid=plus(mid,G[j]);
        P0.push({s:mid,T:T.slice(),V:V.slice(),N:N.slice(),q,k,x:X.map((a,i)=>plus(a,times(T[i],G[j])))});mid=plus(mid,L);
        for(let i=0;i<3;i++){
            let P=plus(T[i],times(q,V[i]));
            let delta=minus(times(times(P,ca),recip),times(N[i],sinc));
            X[i]=plus(X[i],plus(times(plus(G[j],L),T[i]),minus(times(P,e),times(N[i],w))));
            V[i]=plus(V[i],times(q,delta));
            T[i]=plus(T[i],delta);
            N[i]=plus(N[i],plus(times(P,sinc),times(N[i],ca)));
        }
    }
    P0.push({s:mid,x:X.slice(),T:T.slice(),V:V.slice(),N:N.slice(),q:x[17]});mid=plus(mid,scale(G[9],.5));
    for(let i=0;i<3;i++)X[i]=plus(X[i],scale(times(G[9],T[i]),.5));
    P0.push({s:mid,x:X,T,V,N,q:x[17]});
    return {r:[X[1],X[0],N[1],N[0]],bound,P0};
}// The rolling core has nonpositive H-coordinate. Either use its supporting
// line at an exit or the H-coordinate of a covering center, then check all
// nonlocal pairs of material return labels with their full strip widths.
function separation(P){
    let m=P.length, A=[];
    for(let i=0;i<m;i++){
        let p=P[i],l=i===0?.112:sym(minus(p.s,P[i-1].s))*.5;
        let h=i+1===m?0:sym(minus(P[i+1].s,p.s))*.5;
        let r=max(l,h)+1.e-9;
        let d=sqrt(r*r+.24*.24)+1.e-8;
        if(!(r<1&&d*d>r*r+.0576000001))throw Error("cover");
        A.push({x:p.x,r,d,s:p.s});
    }
    let S=A.at(-1).s,lo=1e4,spot=null;
    for(let p of A){
        if(sym(p.s)+p.r>1.87){
            let clear=bd(p.x[2])-p.d;
            if(clear<lo){lo=clear;spot=['H',A.indexOf(p)]}
        }
    }
    let list=A.concat(A.slice(0,-1).reverse().map(p=>({
        s:minus(scale(S,2),p.s),x:[scale(p.x[0],-1),scale(p.x[1],-1),p.x[2]],r:p.r,d:p.d
    })));
    for(let j=1;j<list.length;j++){
        let a=list[j];
        for(let i=0;i<j;i++){
            let b=list[i];
            let du=abs(a.s[0]-b.s[0])+a.s[1]+b.s[1]+a.r+b.r;
            if(du<2.81)continue;
            let d2=0;
            for(let k=0;k<3;k++){
                let g=abs(a.x[k][0]-b.x[k][0])-a.x[k][1]-b.x[k][1];
                d2+=max(0,g-1.e-10)**2;
            }
            let clear=d2-(a.d+b.d)**2;
            if(clear<lo){lo=clear;spot=['pair',i,j]}
        }
    }
    return {lo,spot};
}

function pseudoInverse(cfg,p){
    let x=half(p.x),h=1.e-6;
    let q=x.map((v,i)=>{
        let a=x.slice();
        a[i]+=h;let y=halfResidual(cfg,p.t,a).r;
        a[i]-=2*h;let z=halfResidual(cfg,p.t,a).r;
        return y.map((v,i)=>(v-z[i])/(2*h))
    });
    let a=rows(4,i=>rows(8,j=>j<4?q.reduce((s,v)=>s+v[i]*v[j],0):+(i===j-4)));
    for(let i=0;i<4;i++){
        let d=a[i][i];
        for(let j=0;j<8;j++)a[i][j]/=d;
        for(let k=0;k<4;k++)if(k!==i){
            let e=a[k][i];
            for(let j=0;j<8;j++)a[k][j]-=e*a[i][j];
        }
    }
    let B=q.map((v,k)=>rows(4,i=>v.reduce((r,b,j)=>r+b*a[j][i+4],0)));
    if(p.t===0)for(let j=0;j<18;j++)for(let i=0;i<4;i++)if((j<9)===(i%2===0))B[j][i]=0;
    return B;
}
function makeNode(cfg,idx,D,v){
    const t=.43*idx/D;
    const p={t,x:v};
    if(idx===0&&v.slice(18).some(x=>x!==0))throw Error("middle ruling");
    let B=pseudoInverse(cfg,p),x=half(p.x);
    dim=1;
    let z=circuit(scalar(t),x.map(b=>scalar(b)));
    let err=max(...z.r.map(a=>sym(a)));
    if(!Number.isFinite(err)||err>1.e-7)throw Error("node residual "+err);
    return {idx,t,x,B,err};
}
function box(cfg,p,q,rad){
    dim=7;
    let t=entry(interval(p.t,q.t),10,minus(scalar(q.t),scalar(p.t)));
    let u=p.x.map((x,i)=>{
        let v=interval(x,q.x[i]);
        entry(v,10,minus(scalar(q.x[i]),scalar(x)));
        for(let j=0;j<4;j++){
            let a=interval(p.B[i][j],q.B[i][j]);
            let h=times(a,scalar(0,rad));
            v=plus(v,h);entry(v,2+2*j,a);
        }
        return v;
    });
    let z=circuit(t,u);
    let bias=0,lip=0;
    for(let [i,r] of z.r.entries()){
        let w=0;
        for(let j=0;j<4;j++){
            let a=scalar(r[2*j+2],r[2*j+3]);
            w+=sym(minus(a,scalar(+(i===j))));
        }
        lip=max(lip,w);
        bias=max(bias,sym(r,12)/8);
    }
    const intercept=max(p.err,q.err)+bias;
    let {lo,spot}=separation(z.P0);
    return {nodes:z.P0,lo,spot,a:p.idx,b:q.idx,bias,lip,intercept,bound:z.bound,cost:intercept/rad+lip};
}
function slabs(cfg,sample,N,capDepth,tolerance,cb){
    let D=N*(sample.length-1),a=makeNode(cfg,0,D,sample[0].x);
    let w={count:0,fail:0,depth:0,minSep:100,maxCost:0,maxBound:0,maxBias:0,maxLip:0};
    function drop(p,q,dep){
        let z=null;
        try{z=box(cfg,p,q,tolerance)}catch(e){
            if(!/sqrt test|length|denominator|trig range/.test(String(e)))throw e;
        }
        if(!z||!(z.cost<.9&&z.bound<1.077&&z.lo>1.e-5)){
            if(dep>=capDepth||q.idx-p.idx<2){
                w.fail++;if(!w.bad)w.bad=z??{a:p.idx,b:q.idx};
                return;
            }
            let k=(p.idx+q.idx)/2;
            let m=closeHalf(cfg,.43*k/D,mirror(p.x.map((v,i)=>(v+q.x[i])*.5)));
            let n=makeNode(cfg,k,D,m.x);
            drop(p,n,dep+1);drop(n,q,dep+1);
            return;
        }
        w.count++;w.minSep=min(w.minSep,z.lo);
        w.depth=max(w.depth,dep);w.maxCost=max(w.maxCost,z.cost);
        w.maxBound=max(w.maxBound,z.bound);w.maxBias=max(w.maxBias,z.bias);w.maxLip=max(w.maxLip,z.lip);
        if(cb)cb(p,q,z);
    }
    for(let i=1;i<sample.length;i++){
        let b=makeNode(cfg,i*N,D,sample[i].x);
        drop(a,b,0);a=b;
    }
    return w;
}

function main(){
    const {cfg,arr}=JSON.parse(fs.readFileSync(opt.sources[0].input,"utf8"));
    const dest=process.argv[3];fs.mkdirSync(dest,{recursive:true});
    if(arr.length!==169||cfg.period!==21||cfg.strip!==.24||cfg.N!==18)throw Error("parent");
    let S=[],stats=slabs(cfg,arr,2**opt.depth,opt.depth,opt.rad,(p,q,z)=>{if(!S.length)S.push(p);S.push(q)});
    const data=JSON.stringify({stats,rad:opt.rad,D:(arr.length-1)*2**opt.depth,S});
    fs.writeFileSync(dest+"/family.json",data);
    let sha=require("node:crypto").createHash("sha256").update(data).digest("hex");
    console.log("WHOLE_TIME "+JSON.stringify({stats,n:S.length,sha}));
    if(stats.fail)throw Error("unresolved intervals");
}
module.exports={valuesOnly(){dim=1},box,scalar,minus,plus,times,scale,sym,interval,bd,axisRef,root,divided,trig,St,oneJet};
if(require.main===module)main();
