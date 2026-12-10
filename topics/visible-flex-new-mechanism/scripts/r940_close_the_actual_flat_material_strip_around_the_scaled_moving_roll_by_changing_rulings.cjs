"use strict";
const pi=Math.PI;
const {sin,cos,tan,hypot,abs,max,min,sqrt,atan2}=Math;
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
const rows=(n,f)=>Array.from({length:n},(_,j)=>f(j));
const add=(a,b,t=1)=>[a[0]+t*b[0],a[1]+t*b[1],a[2]+t*b[2]];
const mul=(a,k)=>[k*a[0],k*a[1],k*a[2]];
const lin=(a,k,b,h)=>[k*a[0]+h*b[0],k*a[1]+h*b[1],k*a[2]+h*b[2]];
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const norm=a=>sqrt(dot(a,a));
const diff=(a,b)=>add(a,b,-1);
const sq=v=>{let s=0;for(let x of v)s+=x*x;return s};
function arc({X,T,V,N},k,q,h){
    const p=hypot(1,q),a=k*h*p,c=cos(a),s=sin(a);
    const u=lin(V,1/p,T,-q/p),w=lin(T,1/p,V,q/p);
    const D=abs(a)<1.e-5?1-a*a/6:s/a, E=abs(a)<1.e-5?a/2-a*a*a/24:(1-c)/a;
    const w1=lin(w,c,N,-s);
    return {X:add(X,add(lin(w,D,N,-E),u,-q),h/p),
        T:lin(w1,1/p,u,-q/p),V:lin(w1,q/p,u,1/p),N:lin(w,s,N,c)};
}
function position(cfg,x){
    const {k,l,lam}=cfg;
    let start=-l,end=-l,a=0,h=0,j=0;
    if(x<start)return [x-start,0,0];
    for(let i=0;i<k.length;++i){
        let e=i===k.length-1?x:min(x,-l+(i+1)*2*l/k.length),d=e-start,b=lam*k[i],g=a+b*d;
        h+=b===0?d*cos(a):(sin(g)-sin(a))/b;
        j+=b===0?d*sin(a):(cos(a)-cos(g))/b;
        a=g;start=e;if(e>=x)break;
    }
    return [h,j,a];
}
function head(cfg,t,s,y=0){
    let c=cos(t),d=sin(t);
    let [x,z,a]=position(cfg,s);
    let T=[c*cos(a),d,c*sin(a)],V=[-d*cos(a),c,-d*sin(a)],N=[sin(a),0,-cos(a)];
    return {X:[x,y+s*tan(t),z],T,V,N};
}
function interfaceFrames(cfg,t){
    let a=cfg.left,b=cfg.right;
    return [head(cfg,t,b),head(cfg,t,a),-tan(t),cfg.period-(b-a)/cos(t)];
}
function primitives(cfg,t,x,record=false){
    const [first,last,q0,length]=interfaceFrames(cfg,t);
    const n=cfg.N,parts=[],fix=[];
    const slack=cfg.strip,eps=cfg.smooth;
    let total=0,old=q0;
    for(let j=0;j<=n;j++){
        let q=j===n?q0:x[n+j];
        let s=slack*hypot(eps,q-old)+cfg.pad;
        total+=s;fix.push(s);old=q;
    }
    const L=(length-total)/n;
    let f=first,X=[],A=[],K=[],S=0;
    for(let j=0;j<=n;j++){
        if(record)parts.push({f,s:S,len:fix[j],k:0,q:0,j:-1-j});
        f={...f,X:add(f.X,f.T,fix[j])};
        S+=fix[j];
        if(j===n)break;
        let k=x[j],q=x[n+j];
        if(record)parts.push({f,s:S,len:L,k,q,j});
        f=arc(f,k,q,L);
        S+=L;
    }
    return {first,last,f,parts,total,L,S,err:[...diff(f.X,last.X),...diff(f.T,last.T),...diff(f.V,last.V),...diff(f.N,last.N)]};
}
function init(cfg){
    let n=cfg.N,a=cfg.left,b=cfg.right,ls=cfg.period-b+a,r=cfg.rad;
    let [x,z]=position(cfg,a),[u,v,t]=position(cfg,b),ga=pi-t/2;
    let c=cos(ga),s=sin(ga),d=c*(x-u)-s*(z-v),e=s*(x-u)+c*(z-v);
    function lengths(m){
        let l=(d-2*r*(2*sin(m)-sin(ga)))/cos(m),h=e/sin(m);
        return [r*(m-ga),(l-h)/2,2*r*m,(l+h)/2,r*(m-ga)];
    }
    let lo=pi/2+.000001,hi=1.92;
    for(let j=0;j<48;j++){
        let mid=(lo+hi)/2;
        if(lengths(mid).reduce((a,b)=>a+b)>ls)lo=mid;else hi=mid;
    }
    let h=lengths(lo),b0=0,L=ls/n,P=rows(2*n,()=>0);
    for(let i=0;i<5;i++){
        let k=[-1/r,0,1/r,0,-1/r][i];
        for(let j=0;j<n;j++)P[j]+=k*max(0,min((j+1)*L,b0+h[i])-max(j*L,b0))/L;
        b0+=h[i];
    }
    return P;
}
function factor(A,g){
    const n=g.length;
    for(let i=0;i<n;i++){
        for(let j=0;j<=i;j++){
            let v=A[i][j];
            for(let k=0;k<j;k++)v-=A[i][k]*A[j][k];
            A[i][j]=(j==i)?sqrt(max(v,1.e-24)):v/A[j][j];
        }
    }
    for(let i=0;i<n;i++){
        for(let j=0;j<i;j++)g[i]-=A[i][j]*g[j];
        g[i]/=A[i][i];
    }
    for(let i=n-1;i>=0;i--){
        for(let j=i+1;j<n;j++)g[i]-=A[j][i]*g[j];
        g[i]/=A[i][i];
    }
    return g;
}
function lm(x,residual,steps,mu=.0001){
    x=x.slice();let y=residual(x),energy=sq(y),n=x.length;
    for(let step=0;step<steps;step++){
        const J=rows(n,i=>{
            let a=x[i],e=2.e-6*(1+abs(a));x[i]=a+e;
            let t=residual(x);x[i]=a-e;let r=residual(x);x[i]=a;
            return Float64Array.from(r,(v,k)=>(t[k]-v)/(2*e));
        });
        function sum(a,b){let z=0;for(let j=0;j<a.length;j++)z+=a[j]*b[j];return z}
        const g=J.map(v=>-sum(v,y));
        const H=J.map((v,i)=>Float64Array.from(J,(w,j)=>j<=i?sum(v,w):0));
        let ok=false;
        for(let m=0;m<12;m++){
            let M=H.map((v,i)=>{let w=v.slice();w[i]+=mu*max(1,v[i]);return w});
            let dx=factor(M,g.slice());
            for(let r=1;r>=.125;r*=.5){
                let a=x.map((v,j)=>v+dx[j]*r),t=residual(a),z=sq(t);
                if(z<energy){
                    let predicted=0;
                    for(let j=0;j<n;j++)predicted+=dx[j]*r*(g[j]*(2-r)+mu*max(1,H[j][j])*r*dx[j]);
                    let gain=(energy-z)/max(1.e-26,predicted);
                    x=a;y=t;energy=z;
                    mu=max(1.e-13,mu*(gain>.72?.33:gain>.16?1:6));
                    ok=true;break;
                }
            }
            if(ok)break;mu*=10;
        }
        if(!ok||energy<1.e-24)break;
    }
    return {x,energy};
}
function residual(cfg,t,x,p,force){
    let h=primitives(cfg,t,x),r=h.err.map(z=>force*z);
    let n=cfg.N;
    r.push(40*min(0,h.L-.04));
    for(let i=0;i<n;i++){
        let k=x[i],q=x[n+i];
        r.push(5*max(0,abs(k)*(1+q*q)-cfg.focus));
        r.push(.001*q,.002*(k-p[i]),.001*(q-p[i+n]));
        if(i)r.push(.0005*(q-x[n+i-1]));
    }
    return r;
}
function trace(cfg,ts,p=init(cfg)){
    let data=[];
    for(let t of ts){
        let x=p;
        for(let w of [1,14,500])x=lm(x,z=>residual(cfg,t,z,p,w),cfg.steps).x;
        let q=primitives(cfg,t,x);
        data.push({t,x,L:q.L,err:sqrt(sq(q.err)),focus:max(...x.slice(0,cfg.N).map((k,i)=>abs(k)*(1+x[i+cfg.N]**2))),slope:max(...x.slice(cfg.N).map(abs))});
        p=x;
    }
    return data;
}


