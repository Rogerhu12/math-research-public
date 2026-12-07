"use strict";
/*
 * Closed-ring shoulder design on a radial disk, mirrored at a planar waist.
 * Run with Node 18+ from this directory: node larger_tangent_mirror_candidate.js
 * No input files, station tables, libraries or generated certificates are used.
 * The Darboux cap and banded Lobatto equations follow larger_s4_cap_lobatto.js.
 * Positive material phase motion is measured modulo the full Euclidean group.
 * The metric residual is large and the cap interface is paid only numerically.
 * No global reach, fixed-metric convergence, C2 gluing or image-motion claim.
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
    let r=Math.sqrt(t),{f2,d,K,base}=k.disk(t),f=Math.sqrt(f2);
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
      if(cfg.fixed||m>=(cfg.controls??1))continue;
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
  for(let i=0;i<cfg.mask.length;i++){
    let J=eps.map(()=>0);
    end.push([...I[cfg.mask[i]],...J,-r1[i]]);
  }
  if(end.length===n+k)qr(end,n+k);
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


function macroDisk(a0,C,S,inner=.48,samples=512){
 const f=y=>{let [r,p,a]=y,u=-1/Math.sqrt(1-C*r*r),K=u*u*(u*u-a*a);return [p,-r*K,r>1e-8?a*(-2*u-p*(1+u*u))/r:0];};
 let yh=[[0,1,a0]],dy=[f(yh[0])],ds=S/samples;
 for(let i=0;i<samples;i++){let y=yh[i],A=dy[i],B=f(y.map((v,k)=>v+ds*A[k]/2)),D=f(y.map((v,k)=>v+ds*B[k]/2)),E=f(y.map((v,k)=>v+ds*D[k]));yh.push(y.map((v,k)=>v+ds*(A[k]+2*B[k]+2*D[k]+E[k])/6));dy.push(f(yh.at(-1)));}
 function state(s){let z=Math.min(samples,Math.max(0,s/ds)),i=Math.min(samples-1,Math.floor(z)),t=z-i;return yh[i].map((v,k)=>(1+2*t)*(1-t)**2*v+t*(1-t)**2*ds*dy[i][k]+t*t*(3-2*t)*yh[i+1][k]+t*t*(t-1)*ds*dy[i+1][k]);}
 const R=state(inner)[0], cached=new Map();
 function disk(t){let key=t.toPrecision(15);if(cached.has(key))return cached.get(key);let r=R*Math.sqrt(t),s=inner*Math.sqrt(t);for(let i=0;i<5;i++){let y=state(s);s+=(r-y[0])/y[1];}let [rr,p,a]=state(s),u=-1/Math.sqrt(1-C*rr*rr),K=u*u*(u*u-a*a),G=Math.sqrt(Math.max(0,1-p*p)),gr=r>1e-5?G/r:Math.sqrt(1-a0*a0);let ret={f2:1/(p*p),d:r*r*K/(p*p),K:K*R*R,base:[p*K*R/gr,0,p*R*gr,G,0]};cached.set(key,ret);return ret;}
 function data(s,h){let [r,p,a]=state(s),u=-1/Math.sqrt(1-C*r*r),K=u*u*(u*u-a*a);return [h/R,r/R,-p,K*R*R,Math.acos(p)];}
 return {a0,C,S,inner,R,state,f,disk,data};
}
function macroMetric(m,design,N){
 const {S,inner,R}=m,[W,A,B,E,F=0,G=0,H=0,...higher]=design,first=[],last=[],cut=m.state(S),startK=m.data(S,1)[3]/(R*R),pd=-cut[0]*startK,p0=cut[1];let r=cut[0];
 for(let i=0;i<=2*N;i++)first.push(m.data(inner+(S-inner)*i/(2*N),(S-inner)/N));
 function command(t){let c=Math.cos(Math.PI*t),z=Math.sin(Math.PI*t),U=1-t,amp=A+B*c+F*Math.cos(2*Math.PI*t)+G*Math.cos(3*Math.PI*t)+H*Math.cos(4*Math.PI*t),v=-Math.PI*(B*z+2*F*Math.sin(2*Math.PI*t)+3*G*Math.sin(3*Math.PI*t)+4*H*Math.sin(4*Math.PI*t));for(let k=0;k<higher.length;k++){let w=(k+5)*Math.PI; amp+=higher[k]*Math.cos(w*t);v-=higher[k]*w*Math.sin(w*t);}return [p0*(1+2*t)*U*U+W*pd*t*U*U+W*E*t*t*(t-1)+amp*z*z,
 -6*p0*t*U/W+pd*U*(1-3*t)+E*t*(3*t-2)+(v*z*z+2*Math.PI*amp*z*c)/W];}
 for(let i=0;i<=2*N;i++){let t=i/(2*N),[p,pd]=command(t);if(Math.abs(p)>.997)throw Error('radial slope');if(i)r+=W/(12*N)*(command(t-.5/N)[0]+4*command(t-.25/N)[0]+p);if(r<.19)throw Error('null radius');last.push([W/(N*R),r/R,-p,-pd/r*R*R,Math.acos(p)]);}
 return [first,last];
}


function frameStep(F,dat){
 function rate(F,d){let [h,l,v]=d,z=Array(12);for(let i=0;i<3;i++){z[i]=h*F[i+3];z[i+3]=h*l*F[9+i];z[i+6]=-h*v*F[9+i];z[i+9]=h*(-l*F[i+3]+v*F[i+6]);}return z;}
 const add=(r,k,s)=>r.map((v,i)=>v+k*s[i]);let A=rate(F,dat[0]),B=rate(add(F,.5,A),dat[1]),C=rate(add(F,.5,B),dat[2]),D=rate(add(F,1,C),dat[3]||dat[2]);return F.map((v,i)=>v+(A[i]+2*B[i]+2*C[i]+D[i])/6);
}

function angleRing(j,Q,soft=0){
 const n=2*j,angles=Array.from({length:Q},(_,i)=>2*Math.PI*i/Q),co=angles.map(q=>Array.from({length:j+1},(_,h)=>Math.cos(2*h*q))),si=angles.map(q=>Array.from({length:j+1},(_,h)=>Math.sin(2*h*q)));
 function values(y,i){let q=angles[i],th=q,ps=0,tq=1,pq=0,tt=0,pp=0;for(let k=1;k<=j;k++){let m=2*k,s=si[i][k],c=co[i][k];th+=y[k-1]*s;ps+=y[j+k-1]*s;tq+=m*y[k-1]*c;pq+=m*y[j+k-1]*c;tt-=m*m*y[k-1]*s;pp-=m*m*y[j+k-1]*s;}return [th,ps,tq,pq,tt,pp];}
 function field(y,p,r,dir=1,record=false){let out=Array(n).fill(0),mean=0,md=1,tmin=1e3,cpmin=1,rows=record?[]:null;for(let i=0;i<Q;i++){let [t,x,tq,xq,tt,xx]=values(y,i),cx=Math.cos(x),sx=Math.sin(x);if(!(cx>.055))return null;let a=cx*tq,b=xq,g=Math.hypot(a,b);if(!(g>.012))return null;let c=-p/g,de=1-c*c;if(!soft&&!(de>1e-8))return null;let d=dir*Math.sqrt(soft?(de>=0?(de+Math.hypot(de,soft*soft))/2:soft**4/(2*(Math.hypot(de,soft*soft)-de))):de);if(!d)return null;
 let aq=cx*tt-sx*xq*tq,bq=xx,gq=(a*aq+b*bq)/g,cq=-c*gq/g,dq=soft?-c*cq*(1+de/Math.hypot(de,soft*soft))/(2*d):-c*cq/d,u=(c*a-d*b)/g,v=(c*b+d*a)/g,uq=(cq*a+c*aq-dq*b-d*bq-u*gq)/g,vq=(cq*b+c*bq+dq*a+d*aq-v*gq)/g;
 let tp=(uq-v*tq*sx)/(r*cx),xp=(vq+u*tq*sx)/r;mean+=v*cx/Q;md=Math.min(md,de);tmin=Math.min(tmin,tq);cpmin=Math.min(cpmin,cx);
 for(let k=1;k<=j;k++){let f=2*si[i][k]/Q;out[k-1]+=f*tp;out[j+k-1]+=f*xp;}
 if(rows){let st=Math.sin(t),ct=Math.cos(t);rows.push({T:[-st*cx,ct*cx,sx],U:[-ct,-st,0],V:[st*sx,-ct*sx,cx],u,v,cx,sx,tq,xq,tp,xp});}}
 return {out,mean,md,tmin,cpmin,rows};}
 function capData(cp){let y=Array(n).fill(0);for(let i=0;i<Q;i++){let t=cp.F[i],q=angles[i],at=Math.atan2(-t[6],t[7])-q,z=Math.atan2(Math.sin(at),Math.cos(at)),v=Math.asin(Math.max(-1,Math.min(1,t[8])));for(let k=1;k<=j;k++){let f=2*si[i][k]/Q;y[k-1]+=f*z;y[j+k-1]+=f*v;}}return y;}
 function primitive(rows){let z=Array.from({length:Q},()=>[0,0,0]);for(let m=1;m<Q/2;m++){let b=[0,0,0],odd=m%2;for(let i=0;i<Q;i++){let c=Math.cos(m*angles[i]),s=Math.sin(m*angles[i]);if(odd){b[0]-=2*rows[i][0]*s/(m*Q);b[1]+=2*rows[i][1]*c/(m*Q);}else b[2]-=2*rows[i][2]*s/(m*Q);}for(let i=0;i<Q;i++){let c=Math.cos(m*angles[i]),s=Math.sin(m*angles[i]);z[i][0]+=b[0]*c;z[i][1]+=b[1]*s;z[i][2]+=b[2]*c;}}return z;}
 function world(y,ys,p,r,meanZ=0,dir=1){let f=field(y,p,r,dir,true);if(!f)return null;let pts=primitive(f.rows.map(v=>v.T)).map(p=>[r*p[0],r*p[1],r*p[2]+meanZ]),speedQ=f.rows.map((v,i)=>{let ts=0,ps=0;for(let k=1;k<=j;k++){ts+=ys[k-1]*si[i][k];ps+=ys[j+k-1]*si[i][k];}return v.T.map((t,h)=>p*t+r*(v.cx*ts*v.U[h]+ps*v.V[h]));}),speeds=primitive(speedQ).map(p=>[p[0],p[1],p[2]+f.mean]);let gram=0;for(let i=0;i<Q;i++){let e=speeds[i].reduce((s,z)=>s+z*z,-1),g=speeds[i].reduce((s,z,k)=>s+z*f.rows[i].T[k],0);gram=Math.max(gram,Math.abs(e)/2+Math.hypot(e/2,g));}return {pts,speeds,speedQ,gram,...f};}
 return {j,n,Q,angles,co,si,values,field,capData,primitive,world};}
function orbitPhaseLower(cloud,z0,Q,maxIt=9){
 let champion={gap:0,phase:0},warm=[];
 const val=v=>v[0]-2*(Math.max(Math.hypot(v[1]+v[2],2*v[3]),Math.abs(v[1]-v[2]))+Math.abs(v[4]));
 for(let lag=1;lag<=Q/2;lag++){let rows=[],best=-Infinity,base;
 for(let ring of cloud)for(let q=0;q<Q/2;q++){let a=ring[q],b=ring[(q+lag)%Q],z=a[2]-z0,k=b[2]-z0,
 e=a[0]*a[0]+a[1]*a[1]+b[0]*b[0]+b[1]*b[1]+z*z+k*k,
 v=[e,a[0]*b[0],a[1]*b[1],(a[0]*b[1]-a[1]*b[0])/2,z*k];rows.push(v);let l=val(v);if(l>best){base=v;best=l;}}
 for(let it=0;it<maxIt;it++){let [e,a,d,b,z]=base,x=Math.hypot(a+d,2*b),y=Math.abs(a-d),ca,cd,s;if(x>=y&&x>1e-15){ca=cd=(a+d)/x;s=4*b/x;}else{ca=Math.sign(a-d);cd=-ca;s=0;}let sg=Math.sign(z),hi=-Infinity,chosen;
 for(let r of rows){let score=r[0]-2*(ca*r[1]+cd*r[2]+s*r[3]+sg*r[4]);if(score>hi){hi=score;chosen=r;}}
 if(hi<best+1e-13)break;let der=chosen.map((w,k)=>w-base[k]),evalAt=t=>val(base.map((w,k)=>w+t*der[k])),l=0,h=1;for(let k=0;k<18;k++){let u=(2*l+h)/3,v=(l+2*h)/3;if(evalAt(u)<evalAt(v))l=u;else h=v;}let t=(l+h)/2,n=evalAt(t);if(n<best+1e-14)break;base=base.map((w,k)=>w+t*der[k]);best=n;}
 let gap=Math.sqrt(Math.max(0,best));if(gap>champion.gap)champion={gap,phase:2*Math.PI*lag/Q};}
 return champion;}
function darFrame(m,cap,Q,stations=45){let angles=Array.from({length:Q},(_,k)=>k*2*Math.PI/Q),F=angles.map(q=>[0,0,0,Math.cos(q),Math.sin(q),0,-Math.sin(q),Math.cos(q),0,0,0,-1]),cloud=[],normCloud=[],C=0,capGram=0,diff=angles.map((q,i)=>!i||2*i===Q?0:.5*(i%2?-1:1)/Math.tan(q/2));
for(let s=0;s<stations;s++){for(let k=0;k<Q;k++){let rows=[s,s+.5,s+.5,s+1].map(t=>{let x=t/stations,[l,v,n]=cap.trace(x,angles[k]),ds=m.R*Math.sqrt(m.disk(x*x).f2)/stations;C=Math.max(C,(Math.abs(l+n)/2+Math.hypot((n-l)/2,v))/m.R);return[ds,l/m.R,v/m.R];});F[k]=frameStep(F[k],rows);}if(s%4===3||s===stations-1){cloud.push(F.map(v=>v.slice(0,3)));normCloud.push(F.map(v=>v.slice(9,12)));let rad=(s+1)*m.R/stations;for(let k=0;k<Q;k++){let q=[0,0,0];for(let l=1;l<Q;l++)for(let h=0;h<3;h++)q[h]+=diff[l]*F[(k-l+Q)%Q][h]/rad;let e=q.reduce((s,v)=>s+v*v,-1),g=q.reduce((s,v,i)=>s+v*F[k][3+i],0);capGram=Math.max(capGram,Math.abs(e)/2+Math.hypot(e/2,g));}}}
return {F,Q,cloud,normCloud,crop:C,capGram};}

function tangentPoint(cloud,norms,cen,D,C){let pts=[[0,0,0,0,0,1,-1,0],[0,0,2*cen,0,0,-1,-1,1]],L=cloud.length,Q=cloud[0].length;for(let i=0;i<L;i++)for(let k=0;k<Q;k++){let p=cloud[i][k],n=norms[i][k];pts.push([...p,...n,i,k]);if(i<L-1)pts.push([p[0],p[1],2*cen-p[2],n[0],n[1],-n[2],2*L-i-2,k]);}let reach=1/C,nonlocal=9*D,at=null,nonAt=null,diam=0;for(let i=0;i<pts.length;i++)for(let k=0;k<i;k++){let a=pts[i],b=pts[k],x=a[0]-b[0],y=a[1]-b[1],z=a[2]-b[2],dd=x*x+y*y+z*z,N=Math.max(Math.abs(x*a[3]+y*a[4]+z*a[5]),Math.abs(x*b[3]+y*b[4]+z*b[5])),g=dd/(2*N);diam=Math.max(diam,dd);if(dd>1e-16&&g<reach){reach=g;at=[a.slice(6),b.slice(6),Math.sqrt(dd)];}if(dd>.07*D*D&&g<nonlocal){nonlocal=g;nonAt=[a.slice(6),b.slice(6),Math.sqrt(dd)];}}return {reach,overD:reach/D,at,nonlocalOverD:nonlocal/D,nonAt,diameterSample:Math.sqrt(diam),diameterCentered:D,points:pts.length};}
function angleWorld(cfg,sol,m,N,Q,sub=3){
 const ar=cfg.ar,j=ar.j,P=cfg.prep(sol.p),d=(cfg.both?macroMetric(m,P.design,N*sub).reduce((a,v)=>a.length?[...a.slice(0,-1),...v]:v,[]):macroMetric(m,P.design,N*sub)[1]),cap=P.cap||cfg.cap,cloud=cap.cloud.slice(),norms=cap.normCloud.slice();
 let cen=cap.F.reduce((s,v)=>s+v[2]/Q,0),prevMean=null,G=0,C=cap.crop,disc=1,capP=0,capT=0,last,thetaMin=1e5,areaMin=1e5;
 let total=P.data.length;for(let i=0;i<total;i++){let cells=P.data[i],h=cells[0][0]*m.R,a=cfg.F(cells[0],sol.Y[i],P).out,b=cfg.F(cells[2],sol.Y[i+1],P).out,y=sol.Y[i],z=sol.Y[i+1];for(let u=0;u<=sub;u++){let t=u/sub,t2=t*t,ss=2*(i*sub+u),D=d[ss],r=D[1]*m.R,p=-D[2],ps=-r*D[3]/(m.R*m.R),Y=y.map((v,k)=>(1+2*t)*(1-t)**2*v+t*(1-t)**2*a[k]+t2*(3-2*t)*z[k]+t2*(t-1)*b[k]),ys=y.map((v,k)=>((6*t2-6*t)*(v-z[k])+(1-4*t+3*t2)*a[k]+(3*t2-2*t)*b[k])/h),yss=y.map((v,k)=>((12*t-6)*(v-z[k])+(6*t-4)*a[k]+(6*t-2)*b[k])/(h*h));
 let w=ar.world(Y,ys,p,r,0);if(!w)throw Error('offnode tangent-angle domain');if(u&&prevMean!==null)cen+=h*(prevMean+w.mean)/(2*sub);prevMean=w.mean;let pts=w.pts.map(f=>[f[0],f[1],f[2]+cen]);G=Math.max(G,w.gram);disc=Math.min(disc,w.md);let ep=1e-6,s1=ar.field(Y.map((v,k)=>v+ep*ys[k]),p+ep*ps,r+ep*p),s2=ar.field(Y.map((v,k)=>v-ep*ys[k]),p-ep*ps,r-ep*p);if(!s1||!s2)throw Error('second derivative domain');let mc=(s1.mean-s2.mean)/(2*ep),accQ=w.rows.map((v,k)=>{let ts=0,xs=0,tt=0,xx=0;for(let h=1;h<=j;h++){let s=ar.si[k][h];ts+=ys[h-1]*s;xs+=ys[j+h-1]*s;tt+=yss[h-1]*s;xx+=yss[j+h-1]*s;}let AT=ps-r*((v.cx*ts)**2+xs*xs),AU=2*p*v.cx*ts+r*(v.cx*tt-2*v.sx*ts*xs),AV=2*p*xs+r*(xx+v.cx*v.sx*ts*ts);return v.T.map((y,k)=>AT*y+AU*v.U[k]+AV*v.V[k]);}),acc=ar.primitive(accQ),localNorm=[];for(let k=0;k<Q;k++){let v=w.rows[k],es=w.speeds[k],eq=v.T,T=[eq[1]*es[2]-eq[2]*es[1],eq[2]*es[0]-eq[0]*es[2],eq[0]*es[1]-eq[1]*es[0]],nn=Math.hypot(...T);areaMin=Math.min(areaMin,nn);let norm=T.map(x=>x/nn),dot=(a,b)=>a.reduce((s,z,i)=>s+z*b[i],0),aa=dot(es,es),bb=dot(es,eq),l=dot(norm,[acc[k][0],acc[k][1],acc[k][2]+mc]),v12=dot(norm,w.speedQ[k])/r,n=dot(norm,v.T.map((_,u)=>v.cx*v.tq*v.U[u]+v.xq*v.V[u]))/r,tr=(l+aa*n-2*bb*v12)/(nn*nn),det=(l*n-v12*v12)/(nn*nn);localNorm.push(norm);C=Math.max(C,Math.abs(tr)/2+Math.sqrt(Math.max(0,tr*tr/4-det)));if(!i&&!u){capP=Math.max(capP,Math.hypot(...pts[k].map((v,h)=>v-cap.F[k][h])));capT=Math.max(capT,Math.hypot(...es.map((v,h)=>v-cap.F[k][h+3])));}}
 if(u===sub){cloud.push(pts);norms.push(localNorm);last={pts,w};}if(i===total-1&&u===sub)thetaMin=w.tmin;}}
 let D=2*Math.max(...cloud.map(row=>Math.max(...row.map(f=>Math.hypot(f[0],f[1],f[2]-cen))))),marker=orbitPhaseLower(cloud,cen,Q,4),seam=2*Math.max(...last.pts.map(f=>Math.abs(f[2]-cen))),frame=2*Math.max(...last.w.speeds.map(v=>Math.hypot(v[0],v[1])));return {reachSamples:tangentPoint(cloud,norms,cen,D,C),ratio:marker.gap/D,phase:marker.phase,C,D,CD:C*D,gram:G,capGram:cap.capGram||0,seam,frame,capP,capT,minDisc:disc,thetaMin,areaMin};
}
function diskAngleCfg(m,D,ids,j,N,Q,nr,soft,H1){
  const ar=angleRing(j,Q),port=parabCap(j,nr,m),cache=new Map();
  const data=macroMetric(m,D,N).flatMap(st=>Array.from({length:N},(_,i)=>[st[2*i],st[2*i+1],st[2*i+2]]));
  function prep(p){let key=p.join(','),cap=cache.get(key);if(!cap){cap=darFrame(m,port(p),Q,36);cache.set(key,cap);}return {p,data,y0:ar.capData(cap),design:D,cap};}
 function F(d,y,pp,der){let rad=d[1]*m.R,p=-d[2],h=d[0]*m.R,aa=ar.field(y,p,rad);if(!aa)throw Error('tangent-angle domain');let out=aa.out.map(v=>v*h),V=null;if(der){V=Array.from({length:ar.n},()=>Array(ar.n).fill(0));for(let k=0;k<ar.n;k++){let z=2e-7*(1+Math.abs(y[k])),u=y.slice(),v=y.slice();u[k]+=z;v[k]-=z;let a=ar.field(u,p,rad),b=ar.field(v,p,rad);if(!a||!b)throw Error('tangent-angle Jacobian domain');for(let i=0;i<ar.n;i++)V[i][k]=h*(a.out[i]-b.out[i])/(2*z);}}return {out,V};}

  return {n:2*j,k:j,j,N,ar,prep,F,both:true,controls:0,fixed:true,mask:Array.from({length:j},(_,i)=>j+i)};
}
function coldTangent(design){let {D,polar,inner,j,N,Q,p:heights,waist}=design,m=macroDisk(...polar,inner,360),cfg=diskAngleCfg(m,D,[],j,N,Q,4,0,null),pp=cfg.prep(heights),left=pp.y0,cut=left.map((v,i)=>v*(m.S/m.inner)**(i<j?1.6:1)),smooth=x=>x*x*(3-2*x),Y=[];for(let i=0;i<=2*N;i++){let t=i/N;if(t<=1){Y.push(left.map((v,k)=>v+t*(cut[k]-v)));continue;}t--;let y=left.map((_,k)=>{let h=k%j;if(k<j){let u=smooth(t**(h===0?1:h+1));return (1-u)*cut[k]+u*waist[k];}let v=cut[k]*(1-smooth(t))+(h===0?-.077:h===1?.035:-.01)*Math.sin(Math.PI*t)**2*(h===0?1:t*1.6);return v;});Y.push(y);}return {Y,p:heights.slice(),cfg,m};}
const starter={"D":[0.9659071749907845,-0.6723895572626055,-0.021368912860631688,0.8373754779810149,-0.06207754245391426,0.0028441924859078007,-0.007065585781461204,-0.013423576897905558,0.014188709712611693,-0.012912450012301227],"polar":[0.37256759609307555,-0.8985302001249214,0.754360323071471],"inner":0.48,"j":3,"N":14,"Q":32,"p":[0.03192456416456814,-0.00013633336744796548,0.0000024752351584370807],"waist":[-0.4448990629238681,0.18463214698411207,-0.08104697735513369]}, target={"D":[0.9637823103647635,-0.6465925569692751,-0.01617792295889374,1.031434988882575,-0.07162541895237678,0.015675671820121532,-0.020257997713324087,-0.008348058463553196,0.008496582134574408,-0.009040532908514913],"polar":[0.373537856757835,-0.9018869533671539,0.770504547622932],"inner":0.48,"j":3,"N":14,"Q":32,"p":[0.032187715246186265,-0.00013770182083293626,0.000003038215808408349],"waist":[-0.45045324539174186,0.1874527173312217,-0.08399079817510659]};
/** Re-solve the selected angular Galerkin boundary equations from an analytic starting curve. */
function calculate(){
  const a=coldTangent(starter);
  let z=bvpSolve(a.cfg,a.Y,a.p,2e-10), cfg,m;
  for(let i=1;i<=10;i++){
    const t=i/10,polar=starter.polar.map((v,k)=>v+t*(target.polar[k]-v));
    const design=starter.D.map((v,k)=>v+t*(target.D[k]-v));
    m=macroDisk(...polar,target.inner,360);
    cfg=diskAngleCfg(m,design,[],target.j,target.N,target.Q,4,0,null);
    z=bvpSolve(cfg,z.Y,z.p,2e-10);
  }
  const evalQ=64, evalSub=6;
  const evaluation=diskAngleCfg(m,target.D,[],target.j,target.N,evalQ,4,0,null);
  const slopes=evaluation.F;
  evaluation.F=cfg.F;
  const frozen=angleWorld(evaluation,z,m,target.N,evalQ,evalSub);
  evaluation.F=slopes;
  const recomputed=angleWorld(evaluation,z,m,target.N,evalQ,evalSub);
  return {collocation:z.max,polarHeights:z.p,frozen,recomputed};
}
if(require.main===module)console.log(JSON.stringify(calculate(),null,2));
module.exports={calculate,angleRing,macroDisk,macroMetric,diskAngleCfg,angleWorld,coldTangent,bvpSolve,starter,target};
