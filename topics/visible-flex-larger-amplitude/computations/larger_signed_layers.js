'use strict';
/** Smooth alternating-curvature rotational input and a nonlinear spectral shoulder.
 * Optical coordinate tau obeys ds = r d tau; u' = B, r' = -r tanh(u),
 * with primes here taken in tau. B = K r^2/(1-p^2), p = -dr/ds.
 * The sharp signed layers supply a two-mode initializer. Smooth cubic transitions
 * and an independently solved Dirichlet cap define the actual nonlinear model.
 * The missing mean, raw registry jets and physical Gram are reported independently.
 * Every geometry printed by this program is a floating-point sample.
 */
const {solveBvp}=require('./larger_block_lobatto.js');

function linSolve(A,b){
  A=A.map((r,i)=>[...r,b[i]]);
  let n=b.length;
  for(let i=0;i<n;i++){
    let best=i;
    for(let k=i+1;k<n;k++)if(Math.abs(A[k][i])>Math.abs(A[best][i]))best=k;
    [A[best],A[i]]=[A[i],A[best]];
    if(Math.abs(A[i][i])<1e-17)throw Error('singular linearization');
    for(let k=i+1;k<n;k++){
      let z=A[k][i]/A[i][i];
      for(let j=i+1;j<=n;j++)A[k][j]-=z*A[i][j];
    }
  }
  let u=Array(n);
  for(let i=n-1;i>=0;i--){
    let v=A[i][n];
    for(let j=i+1;j<n;j++)v-=A[i][j]*u[j];
    u[i]=v/A[i][i];
  }
  return u;
}

/** On a supplied radial conformal metric, solve the scalar Darboux equation for axial height. The rotational base height and regular cosine-polynomial perturbations have the prescribed Dirichlet rim coefficients. Derivatives use the orthonormal radial and hoop frame. */
function conformalPort(j,nr,k){
  let n=j+1,S=nr*n;
  const packetCache=new Map();
  function packet(t){
    if(packetCache.has(t))return packetCache.get(t);
    const [lam,w,A,K,Ap]=k.metric(t),r=Math.sqrt(t),base=[-(A+2*t*Ap)/lam,0,-(1+w)*A/lam,-r*A,0];
    function col(j,v,vp,vpp){const m=2*j,F=j*v+t*vp,S=j*(j-1)*v+2*j*t*vp+t*t*vpp,fac=t**(j-1),l2=lam*lam;return [fac*((2-2*w)*F+4*S)/l2,fac*m*((1+w)*v-2*F)/l2,fac*((2+2*w)*F-m*m*v)/l2,2*r*fac*F/lam,-m*r*fac*v/lam];}
    const basis=[],edge=[];let z=2*t-1,C=[[1,0,0],[z,2,0]];
    for(let h=2;h<nr;h++){let [a,b,c]=C[h-1],[d,e,f]=C[h-2];C.push([2*z*a-d,4*a+2*z*b-e,8*b+2*z*c-f]);}
    for(let m=0;m<=j;m++){if(m)edge.push([m,col(m,1,0,0)]);for(let h=0;h<nr;h++){let [a,b,c]=C[h];basis.push([m,col(m,(1-t)*a,(1-t)*b-a,(1-t)*c-2*b)]);}}
    let ans={t,K,base,basis,edge};packetCache.set(t,ans);return ans;
  }
  const slots=Array.from({
    length:nr
  },(_,i)=>packet(.5*(1-Math.cos(Math.PI*(i+.5)/nr)))),end=packet(1);
  function field(pt,H,U,C,F){
    let [A,B,D,G,L]=pt.base;
    for(let which=0;which<2;which++){
      let ar=which?pt.edge:pt.basis, am=which?H:U;
      for(let ij=0;ij<ar.length;ij++){
        let [k,col]=ar[ij],z=am[ij];
        A+=z*col[0]*C[k];
        B+=z*col[1]*F[k];
        D+=z*col[2]*C[k];
        G+=z*col[3]*C[k];
        L+=z*col[4]*F[k];
      }
    }
    return [A,B,D,G,L];
  }
  
/** Compute angular Fourier coefficients of the quadratic Darboux residual and its Jacobian by exact mode convolution. This avoids subtracting the rotational degree-zero background before dividing by a small origin power in higher modes. */
function residual(H,U,der) {
    let f=Array(S).fill(0),J=der?Array.from({
      length:S
    },()=>Array(S).fill(0)):null;
    for(let h=0;h<nr;h++){
      let pt=slots[h],K=pt.K,fields=Array.from({
        length:n
      },(_,i)=>i?Array(5).fill(0):pt.base.slice());
      for(const [terms,amplitudes] of [[pt.basis,U],[pt.edge,H]]){
        for(let c=0;c<terms.length;c++){
          let [u,co]=terms[c],v=amplitudes[c];
          for(let i=0;i<5;i++)fields[u][i]+=v*co[i];
        }
      }
      for(let i=0;i<n;i++)for(let j=0;j<n;j++){
        let x=fields[i],y=fields[j],a=.5*(x[0]*y[2]+K*x[3]*y[3]),b=.5*(-x[1]*y[1]+K*x[4]*y[4]);
        f[h*n+Math.abs(i-j)]+=a+b;
        if(i+j<n)f[h*n+i+j]+=a-b;
      }
      f[h*n]-=K;
      if(der){
        for(let c=0;c<S;c++){
          let [i,dx]=pt.basis[c];
          for(let j=0;j<n;j++){
            let y=fields[j],a=.5*(dx[0]*y[2]+dx[2]*y[0]+2*K*dx[3]*y[3]),b=-dx[1]*y[1]+K*dx[4]*y[4];
            J[h*n+Math.abs(i-j)][c]+=a+b;
            if(i+j<n)J[h*n+i+j][c]+=a-b;
          }
        }
      }
      for(let i=0;i<n;i++){
        let scale=pt.t**Math.max(0,i-1),row=h*n+i;
        f[row]/=scale;
        if(der)for(let c=0;c<S;c++)J[row][c]/=scale;
      }
    }
    return [f,J];
  }
  function solve(H){
    let U=Array(S).fill(0);
    for(let i=0;i<10;i++){
      let [f,J]=residual(H,U,true),mx=Math.max(...f.map(Math.abs));
      if(mx<2e-15)break;
      let v=linSolve(J,f.map(z=>-z)),ok=false;
      for(let a=1;a>=.015625;a*=.5){
        let V=U.map((q,i)=>q+a*v[i]);
        if(Math.max(...residual(H,V,false)[0].map(Math.abs))<mx){
          U=V;
          ok=true;
          break;
        }
      }
      if(!ok)break;
    }
    let defect=Math.max(...residual(H,U,false)[0].map(Math.abs));
    if(defect>1.e-9)throw Error('cap residual '+defect);
    return {
      defect,trace(x,q){
        let pt=packet(Math.max(x*x,1.e-14)),C=Array.from({
          length:n
        },(_,i)=>Math.cos(2*i*q)),F=Array.from({
          length:n
        },(_,i)=>Math.sin(2*i*q)),[A,B,D,G,L]=field(pt,H,U,C,F),den=Math.sqrt(1-G*G-L*L);
        return [-A/den,B/den,-D/den,G,L];
      },meanHeight:U[0],U
    };
  }
  return solve;
}