const nodes=[.0198550717512319,.1016667612931866,.2372337950418355,.4082826787521751,
             .5917173212478249,.7627662049581645,.8983332387068134,.9801449282487681];
const weights=[.0506142681451881,.1111905172266872,.1568533229389436,.1813418916891810,
               .1813418916891810,.1568533229389436,.1111905172266872,.0506142681451881];
function H(t){return t*t*t*t*(2.5-3*t+t*t)}
function turn(f,q,k0,k1,length,d=length){
    if(d===0)return f;
    if(k0===k1)return arc(f,k0,q,d);
    const {X,T,V,N}=f,p=hypot(1,q);
    let angle=s=>p*(k0*s+(k1-k0)*length*H(s/length));
    let a=angle(d),s=sin(a),c=cos(a),D=0,E=0;
    for(let j=0;j<8;j++){
        let z=angle(d*nodes[j]);D+=weights[j]*cos(z);E+=weights[j]*sin(z);
    }
    const u=lin(V,1/p,T,-q/p),w=lin(T,1/p,V,q/p),w1=lin(w,c,N,-s);
    return {X:add(X,add(lin(w,D,N,-E),u,-q),d/p),
        T:lin(w1,1/p,u,-q/p),V:lin(w1,q/p,u,1/p),N:lin(w,s,N,c)};
}
function truePosition(cfg,x){
    if(x<=-cfg.l)return [x+cfg.l,0,0];
    let e=cfg.ramp,s=-cfg.l,th=0;
    let f={X:[0,0,0],T:[1,0,0],V:[0,1,0],N:[0,0,-1]};
    for(let j=0;j<cfg.k.length;j++){
        const a=cfg.lam*cfg.k[j],b=cfg.lam*cfg.k[j+1];
        const end=j===cfg.k.length-1?x:min(x,-cfg.l+2*cfg.l*(j+1)/cfg.k.length-e);
        f=arc(f,a,0,end-s);th+=a*(end-s);s=end;
        if(s>=x)break;
        const ds=min(x-s,2*e);
        f=turn(f,0,a,b,2*e,ds);th+=a*ds+(b-a)*2*e*H(ds/(2*e));s+=ds;
        if(ds<2*e)break;
    }
    return [f.X[0],f.X[2],th];
}
const rimCache=new Map();
function trueHead(cfg,t,s){
    let [x,z,a]=truePosition(cfg,s),c=cos(t),d=sin(t);
    let T=[c*cos(a),d,c*sin(a)],V=[-d*cos(a),c,-d*sin(a)],N=[sin(a),0,-cos(a)];
    return {X:[x,s*tan(t),z],T,V,N};
}
function getEnds(cfg,t){
    let key=[cfg.lam,cfg.left,cfg.right,cfg.ramp,cfg.k.join(','),t].join('/');
    if(!rimCache.has(key))rimCache.set(key,[trueHead(cfg,t,cfg.right),trueHead(cfg,t,cfg.left)]);
    return rimCache.get(key);
}
function smoothArc(f,k,q,len,e,d=len){
    let h=k*len/(len-e);
    if(d<=e)return turn(f,q,0,h,e,d);
    f=turn(f,q,0,h,e);
    if(d<=len-e)return arc(f,h,q,d-e);
    f=arc(f,h,q,len-2*e);
    return turn(f,q,h,0,e,d-len+e);
}
function exactParts(cfg,t,x,record=false){
    const [first,last]=getEnds(cfg,t);
    let n=cfg.N,q0=-tan(t),L=cfg.period-(cfg.right-cfg.left)/cos(t);
    let s=0,f=first,q=q0,eps=cfg.round,parts=[],peaks=[],flat=[],old=q0;
    const k0=cfg.lam*cfg.k.at(-1)*cos(t)**2;
    for(let j=0;j<=n;j++){
        let q=j===n?q0:x[n+j];
        let l=cfg.strip*hypot(cfg.smooth,q-old)+cfg.pad;
        flat.push(l);L-=l;old=q;
    }
    const start=cfg.even&&k0===0?0:eps;L=(L-start)/n;
    if(record&&start>0)parts.push({f,s,len:eps,k:k0,q:q0,j:-n-2,taper:true});
    if(start>0){f=turn(f,q0,k0,0,eps);s+=eps;}
    for(let j=0;j<=n;j++){
        if(record)parts.push({f,s,len:flat[j],k:0,q:0,j:-1-j});
        f={...f,X:add(f.X,f.T,flat[j])};s+=flat[j];
        if(j===n)break;
        let k=x[j],q=x[n+j];
        if(record)parts.push({f,s,len:L,k,q,j});
        f=smoothArc(f,k,q,L,eps);s+=L;
        peaks.push(abs(k)*(1+q*q)*L/(L-eps));
    }
    let d=diff(f.X,last.X);
    let E=[...d,...mul(add(add(cross(last.T,f.T),cross(last.V,f.V)),cross(last.N,f.N)),.5)];
    return {first,last,f,L,S:s,parts,peaks,E,
        err:[...d,...diff(f.T,last.T),...diff(f.V,last.V),...diff(f.N,last.N)]};
}
function refine(cfg,t,x,niter=7,reg=1.e-11){
    const n=x.length;let steps=0,score;
    for(let j=0;j<niter;j++){
        const a=exactParts(cfg,t,x),r=a.E;
        if(sq(r)<1.e-27)break;
        const J=rows(n,i=>{
            let d=x[i],e=2.e-6*(1+abs(d));x[i]=d+e;
            let f=exactParts(cfg,t,x).E;x[i]=d-e;
            let b=exactParts(cfg,t,x).E;x[i]=d;
            return f.map((v,k)=>(v-b[k])/(2*e))
        });
        let Q=rows(6,i=>rows(6,k=>J.reduce((s,v)=>s+v[i]*v[k],i===k?reg:0)));
        const v=factor(Q,r.map(a=>-a));
        let dx=J.map(w=>w.reduce((s,u,i)=>s+u*v[i],0));
        let found=false;
        for(let alpha=1;alpha>1.e-4;alpha*=.5){
            let z=x.map((d,i)=>d+dx[i]*alpha);
            if(sq(exactParts(cfg,t,z).E)<sq(r)){
                found=true;x=z;break;
            }
        }
        if(!found)break;steps++;
    }
    const c=exactParts(cfg,t,x);
    return {t,x,L:c.L,steps,err:sqrt(sq(c.err)),focus:max(...c.peaks),slope:max(...x.slice(cfg.N).map(abs))};
}
function chain(cfg,h,n){
    let result=[];
    for(let i=0;i<=n*(h.length-1);i++){
        let a=min(Math.floor(i/n),h.length-2),r=i/n-a;
        let x=h[a].x.map((v,j)=>v*(1-r)+h[a+1].x[j]*r);
        let t=(1-r)*h[a].t+r*h[a+1].t;
        let u=refine(cfg,t,x);
        u.change=sqrt(sq(u.x.map((v,j)=>v-x[j])));
        result.push(u);
    }
    return result;
}


