"use strict";
const {init,residual,probeABC,markcfg,trace,exactParts,refine,fix,check,supports,shape,offsetCheck,truePosition,trueHead,on,quality,chain,pi,sin,cos,tan,hypot,abs,max,min,sqrt,atan2,dot,rows,add,mul,lin,cross,norm,diff,sq,arc,position,turn,smoothArc,lm,pocket,deck,debts,exportFile,log,assess}=require("./r940_close_the_actual_flat_material_strip_around_the_scaled_moving_roll_by_changing_rulings.cjs");
const {walls,trueCheck,judge,sampleBridge,reflect,interior}=require("./r940_physical_repair_of_the_four_normal_ball_gaps_on_a_closed_material_ribbon.cjs");
function mirror(x){
    let a=x.slice(0,x.length/2),b=x.slice(x.length/2);
    return [...a,...a.slice().reverse(),...b,...b.slice().reverse()];
}
function half(x){return [...x.slice(0,x.length/4),...x.slice(x.length/2,x.length*3/4)]}
function symTrace(cfg,ts,weights=[1,7,60]){
    let p=half(init(cfg)),a=[];
    for(let t of ts){
        let x=p;
        for(let w of weights)x=lm(x,z=>residual(cfg,t,mirror(z),mirror(p),w),cfg.steps).x;
        let h=refine(cfg,t,mirror(x));let G=exactParts(cfg,t,h.x);
        a.push({...h,asym:sqrt(sq(h.x.map((v,i)=>v-mirror(half(h.x))[i])))});
        p=x;
    }
    return a
}
function halfResidual(cfg,t,x){
    let z=exactParts(cfg,t,mirror(x),true),m=z.parts.find(p=>p.j===-1-cfg.N/2),V={...m.f,X:add(m.f.X,m.f.T,m.len/2)};
    let v=diff(V.X,mul(add(z.first.X,z.last.X),.5));
    let [u,w,a]=truePosition(cfg,cfg.right),P=[cos(a/2),0,sin(a/2)];
    let Y=[0,1,0];
    return {r:[v[1],dot(v,P),V.N[1],dot(V.N,P)],side:dot(V.N,[-sin(a/2),0,cos(a/2)]),z};
}
function closeHalf(cfg,t,x0,steps=10){
    let a=half(x0);
    const extend=t===0?v=>[...v,...rows(cfg.N/2,()=>0)]:v=>v;
    let p=lm(t===0?a.slice(0,cfg.N/2):a,x=>halfResidual(cfg,t,extend(x)).r,steps,1.e-10);
    const x=extend(p.x),f=halfResidual(cfg,t,x),b=f.z;
    return {t,x:mirror(x),L:b.L,err:sqrt(sq(b.err)),short:sqrt(sq(f.r)),side:f.side,focus:max(...b.peaks),slope:max(...x.slice(cfg.N/2).map(abs))};
}
function lineHalf(cfg,h,n){
    return rows(n*(h.length-1)+1,i=>{
        let l=min(h.length-2,Math.floor(i/n)),x=i/n-l,a=h[l],b=h[l+1];
        let p=a.x.map((u,j)=>u+x*(b.x[j]-u)),t=a.t+x*(b.t-a.t);
        let r=closeHalf(cfg,t,p);
        return {...r,correction:sqrt(sq(r.x.map((v,j)=>v-p[j])))};
    });
}
function reportSim(cfg,h,n){
    return h.map(a=>{let {t,x,err,focus,slope,L,side,short,correction}=a;
        let {ball,maxD,best}=trueCheck(cfg,t,x,n);
        return [t,err,focus,ball,maxD,best,L,side,short,correction]});
}

function halfFit(cfg,ts,initial,penalties=[.2,2,10]){
    let p=half(initial??init(cfg)),n=cfg.N/2,a=[];
    for(let t of ts){
        let x=p.slice();
        const extend=t===0?v=>[...v,...rows(n,()=>0)]:v=>v;
        for(let w of penalties){
            let f=z=>{
                let u=extend(z),g=halfResidual(cfg,t,u),r=g.r.map(v=>w*v),L=g.z.L;
                r.push(2*min(0,L-.04));
                for(let i=0;i<n;i++){
                    let k=u[i],q=u[n+i],h=k*(1+q*q);
                    r.push(min(0,h-cfg.minimum),max(0,h-cfg.maximum),.001*(k-p[i]),.0003*(q-p[n+i]),.0002*q);
                    if(i)r.push(.0001*(q-u[n+i-1]));
                }
                return r;
            }
            x=extend(lm(t===0?x.slice(0,n):x,f,cfg.steps,.0001).x);
        }
        p=x;
        let b=closeHalf(cfg,t,mirror(x));
        a.push({...b,low:min(...b.x.slice(0,2*n)),err0:sqrt(sq(halfResidual(cfg,t,x).r))});
    }
    return a;
}
function step(z){let x=min(1,max(0,z));return x*x*x*(10+x*(-15+6*x))}
function width(u){u=abs(u);return u>=4.05?.24:2.245-.187*step((u-3.19)/.31)-1.818*step((u-3.47)/.58)}