function polarProfile(R,p,coeff){const a=(1-p)/(1+p),ell=R*(1+a),hh=coeff[3]||0;return {metric(t){const s=1-t,z=1+a*t,A=coeff[0]+coeff[1]*t+coeff[2]*t*t,B=coeff[1]+2*coeff[2]*t,C=2*coeff[2],H=A*s**3+hh*s*s,Hp=B*s**3-3*A*s*s-2*hh*s,Hpp=C*s**3-6*B*s*s+6*A*s+2*hh,la=ell*Math.exp(H)/z,f=-a/z+Hp,ff=a*a/(z*z)+Hpp,Ax=Math.sqrt(-4*f*(1+t*f));return [la,2*t*f,Ax,-4*(f+t*ff)/(la*la),-2*(ff*(1+2*t*f)+f*f)/Ax];}};}

function layerTransfer(A,M,u,B,h,m){let v=u+B*h,p=Math.tanh(u),q=Math.tanh(v);if(B===1){let e=Math.exp(-m*h),z=(A+M)*e/2,w=(A-M)/(2*e),a=z+w,b=z-w,k=Math.hypot(a,b);return [a/k,b/k];}
 let k=Math.sqrt(m*m-1),c=Math.cos(k*h),s=Math.sin(k*h),vp=-m*M-p*A,an=c*A+s*vp/k,bn=(q*an-k*s*A+c*vp)/(-m),n=Math.hypot(an,bn);return [an/n,bn/n];}
function layered(w,ms=[2,4],N=12){let u=0,r=w.r||.8590125446526646,z=0,R=r,C=1/r,minP=1;let len=w.lens,Bs=w.B||len.map((_,i)=>(i%2?1:-1));let ang=ms.map(()=>[1,0]);for(let i=0;i<len.length;i++){let s=len[i],B=Bs[i],u0=u,r0=r,z0=z,p0=Math.tanh(u0),c0=Math.cosh(u0);for(let l=1;l<=N;l++){let h=s*l/N,uu=u0+B*h,ch=Math.cosh(uu),rr=r0*(B===1?c0/ch:ch/c0),zz;if(B===1){zz=z0+r0*c0*(Math.tanh(uu)-p0);}else zz=z0+r0*h/c0;R=Math.max(R,Math.hypot(rr,zz));C=Math.max(C,1/(ch*rr));if(l===N){r=rr;z=zz;u=uu;}}ang=ang.map(([a,b],k)=>layerTransfer(a,b,u0,B,s,ms[k]));}
 let capRadius=r*Math.cosh(u),p=Math.tanh(u),pole=z+capRadius*(1-p);for(let l=0;l<=N;l++){let v=p+(1-p)*l/N;R=Math.max(R,Math.hypot(capRadius*Math.sqrt(Math.max(0,1-v*v)),z+capRadius*(v-p)));}C=Math.max(C,1/capRadius);let F=ang.map(([a,b])=>{let t=Math.atan2(b-a,b+a);if(t>Math.PI/2)t-=Math.PI;if(t< -Math.PI/2)t+=Math.PI;return t;});return {F,D:2*R,C,CD:2*R*C,waistRadius:w.r||.8590125446526646,pole,endR:r,p,capRadius,capCore:capRadius*(1-p),width:len.reduce((a,b)=>a+b,0)};}

function layerMetric(w){let lens=w.layers,B=w.signs,n=lens.length,hh=w.ramp??.035,r0=w.waist_perimeter_radius,loc=[],widths=[],sum=0;for(let i=0;i<n;i++){sum+=lens[i];loc.push(sum);widths.push(Math.min(hh,lens[i]*.3,(lens[i+1]||.1)*.3));}let total=sum+widths.at(-1),move=t=>{let u=B[0]*t,b=B[0];for(let i=0;i<n;i++){let h=widths[i],a=loc[i]-h,d=t-a,k=(B[i+1]??1)-B[i],p=d/(2*h);if(p<=0)continue;if(p>=1){b+=k;u+=k*(d-h);}else{b+=k*p*p*(3-2*p);u+=k*2*h*p**3*(1-p/2);}}return [u,b];},nodes=Array.from(new Set([0,total,...loc.flatMap((x,i)=>[x-widths[i],x,x+widths[i]]),...Array.from({length:321},(_,i)=>total*i/320)])).sort((a,b)=>a-b).filter((v,i,a)=>!i||v-a[i-1]>1e-12),vals=[[r0,0,0]],der=(t,a)=>{let u=move(t)[0];return [-a[0]*Math.tanh(u),a[0],a[0]/Math.cosh(u)];};for(let i=0;i+1<nodes.length;i++){let t=nodes[i],h=nodes[i+1]-t,a=vals.at(-1),A=der(t,a),C=der(t+h/2,a.map((v,i)=>v+h*A[i]/2)),D=der(t+h/2,a.map((v,i)=>v+h*C[i]/2)),E=der(t+h,a.map((v,i)=>v+h*D[i]));vals.push(a.map((v,i)=>v+h*(A[i]+2*C[i]+2*D[i]+E[i])/6));}let E=vals.at(-1)[1],p=Math.tanh(move(total)[0]),R=vals.at(-1)[0],rate=nodes.map((t,i)=>der(t,vals[i]));function bracket(x,sel){let lo=0,hi=nodes.length-1;while(hi-lo>1){let i=(lo+hi)>>1;if(sel(i)>x)hi=i;else lo=i;}return lo;}function get(t,i){let h=nodes[i+1]-nodes[i],v=(t-nodes[i])/h,S=v*v*(3-2*v);return vals[i].map((x,k)=>(1-S)*x+S*vals[i+1][k]+h*v*(1-v)*((1-v)*rate[i][k]-v*rate[i+1][k]));}let st=new Map();function at(x){if(st.has(x))return st.get(x);let s=Math.min(E,Math.max(0,x*E)),i=bracket(s,k=>vals[k][1]),h=nodes[i+1]-nodes[i],t=nodes[i]+h*(s-vals[i][1])/(vals[i+1][1]-vals[i][1]);for(let k=0;k<2;k++){let q=get(t,i);t+=(s-q[1])/q[0];}let [r,ar,z]=get(t,i),[u,B]=move(t),p=Math.tanh(u),val=[r,p,(1-p*p)*B/(r*r)];let a={r,p,B,z,t,val};st.set(x,a);return a;}
 let kn=Array.from(new Set([0,1,...loc.flatMap((t,i)=>[t-widths[i],t,t+widths[i]]).map(t=>{let k=bracket(t,i=>nodes[i]);return get(t,k)[1]/E;})])).sort((a,b)=>a-b);return {val:x=>at(x).val,at,E,rs:r0,L:E,st:0,kn,port:polarProfile(R,p,[0,0,0,0]),tip:{R,p},move,nodes,vals,total,knots:kn};}