function shape(cfg,t,x,sub=4,width=cfg.strip,crop=cfg.vertices){
    let h=exactParts(cfg,t,x,true),m=6,core=[],rim=[];
    const ct=cos(t),p=cfg.phase/2+t;
    let corners=crop.map(([x,y])=>[x*cos(p)-y*sin(p),x*sin(p)+y*cos(p)]);
    let lo=cfg.left,hi=cfg.right,ns=max(50,20*sub);
    let knots=[...rows(ns+1,i=>lo+(hi-lo)*i/ns),...corners.map(t=>t[0])].sort((a,b)=>a-b);
    for(let s of knots){
        let z=trueHead(cfg,t,s),a=z.X[1]-width/ct,b=z.X[1]+width/ct;
        for(let j=0;j<corners.length;j++){
            let [l,u]=corners[j],[r,v]=corners[(j+1)%corners.length];
            if(s>=min(l,r)&&s<=max(l,r)){
                let h=(s-l)/(r-l),w=u+(v-u)*h;
                a=min(a,w);b=max(b,w);
            }
        }
        core.push({s,X:z.X,N:z.N,a,b});
    }
    const n=cfg.N;
    for(let part of h.parts){
        const {f,s,len,k,q,j}=part,flat=j<0,ind=-1-j;
        let q0=part.taper?q:flat?(ind===0?-tan(t):x[n+ind-1]):q,q1=part.taper?q:flat?(ind===n?-tan(t):x[n+ind]):q;
        let N=flat?max(1,Math.ceil(len*sub)):sub;
        for(let l=0;l<=N;l++){
            let v=l/N,ds=len*v,Z=part.taper?turn(f,q,k,0,len,ds):flat?arc(f,k,q,ds):smoothArc(f,k,q,len,cfg.round,ds),g=add(Z.V,Z.T,-(q0+v*(q1-q0)));
            for(let h of [-width,0,width]){
                let X=add(Z.X,g,h);
                rim.push({X,N:Z.N,j,t:v,h,s:s+ds});
            }
        }
    }
    return {rim,core};
}
function check(cfg,t,x,sub=4,width=cfg.strip){
    let {rim,core}=shape(cfg,t,x,sub,width);
    let D=0,K=0,J=0,B=0,D0=0,far=null,wit=null,hit=null;
    for(let i=0;i<rim.length;i++){
        let p=rim[i],a=p.X,N=p.N;
        for(let j=0;j<i;j++){
            let w=rim[j],q=diff(w.X,a),d2=dot(q,q);
            if(d2>D){D=d2;far=[i,j]}
            if(d2<.0036)continue;
            let k=2*max(abs(dot(q,N)),abs(dot(q,w.N)))/d2;
            if(k>K){K=k;wit=[i,j,p.s,w.s]}
        }
        for(let b of core){
            let dx=b.X[0]-a[0],dz=b.X[2]-a[2],v=b.a-a[1],w=b.b-a[1],q=dx*dx+dz*dz;
            let m=max(v*v,w*w)+q;
            if(m>D){D=m;far=[i,b.s]}
            let r=dx*N[0]+dz*N[2],u=N[1],base=abs(dx*b.N[0]+dz*b.N[2]),d=hypot(r,sqrt(q)*u);
            let ys=[v,w,max(v,min(w,0))];if(abs(u)>.0000001)ys.push((-r-d)/u,(-r+d)/u);
            for(let y of ys)if(y>=v&&y<=w&&q+y*y>.0036){
                let k=2*max(base,abs(r+u*y))/(q+y*y);
                if(k>J){J=k;hit=[i,p.j,p.s,p.h,b.s,y+a[1]]}
            }
        }
    }
    for(let a of core)for(let b of core)if(a.s>b.s){
        let d=(a.X[0]-b.X[0])**2+(a.X[2]-b.X[2])**2;
        D0=max(D0,d+max((a.a-b.b)**2,(a.b-b.a)**2));
        if(d>.0036)B=max(B,2*abs(dot(diff(a.X,b.X),a.N))/d,2*abs(dot(diff(a.X,b.X),b.N))/d)
    }
    return {D:sqrt(max(D,D0)),D0:sqrt(D0),far,ball:1/K,wit,crossing:1/J,hit,base:1/B};
}


