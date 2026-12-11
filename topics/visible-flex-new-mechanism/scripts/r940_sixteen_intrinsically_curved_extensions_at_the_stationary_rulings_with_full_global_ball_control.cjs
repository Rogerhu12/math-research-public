"use strict";
const fs=require("node:fs"),opt=JSON.parse(fs.readFileSync(process.argv[2],"utf8"));
const {valuesOnly,box,scalar,minus,plus,times,scale,sym,interval,bd,axisRef,root,divided,trig,St,oneJet}=require(process.cwd()+"/"+opt.deps[2]);
const {abs,min,max,sqrt}=Math;


// A bilinear patch is recorded by its four endpoint jets and an error.
// At interior ruling cuts we use the plateau extension plus an explicit
// positional / normal slack. On a planar connector both slacks vanish.
const sq=A=>times(A,A);
function onCircle(a,b,h){
    if(h===0)return a;
    if(h===1)return b;
    const q=a.q,L=minus(b.s,a.s),l=scale(L,h),s=plus(a.s,l);
    if(!a.k)return {s,T:a.T,V:a.V,N:a.N,x:a.x.map((v,i)=>plus(v,times(l,a.T[i]))),
        q:plus(scale(q,1-h),scale(b.q,h))};
    const p=plus(oneJet,sq(q)),t=minus(l,scalar(.00036)),r=times(divided(times(a.k,L),minus(L,scalar(.00072))),t),z=times(sq(r),p);
    const c=trig(z),sinc=trig(z,St),u=divided(times(t,minus(sinc,oneJet)),p);
    const w=scale(times(times(t,r),sq(trig(scale(z,.25),St))),-.5);
    const P=a.T.map((v,i)=>plus(v,times(q,a.V[i])));
    const N=P.map((v,i)=>plus(times(c,a.N[i]),times(v,times(r,sinc))));
    const x=a.x.map((v,i)=>plus(plus(v,times(l,a.T[i])),plus(times(u,P[i]),times(w,a.N[i]))));
    return {s,q,T:a.T,V:a.V,N,x,smoothed:true};
}
function endVertices(p,flip,S,fin){
    let z=[];
    for(let v of (fin?fin.v:[-.06,.06])){
        let x=p.x.map((a,i)=>plus(a,scale(minus(p.V[i],times(p.q,p.T[i])),v)));
        let s=minus(p.s,scale(p.q,v)),N=p.N;
        if(flip){
            s=minus(scale(S,2),s);
            x=x.map((a,i)=>i===2?a:scale(a,-1)); N=N.map((a,i)=>i===2?a:scale(a,-1));
        }
        let r=0,n=0;
        for(let a of x)r+=a[1];for(let a of N)n+=a[1];
        if(r>=1||n>=1||s[1]>=1||sym(s)>=30||!x.every(a=>sym(a)<30)||!N.every(a=>sym(a)<2))throw Error("vertex range");
        z.push({x:x.map(a=>a[0]),N:N.map(a=>a[0]),s:s[0],sr:s[1],r:r+(p.smoothed?.0000008:0),n:n});
    }
    return z;
}
function partition(nodes,d,flip,h=0,k=1,depth=0,fin=null){
    let a=nodes[d],b=nodes[d+1],S=nodes.at(-1).s;
    let A=endVertices(onCircle(a,b,h),flip,S,fin),B=endVertices(onCircle(a,b,k),flip,S,fin);
    let v=A.concat(B),u=[0,0,0],n=[0,0,0],lo=100,hi=-100;
    for(let e of v){
        for(let i=0;i<3;i++){u[i]+=e.x[i]*.25;n[i]+=e.N[i]*.25}
        lo=min(lo,e.s-e.sr);hi=max(hi,e.s+e.sr);
    }
    let l=sym(minus(b.s,a.s))*(k-h);
    let xerr=a.k?1.078*l*l/8:0;
    let nerr=a.k?1.078**2*l*l/8+((h===0||k===1)?.00078:0):0;
    if(fin){xerr+=fin.dx;nerr+=fin.dn}let label=flip?37-d:d,child=null;
    return {u,n,v,lo,hi,label,xerr,nerr,h,k,depth,l,fin,
        split(){return child??= [partition(nodes,d,flip,h,(h+k)/2,depth+1,fin),partition(nodes,d,flip,(h+k)/2,k,depth+1,fin)]}};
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
function plateScore(a,h,k,R,base){
    let minX=100,maxX=-100,minY=100,maxY=-100,p=[];
    for(let e of a.v){
        const l=e.x.map((v,i)=>minus(scalar(v+h*e.N[i]),base.x[i]));
        function along(u){return plus(plus(times(u[0],l[0]),times(u[1],l[1])),times(u[2],l[2]))}
        let x=along(base.T),y=minus(along(base.N),scalar(k)),a0=x[0],b0=y[0];
        p.push([a0,b0,e.r+abs(h)*e.n+x[1]+y[1]+1.e-11]);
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

function steep(p,q,rad,aa=0,bb=1,info=null){
    let A=info??box(null,p,q,rad).nodes;
    let h=(aa+bb)/2;
    function mid(s){
        let t=(1-h)*p.t+h*q.t+s*1.e-12;
        let x=p.x.map((a,i)=>(1-h)*a+h*q.x[i]+s*1.e-12);
        return {...p,t,x};
    }
    let B=box(null,mid(-1),mid(1),0).nodes;
    valuesOnly();
    function cut(x,y){
        let w=sym(x,10)*.5*(bb-aa);
        for(let i=2;i<=8;i+=2)w+=sym(x,i)*rad;
        return scalar(y[0],(w+y[1])*1.0000001+1.e-13);
    }
    return A.map((a,j)=>{
        let b=B[j],z={};
        for(let key of ["s","q","k"])if(a[key])z[key]=cut(a[key],b[key]);
        for(let key of ["x","N","T","V"])z[key]=a[key].map((x,i)=>cut(x,b[key][i]));
        return z;
    });
}

function ctr(a,b,h,k,R){
    let A=[],B=[];
    for(let p of a.v)A.push([...p.x.map((v,i)=>v+h*p.N[i]),p.r+abs(h)*p.n]);
    for(let p of b.v)B.push([...p.x.map((v,i)=>v+k*p.N[i]),p.r+abs(k)*p.n]);
    let h0=R+a.xerr+b.xerr+abs(h)*a.nerr+abs(k)*b.nerr;
    let w=delta(b,a,k,h),best=-1.e4;
    for(let j=0;j<20;j++){
        let e=unit(w),lo=100,hi=-100,H,L;
        for(let x of A){let g=dot(x,e)+x[3];if(g>hi){hi=g;H=x}}
        for(let x of B){let g=dot(x,e)-x[3];if(g<lo){lo=g;L=x}}
        best=max(best,lo-hi-h0);
        if(best>.00001)return best;
        let z=[0,1,2].map(i=>L[i]-H[i]-e[i]*(L[3]+H[3])),d=z.map((x,i)=>x-w[i]),alpha=min(1,max(0,-dot(w,d)/max(1.e-17,dot(d,d))));
        w=w.map((x,i)=>x+alpha*d[i]);
        if(alpha<1.e-12)break;
    }
    return best;
}
function finSet(nodes){
    let A=[];
    for(let i=0;i<4;i++)for(let g=0;g<2;g++)for(let f of [false,true]){
        let d=opt.heights[2*i+g],sg=2*g-1;
        A.push(partition(nodes,9+2*i,f,opt.begin,1-opt.begin,0,{v:[sg*.06,sg*(.06+d)],dx:16*opt.amplitude*d**3,dn:33*opt.amplitude*d**2,index:2*i+g}));
    }
    return A;
}
function trial(nodes,R,maxD){
    let P=patches(nodes),Y=finSet(nodes),failed=[],tr=0,lo=100;
    function dive(a,b,h,k){
        tr++;
        let cost=ctr(a,b,h,k,R);
        if(!Number.isFinite(cost))throw Error('support');
        if(cost>.00001){lo=min(lo,cost);return}
        if((a.l>=b.l||b.depth>=maxD)&&a.depth<maxD){for(let x of a.split())dive(x,b,h,k);return}
        if(b.depth<maxD){for(let x of b.split())dive(a,x,h,k);return}
        if(failed.length<8)failed.push([a.label,b.label,a.fin?.index,b.fin?.index,h,k,a.h,b.h,cost]);
    }
    for(let i=0;i<Y.length;i++){
        let a=Y[i];
        if(a.label>=19)continue;
        for(let b of P.concat(Y)){
            if(a.label===b.label)continue;
            for(let h of [R,-R]){
                dive(a,b,h,0);dive(a,b,0,h);
            }
            if(failed.length>=8)break;
        }
    }
    return {tr,lo,count:failed.length,worst:failed};
}
function strongCore(nodes,R,maxD){
    let P=finSet(nodes),lo=100,gH=100,tr=0,bad=[],worst=null;
    function wing(a){
        tr++;
        let h=100,v=100;
        for(let j of [-R,R]){
            for(let p of a.v)h=min(h,p.x[2]+j*p.N[2]-p.r-abs(j)*p.n-a.xerr-abs(j)*a.nerr);
            if(a.label>1)v=min(v,plateScore(a,j,0,R,nodes[0]),plateScore(a,0,j,R,nodes[0]));
        }
        if(!Number.isFinite(h+v))throw Error("wing");
        if((v<=.00001||h<=-1.39)&&a.depth<maxD){for(let b of a.split())wing(b);return}
        if(h<=-1.39||v<=.00001)bad.push([a.label,a.h,h,v]);
        if(v<lo){lo=v;worst=[a.label,a.h]}
        gH=min(gH,h);
    }
    for(let a of P)wing(a);
    return {lo,tr,gH,worst,count:bad.length,bad:bad.sort((a,b)=>a[3]-b[3]).slice(0,3)};
}

function axes(){
    let t=scalar(.43),z=times(t,t),c=trig(z)[0],s=times(t,trig(z,St))[0];
    if(!(c>.9&&s>.41&&s<.42))throw Error("frame");
    return {s,c};
}
function shapeXZ(x,Y){
    const segment=(a,b,k)=>[(b[0]-a[0])/k,(a[1]-b[1])/k];
    function sc(t){
        let a=scalar(t),b=times(a,a),s=times(a,trig(b,St)),c=trig(b);
        if(!(s[1]<1e-8&&c[1]<1e-8))throw Error("core trig");
        return [s[0],c[0]];
    }
    function primitive(t){
        let h=3.88/18,b=7*h;
        let a=sc(.9995*min(t,b)),u=sc(.9995*min(t,b)+.18*max(0,min(t,8*h)-b));
        let [p,y]=segment([0,1],a,.9995),[q,z]=segment(a,u,.18),d=max(0,t-8*h);
        return [p+q+u[1]*d,y+z+u[0]*d,u[0],u[1]];
    }
    let sign=x<0?-1:1;
    let [a,b,s,c]=primitive(abs(x));
    return {x:[sign*a,Y,b-primitive(4.11)[1]],N:[sign*s,0,-c],r:.000002,n:.000023};
}
function maxWidth(a){
    let e=v=>{let z=max(0,min(v,1));return z*z*z*(10+z*(-15+6*z))};
    return 2.245-.187*e((a-3.19)/.31)-1.818*e((a-3.47)/.58)+.000001;
}
function coreList(nx=300,nu=552){
    let {s,c}=axes(),U=[];
    for(let j=0;j<nu;j++){
        let u=-4.65+9.30*j/nu,t=-4.65+9.30*(j+1)/nu;
        U.push([u,t,maxWidth(max(0,u,-t))]);
    }
    let V=[];
    for(let i=0;i<nx;i++){
        let l=-4.11+8.22*i/nx,h=-4.11+8.22*(i+1)/nx;
        let lo=100,hi=-100;
        for(let [u,t,w] of U){
            let a=max((u-h*c)/s,(s*l-w)/c)-.000001;
            let b=min((t-l*c)/s,(s*h+w)/c)+.000001;
            if(a<=b){lo=min(lo,a);hi=max(hi,b)}
        }
        if(!(lo<=hi&&lo>-6&&hi<6))throw Error('grid');
        for(let y of [lo,hi]){
            let v=shapeXZ((l+h)/2,-y);
            v.r+=4.11/nx+.0000002;V.push(v);
        }
    }
    return V;
}
function initial(nodes){
    let tr=patches(nodes),cloud=[],anchors=[];
    function collect(a){
        if(a.depth<3&&a.xerr>.003){for(let u of a.split())collect(u);return}
        for(let e of a.v){
            cloud.push({...e,r:e.r+a.xerr,n:e.n+a.nerr});
            if(!a.fin)anchors.push(e);
        }
    }
    for(let a of tr)collect(a);
    for(let a of finSet(nodes))collect(a);
    let base=shapeXZ(1.514,-3.163),{s,c}=axes();
    if(!(1.514*c+3.163*s<3.18&&abs(-s*1.514+c*3.163)<2.2445))throw Error("witness");
    let lower=[],guess=0;
    function distance(a,b,r){
        let u=a.x[0]-b.x[0]+r*(a.N[0]-b.N[0]);
        let v=a.x[1]-b.x[1]+r*(a.N[1]-b.N[1]);
        let w=a.x[2]-b.x[2]+r*(a.N[2]-b.N[2]);
        let t=u*u+v*v+w*w,h=sqrt(t);
        if(!(h<50&&h>=0&&abs(h*h-t)<1.e-11))throw Error('sqrt');
        return h;
    }
    for(let i=0;i<6;i++){
        let t=guess/10,k=0;
        for(let a of anchors){
            let g=min(distance(a,base,t),distance(a,base,-t))-
               (a.r+base.r+t*(a.n+base.n))-.00001;
            k=max(k,g+2*t);
        }
        guess=max(guess,k);lower.push(guess);
    }
    cloud=cloud.concat(coreList());
    let raw=0,inner=0;
    for(let j=0;j<cloud.length;j++){
        let a=cloud[j];
        for(let i=0;i<=j;i++){
            let b=cloud[i],p=a.r+b.r+.00001;
            raw=max(raw,distance(a,b,0)+p);
            inner=max(inner,distance(a,b,-.92)+p+.92*(a.n+b.n)+1.84);
        }
    }
    if(!Number.isFinite(raw+inner+guess))throw Error('diameter');
    return {raw,inner,lower,vertices:cloud.length};
}

function run(){
    const {stats,S}=JSON.parse(fs.readFileSync(opt.sources[0].input,"utf8")),rad=opt.rad;
    if(stats.fail||S.length!==stats.count+1||rad!==.0000031)throw Error("closure");
    if(S.some(a=>a.x.some(v=>abs(v)>=20)))throw Error("controls");
    const R=opt.R;
    let w={slabs:0,deep:0,fail:0,tr:0,plate:100,height:100,pair:100};
    function drop(j,a,b,d,A){
        let N=steep(S[j-1],S[j],rad,a,b,A),W=strongCore(N,R,opt.maxD),Q=trial(N,R,opt.maxD);
        w.tr+=Q.tr+W.tr;
        if(W.count||Q.count||!(W.lo>.00001&&Q.lo>.00001&&W.gH>-1.39)){
            if(d>=opt.time){
                if(!w.fail)w.first={j,a,b,W,Q};
                w.fail++;return;
            }
            drop(j,a,(a+b)/2,d+1,A);drop(j,(a+b)/2,b,d+1,A);return;
        }
        w.deep=max(w.deep,d);w.slabs++;
        w.plate=min(w.plate,W.lo);w.height=min(w.height,W.gH);w.pair=min(w.pair,Q.lo);
    }
    w.init=initial(steep(S[0],S[0],rad));
    console.log("DIA_RANGE "+JSON.stringify(w.init));
    for(let j=1;j<S.length;j++){
        let check=box(null,S[j-1],S[j],rad);if(!(check.cost<.9&&check.bound<1.071))throw Error('predictor cost');let A=check.nodes;
        drop(j,0,1,0,A);
        if(w.fail)break;
    }
    let data=JSON.stringify(w),out=process.argv[3];fs.mkdirSync(out,{recursive:true});
    fs.writeFileSync(out+"/expanded.json",data);
    console.log("BOTH_CAP_STRIPS "+JSON.stringify({w,sha:require("node:crypto").createHash("sha256").update(data).digest("hex")}));
    if(w.fail)throw Error("undecided pairs");
}
run();