function layerMode(g,x,ms){let rows=ms.map(()=>[1,0]),out=[],t0=0;function rhs(t,y,m){let [u,b]=g.move(t),p=Math.tanh(u);return [p*(1+b)*y[0]-m*y[1],-m*b*y[0]+2*p*y[1]];}for(let s of x){let t=g.at(s).t,N=Math.max(1,Math.ceil((t-t0)/.004)),h=(t-t0)/N;for(let k=0;k<N;k++){let y=t0+k*h;rows=rows.map((v,j)=>{let m=ms[j],A=rhs(y,v,m),B=rhs(y+h/2,v.map((a,k)=>a+h*A[k]/2),m),C=rhs(y+h/2,v.map((a,k)=>a+h*B[k]/2),m),D=rhs(y+h,v.map((a,k)=>a+h*C[k]),m);return v.map((x,i)=>x+h*(A[i]+2*B[i]+2*C[i]+D[i])/6);});}out.push(rows);t0=t;}return out;}
function layerResidual(w,ms){let g=layerMetric(w),a=layerMode(g,[1],ms)[0];return a.map(([A,M])=>(A-M)/Math.hypot(A,M));}
function adjustLayer(w,ms,free){let l=w.layers.slice(),hist=[];for(let z=0;z<14;z++){let base={...w,layers:l},f=layerResidual(base,ms),d=2e-5;hist.push(Math.max(...f.map(Math.abs)));if(hist.at(-1)<1e-10)break;let J=f.map(()=>[]);for(let k=0;k<free.length;k++){let a=l.slice(),b=l.slice();a[free[k]]+=d;b[free[k]]-=d;let y=layerResidual({...w,layers:a},ms),v=layerResidual({...w,layers:b},ms);for(let j=0;j<f.length;j++)J[j][k]=(y[j]-v[j])/(2*d);}let G=J.map((r,i)=>J.map((s,j)=>r.reduce((u,v,k)=>u+v*s[k],i===j?1e-13:0))),coef=linSolve(G,f.map(v=>-v)),dl=free.map((_,i)=>J.reduce((s,r,k)=>s+r[i]*coef[k],0)),ok=false;for(let h=1;h>1e-4;h/=2){let v=l.slice();free.forEach((k,j)=>v[k]+=h*dl[j]);if(Math.min(...v)<.035)continue;let q=layerResidual({...w,layers:v},ms);if(Math.max(...q.map(Math.abs))<hist.at(-1)){l=v;ok=true;break;}}if(!ok)break;}return {word:{...w,layers:l},hist};}
function nativeV8(w,degree,ord){let ng=10*degree+12,n=2*degree+1,g=w.radial_solver==='gauss16'?require('./larger_signed_metric.js').integralMetric(w):layerMetric(w),capSolve=conformalPort(degree,ord,g.port),cache=new Map(),caps=new Map(),le=[...Array(degree)].map((_,k)=>(1-(-1)**(k+1))/(1-4*(k+1)**2)),phis=Array.from({length:ng},(_,i)=>2*Math.PI*i/ng),Z=phis.map(q=>Array.from({length:degree},(_,k)=>Math.cos(2*(k+1)*q))),S=phis.map(q=>Array.from({length:degree},(_,k)=>Math.sin(2*(k+1)*q)));
 function waist(p){let ky=Array.from(p.slice(0,degree-1)).concat([p[p.length-1]]).join('|');if(cache.has(ky))return cache.get(ky);let co=Array.from(p.slice(0,degree-1)),c0=p[p.length-1];for(let j=0;j<co.length;j++)c0-=le[j+1]*co[j];co.unshift(c0/le[0]);let rho=phis.map((_,i)=>g.rs+co.reduce((a,c,k)=>a+c*Z[i][k],0)),qs=phis.map((q,i)=>q+co.reduce((a,c,k)=>a+c*S[i][k]/(2*(k+1)*g.rs),0)),iw=rho.map(v=>g.rs/v),left=new Float64Array(n);for(let i=0;i<ng;i++){left[0]-=1/(ng*rho[i]);for(let k=0;k<degree;k++)left[k+1]-=2*Z[i][k]/(ng*rho[i]);}let ans={co,rho,qs,iw,left};if(cache.size>128)cache.clear();cache.set(ky,ans);return ans;}
 function boundary(p){let ca=Array.from(p.slice(degree-1,2*degree-1)),ky=ca.join('|');if(!caps.has(ky)){if(caps.size>100)caps.clear();caps.set(ky,capSolve(ca));}let z=caps.get(ky),b=waist(p),r=new Float64Array(n);for(let i=0;i<ng;i++){let tr=z.trace(1,b.qs[i]),nr=-tr[2],mr=tr[1];r[0]+=nr/ng;for(let k=0;k<degree;k++){r[k+1]+=2*Z[i][k]*nr/ng;r[degree+1+k]+=2*S[i][k]*mr/ng;}}return r;}
 function field(x,y,p,wantJac=false){let [r,pr,K]=g.val(x),fac=-g.E/(ng*r),u=waist(p),out=wantJac?Array.from({length:n},()=>new Float64Array(n)):new Float64Array(n);
  for(let i=0;i<ng;i++){let co=Z[i],si=S[i],nn=y[0],mm=0,nq=0,mq=0;for(let k=0;k<degree;k++){let z=2*k+2,aa=y[k+1],bb=y[degree+k+1];nn+=aa*co[k];nq-=z*aa*si[k];mm+=bb*si[k];mq+=z*bb*co[k];}let ll=(K+mm*mm)/nn,lq=(2*mm*mq-ll*nq)/nn,iw=u.iw[i];
  if(!wantJac){let dn=fac*(iw*mq+pr*(ll-nn)),dm=fac*(iw*lq-2*pr*mm);out[0]+=dn;for(let k=0;k<degree;k++){out[k+1]+=2*co[k]*dn;out[degree+k+1]+=2*si[k]*dm;}continue;}
  for(let j=0;j<n;j++){let N=0,M=0,Nq=0,Mq=0;if(!j)N=1;else if(j<=degree){N=co[j-1];Nq=-2*j*si[j-1];}else{let k=j-degree-1;M=si[k];Mq=2*(k+1)*co[k];}let dl=(2*mm*M-ll*N)/nn,dq=(2*(M*mq+mm*Mq)-dl*nq-ll*Nq-lq*N)/nn;let a=fac*(iw*Mq+pr*(dl-N)),b=fac*(iw*dq-2*pr*M);out[0][j]+=a;for(let k=0;k<degree;k++){out[k+1][j]+=2*co[k]*a;out[degree+k+1][j]+=2*si[k]*b;}}
 }return out;}
 function paramJac(x,y,p){let out=Array.from({length:n},()=>new Float64Array(p.length));for(let j=0;j<p.length;j++){if(j>=degree-1&&j<p.length-1)continue;let delta=1e-6,lo=Float64Array.from(p),hi=Float64Array.from(p);lo[j]-=delta;hi[j]+=delta;let a=field(x,y,lo),b=field(x,y,hi);for(let k=0;k<n;k++)out[k][j]=(b[k]-a[k])/(2*delta);}return out;}
 return {g,waist,boundary,capAt(p){let key=Array.from(p.slice(degree-1,2*degree-1)).join('|');if(!caps.has(key))boundary(p);return caps.get(key);},field,fieldJac:(x,y,p)=>field(x,y,p,true),paramJac,left:(Y,p)=>Y.map((z,i)=>z-waist(p).left[i]),right:(Y,p)=>{let r=boundary(p);return Y.slice(1).map((z,i)=>z-r[i+1]);},Z,S};}

