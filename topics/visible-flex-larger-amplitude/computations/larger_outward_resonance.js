"use strict";

/*
 * Positive fourth-harmonic continuation on an outward mixed-curvature shoulder.
 * Node.js 18+; no packages or input data. All output is numerical exploration.
 *
 * node larger_outward_resonance.js reference compact
 * node larger_outward_resonance.js branch original .37563 3 22
 * node larger_outward_resonance.js branch compact .394348416 3 24
 *
 * Each continuation step refits beta and width. The cap mean and physical
 * world seam are reported independently of the solved collocation equations.
 * Cprobe and Dprobe are sampled geometric diagnostics, without directed bounds.
 */
const r0=.8590125446526646;
let Ri,k0;
function setPort(R,p){
  Ri=R;
  k0=Math.sqrt(1-p*p)/R;
}

/** Propagate the two infinitesimal angular modes across signed meridional cells by RK4. */
function trans(seg,back=false){
  let Y=[1,back?1:0,1,back?1:0],M=[0,0],C=0;
  let f=(z,y)=>{
    let [h,r,p,K]=z;
    h*=back?-1:1;
    let g=K*r*r/Math.max(1e-13,(1-p*p));
    return [h/r*(p*(1+g)*y[0]-2*y[1]),h/r*(-2*g*y[0]+2*p*y[1]),h/r*(p*(1+g)*y[2]-4*y[3]),h/r*(-4*g*y[2]+2*p*y[3])];
  };
  for(let s of seg){
    if(back)s=[...s].reverse();
    for(let i=0;i<s.length-1;i+=2){
      let a=f(s[i],Y),b=f(s[i+1],Y.map((v,k)=>v+a[k]/2)),c=f(s[i+1],Y.map((v,k)=>v+b[k]/2)),d=f(s[i+2],Y.map((v,k)=>v+c[k]));
      Y=Y.map((v,k)=>v+(a[k]+2*b[k]+2*c[k]+d[k])/6);
      let [h,r,p,K]=s[i+2],n=Math.sqrt(Math.max(1e-13,1-p*p))/r;
      M[0]=Math.max(M[0],Math.abs(Y[0])/n);
      M[1]=Math.max(M[1],Math.abs(Y[2])/n);
      C=Math.max(C,n,Math.abs(K/n));
    }
  }
  return {
    Y,M,C
  };
}
function det(l,r){
  return [0,2].map(i=>(l.Y[i]*r.Y[i+1]-l.Y[i+1]*r.Y[i])/(Math.hypot(l.Y[i],l.Y[i+1])*Math.hypot(r.Y[i],r.Y[i+1])));
}

