// Exact elementary propagation in a frame referred to the diagonal T,N,V.
const sin=Math.sin, cos=Math.cos, sqrt=Math.sqrt, sq=x=>x*x, pi=Math.PI;
function propagate(initial,c,m,l){
    const w=Math.hypot(c,m),u=sin(w*l)/w,v=(1-cos(w*l))/(w*w),d=(l-u)/(w*w);
    const [T,N,V,I]=initial;
    const add=(a,b,f,g=0)=>T.map((t,j)=>a*t+b*N[j]+f*V[j]+g*I[j]);
    return [add(1-c*c*v,c*u,-c*m*v),add(-c*u,cos(w*l),-m*u),
            add(-c*m*v,m*u,1-m*m*v),add(l-c*c*d,c*v,-c*m*d,1)];
}
const identity=[[1,0,0],[0,1,0],[0,0,1],[0,0,0]];
function state(w,lam,b,c1,m1){
    const c=w/Math.hypot(1,lam),m=-lam*c;
    const A=propagate(identity,c,m,b),B=propagate(A,c1,m1,1-b);
    const [T,N,V,I]=B;
    const cb=T[0]*Math.SQRT2,sb=T[2]*Math.SQRT2;
    const h=r=>r[0]*sb-r[2]*cb,base=r=>r[0]*cb+r[2]*sb;
    const a=Math.SQRT2*base(I),x0=I[1]+base(I),z=h(I),vz=-h(V),nz=-h(N);
    const f=propagate(identity,c,m,b-.007)[3],hmark=h(f),rmark=Math.hypot(x0-f[1],base(f));
    return {w,lam,b,c,m,c1,m1,a,x0,z,vz,nz,hmark,rmark,cb,sb,defect:T[1]-Math.SQRT1_2};
}
function root(w,b,c1,m1){
    let lo=.036,hi=2.5
    for(let j=0;j<49;j++){
        let mid=(lo+hi)/2,s=state(w,mid,b,c1,m1);
        if(s.defect>0)lo=mid;else hi=mid;
    }
    return state(w,(lo+hi)/2,b,c1,m1)
}
function budget(s){
    const {w,lam,b,c,m,c1,m1,a,x0,z,vz,nz,hmark:r,rmark,cb,sb}=s;
    let R=r/.30,reach=.20*R;
    const focal=reach*Math.max(c*(1+lam*lam),c1+m1*m1/c1);
    const ctr=Math.hypot(a-reach*vz,z-reach*nz)+reach;
    const req=r*Math.sqrt(1+2*sq(r/rmark));
    const phi=Math.atan2(vz,nz);
    const L=a+reach*(pi-phi-Math.sin(phi));
    const H=req+.03;
    const delta=Math.hypot(a+reach*Math.sin(phi),H-z+reach*(1-Math.cos(phi)));
    const rho=4*reach;
    const lower=delta<rho?rho*(pi-Math.asin(delta/rho))-reach*phi:0;
    return {...s,R,reach,focal,ctr,req,L,lower,room:R-Math.max(ctr,x0,Math.hypot(a,z)),delta};
}
function spline(ctrl,x){
    let i=Math.floor(x),t=x-i,d=1-t;
    if(i===ctrl.length-3){i--;t=1;d=0}
    const A=ctrl[i],B=ctrl[i+1],C=ctrl[i+2],D=ctrl[i+3]
    return [(d*d*d*A+(4-6*t*t+3*t*t*t)*B+(4-6*d*d+3*d*d*d)*C+t*t*t*D)/6,
       (-d*d*A+(-4*t+3*t*t)*B+(4*d-3*d*d)*C+t*t*D)/2];
}
function line(v,g,i,n){
    let L=v[0],m=(v.length-2)/2+1,R=g.a,Z=i?-g.z:g.z,p=Math.atan2(g.vz,g.nz)
    let θ=i?pi-p:p
    let u=v.slice(2+(m-1)*i,2+(m-1)*(i+1))
    let P=[u[0],(3*θ-u[0])/2,...u,0,-u.at(-1)]
    let rows=[];
    for(let k=0;k<=n;k++){
        let [a,b]=spline(P,k*m/n),jx=cos(a),jz=sin(a)
        rows.push([R,Z,a,-m*b/L,R*jz+Z*jx,Math.hypot(R,Z),R*jz,Z*jx]);
        if(k<n){
            let al=spline(P,(k+.5)*m/n)[0],ar=spline(P,(k+1)*m/n)[0]
            R-=L*(jx+4*cos(al)+cos(ar))/(6*n);
            Z+=L*(jz+4*sin(al)+sin(ar))/(6*n);
        }
    }
    return rows
}
const inner=(a,b)=>{let u=0;for(let i=0;i<a.length;i++)u+=a[i]*b[i];return u}
function solveLinear(A,B){
   let m=B.length,x=B.slice()
   for(let i=0;i<m;i++){
      let v=A[i],r=1/v[i]
      for(let j=i+1;j<m;j++){
          let l=A[j],h=l[i]*r;x[j]-=h*x[i]
          for(let k=i;k<m;k++)l[k]-=h*v[k]
      }
   }
   for(let i=m-1;i>=0;i--){
      let s=x[i];
      for(let j=i+1;j<m;j++)s-=A[i][j]*x[j]
      x[i]=s/A[i][i]
   }
   return x
}
function gn(x,F,steps,mu=.04){
    let e=F(x),cost=inner(e,e)
    for(let k=0;k<steps;k++){
        let J=x.map((a,i)=>{
            x[i]+=1.e-6
            let q=F(x)
            x[i]=a
            for(let j=0;j<q.length;j++)q[j]=(q[j]-e[j])*1.e6
            return q
        })
        let M=J.map((a,i)=>J.map((b,j)=>inner(a,b)+(i===j?mu:0)))
        let d=solveLinear(M,J.map(a=>-inner(a,e)))
        let updated=false
        for(let s=1;s>.0003;s*=.5){
            let y=x.map((t,i)=>t+s*d[i])
            if(y[0]<.5||y[0]>3.8)continue
            let q=F(y),loss=inner(q,q)
            if(loss<cost){
                x=y;cost=loss;e=q;updated=true
                mu=Math.max(.0000004,mu*(s===1?.55:s<.25?2.5:1.1))
                break
            }
        }
        if(!updated)mu*=6
        if(mu>1e8)break
    }
    return {x,cost}
}
const pos=x=>Math.max(x,0)
function two(v,g,n,opt){
    let [L,H]=v, a=line(v,g,0,n),b=line(v,g,1,n);
    let f=[pos(.463-H)*9,pos(H-opt.cap)*10,pos(1.1-L)*8],m=1/Math.sqrt(n)
    for(let p of [a,b]){
        let j=p.at(-1)
        f.push(opt.ends*j[0],opt.ends*(j[1]-H))
        for(let k=0;k<=n;k++){
           let [r,z,t,q,q0,r0,s1,s2]=p[k]
           let h=opt.w
           f.push(1.6*m*pos(.278*(sq(sin(t))+h*sq(cos(t)))-s1-h*s2),
            10*m*pos(r0-opt.cap),2*m*pos(.28*(1-k/n)-r),1.6*m*pos(Math.abs(q)*opt.R-.98))
           if(k)f.push(opt.smooth*m*(q-p[k-1][3]))
        }
    }
    for(let k=0;k<=n;k++)f.push(opt.sign*m*pos(-a[k][3]*b[k][3]))
    return f
}
function initial(g,m,L,H,w){
    let α=Math.atan2(g.vz,g.nz)
    return [L,H,...[α,pi-α].flatMap((u,j)=>Array.from({length:m-1},(_,i)=>{
        let t=(i+1)/m;
        return (1-t)*u+(j?.04:w)*sin(2*pi*t)+((j?.02:.24)*sin(pi*t))
    }))]
}
function summary(x,g,n){
    let arcs=[line(x,g,0,n),line(x,g,1,n)]
    let a=arcs.map(p=>({r:p.at(-1)[0],z:p.at(-1)[1],support:Math.min(...p.map(t=>t[4])),rad:Math.max(...p.map(t=>t[5])),bend:Math.max(...p.map(t=>Math.abs(t[3]))),final:p.at(-1)[3]}))
    let height=a[1].z-a[0].z
    let bad=Math.min(...arcs[0].map((t,j)=>t[3]*arcs[1][j][3]))
    return {...{L:x[0],H:x[1]},a,bad}
}

const g=root(1.30,.72,2.1,1.26);
for(let w of [1.8,3,4.5]){
 let opt={ends:7,cap:1.322,w,R:.266,smooth:.001,sign:0}
 let u=gn(initial(g,15,1.75,.53,.67),v=>two(v,g,60,opt),60)
 console.log("LIMIT_MERIDIANS",JSON.stringify({w,cost:u.cost,measurement:summary(u.x,g,512)}));
}