function axgeom(cfg,x,Y,p,Q=33){const j=(p.length/2)|0,bas=cfg.waist(p),co=bas.co,phis=Array.from({length:Q},(_,i)=>Math.PI*i/(2*(Q-1))),ang=phis.map(q=>{let l=0,r=Math.PI/2;for(let k=0;k<45;k++){let z=(l+r)/2,v=z+co.reduce((a,c,j)=>a+c*Math.sin(2*(j+1)*z)/(2*(j+1)*cfg.g.rs),0);if(v>q)r=z;else l=z;}return (l+r)/2;}),cs=ang.map(q=>co.map((_,m)=>Math.cos(2*(m+1)*q))),sn=ang.map(q=>co.map((_,m)=>Math.sin(2*(m+1)*q))),X=ang.map(phi=>{let a=cfg.g.rs*Math.cos(phi),b=cfg.g.rs*Math.sin(phi);for(let k=0;k<j;k++)for(let f of [1+2*(k+1),1-2*(k+1)]){a+=co[k]*Math.cos(f*phi)/(2*f);b+=co[k]*Math.sin(f*phi)/(2*f);}return [a,b,0];}),S=ang.map(()=>[0,0,1]),T=ang.map(phi=>[-Math.sin(phi),Math.cos(phi),0]),N=ang.map(phi=>[Math.cos(phi),Math.sin(phi),0]),csRows=[],rRows=[],mRows=[],meshOut=[],ax=[],ac=[],I=[];
 function ii(s,y,i){let [r,pr,K]=cfg.g.val(s),cc=cs[i],ss=sn[i],n=y[0],m=0;for(let k=0;k<j;k++){n+=cc[k]*y[k+1];m-=ss[k]*y[j+k+1];}return [(K+m*m)/n,m,n];}
 let prev=null;for(let u=0;u<x.length;u++){let row=Y[u],tt=x[u],all=Array.from({length:Q},(_,i)=>ii(tt,row,i)),cx=[],rx=[],mx=[];
  if(prev){let h=(tt-x[u-1])*cfg.g.E;for(let i=0;i<Q;i++){let a=h*(prev[i][0]+all[i][0])/2,b=h*(prev[i][1]+all[i][1])/2,t=Math.hypot(a,b),si=t<1e-5?1-t*t/6:Math.sin(t)/t,cc=t<1e-5?.5-t*t/24:(1-Math.cos(t))/(t*t),th=t<1e-4?1/6-t*t/120:(1-si)/(t*t);for(let k=0;k<3;k++){let s=S[i][k],v=T[i][k],n=N[i][k],a0=a*s+b*v;X[i][k]+=h*(s+a*cc*n-a*th*a0);S[i][k]=s+a*si*n-a*cc*a0;T[i][k]=v+b*si*n-b*cc*a0;N[i][k]=Math.cos(t)*n-si*a0;}}}
  for(let i=0;i<Q;i++){let [l,m,n]=all[i],o=X[i],v=X[Q-1-i];cx.push(Math.abs((l+n)/2)+Math.hypot((l-n)/2,m));rx.push(Math.hypot(...o));let det=o[0]*v[1]+o[1]*v[0];mx.push(Math.sqrt(Math.max(0,o[0]**2+o[1]**2+v[0]**2+v[1]**2-2*Math.abs(det)+(Math.abs(o[2])-Math.abs(v[2]))**2)));}
  meshOut.push(X.map(q=>q.slice()));csRows.push(...cx);rRows.push(...rx);mRows.push(...mx);ax.push([X[0].slice(),X[Q-1].slice()]);let [rad,rp,ka]=cfg.g.val(tt);ac.push(ka);let avn=0;for(let k=0;k<cfg.Z.length;k++){let f=row[0];for(let j0=0;j0<j;j0++)f+=row[j0+1]*cfg.Z[k][j0];avn+=f*bas.rho[k]/(cfg.g.rs*cfg.Z.length);}I.push((rad*avn)**2+rp*rp);prev=all;}
 let C=Math.max(...csRows),R=Math.max(...rRows),mark=Math.max(...mRows),ix=mRows.indexOf(mark);return {csRows,rRows,mRows,ac,I,axes:ax,meshOut,endX:X.map(a=>a.slice()),gap:p.at(-1),W:cfg.g.E-cfg.g.L,waist4:co[1],C,R,mark,at:x[Math.floor(ix/Q)],ratio:mark/(2*R),CD:2*C*R,capMean:Y.at(-1)[0]-cfg.boundary(p)[0]};}

