// Numerical Fermi shooting at a nominal central circle. Quantities from this file are sampled.
// The original R9009 target and physical registration are evaluated separately by audit_original.py.
const P=Math.PI,tw=2*P,r=.3580800775,p=1.000028485,xi=.50006154983;
const vadd=(a,b,k=1)=>a.map((x,i)=>x+k*b[i]);
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],len=a=>Math.hypot(...a);
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const vmul=(x,k)=>x.map(v=>v*k);
function matmul(F,G){
    let S=[];
    for(let i=0;i<3;i++)for(let j=0;j<3;j++)S.push(F[3*i]*G[j]+F[3*i+1]*G[j+3]+F[3*i+2]*G[j+6]);
    return S
}
function skewRot(x,z,h){
    let om=Math.hypot(x,z),aa=Math.sin(om*h)/om,cc=2*(Math.sin(om*h/2)/om)**2;
    return [1-cc*z*z,-aa*z,cc*x*z,aa*z,1-cc*(x*x+z*z),-aa*x,cc*x*z,aa*x,1-cc*x*x]
}
function makeCentral(N,B,NN=48){
    let X=[],V=[],k0=[],F=[0,-1,0,1,0,0,0,0,1],loc=[0,0,0],M,dt=tw/(NN*N);
    for(let i=0;i<=N;i++){
        let th=tw*i/N,cc=-.025*(1+.85*Math.cos(3*th)),kg=-p/r,ka=Math.hypot(kg,cc),ca=kg/ka,sa=cc/ka;
        X.push(loc.slice());
        V.push([0,1,2].map(j=>ca*F[3*j+1]+sa*F[3*j+2]));
        let b=-(B-.06375*p/(p*p+(r*cc)**2))*Math.sin(3*th);
        k0.push(b*b/cc);
        if(i===N/3)M=matmul(F,[0,1,0,-1,0,0,0,0,1]);
        for(let j=0;j<NN;j++){
            let t=th+dt*(j+.5),c=-.025*(1+.85*Math.cos(3*t)),A=skewRot(r*B*Math.sin(3*t),Math.hypot(p,r*c),dt),G=matmul(F,A);
            for(let k=0;k<3;k++)loc[k]+=.5*dt*r*(F[3*k]+G[3*k]);
            F=G
        }
    }
    let tr=M[0]+M[4]+M[8],az=[M[7]-M[5],M[2]-M[6],M[3]-M[1]];
    az=vmul(az,1/len(az));
    if(az[2]<0)az=vmul(az,-1);
    let ey=[0,1,0],ex=cross(ey,az);
    ex=vmul(ex,1/len(ex));
    ey=cross(az,ex);
    let center=[0,0,0];
    X=X.slice(0,N);
    V=V.slice(0,N);
    for(const x of X)center=vadd(center,x,1/N);
    let xx=X.map(x=>[ex,ey,az].map(u=>dot(u,vadd(x,center,-1)))),vv=V.map(v=>[ex,ey,az].map(u=>dot(u,v)));
    return {
        X:xx,V:vv,k:k0.slice(0,N),tr,az,B
    }
}
function bsolve(N,NN){
    let a=.125,b=.16;
    for(let k=0;k<33;k++){
        let t=(a+b)*.5;
        if(makeCentral(N,t,NN).tr<0)a=t;
        else b=t
    }
    return makeCentral(N,.5*(a+b),NN)
}
function geo(y){
    let l=y<=.5,u=l?tw*y:P*(2*y-1),ff=l?-.5014824793677607:.7931279734076653,kk=l?.06410821791077513:0,s=Math.sin(u),c=Math.cos(u),phi=P*y*y*(3-2*y)+ff*s**3+kk*s**3*c,ph1=6*P*y*(1-y)+6*P*ff*s*s*c+tw*kk*(3*s*s*c*c-s**4),el=1+.1*(Math.hypot(ph1,.5)-4);
    return [phi,ph1,el]
}
function deriv(x,i){
    let n=x.length,y=new Array(3),h=tw/n;
    for(let j=0;j<3;j++)y[j]=(45*(x[(i+1)%n][j]-x[(i+n-1)%n][j])-9*(x[(i+2)%n][j]-x[(i+n-2)%n][j])+(x[(i+3)%n][j]-x[(i+n-3)%n][j]))/(60*h);
    return y
}
function coreWeight(distance, width) {
    const h=Math.abs(distance), t=Math.max(0,Math.min(1,(h-.14)/.04));
    return (1-t*t*t*(10+t*(-15+6*t)))*Math.exp(-((h/width)**2));
}
function evolve(c,end,steps,coeff=[],opt={
}){
    let X=c.X,V=c.V,N=X.length,h=(end-xi)/steps,stats=[],lo=Math.min(end,xi),range=Math.abs(end-xi);
    let ctx=opt.ctx||[[.23,.15,0],[.54,.19,0],[.80,.16,0],[.23,.15,3],[.54,.19,3],[.80,.16,3],[.23,.15,6],[.54,.19,6],[.80,.16,6]];
    let path=opt.path?[X]:[],nang=N,Fang=ctx.map(q=>Array.from({
        length:N
    },(_,i)=>Math.cos(q[2]*tw*i/N)));
    function rhs(y,x,v){
        const [phi,p1,ell]=geo(y),w=coreWeight(y-xi,opt.core||.012),q=(y-xi)/(end-xi),basis=ctx.map(z=>{
            let a=(q-z[0])/z[1];
            return Math.abs(a)>=1?0:(1-a*a)**3
        });
        let Y=[],Z=[];
        for(let i=0;i<N;i++){
            let d=deriv(x,i),n=cross(v[i],d),a=-(1-w)*p1+w*geo(xi)[2]*c.k[i];
            for(let j=0;j<coeff.length;j++)a+=coeff[j]*basis[j]*Fang[j][i];
            Y.push(vmul(v[i],ell));
            Z.push(vmul(n,a/len(n)))
        }
        return [Y,Z]
    }
    for(let j=0;j<steps;j++){
        let y=xi+j*h,[d,e]=rhs(y,X,V),[d2,e2]=rhs(y+h/2,X.map((v,i)=>vadd(v,d[i],h/2)),V.map((v,i)=>vadd(v,e[i],h/2))),[d3,e3]=rhs(y+h/2,X.map((v,i)=>vadd(v,d2[i],h/2)),V.map((v,i)=>vadd(v,e2[i],h/2))),[d4,e4]=rhs(y+h,X.map((v,i)=>vadd(v,d3[i],h)),V.map((v,i)=>vadd(v,e3[i],h)));
        X=X.map((v,i)=>v.map((x,k)=>x+h/6*(d[i][k]+2*d2[i][k]+2*d3[i][k]+d4[i][k])));
        V=V.map((v,i)=>v.map((x,k)=>x+h/6*(e[i][k]+2*e2[i][k]+2*e3[i][k]+e4[i][k])));
        if(opt.path)path.push(X);
        if(j%Math.max(1,Math.floor(steps/20))===0){
            let J=X.map((v,i)=>len(deriv(X,i)));
            stats.push([y,Math.min(...J),Math.max(...J)])
        }
    }
    let radial=[],tan=[],sped=[],height=[];
    for(let i=0;i<N;i++){
        let t=tw*i/N,co=Math.cos(t),si=Math.sin(t);
        radial.push(V[i][0]*co+V[i][1]*si);
        tan.push(V[i][1]*co-V[i][0]*si);
        sped.push(len(deriv(X,i)));
        height.push(X[i][2])
    }
    function proj(arr,maxk=36){
        let out=[];
        for(let k=0;k<=maxk;k+=3){
            out.push(arr.reduce((a,v,i)=>a+(k?2:1)*v*Math.cos(tw*i*k/N)/N,0));
            if(k)out.push(arr.reduce((a,v,i)=>a+2*v*Math.sin(tw*i*k/N)/N,0))
        }
        return out
    }
    return {
        X,V,path,radial:proj(radial),tan:proj(tan),speed:proj(sped),zspread:Math.max(...height)-Math.min(...height),tilt:Math.max(...V.map(v=>Math.hypot(v[0],v[1]))),stats
    }
}
function dense(A,b){
    let n=b.length;
    let z=A.map((r,i)=>r.concat([b[i]]));
    for(let i=0;i<n;i++){
        let j=i;
        for(let v=i+1;v<n;v++)if(Math.abs(z[v][i])>Math.abs(z[j][i]))j=v;
        if(j!==i)[z[i],z[j]]=[z[j],z[i]];
        let s=z[i][i];
        if(Math.abs(s)<1e-18)throw 'singular';
        for(let k=i;k<=n;k++)z[i][k]/=s;
        for(let v=0;v<n;v++)if(v!==i){
            s=z[v][i];
            for(let k=i;k<=n;k++)z[v][k]-=s*z[i][k]
        }
    }
    return z.map(r=>r[n])
}
function opt(c,end,steps,nm,nit,xx=null,arg={
}){
    const cen=arg.cen||[.13,.36,.64,.85],ctx=[];
    for(let k=0;k<=nm;k++)for(let j=0;j<cen.length;j++)ctx.push([cen[j],arg.width||.18,3*k]);
    let x=xx||ctx.map(z=>0),N=c.X.length;
    function val(x){
        let z=evolve(c,end,steps,x,{
            ctx,core:arg.core||.012
        }),f=[z.radial[0],(z.speed[0]-(end?(arg.rim||.5):.17))*3];
        for(let k=1;k<=nm;k++)f.push(z.radial[2*k-1],z.tan[2*k],z.speed[2*k-1]*3);
        if(arg.amp!==undefined){
            let a=z.X.reduce((sum,v,i)=>{
                let t=tw*i/N;
                return sum+2*(Math.cos(t)*v[0]+Math.sin(t)*v[1])*Math.cos(3*t)/N
            },0);
            f.push((a-arg.amp)*3)
        }
        return [f,z]
    }
    const mag=f=>Math.sqrt(f.reduce((a,b)=>a+b*b,0)),hist=[];
    for(let j=0;j<nit;j++){
        let [f,z]=val(x),e=.0002,J=x.map((cv,k)=>{
            let q=x.slice();
            q[k]+=e;
            return val(q)[0].map((v,i)=>(v-f[i])/e)
        }),M=J.map((a,i)=>J.map((b,k)=>a.reduce((v,t,h)=>v+t*b[h],0)+(i===k?(arg.reg||3e-8):0))),rhs=J.map(a=>-a.reduce((v,t,h)=>v+t*f[h],0)),d=dense(M,rhs);
        let accepted=0;
        for(let w=1;w>=1/128;w/=2){
            let xx=x.map((v,i)=>v+w*d[i]),ff=val(xx)[0];
            if(mag(ff)<mag(f)){
                x=xx;
                accepted=w;
                break
            }
        }
        hist.push([j,mag(f),z.tilt,z.zspread,accepted,Math.max(...x.map(Math.abs))]);
        if(!accepted)break
    }
    let [f,z]=val(x);
    return {
        x,ctx,hist,f,z,mag:mag(f)
    }
}
function bessel(n,z){
    let m=Math.abs(n),v=1;
    for(let a=1;a<=m;a++)v*=z/2/a;
    let sum=v;
    for(let a=1;a<=15;a++){
        v*=-z*z/(4*a*(m+a));
        sum+=v
    }
    return n<0&&m%2?-sum:sum
}
function target(end,u,R){
    if(end){
        let x=0,y=0;
        for(let k=-10;k<=10;k++){
            let m=1+3*k,v=R*bessel(k,.19)/m;
            x+=v*Math.cos(m*u);
            y+=v*Math.sin(m*u)
        }
        return [x,y,0]
    }
    let L=tw/3,j=Math.floor(u/L),v=u-j*L;
    function integ(b){
        let xx=0,yy=0,M=144;
        for(let k=0;k<M;k++){
            let t=(k+.5)*b/M,h=(t-L*.5)/(P/9),f=Math.abs(h)<1?h*Math.exp(1-1/(1-h*h)):0,d=1e-5*f;
            xx+=.17*(-Math.sin(t+d)+Math.sin(t))*b/M;
            yy+=.17*(Math.cos(t+d)-Math.cos(t))*b/M
        }
        return[xx,yy]
    }
    const int=integ(L),cos=Math.cos(L)-1,sin=Math.sin(L),cent=(int[0]*cos+int[1]*sin)/(cos*cos+sin*sin),df=integ(v);
    return [.17*Math.cos(u)+Math.cos(j*L)*(cent+df[0])-Math.sin(j*L)*df[1],.17*Math.sin(u)+Math.sin(j*L)*(cent+df[0])+Math.cos(j*L)*df[1],0]
}
function finish(out,end,N,band=.16,R=.5){
    let path=out.path.map(a=>a.map(v=>v.slice())),n=path.length-1,E=out.X,V=out.V,e=geo(end)[2],height=E.reduce((s,v)=>s+v[2]/N,0),d0=[],d1=[];
    for(let i=0;i<N;i++){
        let tg=target(end,tw*i/N,R);
        tg[2]=height;
        d0.push(vadd(tg,E[i],-1));
        d1.push(vmul(vadd([0,0,end?-1:1],V[i],-1),e))
    }
    const sg=end?1:-1;
    for(let j=0;j<=n;j++){
        let y=xi+(end-xi)*j/n,t=Math.max(0,1-Math.abs(end-y)/band),h0=t**3*(10+t*(-15+6*t)),h1=t**3*(-4+t*(7-3*t));
        path[j]=path[j].map((v,i)=>vadd(vadd(v,d0[i],h0),d1[i],sg*band*h1))
    }
    return {
        path,height,dx:Math.max(...d0.map(len)),dv:Math.max(...d1.map(len))
    }
}
function fdw(t,d){
    let nn=t.length,a=t.map((b,j)=>{
        let l=1;
        for(let i=0;i<nn;i++)if(i!==j)l*=t[j]-t[i];
        let poly=[1];
        for(let i=0;i<nn;i++)if(i!==j){
            let q=new Array(poly.length+1).fill(0);
            for(let k=0;k<poly.length;k++){
                q[k]-=t[i]*poly[k];
                q[k+1]+=poly[k]
            }
            poly=q
        }
        return poly[d]*(d===2?2:1)/l
    });
    return a
}
function inspect(inn,outer,N,S){
    let dz=.061-inn.height,peak=0,az=0,maE=0,maF=0,D=0,minZ=1e9,minA=1e9,where=null,rows=[];
    for(const [h,end] of [[inn,0],[outer,1]]){
        let path=h.path;
        for(let i=0;i<=S;i++){
            let ys=xi+(end-xi)*i/S,dy=(end-xi)/S,st=Math.min(S-6,Math.max(0,i-3)),nodes=Array.from({
                length:7
            },(_,j)=>j+st-i),www=fdw(nodes,1),qqq=fdw(nodes,2),x=path[i],w=x.map((q,k)=>deriv(x,k)),ww=w.map((q,k)=>deriv(w,k)),vy=[],ayy=[];
            for(let k=0;k<N;k++){
                let vv=[0,0,0],aa=[0,0,0];
                for(let j=0;j<7;j++){
                    vv=vadd(vv,path[st+j][k],www[j]/dy);
                    aa=vadd(aa,path[st+j][k],qqq[j]/(dy*dy))
                }
                vy.push(vv);
                ayy.push(aa)
            }
            let Gs=w.map(v=>dot(v,v)),g=Gs.reduce((a,b)=>a+b,0)/N,el=geo(ys)[2];
            let max=0;
            for(let k=0;k<N;k++){
                let vv=vy[k],wu=w[k],no=cross(vv,wu),A0=len(no),E=dot(vv,vv),F=dot(vv,wu),G=Gs[k],j=deriv(vy,k);
                no=vmul(no,1/A0);
                let a=dot(no,ayy[k]),b=dot(no,j),c=dot(no,ww[k]),K=(a*c-b*b)/A0**2,H=(G*a-2*F*b+E*c)/(2*A0**2),kap=Math.abs(H)+Math.sqrt(Math.max(0,H*H-K));
                if(kap>peak){
                    peak=kap;
                    where=[ys,tw*k/N]
                }
                minA=Math.min(minA,A0);
                let xx=x[k].slice();
                xx[2]+=dz;
                D=Math.max(D,2*len(xx));
                minZ=Math.min(minZ,xx[2]);
                maE=Math.max(maE,Math.abs(E/el**2-1));
                maF=Math.max(maF,Math.abs(F)/(el*Math.sqrt(g)));
                max=Math.max(max,Math.abs(G/g-1));
            }
            az=Math.max(az,max);
            if(i%10===0)rows.push([ys,Math.sqrt(g),max])
        }
    }
    return {
        peak,where,angularG:az,Erefell:maE,F:maF,DupperSample:D,minZ,minA,innerdx:inn.dx,innerdv:inn.dv,outerdx:outer.dx,outerdv:outer.dv,heights:[inn.height+dz,outer.height+dz],rows
    }
}
function whole(N,S,cin,cout,a=.16){
    let C=bsolve(N,48),res=[];
    for(const [end,coeff] of [[0,cin],[1,cout]]){
        let ctx=[];
        for(let k=0;k<coeff.length/4;k++)for(let cc of [.13,.36,.64,.85])ctx.push([cc,.18,3*k]);
        let o=evolve(C,end,S,coeff,{
            ctx,path:true
        });
        res.push(finish(o,end,N,a,.5))
    }
    return inspect(res[0],res[1],N,S)
}
function produce() {
    const coarseOuter=opt(bsolve(60,30),1,60,3,5,null,{
        amp:.0346,rim:.500
    });
    const fineOuter=opt(bsolve(96,24),1,90,6,5,coarseOuter.x.concat(Array(12).fill(0)),{
        amp:.0346,rim:.500
    });
    const inner=opt(bsolve(72,30),0,80,5,6,null,{
        amp:0,rim:.17
    });
    return [inner.x,fineOuter.x];
}
function main() {
    const N=Number(process.argv[2]||144), steps=Number(process.argv[3]||180);
    const output=process.argv[4]||"audit";
    if(N%6||N<36||steps<12)throw Error("Use a multiple of six angles and at least twelve radial steps");
    const [innerCoeffs,outerCoeffs]=produce();
    if(output==="audit") {
        const measured=whole(N,steps,innerCoeffs,outerCoeffs);
        console.log(JSON.stringify(measured));
        return;
    }
    if(output!=="rings")throw Error("Last option must be audit or rings");
    const central=bsolve(N,48);
    for(const [end,coeff] of [[0,innerCoeffs],[1,outerCoeffs]]) {
        const ctx=[];
        for(let k=0;k<coeff.length/4;k++)for(const cc of [.13,.36,.64,.85])ctx.push([cc,.18,3*k]);
        const part=evolve(central,end,steps,coeff,{
            ctx,path:true
        });
        const collar=finish(part,end,N,.16,.5);
        for(let j=0;j<=steps;j++) console.log(JSON.stringify({
            side:end,y:xi+(end-xi)*j/steps,xyz:collar.path[j],raw:part.path[j]
        }));
    }
}
main();