function capJet(cfg,t,x){
    let {parts}=exactParts(cfg,t,x,true),c=cos(t),q=-tan(t);
    let e=cfg.round,lo=cfg.left/c;
    return (u,v)=>{
        let s=u+v*q;
        s-=cfg.period*Math.floor((s-lo)/cfg.period);
        if(s<=cfg.right/c){
            let g=trueHead(cfg,t,s*c),b=(s*c+cfg.l)*cfg.k.length/(2*cfg.l);
            let i=Math.round(b),k=0;
            if(0<i&&i<cfg.k.length){
                let h=(b-i)*(2*cfg.l/cfg.k.length);
                k=cfg.k[i-1]+(cfg.k[i]-cfg.k[i-1])*step(.5+.5*h/cfg.ramp);
            }
            g.X[1]+=v/c;
            return {...g,k:k*cfg.lam*c*c,q};
        }
        for(let p of parts){
            let {f,k,j,len}=p,h=j<0,l=-1-j;
            let a=h?(l===0?q:x[cfg.N+l-1]):p.q,b=h?(l===cfg.N?q:x[cfg.N+l]):p.q;
            let z=(s-cfg.right/c-p.s+(a-q)*v)/(len-(b-a)*v);
            if(z< -1.e-9||z>1+1.e-9)continue;
            if(h)return {...f,X:add(add(f.X,f.T,z*len-(a+z*(b-a))*v),f.V,v),k:0,q:a+z*(b-a)};
            let g=smoothArc(f,k,a,len,e,len*z);
            g.X=add(g.X,add(g.V,g.T,-a),v);
            g.q=a;g.k=k*len/(len-e)*step(min(z,1-z)*len/e);
            return g;
        }
        throw Error("material jet off domain");
    };
}
function rimPoints(cfg,n){
    let ar=rows(n,i=>i*cfg.period/n-cfg.period/2);
    for(let i=0;i<=n/2;++i)for(let g of [-1,1])ar.push(g*(3.18+1.0*2*i/n));
    return ar.sort((a,b)=>a-b);
}
function polarProof(cfg,p,n){
    let f=capJet(cfg,p.t,p.x),a=markcfg(cfg,p.t,p.x),h=0,err=0;
    let R=cfg.want,bad=0,peak=0,D=0,I=0,X=[];
    let O=trueHead(cfg,p.t,0),H=O.N,Z=O.X;
    const rot=w=>add(mul(H,2*dot(w,H)),w,-1);
    const image=v=>add(rot(diff(v,Z)),Z);
    for(let u of rimPoints(cfg,n)){
        let v=width(u),s=f(u,v),t=f(-u,-v),m=a(u,v);
        h=max(h,norm(diff(s.X,m.X)),norm(diff(s.N,m.N)));
        err=max(err,norm(diff(image(s.X),t.X)),norm(diff(rot(s.N),t.N)),
            norm(add(rot(s.T),t.T)),norm(add(rot(s.V),t.V)),abs(s.k-t.k),abs(s.k*s.q-t.k*t.q));
        X.push(s,t);
    }
    for(let i=0;i<X.length;i++){
        let a=X[i];
        for(let j=0;j<i;j++){
            let b=X[j],d=diff(a.X,b.X),z=dot(d,d);
            D=max(D,z);let h=diff(a.N,b.N);
            I=max(I,z-2*R*dot(d,h)+R*R*dot(h,h));
            if(z<.0025)continue;
            let u=abs(dot(d,add(a.N,b.N)));
            let v=(u+sqrt(u*u+z*dot(h,h)))/z;
            if(v>1/R)bad++;
            peak=max(peak,v);
        }
    }
    return {t:p.t,count:X.length,h,err,D:sqrt(D),I:sqrt(I)+2*R,radius:1/peak,bad};
}

function runHalf(){
    let fs=require("node:fs"),cfg=JSON.parse(fs.readFileSync(process.argv[2],"utf8")),dest=process.argv[3];
    fs.mkdirSync(dest,{recursive:true});
    let seed=symTrace(cfg,rows(cfg.frames+1,i=>i*.43/cfg.frames));
    let arr;
    for(let n of cfg.dense){
        arr=lineHalf(cfg,seed,n);
        let b=judge(cfg,arr,"even-"+n,cfg.test);
        let full=reflect(arr,cfg);
        let edges=full.map(v=>polarProof(cfg,v,cfg.check));
        let bad=b.filter(x=>!x.good).length;
        let first=edges[0],worst=edges.reduce((a,b)=>a.radius<b.radius?a:b);
        log("EVEN_REAL",{n,count:full.length,bad,first,worst,minSide:min(...arr.map(x=>x.side)),
            balance:max(...arr.map(x=>x.short)),err:max(...edges.map(x=>x.err)),jets:max(...edges.map(x=>x.h)),
            correction:max(...arr.map(x=>x.correction)),maxWrap:max(...arr.map(x=>x.err))});
        exportFile({cfg,arr,b,edges},"half-"+n,dest);
    }
    let F=reflect(arr,cfg);
    let samples=F.filter((v,i)=>i%cfg.test_stride===0||i===F.length-1);
    log("EVEN_BRIDGE",sampleBridge({...cfg,additional:rimPoints(cfg,48).flatMap(u=>[[-u,-width(u)],[u,width(u)]])},samples));
    let S=F[0],init=offsetCheck(cfg,S.t,S.x,cfg.want,15);
    log("EVEN_START",{init,marks:interior(cfg).length});
    for(let z of cfg.signs){
        let A=halfFit({...cfg,...z},rows(8,i=>i*.43/7));
        let test=judge({...cfg,...z},A,"positive-"+z.strip,6);
        let results=A.map(({t,low,focus,err,slope},i)=>[t,low,focus,err,slope,test[i].ball]);
        log("EVEN_POSITIVE",{z,results});
        exportFile({base:cfg,z,A,test},"positive-"+z.strip,dest);
    }
}
module.exports={closeHalf,lineHalf,capJet,step,width,polarProof,symTrace};
if(require.main===module)runHalf();