function fullMonitor(m,x,Y,p,Q=17,N=24){let z=axgeom(m,x,Y,p,Q),ca=m.capAt(p),end=z.endX,phi=Array.from({length:Q},(_,i)=>Math.PI*i/(2*Q-2)),X=phi.map(q=>[0,0,0]),U=phi.map(q=>[Math.cos(q),Math.sin(q),0]),T=phi.map(q=>[-Math.sin(q),Math.cos(q),0]),Nn=phi.map(q=>[0,0,1]),mesh=[X.map(o=>o.slice())],C=[];for(let i=0;i<N;i++){let v=(i+.5)/N,h=m.g.port.metric(v*v)[0]/N;for(let j=0;j<Q;j++){let t=ca.trace(v,phi[j]),a=-t[0]*h,b=t[1]*h,ka=-t[2],ell=-t[0],mm=t[1];C.push(Math.abs((ka+ell)/2)+Math.hypot((ka-ell)/2,mm));let ang=Math.hypot(a,b),si=ang<1e-5?1-ang*ang/6:Math.sin(ang)/ang,cc=ang<1e-5?.5-ang*ang/24:(1-Math.cos(ang))/(ang*ang),rr=ang<1e-4?1/6-ang*ang/120:(1-si)/(ang*ang);for(let k=0;k<3;k++){let s=U[j][k],tt=T[j][k],n=Nn[j][k],w=a*s+b*tt;X[j][k]+=h*(s+a*cc*n-a*rr*w);U[j][k]=s+a*si*n-a*cc*w;T[j][k]=tt+b*si*n-b*cc*w;Nn[j][k]=Math.cos(ang)*n-si*w;}}mesh.push(X.map(q=>q.slice()));}let off=0;for(let j=0;j<Q;j++)off+=(end[j][2]-X[j][2])*(j===0||j===Q-1?.5:1)/(Q-1);for(let slice of mesh){for(let k=0;k<Q;k++){let u=slice[k],v=slice[Q-1-k];z.rRows.push(Math.hypot(u[0],u[1],u[2]+off));let det=u[0]*v[1]+u[1]*v[0];z.mRows.push(Math.sqrt(Math.max(0,u[0]*u[0]+u[1]*u[1]+v[0]*v[0]+v[1]*v[1]-2*Math.abs(det)+(Math.abs(u[2]+off)-Math.abs(v[2]+off))**2)));}}z.csRows.push(...C);z.R=Math.max(...z.rRows);z.C=Math.max(...z.csRows);z.mark=Math.max(...z.mRows);z.ratio=z.mark/(2*z.R);z.CD=2*z.R*z.C;z.pole=off;return z;}

function r1304Word(r,j,N=8192){let bin=(n,k)=>{let a=1;for(let i=1;i<=k;i++)a=a*(n-i+1)/i;return a;},d=Array.from({length:8},(_,i)=>bin(16,7-i)/12870),v=new Float64Array(j);for(let k=0;k<N;k++){let q=(k+.5)*Math.PI/N,t=q;for(let i=0;i<d.length;i++)t+=d[i]*Math.sin(2*(i+1)*q)/(2*(i+1));for(let i=0;i<j;i++)v[i]+=2*r*Math.cos(2*(i+1)*t)/N;}let ls=Array.from(v,(_,i)=>(1-(-1)**(i+1))/(1-4*(i+1)**2)),gap=ls.reduce((s,l,i)=>s+l*v[i],0),rr=Array.from({length:1201},(_,i)=>{let s=r;for(let k=0;k<j;k++)s+=v[k]*Math.cos((k+1)*i*Math.PI/1200);return s;});return {co:Array.from(v),gap,curvature:1/Math.min(...rr),rhoMin:Math.min(...rr),rhoMax:Math.max(...rr)};}

function interpolateState(z,u){let x=z.x,l=0,h=x.length-1;while(h-l>1){let k=(h+l)>>1;if(x[k]>u)h=k;else l=k;}let d=x[h]-x[l],s=(u-x[l])/d,t=s*s*(3-2*s);let y=z.Y[l].map((v,i)=>(1-t)*v+t*z.Y[h][i]+d*s*(1-s)*((1-s)*z.rate[l][i]-s*z.rate[h][i]));return y;}