/** Build three signed shoulder segments: the constant-turn core, outward log-slope bump, and return to a spherical polar disk. Each array alternates cell endpoints and midpoints, with entries [cell length multiplier, radius, negative radius derivative, Gauss curvature]. */
function mixedGeom(c,e1,e2,Rc,pc,power=3,skew=0,tail=0,rampk=0){
  let q1=Math.asin(e1),q2=Math.asin(e2),r1=r0+(1-Math.cos(q1))/c,r2=r0+(1-Math.cos(q2))/c;
  function inner(b,N){
    let nc=[];
    for(let i=0;i<=2*N;i++){
      let th=q1*i/(2*N),r=r0+(1-Math.cos(th))/c;
      nc.push([q1/(N*c),r,-Math.sin(th),-c*Math.cos(th)/r]);
    }
    let dR=r2-r1,cc=[];
    for(let i=0;i<=2*N;i++){
      let v=i/(2*N),r=r1+v*dR,vv=2*v-1,B=(4*v*(1-v))**power,S=1+skew*vv+tail*(vv*vv-.2),h=B*S,dh=(4*power*(4*v*(1-v))**(power-1)*(1-2*v)*S+B*(2*skew+4*tail*vv))/dR,w=1-c*(r-r0),co=Math.sqrt(1-w*w),P=w/co*Math.exp(b*h),A=-c*r/(w*(1-w*w))+b*r*dh,f=Math.sqrt(1+P*P);
      cc.push([dR*f/N,r,-1/f,P*P*A/(r*r*f**4)]);
    }
    return [nc,cc];
  }
  function angular(W,N){
    let th0=q2,th1=-Math.asin(pc),d=th1-th0,a=W*c-d,b=-W*Math.sqrt(1-pc*pc)/Rc-d;
    const kr=-Math.sqrt(1-pc*pc)/Rc,kc=(d/W-(c+kr)/(rampk+1))/(1-2/(rampk+1));
    function theta(z){
      if(!rampk)return th0+d*z+a*z*(1-z)**12-b*(1-z)*z**12;
      return th0+W*(kc*z+(c-kc)*(1-(1-z)**(rampk+1))/(rampk+1)+(kr-kc)*z**(rampk+1)/(rampk+1));
    }
    let alpha=0;
    for(let h=0;h<7;h++){
      let val=0,j=0;
      for(let i=0;i<=100;i++){
        let z=i/100,wt=(i===0||i===100?1:i%2?4:2)/300,sh=16*z*z*(1-z)**2,t=theta(z)+alpha*sh;
        val+=wt*Math.sin(t);
        j+=wt*Math.cos(t)*sh;
      }
      alpha-=(val-(Rc-r2)/W)/j;
      if(Math.abs(alpha)>2.3)return null;
    }
    let ang=z=>theta(z)+alpha*16*z*z*(1-z)**2;
    function deriv(z){
      let t=1-z;
      if(!rampk)return (d+a*(t**12-12*z*t**11)+b*(z**12-12*t*z**11)+32*alpha*z*t*(1-2*z))/W;
      return kc+(c-kc)*t**rampk+(kr-kc)*z**rampk+32*alpha*z*t*(1-2*z)/W;
    }
    let r=r2,cc=[];
    for(let i=0;i<=2*N;i++){
      let z=i/(2*N),th=ang(z);
      if(i)r+=W/(12*N)*(Math.sin(ang(z-1/(2*N)))+4*Math.sin(ang(z-1/(4*N)))+Math.sin(th));
      if(Math.abs(th)>1.54)return null;
      cc.push([W/N,r,-Math.sin(th),-Math.cos(th)*deriv(z)/r]);
    }
    return [cc];
  }
  let left=(b,n)=>trans(inner(b,n)),right=(w,n)=>{
    let z=angular(w,n);
    return z?trans(z,true):null;
  };
  function D(w,b,n){
    let cells=[...inner(b,n),...angular(w,n)],h=0,rr=r0;
    for(let s of cells)for(let i=0;i<s.length-1;i+=2){
      const dx=t=>t[0]*Math.sqrt(Math.max(1.e-13,1-t[2]*t[2]));
      h+=(dx(s[i])+4*dx(s[i+1])+dx(s[i+2]))/6;
      rr=Math.max(rr,Math.hypot(h,s[i+2][1]));
    }
    let z=h+Rc*Math.sqrt((1-pc)/(1+pc));
    return 2*Math.max(z,rr);
  }
  return {
    left,right,D,make:(w,b,n)=>[...inner(b,n),...angular(w,n)]
  };
}

/** Find the two zeros of the angular-mode endpoint determinants, varying physical width and log-slope amplitude. This selects a reference metric. */
function mixedroot(par,w,b,N=100){
  if((par.length>5&&(par[5]<1.15||par[5]>6||Math.abs(par[6])>3.1||Math.abs(par[7])>3.1||par[8]<6||par[8]>60))||par[0]<.3||par[0]>5||par[1]<.01||par[1]>.8||par[2]<par[1]+.08||par[2]>.985||par[3]<.5||par[3]>1.55||par[4]<.1||par[4]>.998)return null;
  let a=mixedGeom(...par);
  for(let it=0;it<13;it++){
    let l=a.left(b,N),r=a.right(w,N);
    if(!r)return null;
    let d=det(l,r);
    if(Math.max(...d.map(Math.abs))<5e-8){
      let M=[0,1].map(k=>Math.max(l.M[k],r.M[k]*Math.hypot(l.Y[2*k],l.Y[2*k+1])/Math.hypot(r.Y[2*k],r.Y[2*k+1]))),D=a.D(w,b,N),C=Math.max(l.C,r.C);
      return {
        par,w,b,M2:M[0],M4:M[1],C,D,CD:C*D
      };
    }
    let h=2e-5,r1=a.right(w+h,N);
    if(!r1)return null;
    let q=det(a.left(b+h,N),r).map((v,k)=>(v-d[k])/h),t=det(l,r1).map((v,k)=>(v-d[k])/h),den=q[0]*t[1]-q[1]*t[0],db=(-d[0]*t[1]+d[1]*t[0])/den,dw=(-q[0]*d[1]+q[1]*d[0])/den;
    if(!Number.isFinite(db+dw)||Math.abs(db)>2||Math.abs(dw)>1)return null;
    b+=db;
    w+=dw;
    if(w<=.17||w>1.8||Math.abs(b)>5)return null;
  }
  return null;
}

