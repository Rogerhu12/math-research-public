'use strict';
// Original two-ended shoulder solve and independent Cartesian readback of the common raw words.
// Decode the signed binary64 parameters without a decimal conversion.
function hex(x){
    if(typeof x==='number')return x;
    let [a,e]=x.split('p'),sg=a.startsWith('-')?-1:1;
    let [i,f='']=a.replace(/^-?0x/,'').split('.');
    return sg*(parseInt(i,16)+(f.length?parseInt(f,16)*16**-f.length:0))*2**Number(e)
}
function fft(x,y,back=false){
    let n=x.length;
    for(let i=1,j=0;i<n;i++){
        let t=n>>1;
        for(;j&t;t>>=1)j^=t;
        j^=t;
        if(i<j){
            [x[i],x[j]]=[x[j],x[i]];
            [y[i],y[j]]=[y[j],y[i]]
        }
    }
    for(let m=2;m<=n;m*=2){
        let h=m/2,ca=Math.cos((back?2:-2)*Math.PI/m),sa=Math.sin((back?2:-2)*Math.PI/m);
        for(let i=0;i<n;i+=m){
            let a=1,b=0;
            for(let j=i;j<i+h;j++){
                let k=j+h,p=a*x[k]-b*y[k],q=a*y[k]+b*x[k];
                x[k]=x[j]-p;
                y[k]=y[j]-q;
                x[j]+=p;
                y[j]+=q;
                [a,b]=[a*ca-b*sa,a*sa+b*ca]
            }
        }
    }
    if(back)for(let j=0;j<n;j++){
        x[j]/=n;
        y[j]/=n
    }
}
// Integrate the actual piecewise-linear turning rate of the frozen meridian.
function makeProfile(meta){
    let list=[],lo=0,angle=0;
    for(let [to,cap]of[[meta.frozen_peak,meta.turn_caps[0]],[-Math.atan2(1,meta.physical_cut.backgroundSlope),meta.turn_caps[1]]]){
        let sign=Math.sign(to-angle),d=Math.abs(to-angle)/(.9*cap);
        for(let [l,p,q]of[[.1*d,0,sign*cap/(.1*d)],[.8*d,sign*cap,0],[.1*d,sign*cap,-sign*cap/(.1*d)]]){
            list.push([lo,lo+l,angle,p,q]);
            lo+=l;
            angle+=p*l+q*l*l/2
        }
    }
    list.push([lo,2,angle,0,0]);
    let nodes=[.09501250983763744,.2816035507792589,.4580167776572274,.6178762444026438,.755404408355003,.8656312023878318,.9445750230732326,.9894009349916499],w=[.1894506104550685,.1826034150449236,.16915651939500254,.14959598881657674,.12462897125553387,.09515851168249278,.06225352393864789,.027152459411754095];
    function at(t){
        let r=1,p=0,pp=0;
        for(let [a,b,initial,k,kp]of list){
            if(t<a)break;
            let u=Math.min(b,t)-a;
            for(let j=0;j<nodes.length;j++)for(let sign of [-1,1]){
                let x=u*(1+sign*nodes[j])/2;
                r+=u*w[j]*Math.sin(initial+k*x+kp*x*x/2)/2
            }
            let al=initial+k*u+kp*u*u/2;
            p=Math.sin(al);
            pp=Math.cos(al)*(k+kp*u);
            if(t<=b)break
        }
        return [r,p,pp]
    }
    return {
        at,knots:list.map(t=>t[0])
    }
}
// Rebuild the extremal curves and the analytic, arclength-normalized outward ruling.
function ports(eq,raw,K,r,count=1024){
    const R=hex(raw.R_hex),W=hex(raw.W_hex),E=1+W*W,S=Math.sqrt(E),zeros=()=>new Float64Array(count),u=Array.from({
        length:count
    },(_,i)=>2*Math.PI*i/count);
    const cmp=[raw.odd,raw.odd,raw.even],coeff=[raw.x_odd_cos_hex,raw.y_odd_sin_hex,raw.z_even_cos_hex].map(c=>c.map(hex));
    const old=Array.from({
        length:4
    },(_,j)=>Array.from({
        length:3
    },(_,a)=>Float64Array.from(u,v=>cmp[a].reduce((s,m,k)=>s+m**(j+1)*coeff[a][k]*Math.cos(m*v+(j+1)*Math.PI/2-(a===1?Math.PI/2:0)),0))));
    const zb=Array.from({
        length:4
    },(_,j)=>Array.from({
        length:K
    },(_,k)=>Float64Array.from(u,v=>(2*k+2)**(j+1)*Math.cos((2*k+2)*v+(j+1)*Math.PI/2))));
    const mode=eq.core_frequencies,c0=eq.core_coefficients_hex.map(hex);
    const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
    function left(offset){
        let n=new Float64Array(K+1),values=[];
        n[0]=-1;
        let c=c0.map((x,k)=>x+(offset[k]||0)),gap=2*c.reduce((v,x,k)=>v+(mode[k]%4===2?x:0),0);
        for(let x of u){
            let theta=x,rho=1;
            for(let j=0;j<mode.length;j++){
                theta+=(1-mode[j]**2)/mode[j]*c[j]*Math.sin(mode[j]*x);
                rho+=(1-mode[j]**2)*c[j]*Math.cos(mode[j]*x)
            }
            values.push([theta,0,-1/rho]);
            for(let i=1;i<=K;i++)n[i]-=2*Math.cos(2*i*theta)/count
        }
        return {
            M:new Float64Array(K),N:n,gap,values
        }
    }
    function right(offset){
        let tab=[],h=zeros(),Qmin=Infinity,Jmin=Infinity;
        for(let i=0;i<count;i++){
            let vals=old.map((part,j)=>[part[0][i],part[1][i],part[2][i]+offset.reduce((sum,v,k)=>sum+v*zb[j][k][i],0)]),[p,q,j,f]=vals;
            let P=dot(p,p),pt=2*dot(p,q),ptt=2*(dot(q,q)+dot(p,j)),D=cross(p,q),Dt=cross(p,j),dx=cross(q,j),dy=cross(p,f),Dtt=dx.map((v,k)=>v+dy[k]);
            h[i]=Math.sqrt(P);
            let X=cmp.map((ms,ax)=>ms.reduce((z,k,h)=>z+coeff[ax][h]*Math.cos(k*u[i]-(ax===1?Math.PI/2:0)),0));
            X[2]+=hex(raw.z_mean_hex)+offset.reduce((w,v,k)=>w+v*Math.cos((2*k+2)*u[i]),0);
            tab.push([P,pt,ptt,dot(D,D),2*dot(D,Dt),2*(dot(Dt,Dt)+dot(D,Dtt)),dot(D,j),dot(D,f),X,p,D])
        }
        let mu=h.reduce((a,v)=>a+v,0)/count,re=h.slice(),im=zeros();
        fft(re,im);
        re[0]=im[0]=0;
        for(let j=1;j<count;j++){
            let k=j<count/2?j:j-count;
            let t=re[j];
            re[j]=im[j]/(k*mu);
            im[j]=-t/(k*mu)
        }
        fft(re,im,true);
        let M=new Float64Array(K),N=new Float64Array(K+1),values=[];
        for(let i=0;i<count;i++){
            let [P,Pt,Ptt,H,Ht,Htt,tr,trp]=tab[i],A=3*Pt*H-P*Ht,At=3*Ptt*H+2*Pt*Ht-P*Htt,Q=E*mu*mu*H-P**3,Qt=E*mu*mu*Ht-3*P*P*Pt,qs=Math.sqrt(Q);
            let G=tr/qs-A/(2*Q),Gt=trp/qs-tr*Qt/(2*Q*qs)+A*Qt/(2*Q*Q)-At/(2*Q),fac=-S*mu*P*h[i]/H,b=fac*G,bt=mu/h[i]*fac*(Gt+G*(1.5*Pt/P-Ht/H)),t=(r*r-R*R)/(R+Math.sqrt(r*r+b*b*(r*r-R*R)));
            let cs=(R+t)/r,sn=b*t/r,J=1+S*bt*(1-(R/r)/Math.sqrt(1+(1-(R/r)**2)*b*b))/(1+b*b),phi=u[i]+re[i]-re[0]+S*Math.atan2(b*t,R+t),jac=J*h[i]/mu,C=-qs/(S*P*h[i]),m=C*(b*cs-sn)/J,n=C*r*(cs+b*sn)/J;
            let X=tab[i][8],Tp=tab[i][9].map(v=>v/h[i]),Bp=tab[i][10].map(v=>v/Math.sqrt(H)),NF=cross(Bp,Tp),aa=-P*h[i]/(mu*Math.sqrt(H)),bb=-Math.sqrt(E-aa*aa),norm=NF.map((v,z)=>(bb*v-aa*Bp[z])/S),A0=NF.map((v,z)=>(aa*v+bb*Bp[z])/S),O=[0,0,hex(raw.z_mean_hex)],Y=O.map((v,z)=>v+R/mu*(X[z]-v)+S*t*(A0[z]+b*Tp[z])),Al=A0.map((v,z)=>-(cs*v+sn*Tp[z])),Xu=A0.map((v,z)=>r*(-sn*v+cs*Tp[z])),u0=cs+b*sn,v0=b*cs-sn;
            let Xll=norm.map(v=>v*C*v0*v0/(r*J*u0)),Xlu=norm.map((v,z)=>v*m-Xu[z]/(r*S)),Xuu=norm.map((v,z)=>v*n+r*Al[z]/S);
            values.push([phi,m,n,jac,Y,Al,Xu,Xll,Xlu,Xuu]);
            if(!(Q>0&&J>0))throw Error('cone lost positive branch');
            Qmin=Math.min(Q,Qmin);
            Jmin=Math.min(J,Jmin);
            N[0]+=n*jac/count;
            for(let j=1;j<=K;j++){
                M[j-1]+=2*m*jac*Math.sin(2*j*phi)/count;
                N[j]+=2*n*jac*Math.cos(2*j*phi)/count
            }
        }
        return {
            M,N,Qmin,Jmin,mu,values
        }
    }
    return {
        left,right
    }
}
// Pivoted band elimination of all original Hermite–Simpson rows and mixed N boundary rows.
function bandSolve(cells,K,bcs,rhss){
    let d=2*K+1,n=(cells.length+1)*d,B=2*d,m=3*B+1,t=rhss[0].length,A=new Float64Array(n*m),rhs=rhss.map(v=>Float64Array.from(v));
    let ix=(i,j)=>i*m+j-i+B;
    if(bcs) {
        for(let j=0;j<K;j++) A[ix(j,j)]=1;
        for(let j=0;j<=K;j++) A[ix(K,K+j)]=bcs[j];
    } else {
        for(let j=0;j<=K;j++) A[ix(j,K+j)]=1;
    }
    for(let i=0;i<K;i++)A[ix(n-K+i,n-K+i)]=1;
    for(let j=0;j<cells.length;j++){
        let [a,b]=cells[j];
        for(let i=0;i<d;i++){
            let ri=K+1+j*d+i;
            for(let k=0;k<d;k++){
                A[ix(ri,j*d+k)]=a[i*d+k];
                A[ix(ri,(j+1)*d+k)]=b[i*d+k]
            }
        }
    }
    for(let j=0;j<n;j++){
        let last=Math.min(n,j+B+1),cols=Math.min(n,j+2*B+1),pivot=j;
        for(let i=j+1;i<last;i++)if(Math.abs(A[ix(i,j)])>Math.abs(A[ix(pivot,j)]))pivot=i;
        if(Math.abs(A[ix(pivot,j)])<1e-15)throw Error('singular original mixed rows '+j);
        if(pivot!==j){
            for(let k=j;k<cols;k++){
                let v=A[ix(j,k)];
                A[ix(j,k)]=A[ix(pivot,k)];
                A[ix(pivot,k)]=v
            }
            [rhs[j],rhs[pivot]]=[rhs[pivot],rhs[j]]
        }
        for(let i=j+1;i<last;i++){
            let ratio=A[ix(i,j)]/A[ix(j,j)];
            if(ratio===0)continue;
            for(let k=j+1;k<cols;k++)A[ix(i,k)]-=ratio*A[ix(j,k)];
            for(let f=0;f<t;f++)rhs[i][f]-=ratio*rhs[j][f]
        }
    }
    for(let j=n-1;j>=0;j--){
        for(let k=j+1;k<Math.min(n,j+2*B+1);k++){
            let v=A[ix(j,k)];
            if(v)for(let f=0;f<t;f++)rhs[j][f]-=v*rhs[k][f]
        }
        for(let f=0;f<t;f++)rhs[j][f]/=A[ix(j,j)]
    }
    return rhs
}
// Only the N rows listed in the theorem are imposed; both M traces and the final N mean are evaluated.
function originalFull(eq,raw,meta,K,n,fixedC,prior=null,onStep=null,derivative=null,equatorBuilder=null,linearSolver=bandSolve,radialRule=null){
    let end=1.5949426040405668,pr=makeProfile(meta),grid=[...new Set([...Array.from({
        length:n+1
    },(_,j)=>j*end/n),...(radialRule?[.8]:[]),...pr.knots.filter(x=>x>0&&x<end)])].sort((a,b)=>a-b);
    let pa=t=>[...pr.at(t),t],pp=grid.map(pa),pm=grid.slice(0,-1).map((x,i)=>pa((x+grid[i+1])/2)),p=ports(eq,raw,K,pp.at(-1)[0]),d=2*K+1,ng=12*K+32,nx=grid.length;
    let S=Array.from({
        length:ng
    },(_,j)=>Float64Array.from({
        length:K
    },(_,i)=>Math.sin((2*i+2)*(j+.37)*2*Math.PI/ng)));
    let C=Array.from({
        length:ng
    },(_,j)=>Float64Array.from({
        length:K+1
    },(_,i)=>Math.cos(2*i*(j+.37)*2*Math.PI/ng)));
    const support=eq.core_coefficients_hex.map(hex),freq=eq.core_frequencies,angle=Array.from({
        length:ng
    },(_,i)=>(i+.37)*2*Math.PI/ng);
    const warp0=angle.map(x=>freq.reduce((v,m,i)=>v+((1-m*m)/m)*support[i]*Math.sin(m*x),0));
    const warp1=angle.map(x=>freq.reduce((v,m,i)=>v+(1-m*m)*support[i]*Math.cos(m*x),0));
    function warp(t){
        let scale=.8,x=Math.min(1,Math.max(0,t/scale));
        return [1-x*x*x*(10-15*x+6*x*x),-30*x*x*(1-x)**2/scale]
    }
    function fun(y,profile,jac){
        let [r,rp,rpp,t]=profile,[eta,ep]=warp(t),lam=rp/r,rs=r*rp, f=new Float64Array(d),A=jac?new Float64Array(d*d):null,neg=1e9;
        const dans=new Float64Array(d),dnas=new Float64Array(d);
        for(let a=0;a<ng;a++){
            let sa=S[a],ca=C[a],m=0,n=y[K],mt=0,nt=0;
            for(let j=0;j<K;j++){
                let k=2*j+2;
                m+=sa[j]*y[j];
                n+=ca[j+1]*y[K+j+1];
                mt+=k*ca[j+1]*y[j];
                nt-=k*sa[j]*y[K+j+1]
            }
            if(n>=-1e-5)throw Error('N branch');
            neg=Math.min(neg,-n);
            let inv=1/(1+eta*warp1[a]),vel=ep*warp0[a],L=(m*m-r*rpp)/n,Lt=(2*m*mt-L*nt)/n,fm=(Lt+vel*mt)*inv-lam*m,fn=(mt+vel*nt)*inv+rs*L+lam*n;
            if(jac)for(let j=0;j<d;j++){
                let dm=j<K?sa[j]:0,dn=j<K?0:ca[j-K],dmt=j<K?(2*j+2)*ca[j+1]:0,dnt=j>K?-2*(j-K)*sa[j-K-1]:0,dl=(2*m*dm-L*dn)/n,dt=(2*dm*mt+2*m*dmt-dl*nt-L*dnt-Lt*dn)/n;
                dans[j]=(dt+vel*dmt)*inv-lam*dm;
                dnas[j]=(dmt+vel*dnt)*inv+rs*dl+lam*dn
            }
            for(let j=0;j<d;j++){
                let prj=(j===K?1:2)*(j<K?sa[j]:ca[j-K])/ng;
                f[j]+=prj*(j<K?fm:fn);
                if(jac){
                    let v=j<K?dans:dnas;
                    for(let k=0;k<d;k++)A[j*d+k]+=prj*v[k]
                }
            }
        }
        return{
            f,A,neg
        }
    }
    const meanRow=equatorBuilder?[1,...Array.from({length:K},(_,j)=>(1-(2*j+2)**2)*(support[j]||0)/2)]:null;
    function chartLeft(c){
        let count=1024,n=new Float64Array(K+1),all=support.map((v,i)=>v+(c[i]||0));
        let gap=all.reduce((s,v,i)=>s+(freq[i]%4===2?2*v:0),0);
        for(let j=0;j<count;j++){
            let x=j*2*Math.PI/count,phi=x,u=x;
            for(let k=0;k<freq.length;k++)u+=(1-freq[k]**2)/freq[k]*support[k]*Math.sin(freq[k]*x);
            let rho=1;
            for(let it=0;it<8;it++){
                let q=phi-u;
                rho=1;
                for(let k=0;k<freq.length;k++){
                    let m=freq[k],v=(1-m*m)*all[k];
                    q+=v*Math.sin(m*phi)/m;
                    rho+=v*Math.cos(m*phi)
                }
                phi-=q/rho;
                if(Math.abs(q)<2e-15)break
            }
            if(rho<=0)throw Error('convexity');
            for(let k=0;k<=K;k++)n[k]-=(k?2:1)*Math.cos(2*k*x)/(rho*count)
        }
        return{
            M:new Float64Array(K),N:n,gap
        }
    }
    function endpoints(c){
        let l=chartLeft(c.slice(0,K)),r=p.right(c.slice(K));
        return {
            B:[...l.N,...r.N.slice(1)],H:[...l.M,...r.M,r.N[0]],l,r
        }
    }
    let co=Array(2*K).fill(0),y=pp.map(([r,v])=>{
        let z=Array(d).fill(0);
        z[K]=-r*Math.sqrt(1-v*v);
        return z
    });
    if(prior){
        for(let i=0;i<K;i++){
            co[i]=prior.c[i]||0;
            co[K+i]=prior.z[i]||0
        }
        for(let j=0;j<nx;j++){
            let t=grid[j],i=0;
            while(i<prior.grid.length-2&&prior.grid[i+1]<t)i++;
            let fr=(t-prior.grid[i])/(prior.grid[i+1]-prior.grid[i]);
            let k0=prior.K;
            for(let k=0;k<Math.min(K,k0);k++)y[j][k]=(1-fr)*prior.y[i][k]+fr*prior.y[i+1][k];
            for(let k=0;k<=Math.min(K,k0);k++)y[j][K+k]=(1-fr)*prior.y[i][k0+k]+fr*prior.y[i+1][k0+k]
        }
    }
    for(let j=0;j<K;j++)co[j]=fixedC[j]||0;
    let norm=(a)=>a.reduce((s,v)=>s+v*v,0),peak=a=>Math.max(...a.map(Math.abs));
    function read(y,edge,alpha,jac){
        let F=[],H=[],cells=[],dense=[],node=y.map((v,i)=>fun(v,pp[i],jac)),neg=1e9;
        if(meanRow) {
            for(let k=0;k<K;k++) F.push(y[0][k]);
            F.push(1+meanRow.reduce((v,w,j)=>v+w*y[0][K+j],0));
        } else {
            for(let k=0;k<=K;k++) F.push(y[0][K+k]-(alpha*edge.B[k]-(k===0?1-alpha:0)));
        }
        for(let j=0;j<nx-1;j++){
            if(radialRule) {
                const cell=radialRule({y0:y[j],y1:y[j+1],t0:grid[j],t1:grid[j+1],
                    evaluate:(z,t,wantJac)=>fun(z,pa(t),wantJac),left:node[j],right:node[j+1],jacobian:jac});
                F.push(...cell.F);
                neg=Math.min(neg,cell.negative_margin,node[j].neg,node[j+1].neg);
                if(jac)cells.push([cell.lo,cell.hi]);
                dense.push(cell.bubble.map(row=>Array.from(row)));
                continue;
            }
            let h=grid[j+1]-grid[j],a=node[j],b=node[j+1],mid=y[j].map((v,i)=>(v+y[j+1][i])/2+h*(a.f[i]-b.f[i])/8),m=fun(mid,pm[j],jac);
            neg=Math.min(neg,a.neg,b.neg,m.neg);
            let lo=jac?new Float64Array(d*d):null,hi=jac?new Float64Array(d*d):null;
            for(let i=0;i<d;i++){
                F.push(y[j+1][i]-y[j][i]-h*(a.f[i]+4*m.f[i]+b.f[i])/6);
                if(jac)for(let k=0;k<d;k++){
                    let al=0,be=0;
                    for(let q=0;q<d;q++){
                        al+=m.A[i*d+q]*a.A[q*d+k];
                        be+=m.A[i*d+q]*b.A[q*d+k]
                    }
                    lo[i*d+k]=-(i===k)-h*(a.A[i*d+k]+2*m.A[i*d+k]+h*al/2)/6;
                    hi[i*d+k]=+(i===k)-h*(b.A[i*d+k]+2*m.A[i*d+k]-h*be/2)/6
                }
            }
            if(jac)cells.push([lo,hi])
        }
        for(let k=1;k<=K;k++)F.push(y.at(-1)[K+k]-alpha*edge.B[K+k]);
        let hv=[...y[0].slice(0,K),...y.at(-1).slice(0,K),y.at(-1)[K]];
        H=hv.map((v,i)=>v-edge.H[i]);
        return {
            F,H,cells,neg,...(radialRule?{dense,node_derivatives:node.map(z=>Array.from(z.f))}:{})
        }
    }
    if(derivative) {
        if(!prior || K!==prior.K || grid.length!==prior.grid.length || grid.some((x,i)=>x!==prior.grid[i])) throw Error('The exact derivative requires the original field grid.');
        return derivative({K,grid,y:prior.y,co,eq,raw,radius:pp.at(-1)[0],read,endpoints,ports,bandSolve:linearSolver,hex});
    }
    // Track the mixed BVP from its rotational solution. Each Newton update acts on the original rows.
    const history = [];
    const target = endpoints(co);
    const startAlpha = prior ? (prior.alpha ?? 1) : .2;
    for (const alpha of [.2,.4,.6,.8,1].filter(a => a>=startAlpha)) {
        for (let it = 0; it < 16; it++) {
            const before = read(y,target,alpha,true);
            const residual = peak(before.F);
            history.push([alpha, it, residual]);
            if (residual < 1e-12) break;
            const step = linearSolver(before.cells,K,meanRow,before.F.map(x=>[-x]));
            let accepted = false;
            for (let fraction=1; fraction>=1/65536; fraction/=2) {
                const trial = y.map((row,j)=>row.map((v,k)=>v+fraction*step[j*d+k][0]));
                try {
                    if (norm(read(trial,target,alpha,false).F) < norm(before.F)) {
                        y=trial;
                        if (onStep) onStep({K,grid,y,c:co.slice(0,K),z:co.slice(K),alpha,iteration:it+1});
                        accepted=true;
                        break;
                    }
                }
                catch(error) {
                    if (!String(error).includes('N branch')) throw error;
                }
            }
            if (!accepted) throw Error('The projected original equations did not accept a step.');
        }
        if (peak(read(y,target,alpha,false).F)>1e-10) throw Error('Incomplete original interior homotopy.');
    }
    const final = read(y,target,1,false);
    return {
        K,grid,y,c:co.slice(0,K),z:co.slice(K),history,
        ...(radialRule?{radial_rule:'lobatto6',dense:final.dense,node_derivatives:final.node_derivatives}:{}),final:{
            f:peak(final.F),left:final.H.slice(0,K),right:final.H.slice(K,2*K),
            mean:final.H.at(-1),neg:final.neg,gap:equatorBuilder?equatorBuilder(eq,y[0],[],hex).G:target.l.gap,coneJ:target.r.Jmin
        }
    };
}
// Develop the full Cartesian frame at fixed physical azimuth, then differentiate the developed map on an independent grid.
function audit(sol,eq,raw,meta,nang=512,sub=5,bodyReader=null,equatorBuilder=null,edgeReader=null){
    let K=sol.K,g=sol.grid,y=sol.y,d=2*K+1,pr=makeProfile(meta),p=ports(eq,raw,K,pr.at(g.at(-1))[0],nang),ll=p.left(sol.c),rr=p.right(sol.z),u=rr.values.map(r=>r[0]),jac=rr.values.map(r=>r[3]);
    let c=eq.core_coefficients_hex.map((v,i)=>hex(v)+(sol.c[i]||0)),freq=eq.core_frequencies;
    let v=Array.from({
        length:nang
    },(_,i)=>{
        let x=u[i];
        for(let t=0;t<14;t++){
            let w=x-u[i],wp=1;
            for(let k=0;k<freq.length;k++){
                let m=freq[k],a=(1-m*m)*c[k];
                w+=a*Math.sin(m*x)/m;
                wp+=a*Math.cos(m*x)
            }
            x-=w/wp
        }
        return x
    });
    let states=new Float64Array(12*nang),gamma=[],initT=[],initN=[],rho=[];
    for(let j=0;j<nang;j++){
        let t=v[j],h=1,hp=0,r=1;
        for(let k=0;k<freq.length;k++){
            let m=freq[k];
            h+=c[k]*Math.cos(m*t);
            hp-=m*c[k]*Math.sin(m*t);
            r+=(1-m*m)*c[k]*Math.cos(m*t)
        }
        let a=Math.cos(t),b=Math.sin(t);
        rho.push(r);
        gamma.push([h*a-hp*b,h*b+hp*a,0]);
        initT.push([-b,a,0]);
        initN.push([a,b,0]);
        for(let z=0;z<3;z++){
            states[12*j+3+z]=+(z===2);
            states[12*j+6+z]=initT[j][z];
            states[12*j+9+z]=initN[j][z]
        }
    }
    const free=equatorBuilder?equatorBuilder(eq,y[0],u,hex):null;
    const meanShift=free?free.mean_shift:0;
    if(free) {
        gamma=free.gamma;initT=free.T;initN=free.normal;rho=free.rho;
        ll.values=u.map((v,i)=>[v,0,free.N[i]]);
        for(let i=0;i<nang;i++)for(let k=0;k<3;k++){
            states[i*12+6+k]=initT[i][k];states[i*12+9+k]=initN[i][k];
        }
    }
    let nproj=12*K+32,pa=Array.from({
        length:nproj
    },(_,j)=>2*Math.PI*(j+.37)/nproj);
    const basis=angles=>angles.map(t=>[Array.from({
        length:K
    },(_,k)=>Math.sin(2*(k+1)*t)),Array.from({
        length:K+1
    },(_,k)=>Math.cos(2*k*t))]);
    let b0=basis(pa),b1=basis(u),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),mv=(row,z)=>[dot(row[0],z.slice(0,K)),dot(row[1],z.slice(K))];
    const c0=eq.core_coefficients_hex.map(hex);
    function wt(t){
        let x=Math.max(0,Math.min(1,t/.8));
        return [1-x*x*x*(10-15*x+6*x*x),-30*x*x*(1-x)**2/.8]
    }
    const nn=32768,ww=2*Math.PI/nn,q0=new Float64Array(nn),q1=new Float64Array(nn);
    for(let i=0;i<nn;i++){
        let t=i*ww;
        for(let j=0;j<freq.length;j++){
            let w=(1-freq[j]**2)*c0[j];
            q0[i]+=w*Math.sin(freq[j]*t)/freq[j];
            q1[i]+=w*Math.cos(freq[j]*t)
        }
    }
    function qdata(t){
        let base=t/ww,lo=Math.floor(base),fr=base-lo,a=(lo%nn+nn)%nn,b=(a+1)%nn;
        return [(1-fr)**2*(1+2*fr)*q0[a]+fr*(1-fr)**2*ww*q1[a]+fr*fr*(3-2*fr)*q0[b]+fr*fr*(fr-1)*ww*q1[b],6*fr*(fr-1)*(q0[a]-q0[b])/ww+(1-4*fr+3*fr*fr)*q1[a]+(3*fr*fr-2*fr)*q1[b]]
    }
    const baselinePhase=pa.map(qdata);
    function chartBasis(t,angles){
        let [w,wp]=wt(t);
        if(w===0&&wp===0&&angles===u)return b1;
        return angles.map(angle=>{
            let x=angle,qd=qdata(x);
            for(let k=0;k<6;k++){
                let er=x+w*qd[0]-angle;
                x-=er/(1+w*qd[1]);
                if(Math.abs(er)<2e-15)break;
                qd=qdata(x)
            }
            let C=Array(K+1),S=Array(K),a=Math.cos(2*x),b=Math.sin(2*x),v=1,c=0;
            C[0]=1;
            for(let k=0;k<K;k++){
                [v,c]=[v*a-c*b,c*a+v*b];
                C[k+1]=v;
                S[k]=c
            }
            return [S,C,1+w*qd[1],wp*qd[0]]
        })
    }
    function fun(z,t){
        let [r,rp,rpp]=pr.at(t),[w,wp]=wt(t),f=new Float64Array(d);
        for(let q=0;q<nproj;q++){
            let [S,C]=b0[q],J=1+w*baselinePhase[q][1],v=wp*baselinePhase[q][0],m=0,n=z[K],mt=0,nt=0;
            for(let j=0;j<K;j++){
                m+=S[j]*z[j];
                n+=C[j+1]*z[K+j+1];
                mt+=(2*j+2)*C[j+1]*z[j];
                nt-=(2*j+2)*S[j]*z[K+j+1]
            }
            let L=(m*m-r*rpp)/n,lt=(2*m*mt-L*nt)/n,gg=(lt+v*mt)/J-rp*m/r,hh=(mt+v*nt)/J+r*rp*L+rp*n/r;
            for(let j=0;j<K;j++)f[j]+=2*S[j]*gg/nproj;
            for(let j=0;j<=K;j++)f[K+j]+=(j?2:1)*C[j]*hh/nproj;
        }
        return f
    }
    if(sol.radial_rule==='lobatto6'&&(!sol.dense||!sol.node_derivatives||sol.dense.length!==g.length-1))
        throw Error('The actual sixth-order field requires its original dense words.');
    let fy=sol.node_derivatives||g.map((t,i)=>fun(y[i],t)),maxF=0,maxH=0,minN=1e9,gram=0,compat=0,Kpeak=0,sup=1e9,rad=0,area=1e9;
    if(bodyReader&&sol.dense&&bodyReader.supportsDense!==true)
        throw Error('This reader does not reconstruct the actual sixth-order dense field.');
    if(bodyReader)return bodyReader({K,g,y,u,rho,chartBasis,pr,fy,sub,meanShift,dense:sol.dense||null});
    let end=[...ll.values,...rr.values].length;
    let trace=[ll,rr].map((arr,j)=>{
        let out=[0,0],b=chartBasis(j?g.at(-1):0,arr.values.map(v=>v[0])),zx=j?y.at(-1):y[0];
        for(let [i,q] of arr.values.entries()){
            let [m,n]=mv(b[i],zx);
            out[0]=Math.max(out[0],Math.abs(q[1]-m));
            out[1]=Math.max(out[1],Math.abs(q[2]-(n+meanShift)))
        }
        return out
    });
    const k1=states.slice(),k2=states.slice(),k3=states.slice(),k4=states.slice(),tmp=states.slice(),buf=()=>[new Float64Array(nang),new Float64Array(nang)];
    function rhs(U,t,mlo,out){
        let [L,m]=mlo;
        for(let j=0;j<nang;j++)for(let a=0;a<3;a++){
            let n=j*12+a,A=U[n+3],T=U[n+6],v=U[n+9];
            out[n]=A-(a===2);
            out[n+3]=L[j]*v;
            out[n+6]=m[j]*v;
            out[n+9]=-L[j]*A-m[j]*T
        }
    }
    function angular(a,order=1){
        let re=Float64Array.from(a),im=new Float64Array(nang);
        fft(re,im);
        for(let j=0;j<nang;j++){
            let k=j<nang/2?j:j-nang,v=re[j];
            if(order===1){
                re[j]=-k*im[j];
                im[j]=k*v;
                if(j===nang/2)re[j]=im[j]=0
            }
            else{
                re[j]*=-k*k;
                im[j]*=-k*k
            }
        }
        fft(re,im,true);
        return re
    }
    let jacx=angular(jac);
    let final=null;
    function read(s,r,L,save){
        let ds=[],dss=[],da=[];
        for(let a=0;a<3;a++){
            let xx=Float64Array.from({
                length:nang
            },(_,j)=>states[12*j+a]),aa=Float64Array.from({
                length:nang
            },(_,j)=>states[12*j+3+a]);
            ds.push(angular(xx));
            dss.push(angular(xx,2));
            da.push(angular(aa))
        }
        let rows=[];
        for(let j=0;j<nang;j++){
            let z=12*j,U=states.slice(z,z+3),A=Array.from(states.slice(z+3,z+6)),T=states.slice(z+6,z+9),N=states.slice(z+9,z+12),X=gamma[j].map((v,i)=>v+U[i]+(i===2?s:0)),Xu=initT[j].map((v,a)=>v+ds[a][j]/jac[j]),Xuu=initN[j].map((v,a)=>-v/rho[j]+(dss[a][j]-ds[a][j]*jacx[j]/jac[j])/(jac[j]*jac[j])),Xlu=da.map(v=>v[j]/jac[j]),Xll=Array.from(N,x=>x*L[j]),B=Xu.map(x=>x/r),nn=[B[1]*A[2]-B[2]*A[1],B[2]*A[0]-B[0]*A[2],B[0]*A[1]-B[1]*A[0]],vA=Math.hypot(...nn);
            nn=nn.map(x=>x/vA);
            let a=dot(A,A),b=dot(A,B),c=dot(B,B),h0=dot(nn,Xll),h1=dot(nn,Xlu)/r,h2=dot(nn,Xuu)/(r*r),tr=(c*h0-2*b*h1+a*h2)/(vA*vA),det=(h0*h2-h1*h1)/(vA*vA);
            Kpeak=Math.max(Kpeak,Math.abs(tr/2)+Math.sqrt(Math.max(0,tr*tr/4-det)));
            sup=Math.min(sup,dot(X,nn));
            rad=Math.max(rad,Math.hypot(...X));
            area=Math.min(area,vA);
            gram=Math.max(gram,Math.abs((a+c)/2-1)+Math.hypot((a-c)/2,b));
            compat=Math.max(compat,Math.hypot(...B.map((v,i)=>v-T[i])));
            if(save)rows.push([X,A,Xu,Xll,Xlu,Xuu])
        }
        return rows
    }
    for(let i=0;i<g.length-1;i++){
        let h=g[i+1]-g[i],n=Math.max(sub,Math.ceil(h/.001)),mlo=buf(),mhi=buf(),mm=buf();
        function coeff(t){
            return y[i].map((v,j)=>(1-t)**2*(1+2*t)*v+t*(1-t)**2*h*fy[i][j]+t*t*(3-2*t)*y[i+1][j]+t*t*(t-1)*h*fy[i+1][j]+(sol.dense?t*t*(1-t)**2*(sol.dense[i][0][j]+t*sol.dense[i][1][j]):0))
        }
        function vals(t,box,audit=false){
            let co=coeff(t),[r,rp,rpp]=pr.at(g[i]+t*h),ds=audit?y[i].map((v,j)=>6*t*(t-1)*(v-y[i+1][j])/h+(1-4*t+3*t*t)*fy[i][j]+(3*t*t-2*t)*fy[i+1][j]):null;
            if(ds&&sol.dense)for(let j=0;j<ds.length;j++)
                ds[j]+=(2*t*(1-t)*(1-2*t)*(sol.dense[i][0][j]+t*sol.dense[i][1][j])+t*t*(1-t)**2*sol.dense[i][1][j])/h;
            let bchart=chartBasis(g[i]+t*h,u);
            for(let j=0;j<nang;j++){
                let S=bchart[j][0],C=bchart[j][1],J=bchart[j][2]||1,vel=bchart[j][3]||0,M=0,N=co[K],Mu=0,Nu=0;
                for(let k=0;k<K;k++){
                    M+=S[k]*co[k];
                    N+=C[k+1]*co[K+k+1];
                    if(audit){
                        Mu+=(2*k+2)*C[k+1]*co[k];
                        Nu-=(2*k+2)*S[k]*co[K+k+1]
                    }
                }
                N+=meanShift;
                let L=(M*M-r*rpp)/N;
                box[0][j]=L;
                box[1][j]=M/r;
                if(audit){
                    let [mt0,nt0]=mv(bchart[j],ds);
                    Mu/=J;
                    Nu/=J;
                    let mt=mt0-vel*Mu,nt=nt0-vel*Nu;
                    maxF=Math.max(maxF,Math.abs(mt-(2*M*Mu-L*Nu)/N+rp*M/r));
                    maxH=Math.max(maxH,Math.abs(nt-Mu-r*rp*L-rp*N/r));
                    minN=Math.min(minN,-N)
                }
            }
        }
        vals(.317,mlo,true);
        vals(.683,mlo,true);
        vals(0,mlo);
        for(let j=0;j<n;j++){
            let dt=h/n,w=j/n;
            vals((j+.5)/n,mm);
            vals((j+1)/n,mhi);
            rhs(states,0,mlo,k1);
            for(let a=0;a<states.length;a++)tmp[a]=states[a]+dt*k1[a]/2;
            rhs(tmp,0,mm,k2);
            for(let a=0;a<states.length;a++)tmp[a]=states[a]+dt*k2[a]/2;
            rhs(tmp,0,mm,k3);
            for(let a=0;a<states.length;a++)tmp[a]=states[a]+dt*k3[a];
            rhs(tmp,0,mhi,k4);
            for(let a=0;a<states.length;a++)states[a]+=dt*(k1[a]+2*k2[a]+2*k3[a]+k4[a])/6;
            [mlo,mhi]=[mhi,mlo]
        }
        let last=i===g.length-2;
        let z=read(g[i+1],pr.at(g[i+1])[0],mlo[0],last);
        if(last)final=z
    }
    let target=rr.values.map(z=>z.slice(4)),dz=final.reduce((s,v,j)=>s+v[0][2]-target[j][0][2],0)/nang,ej=Array(6).fill(0);
    for(let j=0;j<nang;j++)for(let a=0;a<6;a++)ej[a]=Math.max(ej[a],Math.hypot(...final[j][a].map((x,k)=>x-target[j][a][k]-(a===0&&k===2?dz:0))));
    if(edgeReader) {
        const [r,r_s,r_ss]=pr.at(g.at(-1));
        edgeReader({K,s_m:g.at(-1),r,r_s,r_ss,u:Array.from(u),final,target,dz});
    }
    return {
        ...(free?{actual_equator:{x0:free.x0,y0:free.y0,G:free.G,exact_mean_shift:free.exact_mean_shift}}:{}),K,nang,full_rows:[maxF,maxH],minimum_minus_N:minN,full_edge:trace,gram,compat,curvature:Kpeak,area,support:sup,radius:rad,height:dz,translated_six:ej
    }
}