function physicalWord(z,Q=33,cells=360,dc=120,model=nativeV8,ringsFn=null){
 const m=model(z.word,z.j,z.order),g=m.g,cap=m.capAt(z.p),co=m.waist(z.p).co,j=z.j,qq=Array.from({length:Q},(_,i)=>Math.PI*i/(2*(Q-1))),P=12;
 const px=qq.map(q=>{let a=0,b=Math.PI/2;for(let i=0;i<47;i++){let t=(a+b)/2,o=t+co.reduce((l,c,k)=>l+c*Math.sin(2*(k+1)*t)/(2*(k+1)*g.rs),0);if(o>q)b=t;else a=t;}return (a+b)/2;}),cs=px.map(t=>co.map((v,k)=>Math.cos(2*(k+1)*t))),sn=px.map(t=>co.map((v,k)=>Math.sin(2*(k+1)*t)));
 let zero=new Float64Array(P*Q),fs=new Float64Array(P*Q),states=z.x.map((u,i)=>Array.from(m.field(u,z.Y[i],z.p))),base={...z,rate:states};for(let i=0;i<Q;i++){let a=px[i],x=g.rs*Math.cos(a),y=g.rs*Math.sin(a),o=P*i;for(let k=0;k<j;k++)for(let h of [1+2*(k+1),1-2*(k+1)]){x+=co[k]*Math.cos(h*a)/(2*h);y+=co[k]*Math.sin(h*a)/(2*h);}fs.set([x,y,0,0,0,1,-Math.sin(a),Math.cos(a),0,Math.cos(a),Math.sin(a),0],o);let q=qq[i];zero.set([0,0,0,Math.cos(q),Math.sin(q),0,-Math.sin(q),Math.cos(q),0,0,0,1],o);}
 function rates(s,side){let k=new Float64Array(2*Q),a=1;if(side){a=g.port.metric(s*s)[0];for(let i=0;i<Q;i++){let b=cap.trace(s,qq[i]);k[2*i]=-b[0];k[2*i+1]=b[1];}}else{let Y=interpolateState(base,s/g.E),K=g.val(s/g.E)[2];if(m.recover)Y[0]=m.recover(s/g.E,Y,z.p).R0;for(let i=0;i<Q;i++){let n=Y[0],v=0;for(let h=0;h<j;h++){n+=cs[i][h]*Y[h+1];v-=sn[i][h]*Y[j+h+1];}if(m.reciprocal){k[2*i]=-K*n-v*v/n;k[2*i+1]=v/n;}else{k[2*i]=(K+v*v)/n;k[2*i+1]=v;}}}return [k,a];}
 function rhs(F,r){let A=new Float64Array(F.length),[p,h]=r;for(let i=0;i<Q;i++)for(let j=0;j<3;j++){let v=i*P+j,l=p[2*i],m=p[2*i+1],U=F[v+3],T=F[v+6],N=F[v+9];A[v]=h*U;A[v+3]=h*l*N;A[v+6]=h*m*N;A[v+9]=-h*(l*U+m*T);}return A;}
 function integrate(mesh,F,side){let out=[F],r0=rates(mesh[0],side);for(let i=0;i<mesh.length-1;i++){let u=mesh[i],v=mesh[i+1],h=v-u,rm=rates((u+v)/2,side),r1=rates(v,side),A=rhs(F,r0),B=rhs(F.map((a,j)=>a+h*A[j]/2),rm),C=rhs(F.map((a,j)=>a+h*B[j]/2),rm),D=rhs(F.map((a,j)=>a+h*C[j]),r1);F=F.map((a,j)=>a+h*(A[j]+2*B[j]+2*C[j]+D[j])/6);out.push(F);r0=r1;}return out;}
 let og=g.old||g,st=og.st,os=og.L;let mesh=Array.from(new Set([...z.x.map(x=>x*g.E),...og.kn.map(t=>st+(os-st)*t),...Array.from({length:cells+1},(_,i)=>g.E*i/cells),...(g.oldE?[g.oldE]:[])])).sort((a,b)=>a-b).filter((v,i,a)=>!i||v-a[i-1]>1e-12);mesh[mesh.length-1]=g.E;let v=Array.from({length:dc+1},(_,i)=>i/dc),rawFrames=integrate(mesh,fs,0),rings=ringsFn?ringsFn(z,m,base,px,qq,mesh,rawFrames,interpolateState):null,A=rings?rings.frames:rawFrames,B=integrate(v,zero,1),a=A.at(-1),b=B.at(-1),mu=0;for(let i=0;i<Q;i++)mu+=(a[P*i+2]-b[P*i+2])*(i===0||i===Q-1?.5:1)/(Q-1);
 let ca=rates(1,1)[0],sh=rates(g.E,0)[0],de=Array.from({length:3},()=>new Float64Array(Q*3));for(let i=0;i<Q;i++)for(let t=0;t<3;t++){let o=P*i+t,k=3*i+t;de[0][k]=b[o]-a[o]+(t===2?mu:0);de[1][k]=-b[o+3]-a[o+3];de[2][k]=b[o+9]*ca[2*i]-(rings?rings.second.get(g.E)[k]:a[o+9]*sh[2*i]);}
 let H=4*(Q-1),sign=[[1,1,1],[-1,1,1],[-1,-1,1],[1,-1,1]],dd=qq.map((_,i)=>Array.from({length:3},(_,k)=>{let R=Array(Q).fill(0);for(let l=0;l<H;l++){let d=i-l;if(!d)continue;let h=Math.floor(l/(Q-1)),a=l%(Q-1),q=h%2?Q-1-a:a;R[q]+=sign[h][k]*.5*(Math.abs(d)%2?-1:1)/Math.tan(Math.PI*d/H);}return R;}));let qs=(X,i,k)=>{let w=dd[i][k],o=0;for(let x=0;x<Q;x++)o+=w[x]*X[3*x+k];return o;};let d2=qq.map((_,i)=>Array.from({length:3},(_,k)=>{let R=Array(Q).fill(0);for(let l=0;l<H;l++){let d=i-l,h=Math.floor(l/(Q-1)),a=l%(Q-1),q=h%2?Q-1-a:a,z=d===0?-(H*H+2)/12:-.5*(Math.abs(d)%2?-1:1)/Math.sin(Math.PI*d/H)**2;R[q]+=sign[h][k]*z;}return R;}));function q2(X,i,k){let w=d2[i][k],v=0;for(let j=0;j<Q;j++)v+=w[j]*X[3*j+k];return v;}let curvature=0,curvatureAt=null,sample=[],secc=0;let worst=0,peak=null,capErr=0,shoulderErr=0,collarErr=0,raw=0,mark=0,R=0,capsize=0;
 let starts=mesh.find(x=>x>=g.E-.12),bw=g.E-starts;
 function inspect(F,s,side){if(side&&s<=1e-13)return;secc++;let rt=rates(s,side)[0];let v=side?g.port.metric(s*s)[0]:1,rad=side?s*v:g.val(s/g.E)[0],X=new Float64Array(Q*3),U=new Float64Array(Q*3),pre=new Float64Array(Q*3),o=side?0:Math.max(0,(s-starts)/bw),f=[o**3*(10-15*o+6*o*o),bw*o**3*(-4+7*o-3*o*o),bw*bw*.5*o**3*(1-o)**2],h=[30*o*o*(1-o)**2/bw,o*o*(-12+28*o-15*o*o),bw*.5*o*o*(3-8*o+5*o*o)];for(let i=0;i<Q;i++)for(let k=0;k<3;k++){let p=P*i+k,l=3*i+k;X[l]=F[p]+(side&&k===2?mu:0);pre[l]=X[l];U[l]=F[p+3];if(o>0){for(let t=0;t<3;t++){X[l]+=f[t]*de[t][l];U[l]+=h[t]*de[t][l];}}}
 for(let i=0;i<Q;i++){let a=0,b=0,d=0,un=0,ud=0,ue=0,qqd=[],qu=[],q2x=[],vvec=[];for(let k=0;k<3;k++){let xy=qs(X,i,k)/rad,xx=U[3*i+k],pr=qs(pre,i,k)/rad,pp=F[P*i+3+k];qqd[k]=xy;vvec[k]=xx;qu[k]=qs(U,i,k)/rad;q2x[k]=q2(X,i,k)/(rad*rad);a+=xx*xx;b+=xx*xy;d+=xy*xy;un+=pp*pr;ud+=pr*pr;ue+=pp*pp;}let e=Math.abs((a+d-2)/2)+Math.hypot((a-d)/2,b),er=Math.abs((ue+ud-2)/2)+Math.hypot((ue-ud)/2,un);if(!side)raw=Math.max(raw,er);if(e>worst){worst=e;peak=[side?'cap':'shoulder',s,qq[i],a,b,d];}if(side)capErr=Math.max(e,capErr);else if(o>0)collarErr=Math.max(e,collarErr);else shoulderErr=Math.max(e,shoulderErr);let nu=[vvec[1]*qqd[2]-vvec[2]*qqd[1],vvec[2]*qqd[0]-vvec[0]*qqd[2],vvec[0]*qqd[1]-vvec[1]*qqd[0]],nn=Math.hypot(...nu);nu=nu.map(t=>t/nn);let l=rt[2*i],ll=0,mm=0,nnn=0,coef=[60*o*(1-o)*(1-2*o)/(bw*bw),(-24*o+84*o*o-60*o**3)/bw,3*o-12*o*o+10*o**3];for(let k=0;k<3;k++){let p=P*i+k,acc=!side&&rings?rings.second.get(s)[3*i+k]:l*F[p+9];if(o>0)for(let t=0;t<3;t++)acc+=coef[t]*de[t][3*i+k];ll+=acc*nu[k];mm+=qu[k]*nu[k];nnn+=q2x[k]*nu[k];}let disc=a*d-b*b,mh=(d*ll+a*nnn-2*b*mm)/(2*disc),Kg=(ll*nnn-mm*mm)/disc,ct=Math.abs(mh)+Math.sqrt(Math.max(0,mh*mh-Kg));if(ct>curvature){curvature=ct;curvatureAt=[side?'cap':'shoulder',s,qq[i]];}if(secc%9===0&&i%Math.max(1,Math.round((Q-1)/12))===0)sample.push([X[3*i],X[3*i+1],X[3*i+2],...nu]);let h=3*i,k=3*(Q-1-i),x=X[h],y=X[h+1],Z=X[h+2],u=X[k],v=X[k+1],T=X[k+2];R=Math.max(R,Math.hypot(x,y,Z));mark=Math.max(mark,Math.sqrt(Math.max(0,x*x+y*y+u*u+v*v-2*Math.abs(x*v+y*u)+(Math.abs(Z)-Math.abs(T))**2)));}}
 for(let i=0;i<mesh.length;i++)inspect(A[i],mesh[i],0);for(let i=1;i<v.length;i++)inspect(B[i],v[i],1);let seam=de.map(r=>{let v=0;for(let i=0;i<Q;i++)v=Math.max(v,Math.hypot(...r.slice(3*i,3*i+3)));return v;});let secant=Infinity,secantEnds=[];for(let i=0;i<sample.length;i++){let [x,y,z,nx,ny,nz]=sample[i];for(let j=0;j<sample.length;j++)for(let ax of [-1,1])for(let ay of [-1,1])for(let az of [-1,1]){let px=ax*sample[j][0]-x,py=ay*sample[j][1]-y,pz=az*sample[j][2]-z,ds=px*px+py*py+pz*pz;if(ds<1e-10)continue;let t=ds/(2*Math.abs(px*nx+py*ny+pz*nz));if(t<secant){secant=t;secantEnds=[i,j,ax,ay,az];}}}return {G:worst,peak,physicalCurvature:curvature,physicalCD:2*R*curvature,curvatureAt,sampledNormalChord:secant,sampledNormalChordByD:secant/(2*R),sampledChordPair:secantEnds,sampledOrbitCount:sample.length,rawShoulder:raw,cap:capErr,shoulder:shoulderErr,collar:collarErr,seam,D:2*R,mark,ratio:mark/(2*R),Q,meridian:mesh.length,capSteps:dc,capNewton:cap.defect,mean:z.Y.at(-1)[0]-m.boundary(z.p)[0]};}