function offsetCheck(cfg,t,x,R,sub=5,width=cfg.strip){
    let {rim,core}=shape(cfg,t,x,sub,width);
    let D=0,H=0,W=0,edge=null,indices=null;
    let p=rim.slice();
    for(let u of core){
        for(let y of [u.a,u.b,u.X[1]])p.push({X:[u.X[0],y,u.X[2]],N:u.N,s:u.s})
    }
    let base=rim.length;
    for(let i=0;i<p.length;i++){
        let a=p[i];
        for(let j=0;j<i;j++){
            let b=p[j],d=diff(b.X,a.X),z=dot(d,d),y=diff(b.N,a.N),l=dot(y,y),v=dot(y,d);
            let inner=z-2*R*v+R*R*l;
            if(inner>D){D=inner;edge=[i,j,a.s,b.s]}
            H=max(H,z+2*R*v+R*R*l);
            if(z<.01||i>=base&&j>=base)continue;
            let h=abs(dot(d,add(a.N,b.N))),rec=(h+sqrt(h*h+z*l))/z;
            if(rec>W){W=rec;indices=[i,j,a.s,b.s]}
        }
    }
    return {D:2*R+sqrt(D),outer:2*R+sqrt(H),edge,ball:1/W,indices};
}


function deck(cfg,t,sub=4,width=cfg.strip){
    let core=[],c=cos(t),s=sin(t);
    for(let g of [-1,1]){
        const p=cfg.phase/2+g*t;
        let poly=cfg.vertices.map(([x,y])=>[x*cos(p)-y*sin(p),g*(x*sin(p)+y*cos(p))]);
        let a=cfg.left,b=cfg.right;
        let grid=[...rows(24*sub+1,i=>a+(b-a)*i/(24*sub)),...poly.map(w=>w[0])];
        for(let x of grid){
            let z=trueHead(cfg,t,x),lo=z.X[1]-width/c,hi=z.X[1]+width/c;
            for(let i=0;i<poly.length;i++){
                let [a,h]=poly[i],[b,k]=poly[(i+1)%poly.length];
                if(x>=min(a,b)&&x<=max(a,b)){
                    let v=h+(k-h)*(x-a)/(b-a);lo=min(lo,v);hi=max(hi,v);
                }
            }
            core.push({g,x,X:z.X,N:z.N,lo,hi});
        }
    }
    return core;
}
function on(parts,cfg,t,x,i,v,y){
    const {f,k,q,len,j,taper}=parts[i];
    if(taper){
        let g=turn(f,q,k,0,len,v*len);
        return {X:add(g.X,add(g.V,g.T,-q),y),N:g.N};
    }
    if(j<0){
        let a=-j-1,u=a===0?-tan(t):x[cfg.N+a-1],w=a===cfg.N?-tan(t):x[cfg.N+a];
        let b=u+(w-u)*v;
        return {X:add(add(f.X,f.T,v*len-b*y),f.V,y),N:f.N};
    }
    let g=smoothArc(f,k,q,len,cfg.round,v*len);
    return {X:add(g.X,add(g.V,g.T,-q),y),N:g.N};
}
function pocket(cfg,t,x,sub,W=cfg.strip){
    const h=exactParts(cfg,t,x,true),m=h.parts.length;
    let u=[];
    for(let i=0;i<m;i++){
        let a=h.parts[i],n=a.j<0?1:sub;
        for(let k=0;k<=n;k++){
            if(a.j<0&&i>0&&k===0)continue;
            let r=k/n;
            for(let y of [-W,0,W]){
                let jet=on(h.parts,cfg,t,x,i,r,y);
                u.push({i,r,y,X:jet.X,N:jet.N});
            }
        }
    }
    return u;
}
const clamp=(x,a,b)=>max(a,min(x,b));
function supports(cfg,t,x,sub,W=cfg.strip){
    const C=deck(cfg,t,sub,W),B=pocket(cfg,t,x,sub,W);
    const R=cfg.pay,L=cfg.cap-2*R,crit=cfg.guard;
    let pairs=new Map(),peak=0,maxD=0,pc=0,pm=0,least=1.e6,w0,w1;
    function stencil(a,b,zone,i,j){
        let N=a.N,P=b.N,u=a.X,v=b.X;
        let dx=v[0]-u[0],dz=v[2]-u[2];
        let lx=N[0]+P[0],lz=N[2]+P[2],ly=N[1]+P[1];
        let q=(N[0]-P[0])**2+(N[1]-P[1])**2+(N[2]-P[2])**2;
        let sep=zone===1;
        let w=sep?clamp(u[1],b.lo,b.hi):v[1];
        let d2=dx*dx+dz*dz+(w-u[1])**2;
        if(d2<.015625)return;
        let y=sep?(abs(b.lo-u[1]+R*N[1])>abs(b.hi-u[1]+R*N[1])?b.lo:b.hi):v[1];
        if(!sep||b.g<0){
            let D=(dx+R*(N[0]-P[0]))**2+(dz+R*(N[2]-P[2]))**2+(y-u[1]+R*(N[1]-P[1]))**2;
            if(D>maxD){maxD=D;w1=[a.i,a.r,a.y,sep?b.x:b.i,y]}
            if(abs(t-.43)<1.e-10&&D>(L-.14)**2){
                let key='D/'+a.i+'/'+(sep?Math.round(b.x):'b'+b.i);
                if(!pairs.has(key)||D>pairs.get(key).value)pairs.set(key,{a,b,sig:0,sep,y,value:D});
            }
        }
        let pre=dx*lx+dz*lz;
        for(let g=-1;g<=1;g+=2){
            let dy=sep?clamp(u[1]+g*R*ly,b.lo,b.hi)-u[1]:v[1]-u[1];
            let n=dx*dx+dz*dz+dy*dy,m=g*(pre+dy*ly);
            let v0=(2*R*m+R*R*q)/n;
            if(v0<crit)continue;
            const key=zone+'-'+g+'-'+a.i+'-'+(sep?Math.round(b.x*1.5):b.i);
            if(!pairs.has(key)||v0>pairs.get(key).value)pairs.set(key,{a,b,sep,y:dy+u[1],sig:g,value:v0});
            let cur=(m+sqrt(m*m+n*q))/n;
            if(cur>peak){w0=[a.i,a.r,a.y,sep?b.x:b.i,dy+u[1]];peak=cur}
            if(sep)pc=max(pc,cur);else pm=max(pm,cur);
        }
    }
    for(let i=0;i<B.length;i++){
        for(let j=0;j<i;j++)stencil(B[i],B[j],0,i,j);
        for(let j=0;j<C.length;j++)stencil(B[i],C[j],1,i,j);
    }
    return {pairs:Array.from(pairs.values()),maxD:2*R+sqrt(maxD),ball:peak?1/peak:null,pc:pc?1/pc:null,pm:pm?1/pm:null,w0,w1};
}
function debts(cfg,t,x,ref,active,price){
    const h=exactParts(cfg,t,x,true),P=h.parts,R=cfg.pay;
    let r=h.E.map(v=>price*v);
    const cache=new Map();
    function lift(a){
        if(!cache.has(a))cache.set(a,on(P,cfg,t,x,a.i,a.r,a.y));
        return cache.get(a);
    }
    for(let q of active){
        let {sig:g,sep,y}=q,u=lift(q.a),w=sep?q.b:lift(q.b),d=diff(w.X,u.X);
        if(sep)d[1]=y-u.X[1];
        if(g===0){
            r.push(.65*max(0,norm(add(d,diff(u.N,w.N),R))+2*R-cfg.cap));continue;
        }
        let s=add(u.N,w.N),m=diff(u.N,w.N);
        r.push(max(0,((2*g*R*dot(d,s)+R*R*dot(m,m))/max(.009,dot(d,d))-1)));
    }
    for(let v of h.peaks)r.push(4*max(0,R*v-.984));
    for(let j=0;j<x.length;j++)r.push(cfg.pull*(x[j]-ref[j]));
    return r;
}
function fix(cfg,t,x){
    let v=x.slice(),history=[];
    for(let [sub,n,price] of cfg.repair){
        let g=supports(cfg,t,x,sub);
        history.push([g.ball,g.maxD,g.pairs.length]);
        if(t===0){
            const extend=y=>y.concat(rows(cfg.N,()=>0));
            let f=lm(x.slice(0,cfg.N),u=>debts(cfg,t,extend(u),v,g.pairs,price),n,.00007);
            x=extend(f.x);
        }else{
            let f=lm(x,u=>debts(cfg,t,u,v,g.pairs,price),n,.00007);
            x=f.x;
        }
    }
    let z=refine(cfg,t,x);z.history=history;
    return z;
}