/** Dense pivoted solve used only inside the small spherical Darboux cap. */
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

/** Solve the spherical graph Darboux equation in conformal disk coordinates. The modes are cos(2k q), the radial variable t is the squared conformal radius. The unknown basis t^k (1-t) t^h fixes the supplied rim heights. The rim supplies both second-form entries to the shoulder BVP. */
function capSetup(j,nr,R,p){
  let n=j+1,S=nr*n,na=8*j+12,ell=2*R/(1+p),a=(1-p)/(1+p),du=-Math.sqrt(1-p*p)/R,cos=[],sin=[];
  for(let u=0;u<na;u++){
    cos.push(Array.from({
      length:n
    },(_,k)=>Math.cos(4*Math.PI*k*u/na)));
    sin.push(Array.from({
      length:n
    },(_,k)=>Math.sin(4*Math.PI*k*u/na)));
  }
  function packet(t){
    let x=Math.sqrt(t),w=-2*a*t/(1+a*t),lam=ell/(1+a*t),base=[(1-a*t)/(1+a*t)*du*lam*lam,0,(1-a*t)/(1+a*t)*du*lam*lam,du*lam*lam*x,0];
    function col(k,val,vp,vpp){
      let m=2*k,first=k*val+t*vp,second=k*(k-1)*val+2*k*t*vp+t*t*vpp,f=t**(k-1);
      return [((2-2*w)*first+4*second)*f,m*((1+w)*val-2*first)*f,((2+2*w)*first-m*m*val)*f,2*x*first*f,-m*x*val*f];
    }
    let basis=[],edge=[];
    for(let k=0;k<=j;k++){
      if(k)edge.push([k,col(k,1,0,0)]);
      for(let h=0;h<nr;h++){
        let val=t**h*(1-t),vp=(h?h*t**(h-1)*(1-t):0)-t**h,vpp=(h>=2?h*(h-1)*t**(h-2)*(1-t):0)-(h?2*h*t**(h-1):0);
        basis.push([k,col(k,val,vp,vpp)]);
      }
    }
    return {
      t,lam,base,basis,edge
    };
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
  function residual(H,U,der){
    let f=Array(S).fill(0),J=der?Array.from({
      length:S
    },()=>Array(S).fill(0)):null;
    for(let i=0;i<nr;i++){
      let pt=slots[i],la=du*du*pt.lam**2;
      for(let u=0;u<na;u++){
        let C=cos[u],F=sin[u],[A,B,D,G,L]=field(pt,H,U,C,F),v=A*D-B*B+la*(G*G+L*L)-du*du*pt.lam**4;
        let jac;
        if(der)jac=pt.basis.map(([k,c])=>C[k]*(D*c[0]+A*c[2]+2*la*G*c[3])+F[k]*(-2*B*c[1]+2*la*L*c[4]));
        for(let m=0;m<n;m++){
          let h=(m?2:1)*C[m]/(na*pt.t**Math.max(0,m-1));
          f[i*n+m]+=v*h;
          if(der)for(let v=0;v<S;v++)J[i*n+m][v]+=h*jac[v];
        }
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
      defect,rate(x,q){
        let pt=packet(Math.max(x*x,1.e-12)),C=Array.from({
          length:n
        },(_,i)=>Math.cos(2*i*q)),F=Array.from({
          length:n
        },(_,i)=>Math.sin(2*i*q)),[A,B,D,G,L]=field(pt,H,U,C,F),den=pt.lam**2*Math.sqrt(1-(G*G+L*L)/pt.lam**2);
        return [pt.lam,A/den,B/den,D/den];
      },at(q){
        let C=Array.from({
          length:n
        },(_,i)=>Math.cos(2*i*q)),F=Array.from({
          length:n
        },(_,i)=>Math.sin(2*i*q)),[A,B,D,G,L]=field(end,H,U,C,F),den=end.lam**2*Math.sqrt(1-(G*G+L*L)/end.lam**2);
        return [D/den,B/den];
      }
    };
  }
  return solve;
}

/** Set up the nonlinear projected Gauss–Codazzi shoulder. The state is the cosine coefficients of hoop curvature (including its mean), followed by the sine coefficients of mixed curvature. Parameters are beta, width, cap heights, and waist harmonics 6 and above. The gap sets the second harmonic. The fourth is prescribed. */
function makeStatic(j,nr,N,geom,gap,fourth){
  const nq=10*j+16,n=2*j+1,k=2*j,ph=Array.from({
    length:nq
  },(_,i)=>2*Math.PI*i/nq),T=ph.map(q=>Array.from({
    length:j+1
  },(_,m)=>[Math.cos(2*m*q),Math.sin(2*m*q)])),lam=T[0].map((_,i)=>i?(1-(-1)**i)/(1-4*i*i):0).slice(1);
  let port=capSetup(j,nr,Ri,Math.sqrt(1-(k0*Ri)**2));
  function prep(p){
    let co=[0,fourth,...p.slice(2+j)],H=p.slice(2,2+j),tar=Array(n).fill(0),y0=tar.slice(),cap=port(H);
    co[0]=(gap-co.reduce((u,v,i)=>u+lam[i]*v,0))/lam[0];
    let wts=ph.map((q,i)=>{
      let t=T[i],rho=r0,dr=0;
      for(let m=1;m<=j;m++){
        rho+=co[m-1]*t[m][0];
        dr-=2*m*co[m-1]*t[m][1];
        q+=co[m-1]*t[m][1]/(2*m*r0);
      }
      let [u,v]=cap.at(q);
      for(let m=0;m<=j;m++){
        let a=(m?2:1)*t[m][0]/nq;
        y0[m]-=a/rho;
        tar[m]+=a*u;
        if(m)tar[j+m]+=2*t[m][1]/nq*v;
      }
      return [r0/rho,-r0*dr/(rho*rho)];
    });
    let data=geom(p[1],p[0],N).flatMap(s=>Array.from({
      length:(s.length-1)/2
    },(_,i)=>[s[2*i],s[2*i+1],s[2*i+2]]));
    return {
      p,co,wts,y0,tar,data
    };
  }
  function F(data,y,pp,der=false){
    let [h,r,P,K]=data,hh=h/(r*nq),out=Array(n).fill(0),V=der?Array.from({
      length:n
    },()=>Array(n).fill(0)):null;
    for(let i=0;i<nq;i++){
      let t=T[i],[iw,dw]=pp.wts[i],u=y[0],v=0,dv=0;
      for(let m=1;m<=j;m++){
        u+=t[m][0]*y[m];
        v+=t[m][1]*y[j+m];
        dv+=2*m*t[m][0]*y[j+m];
      }
      let l=(K+v*v)/u,G=iw*dv+P*(l-u);
      for(let m=0;m<=j;m++){
        let [co,si]=t[m],W=-(m?2:1)*co*hh,Z=2*hh*(2*m*iw*co+dw*si);
        out[m]+=W*G;
        if(m)out[j+m]+=Z*l;
        if(der){
          for(let a=0;a<=j;a++){
            let zc=t[a][0],zs=t[a][1],dl=-l*zc/u;
            V[m][a]+=W*P*(dl-zc);
            if(m)V[j+m][a]+=Z*dl;
            if(a){
              let dm=2*v*zs/u;
              V[m][j+a]+=W*(iw*2*a*zc+P*dm);
              if(m)V[j+m][j+a]+=Z*dm;
            }
          }
        }
      }
    }
    for(let m=1;m<=j;m++){
      out[j+m]+=2*h*P*y[j+m]/r;
      if(der)V[j+m][j+m]+=2*h*P/r;
    }
    return {
      out,V
    };
  }
  return {
    prep,F,n,k,N,j,nr
  };
}
function diag(n){
  return Array.from({
    length:n
  },(_,i)=>Array.from({
    length:n
  },(_,j)=>+(i===j)));
}

/** Householder elimination of the left block in the bordered cell system. */
function qr(B,n){
  let h=B.length,w=B[0].length;
  for(let i=0;i<n;i++){
    let l=0;
    for(let a=i;a<h;a++)l=Math.hypot(l,B[a][i]);
    if(l<1e-18)throw Error('QR rank drop');
    let a0=B[i][i]>=0?-l:l,u=B.slice(i).map(r=>r[i]);
    u[0]-=a0;
    let vv=u.reduce((s,z)=>s+z*z,0);
    for(let b=i;b<w;b++){
      let z=0;
      for(let a=0;a<u.length;a++)z+=u[a]*B[a+i][b];
      z*=2/vv;
      for(let a=0;a<u.length;a++)B[a+i][b]-=z*u[a];
    }
    B[i][i]=a0;
  }
}

/** Fourth-order Lobatto defects and their first derivatives, with a common global parameter border. The left boundary fixes all waist entries. The right boundary matches all nonconstant cap entries. The mean is returned as a separate physical diagnostic. */
function bvpBuild(cfg,Y,p,der){
  let P=cfg.prep(p),n=cfg.n,k=cfg.k,M=P.data.length,res=(a,b)=>a.map((x,i)=>x-b[i]),zeros=(nr,nc)=>Array.from({
    length:nr
  },()=>Array(nc).fill(0)),eps=Array.from(p,(_,i)=>i<2?3e-6:3e-8),plus=[],minus=[];
  let r0=res(Y[0],P.y0),r1=res(Y[M].slice(1),P.tar.slice(1)),max=Math.max(...r0.map(Math.abs),...r1.map(Math.abs)),merit=[...r0,...r1].reduce((s,z)=>s+z*z,0),I=diag(n),carry,saved=[];
  if(der){
    for(let i=0;i<k;i++){
      let a=p.slice(),b=p.slice();
      a[i]+=eps[i];
      b[i]-=eps[i];
      plus.push(cfg.prep(a));
      minus.push(cfg.prep(b));
    }
    carry=r0.map((r,i)=>[...I[i],...eps.map((e,m)=>(minus[m].y0[i]-plus[m].y0[i])/(2*e)),-r]);
  }
  function val(c,slot,y){
    let z=cfg.F(P.data[c][slot],y,P,der);
    if(!der)return z;
    let J=zeros(n,k);
    for(let m=0;m<k;m++){
      if(m>=2&&m<cfg.j+2)continue;
      let a=cfg.F(plus[m].data[c][slot],y,plus[m]).out,b=cfg.F(minus[m].data[c][slot],y,minus[m]).out;
      for(let i=0;i<n;i++)J[i][m]=(a[i]-b[i])/(2*eps[m]);
    }
    return {
      ...z,J
    };
  }
  for(let c=0;c<M;c++){
    let a=val(c,0,Y[c]),b=val(c,2,Y[c+1]),ym=Y[c].map((z,i)=>(z+Y[c+1][i])/2+(a.out[i]-b.out[i])/8),m=val(c,1,ym),rr=Y[c].map((z,i)=>Y[c+1][i]-z-(a.out[i]+4*m.out[i]+b.out[i])/6);
    for(let r of rr){
      max=Math.max(max,Math.abs(r));
      merit+=M*r*r;
    }
    if(!der)continue;
    let H=carry.map(row=>[...row.slice(0,n),...Array(n).fill(0),...row.slice(n)]);
    for(let i=0;i<n;i++){
      let A=[],B=[],G=[];
      for(let j=0;j<n;j++){
        let x=0,z=0;
        for(let s=0;s<n;s++){
          x+=m.V[i][s]*a.V[s][j];
          z+=m.V[i][s]*b.V[s][j];
        }
        A[j]=-I[i][j]-(a.V[i][j]+2*m.V[i][j]+x/2)/6;
        B[j]=I[i][j]-(b.V[i][j]+2*m.V[i][j]-z/2)/6;
      }
      for(let j=0;j<k;j++){
        let z=0;
        for(let s=0;s<n;s++)z+=m.V[i][s]*(a.J[s][j]-b.J[s][j]);
        G[j]=-(a.J[i][j]+b.J[i][j]+4*m.J[i][j]+z/2)/6;
      }
      H.push([...A,...B,...G,-rr[i]]);
    }
    qr(H,n);
    saved.push(H.slice(0,n));
    carry=H.slice(n).map(r=>r.slice(n));
  }
  if(!der)return {
    max,merit,mean:Y[M][0]-P.tar[0],co:P.co
  };
  let end=carry.slice();
  for(let i=0;i<k;i++){
    let J=eps.map((e,m)=>(minus[m].tar[1+i]-plus[m].tar[1+i])/(2*e));
    end.push([...I[i+1],...J,-r1[i]]);
  }
  qr(end,n+k);
  function back(B,v){
    let a=Array(v.length);
    for(let i=v.length-1;i>=0;i--){
      let x=v[i];
      for(let j=i+1;j<v.length;j++)x-=B[i][j]*a[j];
      a[i]=x/B[i][i];
    }
    return a;
  }
  let U=back(end,end.map(r=>r.at(-1))),dp=U.slice(n),dy=Array(M+1);
  dy[M]=U.slice(0,n);
  for(let c=M-1;c>=0;c--){
    let H=saved[c],tail=[...dy[c+1],...dp];
    dy[c]=back(H,H.map(r=>r.at(-1)-tail.reduce((s,v,i)=>s+r[n+i]*v,0)));
  }
  return {
    dp,dy,max,merit
  };
}

/** Damped Newton update on the whole two-boundary system. */
function bvpSolve(cfg,Y,p,tol=1e-10){
  for(let t=0;t<15;t++){
    let a=bvpBuild(cfg,Y,p,false);
    if(a.max<tol)return {
      Y,p,...a,it:t
    };
    let J=bvpBuild(cfg,Y,p,true),ok=false;
    for(let h=1;h>=1/1024;h/=2){
      let V=Y.map((l,i)=>l.map((z,k)=>z+h*J.dy[i][k])),q=p.map((v,i)=>v+h*J.dp[i]);
      try{
        let b=bvpBuild(cfg,V,q,false);
        if(b.merit<a.merit){
          Y=V;
          p=q;
          ok=true;
          break;
        }
      }
      catch(e){
      }
    }
    if(!ok)throw Error('block Newton stalled '+a.max+' '+a.merit);
  }
  throw Error('block iterations');
}

/** Linear double-resonant seed for the nonlinear continuation. */
function seedStatic(cfg,geom,g,h4,w,b,j){
  let co=[-1.5*g,h4,...Array(j-2).fill(0)],p=[b,w,...Array(j).fill(0),...Array(j-2).fill(0)],d0=geom(w,b,cfg.N),Y=[],u=Array.from({
    length:j
  },(_,i)=>[co[i]/r0**2,0]);
  let n0=(c)=>-Math.sqrt(Math.max(1e-14,1-c[2]*c[2]))/c[1];
  function row(c){
    return [n0(c),...u.map(z=>z[0]),...u.map(z=>z[1])];
  }
  Y.push(row(d0[0][0]));
  for(let sig of d0)for(let i=0;i<sig.length-1;i+=2){
    for(let mode=0;mode<j;mode++){
      let m=2*mode+2;
      function f(c,u){
        let [h,r,p,K]=c,alpha=K/(n0(c)**2);
        return [h/r*(p*(1+alpha)*u[0]-m*u[1]),h/r*(-m*alpha*u[0]+2*p*u[1])];
      }
      let y=u[mode],a=f(sig[i],y),bb=f(sig[i+1],y.map((v,k)=>v+a[k]/2)),c=f(sig[i+1],y.map((v,k)=>v+bb[k]/2)),d=f(sig[i+2],y.map((v,k)=>v+c[k]));
      u[mode]=y.map((z,k)=>z+(a[k]+2*bb[k]+2*c[k]+d[k])/6);
    }
    Y.push(row(sig[i+2]));
  }
  let pe=Math.sqrt(1-(k0*Ri)**2);
  for(let k=0;k<j;k++){
    let m=2*k+2;
    p[2+k]=u[k][0]*(-(Ri**2))*(1+m*pe)/(m*(m*m-1));
  }
  return {
    Y,p
  };
}
function assess(cfg,sol){
  let pp=cfg.prep(sol.p),C=0,small=Infinity,dia=0;
  for(let i=0;i<sol.Y.length;i++){
    let [h,r,p,K]=i===pp.data.length?pp.data.at(-1)[2]:pp.data[i][0],y=sol.Y[i];
    for(let q=0;q<100;q++){
      let phi=2*Math.PI*q/100,n=y[0],m=0;
      for(let k=1;k<=cfg.j;k++){
        n+=Math.cos(2*k*phi)*y[k];
        m+=Math.sin(2*k*phi)*y[cfg.j+k];
      }
      let l=(K+m*m)/n;
      C=Math.max(C,Math.abs(n+l)/2+Math.hypot((n-l)/2,m));
      small=Math.min(small,Math.abs(n));
    }
  }
  return {
    C,small
  };
}

/** Integrate the moving meridian frames from the planar waist and the Darboux disk from its pole. Translate the disk axially by its weighted mean rim offset, then report the remaining raw Euclidean mismatch. Diameter and curvature are samples on the separately integrated charts. */
function worldProbe(cfg,geom,sol,sub=3,Q=80){
  let pp=cfg.prep(sol.p),co=pp.co,v=sol.p,N=cfg.N,nu=geom(v[1],v[0],N*sub).flatMap(s=>Array.from({
    length:(s.length-1)/2
  },(_,i)=>[s[2*i],s[2*i+1],s[2*i+2]])),dirs=Array.from({
    length:Q
  },(_,i)=>2*Math.PI*i/Q),angles=dirs.map(f=>f+co.reduce((s,c,k)=>s+c*Math.sin(2*(k+1)*f)/(2*(k+1)*r0),0)),wt=dirs.map(f=>1+co.reduce((s,c,k)=>s+c*Math.cos(2*(k+1)*f)/r0,0));
  let frames=dirs.map(f=>{
    let a=-r0*Math.sin(f),z=r0*Math.cos(f);
    for(let k=0;k<co.length;k++){
      let m=2*(k+1),c=co[k];
      a-=.5*c*(Math.sin((m+1)*f)/(m+1)+Math.sin((m-1)*f)/(m-1));
      z+=.5*c*(Math.cos((m+1)*f)/(m+1)-Math.cos((m-1)*f)/(m-1));
    }
    return [0,a,z,-1,0,0,0,-Math.cos(f),-Math.sin(f),0,-Math.sin(f),Math.cos(f)];
  });
  function rate(F,h,l,m,sgn){
    let out=Array(12);
    for(let j=0;j<3;j++){
      out[j]=sgn*h*F[j+3];
      out[j+3]=sgn*h*l*F[j+9];
      out[j+6]=sgn*h*m*F[j+9];
      out[j+9]=-sgn*h*(l*F[j+3]+m*F[j+6]);
    }
    return out;
  }
  function rk(F,h1,h2,h3,sgn){
    let a=rate(F,...h1,sgn),b=rate(F.map((z,i)=>z+a[i]/2),...h2,sgn),c=rate(F.map((z,i)=>z+b[i]/2),...h2,sgn),d=rate(F.map((z,i)=>z+c[i]),...h3,sgn);
    return F.map((z,i)=>z+(a[i]+2*b[i]+2*c[i]+d[i])/6);
  }
  let Rmax=0,shoulderC=0,capC=0,lower=0,bank=[];
  for(let ii=0;ii<sol.Y.length-1;ii++){
    let y0=sol.Y[ii],y1=sol.Y[ii+1],k0=cfg.F(pp.data[ii][0],y0,pp).out,k1=cfg.F(pp.data[ii][2],y1,pp).out;
    function interp(t){
      return y0.map((z,i)=>(1+2*t)*(1-t)**2*z+t*(1-t)**2*k0[i]+t*t*(3-2*t)*y1[i]-t*t*(1-t)*k1[i]);
    }
    for(let jj=0;jj<sub;jj++){
      let dat=nu[ii*sub+jj],ys=[interp(jj/sub),interp((jj+.5)/sub),interp((jj+1)/sub)];
      for(let f=0;f<Q;f++){
        let w=ys.map((y,i)=>{
          let n=y[0],m=0;
          for(let j=1;j<=cfg.j;j++){
            n+=y[j]*Math.cos(2*j*dirs[f]);
            m+=y[cfg.j+j]*Math.sin(2*j*dirs[f]);
          }
          let l=(dat[i][3]+m*m)/n;
          shoulderC=Math.max(shoulderC,Math.abs(n+l)/2+Math.hypot((n-l)/2,m));
          return [dat[i][0],l,m];
        });
        let F=frames[f]=rk(frames[f],...w,-1);
        Rmax=Math.max(Rmax,Math.hypot(F[0],F[1],F[2]));
      }
    }
  }
  let shoulderR=Rmax,cap=capSetup(cfg.j,cfg.nr||6,Ri,Math.sqrt(1-(k0*Ri)**2))(v.slice(2,2+cfg.j)),C=angles.map(q=>[0,0,0,Math.cos(q),Math.sin(q),0,-Math.sin(q),Math.cos(q),0,0,0,1]),nstep=90;
  for(let k=0;k<nstep;k++){
    C=C.map((F,j)=>{
      let rates=[k,k+.5,k+1].map(x=>{
        let [la,l,m,n]=cap.rate(x/nstep,angles[j]);
        capC=Math.max(capC,Math.abs(n+l)/2+Math.hypot((n-l)/2,m));
        return [la/nstep,l,m];
      });
      return rk(F,...rates,1);
    });
    if((k%4)===0||k===nstep-1)bank.push(C.map(f=>[f[2],-f[1],f[0]]));
  }
  let rim=bank.at(-1),offset=frames.reduce((v,f,i)=>v+wt[i]*(f[0]-rim[i][0])/Q,0),seam=Math.max(...frames.map((f,i)=>Math.hypot(f[0]-rim[i][0]-offset,f[1]-rim[i][1],f[2]-rim[i][2])));
  for(let ring of bank)for(let f of ring)Rmax=Math.max(Rmax,Math.hypot(f[0]+offset,f[1],f[2]));
  return {
    Dprobe:2*Rmax,shoulderD:2*shoulderR,Cprobe:Math.max(capC,shoulderC),capC,shoulderC,seam,CD:2*Rmax*Math.max(capC,shoulderC),gD:sol.g/(2*Rmax)
  };
}

const designs = {
  original: {
    parameters: [0.9328026399882852,0.09324596660913154,0.5688797342776177,0.870052756263604,0.9672270883958687],
    width: 0.6458957452896321, beta: 1.1463787872509357, stations: 22
  },
  compact: {
    parameters: [1.271306262832291,0.25407514143079346,0.6020781226623444,0.8756551771370686,0.9333987770156356,2.4279453945381624,-1.5167793096547943,1.6235110333893594,32.56296687301743],
    width: 0.6392827004049021, beta: 1.3566474292588162, stations: 24
  }
};

function runOutward(command, name, targetGap, modes, stations, print) {
  const choice = designs[name];
  if (!choice) throw Error("unknown profile " + name);
  const par = choice.parameters;
  setPort(par[3], par[4]);
  const reference = mixedroot(par, choice.width, choice.beta, 400);
  if (!reference) throw Error("linear root search failed");
  const geom = mixedGeom(...par);
  const determinants = det(geom.left(reference.b, 400), geom.right(reference.w, 400));
  print({ kind: "rotational-reference", profile: name, ...reference, determinants });
  if (command === "reference") return;
  if (command !== "branch") throw Error("expected reference or branch");
  if (!Number.isFinite(targetGap) || targetGap < .006 || targetGap > .8 ||
      !Number.isInteger(modes) || modes < 2 || modes > 8 ||
      !Number.isInteger(stations) || stations < 8 || stations > 256)
    throw Error("invalid gap, harmonic count or station count");
  const nr = 5;
  const ratio = .53;
  let gap = .006;
  let step = .012;
  let cfg = makeStatic(modes, nr, stations, geom.make, gap, ratio * gap);
  let seed = seedStatic(cfg, geom.make, gap, ratio * gap, reference.w, reference.b, modes);
  let acceptedGap = 0;
  let accepted = 0;
  for (let trial = 0; trial < 140; trial++) {
    cfg = makeStatic(modes, nr, stations, geom.make, gap, ratio * gap);
    let solution;
    try {
      solution = bvpSolve(cfg, seed.Y, seed.p, 3e-10);
    } catch (err) {
      if (accepted === 0 || step < .00005) throw err;
      step *= .5;
      gap = Math.min(targetGap, acceptedGap + step);
      continue;
    }
    solution.g = gap;
    accepted++;
    acceptedGap = gap;
    seed = solution;
    const spectral = assess(cfg, solution);
    const world = worldProbe(cfg, geom.make, solution, 3, 48);
    print({
      kind: "projected-shoulder-and-Darboux-cap", profile: name,
      modes, capRadialTerms: nr, cellsPerShoulderSegment: stations,
      gap, beta: solution.p[0], width: solution.p[1],
      waistHarmonics: solution.co,
      darbouxHeights: solution.p.slice(2, modes + 2),
      solvedMaximum: solution.max, unsolvedMeanRow: solution.mean,
      minimumAbsHoopCurvature: spectral.small, ...world
    });
    if (gap >= targetGap) return;
    if (name === "compact") step = Math.min(.036, 1.32 * step);
    else if (accepted > 1) step = Math.min(.035, 1.45 * step);
    gap = Math.min(targetGap, gap + step);
  }
  throw Error("continuation step limit reached");
}

if (require.main === module) {
  const [command="reference", name="compact", gap=".27063", order="3", cells] = process.argv.slice(2);
  runOutward(command, name, Number(gap), Number(order),
    cells === undefined ? designs[name]?.stations : Number(cells),
    row => console.log(JSON.stringify(row)));
}
module.exports = {runOutward};