function startLayer(w,j,ord,co){let m=nativeV8(w,j,ord),g=m.g,idx=Array.from({length:co.length},(_,i)=>i),x=Array.from(new Set([0,1,...g.kn,...Array.from({length:89},(_,i)=>i/88)])).sort((a,b)=>a-b).filter((v,i,a)=>!i||v-a[i-1]>1e-10),p=Array(2*j).fill(0),le=co.map((_,k)=>(1-(-1)**(k+1))/(1-4*(k+1)**2));p[2*j-1]=co.reduce((s,v,k)=>s+v*le[k],0);for(let i=1;i<co.length;i++)p[i-1]=co[i];let Y=layerMode(g,x,idx.map(k=>2*k+2)).map((a,v)=>{let q=g.at(x[v]),r=Array(2*j+1).fill(0);r[0]=-Math.sqrt(1-q.p*q.p)/q.r;for(let i=0;i<co.length;i++){r[i+1]=co[i]*a[i][0]/(g.rs**2);r[j+i+1]=co[i]*a[i][1]/(g.rs**2);}return r;});let b0=m.boundary(p),end=Y.at(-1),ex=2.e-7;for(let i=0;i<co.length;i++){let z=p.slice();z[j-1+i]+=ex;let b=m.boundary(z),u=(b[i+1]-b0[i+1])/ex,v=(b[j+i+1]-b0[j+i+1])/ex;p[j-1+i]=((end[i+1]-b0[i+1])*u+(end[j+i+1]-b0[j+i+1])*v)/(u*u+v*v);}
 return {x,Y,p,j,order:ord,word:w};}
