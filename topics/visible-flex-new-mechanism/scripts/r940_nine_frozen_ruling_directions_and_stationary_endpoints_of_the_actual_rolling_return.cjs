"use strict";
const fs=require("node:fs"),opt=JSON.parse(fs.readFileSync(process.argv[2],"utf8"));
const R=require(process.cwd()+"/"+opt.deps[1]);
const {abs,cos,sin,tan,hypot,max,min,sqrt,add,mul,diff,lin,dot:dotVector,sq:normSum,norm,rows,lm,arc,turn,smoothArc,log,exportFile}=R;
const ang=(7*.9995+.18)*(3.88/18),sa=sin(ang),ca=cos(ang);
const Xb=sin(.9995*7*3.88/18)/.9995+(sa-sin(.9995*7*3.88/18))/.18;
function root0(o,t){
    let c=cos(t),s=sin(t),b=o.start*c-8*3.88/18;
    return {X:[Xb+b*ca,o.start*s,b*sa],T:[c*ca,s,c*sa],V:[-s*ca,c,-s*sa],N:[sa,0,-ca]};
}
function stationary(o,t,Q,K,record=false,real=false){
    let n=K.length,items=[],p=root0(o,t),G=Q.map((q,i)=>o.w*hypot(.02,q-(i?Q[i-1]:0))+o.pad);
    let L=(o.period/2-o.start-G.reduce((a,b)=>a+b,0)-o.pad)/n;
    let u=o.start;
    for(let i=0;i<n;i++){
        let q=Q[i],k=K[i]/(1+q*q),h=G[i];
        if(record)items.push({u,p,g:h,q0:i?Q[i-1]:0,q,k:0,flat:true});
        p={...p,X:add(p.X,p.T,h)};u+=h;
        if(record)items.push({u,p,L,k,q});
        p=real?smoothArc(p,k,q,L,o.eps):arc(p,k,q,L);u+=L;
    }
    if(record)items.push({u,p,g:o.pad,q0:Q.at(-1),q:Q.at(-1),k:0,flat:true});
    p={...p,X:add(p.X,p.T,o.pad)};
    return {cost:[p.X[0],p.X[1],p.N[0],p.N[1]],items,p,L};
}

function halfResidual(o,t,x){return {r:stationary(o,t,o.Q,x,false,true).cost}}
function correction(o,t,x){return lm(x,v=>halfResidual(o,t,v).r,12,1.e-7).x}
function half(x){return x}
function valuesOnly(){dim=1}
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
function circuit(t,v){
    const Q=opt.Q.map(q=>scalar(q)),q0=scalar(0),G=Q.map((q,j)=>plus(scale(root(plus(scalar(.0004),sqr(minus(q,j?Q[j-1]:q0)))),opt.w),scalar(opt.pad)));
    let L=scalar(opt.period/2-opt.start-opt.pad);
    for(let g of G)L=minus(L,g);
    L=scale(L,1/9);G.push(scalar(2*opt.pad));
    if(!(bd(L)>.69&&sym(L)<.70))throw Error("length");
    let x=v.map((u,i)=>divided(u,plus(oneJet,sqr(Q[i])))).concat(Q);
    let a=sqr(t),c=trig(a),s=times(t,trig(a,St));
    let {x:X0,sa,ca}=axisRef,h0=minus(scale(c,opt.start),scalar(4.11));
    let X=[plus(X0,times(h0,ca)),scale(s,opt.start),times(h0,sa)],T=[times(c,ca),s,times(c,sa)],V=[scale(times(s,ca),-1),c,scale(times(s,sa),-1)],N=[sa,scalar(0),scale(ca,-1)];
    let bound=0,mid=scalar(0),P0=[];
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
    return {r:[X[0],X[1],N[0],N[1]],bound,P0};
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
    return B;
}
function makeNode(cfg,idx,D,v){
    const t=time(idx,D);
    const p={t,x:v};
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
    let lo=1,spot=null;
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
        if(!z||!(z.cost<.9&&z.bound<1.071)){
            if(dep>=capDepth||q.idx-p.idx<2){
                w.fail++;if(!w.bad)w.bad={cost:z?.cost,bound:z?.bound,a:p.idx,b:q.idx};
                return;
            }
            let k=(p.idx+q.idx)/2;
            let m={x:correction(cfg,time(k,D),p.x.map((v,i)=>(v+q.x[i])*.5))};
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

function time(i,n){return .43*((2*i-n)/n)}
function construct(){
    const opt0=opt.anchors.map((x,j)=>({x:correction(opt,time(j,opt.anchors.length-1),x)}));
    const floors=opt.Q.map(()=>100),ceilings=opt.Q.map(()=>-100);
    let S=[],count=0;
    const stats=slabs(opt,opt0,2**opt.depth,opt.depth,opt.rad,(p,q,z)=>{
        if(!S.length)S.push(p);S.push(q);
        let last=0;
        for(let j=0;j<9;j++){
            let k=z.nodes[2*j+1].k;
            floors[j]=min(floors[j],bd(k));ceilings[j]=max(ceilings[j],sym(k));
            if(bd(k)>.08)last++;
        }
        if(last>=4)count++;
    });
    let info={stats,n:S.length,floors,ceilings,count};
    return {S,info};
}
function run(){
    const {S,info}=construct(),data=JSON.stringify({S,...info});
    const out=process.argv[3];fs.mkdirSync(out,{recursive:true});fs.writeFileSync(out+"/stationary.json",data);
    console.log("FIXED_KNOTS "+JSON.stringify({info,sha:require("node:crypto").createHash("sha256").update(data).digest("hex")}));
    if(info.stats.fail)throw Error("unresolved intervals");
}
module.exports={valuesOnly,box,scalar,minus,plus,times,scale,sym,interval,bd,axisRef,root,divided,trig,St,oneJet,stationary,root0,time};
if(require.main===module)run();