const fs = require('node:fs');
const crypto = require('node:crypto');
const path = require('node:path');

function run(args) {
    const known = ['--support','--raw','--fixed','--physical','--parameters','--case','--order','--radial','--rays','--sub','--out','--field','--joint','--seed','--checkpoint','--warm-field','--jacobian','--support-max-mode','--equator','--linear-solver','--raw-modes','--radial-rule','--edge-jets'];
    const opt = {};
    for (let i=0; i<args.length; i+=2) {
        if (!known.includes(args[i]) || !args[i+1]) throw Error('Unknown or unpaired option: '+args[i]);
        opt[args[i].slice(2)] = args[i+1];
    }
    const params = JSON.parse(fs.readFileSync(opt.parameters || path.join(__dirname,'parameters/keep-shared-shoulder/joint-cap-shoulder-support.json'),'utf8'));
    const read = key => {
        const data = fs.readFileSync(opt[key]);
        if (crypto.createHash('sha256').update(data).digest('hex') !== params.inputs[key]) throw Error('Original input SHA mismatch: '+key);
        return JSON.parse(data);
    };
    const support = read('support'), raw = read('raw'), fixed = read('fixed');
    read('physical');
    if (hex(raw.R_hex)!==fixed.physical_cut.radius || hex(raw.W_hex)!==fixed.physical_cut.backgroundSlope ||
        fixed.frozen_peak!==params.physical.frozen_peak || JSON.stringify(fixed.turn_caps)!==JSON.stringify(params.physical.turn_caps)) {
        throw Error('Physical meridian does not match this control packet.');
    }
    if (opt.joint && opt.case) throw Error('Select one physical control definition.');
    const joint = opt.joint ? JSON.parse(fs.readFileSync(opt.joint,'utf8')) : null;
    if (joint && Object.keys(params.inputs).some(k=>joint.inputs[k]!==params.inputs[k])) throw Error('Joint controls refer to different original fields.');
    const name = joint ? joint.canonical_sha256 : (opt.case || 'all-sixteen');
    const spec = joint || params.cases[name];
    if (!spec) throw Error('Unknown control case '+name);
    const order = Number(opt.order || params.order), radial = Number(opt.radial || params.radial);
    const rays = Number(opt.rays || 1024), sub = Number(opt.sub || 3);
    if (![order,radial,rays,sub].every(v => Number.isInteger(v) && v>0) || (rays & (rays-1)) || rays<4*order+2) {
        throw Error('Invalid radial, Fourier or FFT order.');
    }
    const overrides = joint ? joint.words : {z_even_cos_hex:spec.raw_z_word_hex};
    for (const [component,words] of Object.entries(overrides)) {
        if (!['x_odd_cos_hex','y_odd_sin_hex','z_even_cos_hex'].includes(component)) throw Error('Invalid raw component.');
        const modes = component==='z_even_cos_hex' ? raw.even : raw.odd;
        for (const [mode,word] of Object.entries(words)) {
            const index = modes.indexOf(Number(mode));
            if (index<0 || typeof word!=='string' || !Number.isFinite(hex(word))) throw Error('Invalid raw Fourier word.');
            raw[component][index] = word;
        }
    }
    const digest = data => crypto.createHash('sha256').update(data).digest('hex');
    const signature = [raw.R_hex,raw.W_hex,raw.z_mean_hex,raw.odd,raw.even,raw.x_odd_cos_hex,raw.y_odd_sin_hex,raw.z_even_cos_hex];
    const rawSHA = digest(JSON.stringify(signature)+'\n');
    const expectedSHA = joint ? joint.canonical_sha256 : {
        baseline:'5e8605ca98c8913e03f97d4210c4e2b8194c2069b257dedd4ac0f5bb10c21ca1',
        'high-eight':'7759871c2a9a05e8a5667a5e2e9f2f8311887e8eaad5bf9941d2e35998ccaea2',
        'all-sixteen':'b3e481961179db4f98d6bf51bc426f7dd31a1e9ae2eca37caeaab29afbcc44bc'
    }[name];
    if (rawSHA !== expectedSHA) throw Error('The reconstructed material space curve has different words.');
    const supportSHA = digest(JSON.stringify(Object.entries(spec.support_delta_hex).sort((a,b)=>Number(a[0])-Number(b[0])))+'\n');
    const solverKind=opt['linear-solver']||'band';
    if(!['band','structured'].includes(solverKind)) throw Error('Unknown original linear system solver.');
    const linearSolver=solverKind==='structured'?require('./structured_shoulder_linear.cjs').structuredSolve:bandSolve;
    const radialName=opt['radial-rule']||'hermite-simpson';
    if(!['hermite-simpson','lobatto6'].includes(radialName))throw Error('Unknown original radial rule.');
    const radialRule=radialName==='lobatto6'?require('./lobatto6_shoulder_cell.cjs').lobatto6Cell:null;
    const mode=opt.equator||'fixed';
    if(!['fixed','free'].includes(mode)) throw Error('Unknown equator boundary condition.');
    const equatorBuilder=mode==='free'?require('./free_equator_geometry.cjs').freeGeometry:null;
    const binding = {inputs:params.inputs,raw:rawSHA,support:supportSHA,cut:params.cut_hex,chart:params.chart_falloff_hex};
    if(equatorBuilder)binding.equator=mode;
    if(radialRule)binding.radial_rule=radialName;
    const write = (to,data) => {
        fs.writeFileSync(to+'.partial',JSON.stringify(data)+'\n');
        fs.renameSync(to+'.partial',to);
    };
    const changes = Array(order).fill(0);
    for (const [mode,word] of Object.entries(spec.support_delta_hex)) {
        const index = support.core_frequencies.indexOf(Number(mode));
        if (index<0 || index>=order) throw Error('The chosen order cannot represent this equatorial support.');
        changes[index] = hex(word);
    }
    let prior = null;
    if (opt.seed) {
        const seed = JSON.parse(fs.readFileSync(opt.seed,'utf8'));
        if (JSON.stringify(seed.binding)!==JSON.stringify(binding)) throw Error('Checkpoint original field or shape mismatch.');
        prior = seed.field;
        if (![.2,.4,.6,.8,1].includes(prior.alpha ?? 1) || prior.z.some(z=>z!==0)) throw Error('Invalid continuation checkpoint.');
    }
    if(opt['warm-field']) {
        if(opt.seed || opt.jacobian) throw Error('A cross-shape warm start is only valid for a new nonlinear solve.');
        const warm=JSON.parse(fs.readFileSync(opt['warm-field'],'utf8')),a=warm.binding;
        if(!a || JSON.stringify(a.inputs)!==JSON.stringify(binding.inputs) || a.cut!==binding.cut || a.chart!==binding.chart ||
           !warm.field.final || warm.field.final.f>2e-10 || warm.field.z.some(v=>v!==0)) throw Error('Warm field requires accepted original rows on the same metric and chart.');
        prior={...warm.field,alpha:1};
    }
    if(opt.jacobian) {
        if(!opt.seed || !prior.final) throw Error('A Jacobian requires a completed checkpoint for this exact material curve.');
        const response=mode==='free' ? require('./free_raw_joint_schur.cjs').endpointResponse : require('./raw_joint_schur.cjs').endpointResponse;
        if(opt['raw-modes'] && mode!=='free') throw Error('Mode selection requires a reconstructed equator.');
        const control=mode==='free' ? (opt['raw-modes']?opt['raw-modes'].split(',').map(Number):null) : Number(opt['support-max-mode']||16);
        const actual=originalFull(support,raw,fixed,order,radial,changes,prior,null,data=>response(data,control),equatorBuilder,linearSolver,radialRule);
        write(opt.jacobian,{binding,...actual});
        return;
    }
    const checkpoint = opt.checkpoint ? field=>write(opt.checkpoint,{binding,field}) : null;
    const field = originalFull(support, raw, fixed, order, radial, changes,prior,checkpoint,null,equatorBuilder,linearSolver,radialRule);
    if (checkpoint) checkpoint({...field,alpha:1});
    const edgeReader = opt['edge-jets'] ? jets=>write(opt['edge-jets'],{binding,field_sha256:digest(JSON.stringify({binding,field})+'\n'),order,radial,rays,...jets}) : null;
    const frame = audit(field,support,raw,fixed,rays,sub,null,equatorBuilder,edgeReader);
    const out = {binding, input_sha256: params.inputs, case:name, order, radial, actual_nodes: field.grid.length,
        retained_angle_count:12*order+32, frame_rays:rays, minimum_RK4_substeps:sub, history:field.history,
        endpoint:field.final, endpoint_l2:Math.hypot(...field.final.left,...field.final.right,field.final.mean), frame};
    if (opt.field) write(opt.field,{binding,field});
    if (opt.out) fs.writeFileSync(opt.out,JSON.stringify(out,null,2)+'\n');
    else process.stdout.write(JSON.stringify(out,null,2)+'\n');
}
if (require.main === module) run(process.argv.slice(2));
module.exports = {originalFull,audit,ports,hex,makeProfile};