function layerConstraints(z,newGap,high,params,opt={}){let p=z.p.slice(),n=p.length,j=z.j,ord=z.order,goal=[newGap,...high],dims=params.length,cache=new Map();if(params.length!==goal.length)throw Error('bad layer controls');function select(v){let sub=Array.from(v.slice(n)),key=sub.join('|');if(!cache.has(key)){let layer=z.word.layers.slice();params.forEach((l,k)=>layer[l]=sub[k]);if(Math.min(...layer)<.025||Math.max(...layer)>3)throw Error('geometric signed layer collapsed');let word={...z.word,layers:layer},m=nativeV8(word,j,ord);if(cache.size>80)cache.clear();cache.set(key,{m,word});}return cache.get(key);}function ff(t,y,p,der=false){let cfg=select(p).m;return der?cfg.fieldJac(t,y,p.slice(0,n)):cfg.field(t,y,p.slice(0,n));}function pj(t,y,p){let m=select(p).m,y0=p.slice(0,n),r=m.paramJac(t,y,y0).map(u=>{let a=new Float64Array(n+dims);a.set(u);return a;});for(let i=0;i<dims;i++){let v=Float64Array.from(p),u=Float64Array.from(p),d=1.5e-6;v[n+i]+=d;u[n+i]-=d;let f=ff(t,y,v),q=ff(t,y,u);for(let l=0;l<r.length;l++)r[l][n+i]=(f[l]-q[l])/(2*d);}return r;}let cfg={field:ff,fieldJac:(t,y,p)=>ff(t,y,p,true),paramJac:pj,left:(y,p)=>select(p).m.left(y,p.slice(0,n)),right:(y,p)=>[...select(p).m.right(y,p.slice(0,n)),p[n-1]-newGap,...high.map((v,i)=>p[i]-v)]};
 let init=[...p,...params.map(i=>z.word.layers[i])],x=z.x,sol=solveBvp(cfg,x,z.Y,init,{iterations:opt.iterations||11,tolerance:opt.tol||3e-9}),m=select(sol.p),par=Array.from(sol.p.slice(0,n)),Y=sol.Y.map(r=>Array.from(r)),word=m.word,gg=fullMonitor(m.m,x,Y,par,21,26),state={x,Y,word,p:par,j,order:ord,rate:x.map((u,i)=>Array.from(m.m.field(u,Y[i],par)))};return {state,stats:{res:sol.score.max,it:sol.history.length,D:2*gg.R,CD:gg.CD,mean:gg.capMean,gap:gg.gap,geomRatio:gg.ratio,mark:gg.mark,co4:gg.waist4,co6:par[1],layers:word.layers,cap:m.m.g.tip,rhoMin:Math.min(...m.m.waist(par).rho)}};}

function coldRun(options={}) {
  const amplitude=Number(options.amplitude??.003), degree=Number(options.modes??6), order=Number(options.order??6);
  const base={waist_perimeter_radius:.8590125446526646,layers:[1.0038296529973378,.5271042237946661,.1765106115064687,.5095437655145285],signs:[1,-1,1,-1],ramp:.045,polar_profile:[0,0,0,0]};
  const sharp=layered({r:base.waist_perimeter_radius,lens:base.layers,B:base.signs},[2,4],100);
  const smoothed=adjustLayer(base,[2,4],[0,1,2,3]), word=smoothed.word;
  const reference=r1304Word(word.waist_perimeter_radius,36);
  let t=Math.min(.003,amplitude), last=0, previous=null, older=null, oldT=0, step=.002;
  let trial=startLayer(word,degree,order,reference.co.slice(0,2).map(v=>v*t));
  const trace=[];
  for(let cycle=0;cycle<240;cycle++){
    try{
      const out=layerConstraints(trial,t*reference.gap,[t*reference.co[1]],[2,3],{iterations:12,tol:2e-9});
      if(out.stats.res>2e-7) throw Error('retained system residual '+out.stats.res);
      trace.push({t,...out.stats});
      oldT=last;last=t;older=previous;previous=out.state;
      if(last>=amplitude-1e-13) break;
      step=Math.min(.035,step*1.35);
    }catch(error){
      step*=.5;
      if(step<.000002||!previous)throw error;
    }
    t=Math.min(amplitude,last+step);
    if(older&&previous){
      const h=(t-last)/(last-oldT), extend=(v,o)=>v+h*(v-o);
      trial={...previous,p:previous.p.map((v,i)=>extend(v,older.p[i])),Y:previous.Y.map((r,i)=>r.map((v,j)=>extend(v,older.Y[i][j]))),word:{...previous.word,layers:previous.word.layers.map((v,i)=>extend(v,older.word.layers[i]))}};
    }else trial=previous;
  }
  if(!previous)throw Error('no nonlinear shoulder solution');
  const physical=physicalWord(previous,Number(options.angles??49),Number(options.cells??360),Number(options.capCells??132));
  return {input:{sharp:base,degree,order,targetAmplitude:amplitude},angularResonances:sharp.F,smoothedLayers:smoothed,completedAmplitude:last,trace,physical,projectedState:previous};
}
if(typeof module!=='undefined'){
  module.exports={coldRun,layered,layerMetric,adjustLayer,layerResidual,nativeV8,startLayer,layerConstraints,physicalWord};
  if(require.main===module){
    const args=process.argv.slice(2),options={};
    for(let i=0;i<args.length;i+=2)options[args[i].replace(/^--/,'')]=args[i+1];
    const z=coldRun(options);
    if(options.state)require('fs').writeFileSync(options.state,JSON.stringify(z.projectedState));
    delete z.projectedState;
    console.log(JSON.stringify(z,null,2));
  }
}
