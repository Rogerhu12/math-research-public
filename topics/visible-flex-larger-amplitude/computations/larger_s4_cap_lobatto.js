"use strict";

/*
 * Over-equator paraboloid caps and the S4 collar on a specified rotational metric.
 * Usage (Node 18+, no external inputs or packages):
 *   node larger_s4_cap_lobatto.js branch .001 3 20
 *   node larger_s4_cap_lobatto.js fixed 2.45740312 11
 *
 * Each nonlinear solve includes every retained waist parity row. The spatial
 * checks integrate frames on the actual charts. Raw seam, metric, curvature,
 * diameter and quarter-phase ring quantities are sampled on unglued charts.
 * The two diameter outputs are sampled support widths and twice a sampled
 * centered radius. Neither is a certified enclosure of the full smooth image.
 */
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

/** On the intrinsic paraboloid g = (1+k²r²) dr² + r² dq², solve the scalar Darboux equation for axial height. The base height kr²/2 and cosine-polynomial perturbations have the prescribed Dirichlet rim coefficients. Derivatives are expressed in the orthonormal radial and hoop frame. */
function parabCap(j,nr,k){
  let n=j+1,S=nr*n;
  function packet(t){
    let r=Math.sqrt(t),f2=1+k*k*t,f=Math.sqrt(f2),d=k*k*t/f2,K=k*k/(f2*f2),base=[k/(f2*f2),0,k/f2,k*r/f,0];
    function col(j,v,vp,vpp){
      let m=2*j,first=j*v+t*vp,second=j*(j-1)*v+2*j*t*vp+t*t*vpp,rad=t**(j-1);
      return [rad*((2-2*d)*first+4*second)/f2,rad*m*(v-2*first)/f,rad*(2*first/f2-m*m*v),2*r*rad*first/f,-m*r*rad*v];
    }
    let basis=[],edge=[];
    for(let j0=0;j0<=j;j0++){
      if(j0)edge.push([j0,col(j0,1,0,0)]);
      for(let h=0;h<nr;h++){
        let v=t**h*(1-t),vp=(h?h*t**(h-1)*(1-t):0)-t**h,vpp=(h>=2?h*(h-1)*t**(h-2)*(1-t):0)-(h?2*h*t**(h-1):0);
        basis.push([j0,col(j0,v,vp,vpp)]);
      }
    }
    return {
      t,K,base,basis,edge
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

/** Three arclength pieces raise the tangent angle to its apex, hold the angle constant, then return it to pi/2 at the waist. Each cell stores length multiplier, radius, negative radius derivative, Gauss curvature and tangent angle. */
function cone(k,ap,N){
  let ai=Math.atan(k),v0=k/(1+k*k)**1.5,w1=1.65*(ap-ai)/2.1,w2=.35,w3=1.55*(ap-Math.PI/2)/2.1,r=1;
  function side(j,t){
    let sh=t*t*(3-2*t),d=6*t*(1-t);
    if(j===0)return [w1,ai+(ap-ai)*sh+w1*v0*t*(1-t)**2, (ap-ai)*d/w1+v0*(1-t)*(1-3*t)];
    if(j===1)return [w2,ap,0];
    return [w3,ap+(Math.PI/2-ap)*sh,(Math.PI/2-ap)*d/w3];
  }
  let blocks=[];
  for(let j=0;j<3;j++){
    let D=[];
    for(let i=0;i<=2*N;i++){
      let t=i/(2*N),[w,al,da]=side(j,t);
      if(i)r+=w/(12*N)*(Math.cos(side(j,t-.5/N)[1])+4*Math.cos(side(j,t-.25/N)[1])+Math.cos(al));
      D.push([w/N,r,-Math.cos(al),Math.sin(al)*da/r,al]);
    }
    blocks.push(D);
  }
  return blocks;
}

/** The shoulder unknowns are normalized hoop curvature n=N/r² and negative normalized mixed curvature v=−M/r. Left values come from the Darboux disk. At the right enforce n harmonic 2j for odd j, v harmonic 2j for even j. Thus every retained S4 parity condition is a boundary row. */
function paraStatic(j,nr,N,kk,value,fixed=false,meridian=cone){
  let nq=10*j+16,n=2*j+1,k=j,ph=Array.from({
    length:nq
  },(_,i)=>2*Math.PI*i/nq),T=ph.map(q=>Array.from({
    length:j+1
  },(_,m)=>[Math.cos(2*m*q),Math.sin(2*m*q)])),mask=Array.from({
    length:j
  },(_,i)=>i%2?j+i+1:i+1),port=parabCap(j,nr,kk),wts=ph.map(q=>[1,0]),cache=new Map();
  function prep(p){
    let heights=fixed?p:[value,...p.slice(1)], apex=fixed?value:p[0];
    let cap=cache.get(''+heights);
    if(!cap){
      cap=port(heights);
      cache.set(''+heights,cap);
    }
    let y0=Array(n).fill(0);
    for(let i=0;i<nq;i++){
      let [l,v,u]=cap.trace(1,ph[i]);
      for(let m=0;m<=j;m++){
        y0[m]+=(m?2:1)*T[i][m][0]*u/nq;
        if(m)y0[j+m]+=2*T[i][m][1]*v/nq;
      }
    }
    let data=meridian(kk,apex,N).flatMap(s=>Array.from({
      length:(s.length-1)/2
    },(_,i)=>[s[2*i],s[2*i+1],s[2*i+2]]));
    return {
      wts,p,y0,data,cap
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
    prep,F,n,k,N,j,nr,mask,fixed,meridian
  };
}
function diag(n){
  return Array.from({
    length:n
  },(_,i)=>Array.from({
    length:n
  },(_,j)=>+(i===j)));
}

/** Householder reduction of a local bordered cell. */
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

/** Assemble the fourth-order Lobatto equations and the separated two-port Newton boundary rows, then eliminate stations successively while retaining a global parameter border. */
function bvpBuild(cfg,Y,p,der){
  let P=cfg.prep(p),n=cfg.n,k=cfg.k,M=P.data.length,res=(a,b)=>a.map((x,i)=>x-b[i]),zeros=(nr,nc)=>Array.from({
    length:nr
  },()=>Array(nc).fill(0)),eps=Array.from(p,(_,i)=>i<2?3e-6:3e-8),plus=[],minus=[];
  let r0=res(Y[0],P.y0),r1=cfg.mask.map(i=>Y[M][i]),max=Math.max(...r0.map(Math.abs),...r1.map(Math.abs)),merit=[...r0,...r1].reduce((s,z)=>s+z*z,0),I=diag(n),carry,saved=[];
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
      if(cfg.fixed||m>0)continue;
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
    max,merit,waist:Y[M],co:P.co
  };
  let end=carry.slice();
  for(let i=0;i<k;i++){
    let J=eps.map(()=>0);
    end.push([...I[cfg.mask[i]],...J,-r1[i]]);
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

/** Seed the first nonzero branch from the rotational surface and Taylor-linearized propagation of its cap boundary data. */
function paraSeed(cfg,k,ap){
  let pp=cfg.prep([ap,...Array(cfg.j-1).fill(0)]),nn=cfg.n,j=cfg.j;
  function ref(d){
    return -Math.sin(d[4])/d[1];
  }
  let one=pp.data[0][0],y=[...pp.y0],U=[...pp.y0],Y=[y];
  U[0]-=ref(one);
  for(let cell of pp.data){
    function G(d,Y){
      let [h,r,P,K]=d,alpha=K/ref(d)**2,dy=[h*P*(1+alpha)*Y[0]/r];
      for(let i=1;i<=j;i++)dy[i]=h/r*(P*(1+alpha)*Y[i]-2*i*Y[j+i]);
      for(let i=1;i<=j;i++)dy[j+i]=h/r*(-2*i*alpha*Y[i]+2*P*Y[j+i]);
      return dy;
    }
    let a=G(cell[0],U),b=G(cell[1],U.map((v,i)=>v+a[i]/2)),c=G(cell[1],U.map((v,i)=>v+b[i]/2)),d=G(cell[2],U.map((v,i)=>v+c[i]));
    U=U.map((v,i)=>v+(a[i]+2*b[i]+2*c[i]+d[i])/6);
    let row=[...U];
    row[0]+=ref(cell[2]);
    Y.push(row);
  }
  return {
    Y,p:[ap,...Array(j-1).fill(0)]
  };
}
function paraInspect(cfg,sol){
  let P=cfg.prep(sol.p),C=0,small=1e9,capC=0;
  for(let i=0;i<sol.Y.length;i++){
    let d=i===P.data.length?P.data.at(-1)[2]:P.data[i][0],y=sol.Y[i];
    for(let k=0;k<81;k++){
      let a=Math.PI*k/160,n=y[0],v=0;
      for(let m=1;m<=cfg.j;m++){
        n+=y[m]*Math.cos(2*m*a);
        v+=y[cfg.j+m]*Math.sin(2*m*a);
      }
      let l=(d[3]+v*v)/n;
      C=Math.max(C,Math.abs(n+l)/2+Math.hypot((n-l)/2,v));
      small=Math.min(small,Math.abs(n));
    }
  }
  for(let i=0;i<=20;i++)for(let h=0;h<32;h++){
    let [l,v,n]=P.cap.trace(i/20,h*Math.PI/64);
    capC=Math.max(capC,Math.abs(n+l)/2+Math.hypot((n-l)/2,v));
  }
  return {
    shoulderC:C,capC,small,capDefect:P.cap.defect
  };
}
function interpolateStations(Y,oldCfg,pp,oldN,newN){
  let rez=[];
  for(let i=0;i<=(Y.length-1)/oldN*newN;i++){
    let x=i*oldN/newN,k=Math.min(Math.floor(x),Y.length-2),t=x-k,y0=Y[k],y1=Y[k+1],a=oldCfg.F(pp.data[k][0],y0,pp).out,b=oldCfg.F(pp.data[k][2],y1,pp).out;
    rez.push(y0.map((z,j)=>(1+2*t)*(1-t)**2*z+t*(1-t)**2*a[j]+t*t*(3-2*t)*y1[j]-t*t*(1-t)*b[j]));
  }
  return rez;
}

/** Integrate each polar ray from the regular pole into the actual shoulder. Test relative Gram with the spectral angular derivative, and test position and all three frame vectors against the rotoreflection on the physical waist. */
function paraWorld(cfg,sol,kk,sub=3,Q=64,fixedApex=sol.p[0]) {
  if(Q%4)throw Error("quadrature must be divisible by four");
  const pp=cfg.prep(sol.p),cap=pp.cap;
  const angles=Array.from({
    length:Q
  },(_,i)=>i*2*Math.PI/Q),rm=(i)=>((i%Q)+Q)%Q;
  let frm=angles.map(a=>[0,0,cap.meanHeight,Math.cos(a),Math.sin(a),0,-Math.sin(a),Math.cos(a),0,0,0,-1]);
  let gram=0,shoulderGram=0,capGram=0,anisotropy=0,cloud=[],last;
  function rate(F,dat){
    let [h,l,v]=dat,d=Array(12);
    for(let i=0;i<3;i++){
      d[i]=h*F[3+i];
      d[3+i]=h*l*F[9+i];
      d[6+i]=-h*v*F[9+i];
      d[9+i]=h*(-l*F[3+i]+v*F[6+i]);
    }
    return d;
  }
  function rk(F,d){
    let a=rate(F,d[0]),b=rate(F.map((v,i)=>v+a[i]/2),d[1]),c=rate(F.map((v,i)=>v+b[i]/2),d[1]),e=rate(F.map((v,i)=>v+c[i]),d[2]);
    return F.map((v,i)=>v+(a[i]+2*b[i]+2*c[i]+e[i])/6);
  }
  let diff=Array.from({
    length:Q
  },(_,i)=>i===0||2*i===Q?0:.5*((i%2)?-1:1)/Math.tan(Math.PI*i/Q));
  function probe(r){
    if(r<1e-7)return 0;
    let mx=0;
    for(let k=0;k<Q;k++){
      let a=frm[k],ray=Math.hypot(a[0],a[1]),other=frm[rm(k+Q/4)];
      anisotropy=Math.max(anisotropy,Math.abs(ray-Math.hypot(other[0],other[1])));
      let x=[0,0,0];
      for(let h=1;h<Q;h++){
        let f=frm[rm(k-h)],c=diff[h]/r;
        for(let i=0;i<3;i++)x[i]+=c*f[i];
      }
      let gg=x.reduce((s,v)=>s+v*v,-1),gf=x.reduce((s,v,i)=>s+v*a[3+i],0);
      mx=Math.max(mx,Math.abs(gg)/2+Math.hypot(gg/2,gf));
    }
    return mx;
  }
  let nd=60;
  for(let i=0;i<nd;i++){
    for(let q=0;q<Q;q++){
      let dat=[i,i+.5,i+1].map(s=>{
        let x=s/nd,[l,v,n]=cap.trace(x,angles[q]);
        return [Math.sqrt(1+kk*kk*x*x)/nd,l,v];
      });
      frm[q]=rk(frm[q],dat);
    }
    if(i%4===3||i===nd-1){
      capGram=Math.max(capGram,probe((i+1)/nd));
      cloud.push(frm.map(r=>r.slice(0,3)));
    }
  }
  let nu=cfg.meridian(kk,fixedApex,cfg.N*sub).flatMap(s=>Array.from({
    length:(s.length-1)/2
  },(_,i)=>[s[2*i],s[2*i+1],s[2*i+2]]));
  for(let ii=0;ii<sol.Y.length-1;ii++){
    let y0=sol.Y[ii],y1=sol.Y[ii+1],k0=cfg.F(pp.data[ii][0],y0,pp).out,k1=cfg.F(pp.data[ii][2],y1,pp).out;
    function interp(t){
      return y0.map((z,i)=>(1+2*t)*(1-t)**2*z+t*(1-t)**2*k0[i]+t*t*(3-2*t)*y1[i]-t*t*(1-t)*k1[i]);
    }
    for(let jj=0;jj<sub;jj++){
      let dat=nu[ii*sub+jj],ys=[interp(jj/sub),interp((jj+.5)/sub),interp((jj+1)/sub)];
      for(let q=0;q<Q;q++){
        let a=angles[q],d=ys.map((y,i)=>{
          let n=y[0],v=0;
          for(let u=1;u<=cfg.j;u++){
            n+=y[u]*Math.cos(2*u*a);
            v+=y[cfg.j+u]*Math.sin(2*u*a);
          }
          return [dat[i][0],(dat[i][3]+v*v)/n,v];
        });
        frm[q]=rk(frm[q],d);
      }
      last=dat[2][1];
    }
    shoulderGram=Math.max(shoulderGram,probe(last));
    cloud.push(frm.map(r=>r.slice(0,3)));
  }
  let z0=frm.reduce((s,f)=>s+f[2]/Q,0),seam=0,frame=0,diskz=0;
  function R(v,i){
    return [-v[i+1],v[i],-v[i+2]];
  }
  for(let q=0;q<Q;q++){
    let a=frm[q],b=frm[rm(q+Q/4)],v=R(a,0);
    v[2]+=2*z0;
    seam=Math.max(seam,Math.hypot(...v.map((z,i)=>z-b[i])));
    for(let id=1;id<=3;id++){
      let d=R(a,3*id),sg=id===1?-1:1;
      frame=Math.max(frame,Math.hypot(...d.map((z,i)=>z-sg*b[3*id+i])));
    }
  }
  let Rmax=0,Dlow=0;
  for(let ri of cloud)for(let f of ri)Rmax=Math.max(Rmax,Math.hypot(f[0],f[1],f[2]-z0));
  for(let i=0;i<52;i++){
    let vz=(2*i+1)/52-1,ph=i*2.39996322972865,vr=Math.sqrt(1-vz*vz),vx=vr*Math.cos(ph),vy=vr*Math.sin(ph),lo=Infinity,hi=-Infinity;
    for(let ri of cloud)for(let f of ri){
      let z=f[2]-z0,x=vx*f[0]+vy*f[1]+vz*z,y=-vx*f[1]+vy*f[0]-vz*z;
      lo=Math.min(lo,x,y);
      hi=Math.max(hi,x,y);
    }
    Dlow=Math.max(Dlow,hi-lo);
  }
  return {
    waistR:last,waistMeanHeight:z0,worldSeam:seam,frameSeam:frame,capGram,shoulderGram,materialRingGap:anisotropy,Dlow,Dcenter:2*Rmax
  };
}

/** Reconstruct chart diagnostics after matching the retained parity rows. */
function report(cfg, solution, apex, firstHeight, print) {
  const spectrum = paraInspect(cfg, solution);
  const physical = paraWorld(cfg, solution, .4, 5, 80, apex);
  print({
    kind: cfg.fixed ? "fixed-apex" : "selected-apex",
    apex, modes: cfg.j, cellsPerSegment: cfg.N, capRadialTerms: cfg.nr,
    capHeights: cfg.fixed ? solution.p : [firstHeight, ...solution.p.slice(1)],
    solvedMaximum: solution.max, ...spectrum, ...physical
  });
}

function initialSolution(order, cells, firstHeight) {
  const cfg = paraStatic(order, 5, cells, .4, firstHeight);
  const seed = paraSeed(cfg, .4, 2.4565);
  const solution = bvpSolve(cfg, seed.Y, seed.p, 2e-12);
  return {cfg, solution};
}

/** Prescribe the first cap height and allow the turn to change with amplitude. */
function runBranch(target, order, cells, print) {
  const initial = initialSolution(order, cells, .0004);
  let prior;
  let last = {amp: .0004, ...initial.solution};
  report(initial.cfg, last, last.p[0], last.amp, print);
  let step = .00035;
  for (let trial = 0; last.amp < target && trial < 140; trial++) {
    const amp = Math.min(target, last.amp + step);
    const cfg = paraStatic(order, 5, cells, .4, amp);
    let Y = last.Y, p = last.p;
    if (prior) {
      const ratio = (amp - last.amp) / (last.amp - prior.amp);
      Y = last.Y.map((row,i)=>row.map((v,j)=>v+ratio*(v-prior.Y[i][j])));
      p = last.p.map((x,i)=>x+ratio*(x-prior.p[i]));
    }
    let next;
    try { next = bvpSolve(cfg, Y, p, 2e-11); }
    catch (err) {
      step *= .5;
      if (step < 2e-6) throw err;
      continue;
    }
    prior = last;
    last = {amp, ...next};
    report(cfg, last, last.p[0], amp, print);
    step = Math.min(.0024, 1.4 * step);
  }
  if (last.amp < target) throw Error("continuation stopped before target");
}

/** Hold the complete analytic metric fixed and solve for every cap height. */
function runFixed(apex, lastLevel, print) {
  const levels = [[3,20,5],[4,20,5],[5,20,5],[6,28,6],[7,36,6],
    [8,48,6],[9,60,7],[10,72,7],[11,88,8],[12,112,8],[13,144,8],
    [14,180,8],[15,220,8],[16,270,9],[17,330,9],[18,400,9]];
  if (!Number.isInteger(lastLevel) || lastLevel < 3 || lastLevel > levels.at(-1)[0])
    throw Error("unsupported last angular order");
  const initial = initialSolution(3,20,.0004);
  let Y = initial.solution.Y;
  let p = [.0004, ...initial.solution.p.slice(1)];
  let old = paraStatic(3,5,20,.4,apex,true);
  for (const [j,N,nr] of levels) {
    if (N !== old.N) Y = interpolateStations(Y,old,old.prep(p),old.N,N);
    if (j > old.j) {
      Y = Y.map(row=>[...row.slice(0,old.j+1),0,...row.slice(old.j+1),0]);
      p = [...p,0];
    }
    const cfg = paraStatic(j,nr,N,.4,apex,true);
    const solution = bvpSolve(cfg,Y,p,2e-12);
    report(cfg,solution,apex,solution.p[0],print);
    Y = solution.Y; p = solution.p; old = cfg;
    if (j === lastLevel) break;
  }
}

if (require.main === module) {
  const [command="fixed", value, order, cells] = process.argv.slice(2);
  const print = row=>console.log(JSON.stringify(row));
  if (command === "fixed") {
    const apex = Number(value ?? "2.45740312");
    if (!(apex > 2.43 && apex < 2.49)) throw Error("apex outside local branch");
    runFixed(apex, Number(order ?? "11"), print);
  } else if (command === "branch") {
    const target=Number(value ?? ".0004"), modes=Number(order ?? "3"), N=Number(cells ?? "20");
    if (!(target >= .0004 && target < .1 && Number.isInteger(modes) && modes>=2 &&
          modes<=18 && Number.isInteger(N) && N>=8 && N<=512)) throw Error("invalid continuation inputs");
    runBranch(target,modes,N,print);
  } else throw Error("expected fixed or branch");
}
module.exports = {runFixed,runBranch,paraStatic,paraSeed,bvpSolve,paraInspect,paraWorld,interpolateStations};