function markcfg(cfg,t,x){
    const z=exactParts(cfg,t,x,true),c=cos(t),d=sin(t),q=-tan(t);
    return (u,v)=>{
        let s=u+v*q;
        s-=cfg.period*Math.floor((s-cfg.left/c)/cfg.period);
        if(s<=cfg.right/c){
            const g=trueHead(cfg,t,s*c);
            g.X[1]+=v/c;return g;
        }
        const a=s-cfg.right/c;
        for(let i=0;i<z.parts.length;++i){
            const m=z.parts[i],w=m.j<0&&!m.taper;
            let j=-1-m.j,alpha=w?(j===0?q:x[cfg.N+j-1]):m.q;
            let beta=w?(j===cfg.N?q:x[cfg.N+j]):m.q;
            let b=(a-m.s+(alpha-q)*v)/(m.len-(beta-alpha)*v);
            if(b>=-1.e-8&&b<=1+1.e-8)return on(z.parts,cfg,t,x,i,b,v);
        }
        throw Error("material coordinate not covered");
    };
}
function probeABC(cfg,frames,n=84){
    let pts=[...rows(n,i=>[-4.59+i*cfg.period/n,0]),...cfg.vertices.map(([x,y])=>[x*cos(.43)-y*sin(.43),x*sin(.43)+y*cos(.43)])];
    let m=pts.length;
    let S=frames.map(({t,x})=>{let f=markcfg(cfg,t,x);return pts.map(p=>f(...p))});
    let u=0,best=null,ct=0,r=cfg.want;
    for(let i=0;i<m;i++)for(let j=0;j<i;j++){
        let maxd=max(...S.map(h=>norm(diff(h[i].X,h[j].X))));
        if(maxd<2*r)continue;
        for(let k=0;k<S.length;k++){
            let a=S[k][i],b=S[k][j],w=diff(a.X,b.X),d=norm(w);
            if(d>=2*sqrt(3)*r)continue;
            let M=mul(add(a.X,b.X),.5),p=M;
            let B=[add(a.X,a.N,r),add(a.X,a.N,-r),add(b.X,b.N,r),add(b.X,b.N,-r)];
            if(max(norm(diff(B[0],B[2])),norm(diff(B[0],B[3])),norm(diff(B[1],B[2])),norm(diff(B[1],B[3])))>=4*r)continue;
            for(let s=0;s<18;s++)for(let b of B){
                let z=diff(p,b),q=norm(z);
                if(q>=1.99998*r)p=add(b,z,1.99997*r/q);
            }
            let dm=max(...B.map(b=>norm(diff(b,p))));
            if(dm>=2*r)continue;
            let L=hypot(d*.5,dm-r+norm(cross(w,diff(p,M)))/d);
            if(L>=2*r)continue;
            let U=4*r*Math.asin(L/(2*r));
            ct++;
            if(maxd/U>u){u=maxd/U;best={i,j,k,u,d,maxd,U,L,p}}
        }
    }
    return {ct,best};
}

