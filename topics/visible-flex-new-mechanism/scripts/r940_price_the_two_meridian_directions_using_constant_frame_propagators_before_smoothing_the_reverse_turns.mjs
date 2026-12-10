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
function inspect(){
    let out=[];
    for(const b of [.6,.64,.68,.72,.76,.80,.84,.88,.92]){
        let good=[],wide=[];
        for(let i=0;i<=28;i++)for(let j=0;j<=11;j++)for(let k=0;k<=7;k++){
            const w=1.30+.027*i,c1=.5+.2*j,m1=.18*k;
            let s=budget(root(w,b,c1,m1));
            if(Math.abs(s.defect)>1e-8||s.cb<.24||s.sb<=0||s.vz<0||s.nz<0||s.rmark<1.42*s.hmark||s.focal>.972||s.room<.027)continue;
            good.push(s);if(s.room>=.105)wide.push(s);
        }
        let sort=(a,b)=>b.vz-a.vz;
        let best=good.sort(sort)[0],second=wide.sort(sort)[0];
        if(best)out.push({b,n:good.length,best,second});
    }
    return out;
}

const a=inspect();
for(const {b,n,best,second} of a)console.log("REVERSED_AXES",JSON.stringify({b,n,high:best.vz,room:best.room,wider:second?.vz}));
console.log("SELECTED_SCREW",JSON.stringify(budget(root(1.3,.72,2.1,1.26))));