function quality(cfg,row,n){
    const {t,x,err,focus,L}=row;
    const {pairs,...v}=supports(cfg,t,x,n);
    let valid=err<1.e-9&&L>2*cfg.round&&focus<=1/cfg.want&&(!v.ball||v.ball>cfg.want);
    return {t,err,focus,L,valid,...v};
}
function exportFile(data,name,path){
    const bytes=JSON.stringify(data);
    require("node:fs").writeFileSync(path+"/"+name+".json",bytes);
    log("RIBBON_DATA",{name,sha:require("node:crypto").createHash("sha256").update(bytes).digest("hex")});
}
function log(key,record){console.log(key+" "+JSON.stringify(record));}
function assess(cfg,arr,stage,n){
    const a=arr.map(u=>quality(cfg,u,n));
    let worst=a.reduce((p,q)=>(p.ball??2)<(q.ball??2)?p:q);
    let high=a.reduce((p,q)=>p.focus>q.focus?p:q);
    let bad=a.filter(t=>!t.valid).map(o=>o.t);
    log("RIBBON_REAL",{stage,n,phases:2*a.length-1,first:a[0],last:a.at(-1),worst,high,
        maxWrap:max(...a.map(v=>v.err)),bad:bad.length,witness:bad.slice(0,12)});
    return a;
}
function main(){
    const fs=require("node:fs"),cfg=JSON.parse(fs.readFileSync(process.argv[2],"utf8"));
    const dest=process.argv[3];fs.mkdirSync(dest,{recursive:true});
    const base=trace(cfg,rows(8,i=>i*.43/7));
    log("SEED_ERRORS",{phase:base.map(z=>z.t),focus:base.map(z=>z.focus),wrap:base.map(z=>z.err)});
    const smooth=chain(cfg,base,4);
    const entry=assess(cfg,smooth,"smoothed",5);
    exportFile({cfg,smooth,entry},"smoothed",dest);
    let arr=[];
    for(let [i,r] of smooth.entries()){
        let a=fix(cfg,r.t,r.x);
        if(a.t===0&&a.x.slice(cfg.N).some(v=>abs(v)>1.e-10))throw Error("nonplanar middle");
        arr.push(a);log("PHYSICAL_FIX",{i,t:a.t,focus:a.focus,err:a.err});
    }
    let rep=assess(cfg,arr,"active",9);
    exportFile({cfg,arr,rep},"active",dest);
    for(let j=0;j<cfg.midpasses;j++){
        const pool=chain(cfg,arr,2),pre=assess(cfg,pool,"pre-"+j,6);
        let paid=0;
        arr=pool.map((p,i)=>{
            if(pre[i].valid)return p;
            paid++;
            return fix(cfg,p.t,p.x);
        });
        rep=assess(cfg,arr,"resolved-"+j,9);
        log("MORE_CONTACTS",{j,paid});
        exportFile({cfg,arr,rep},"resolved-"+j,dest);
    }
    let sample=arr.filter((z,i)=>i%cfg.bridge_skip===0||i===arr.length-1);
    let full=[...sample.slice(1).reverse().map(p=>({t:-p.t,x:p.x.map((v,i)=>i<cfg.N?v:-v)})),...sample];
    let bridge=probeABC(cfg,full,cfg.bridge_grid);
    log("ACTUAL_BRIDGE",{phases:full.length,...bridge});
    let neg=arr.at(-1);
    let y=neg.x.map((v,i)=>i<cfg.N?v:-v);
    let start=check(cfg,-neg.t,y,12);
    let initCore=offsetCheck(cfg,-neg.t,y,cfg.want,10);
    let center=check(cfg,0,arr[0].x,12);
    log("RIBBON_SPAN",{start,center,initCore});
}
module.exports={init,residual,pi,sin,cos,tan,hypot,abs,max,min,sqrt,atan2,dot,rows,add,mul,lin,cross,norm,diff,sq,arc,position,turn,smoothArc,lm,pocket,deck,debts,exportFile,log,assess,probeABC,markcfg,trace,exactParts,primitive:primitives,refine,fix,check,supports,shape,offsetCheck,truePosition,trueHead,on,quality,chain};
if(require.main===module)main();
