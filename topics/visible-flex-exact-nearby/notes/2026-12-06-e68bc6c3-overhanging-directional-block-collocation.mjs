/* Floating block-tridiagonal collocation of both complete Codazzi rows.
 * Physical inputs contain uniformly spaced Q and P over one material quarter.
 * Analysis and exact cap existence are in R466 and R470.
 */
const vec = n => new Float64Array(n);
const mx = (r,c) => Array.from({length:r},()=>vec(c));
const norm = y => y.reduce((v,x)=>Math.max(v,Math.abs(x)),0);
function spline(t,val,x) {
  const n=t.length, y=vec(n),work=vec(n);
  for(let i=1;i<n-1;i++){
    const w=(t[i]-t[i-1])/(t[i+1]-t[i-1]), p=w*y[i-1]+2;
    y[i]=(w-1)/p;
    const g=(val[i+1]-val[i])/(t[i+1]-t[i])-(val[i]-val[i-1])/(t[i]-t[i-1]);
    work[i]=(6*g/(t[i+1]-t[i-1])-w*work[i-1])/p;
  }
  for(let i=n-2;i>=0;i--)y[i]=y[i]*y[i+1]+work[i];
  let i=0;while(i<n-2&&t[i+1]<x)i++;
  const dt=t[i+1]-t[i],a=(t[i+1]-x)/dt,b=1-a;
  return a*val[i]+b*val[i+1]+((a*a*a-a)*y[i]+(b*b*b-b)*y[i+1])*dt*dt/6;
}
function metric(d,nc,tail,params) {
  const nodes=Array.from({length:params.length+2},(_,i)=>(1-Math.cos(Math.PI*i/(params.length+1)))/2);
  const vals=[0,...params,0], k=[],u=[],wt=[],un=[d.u0];
  const U=.626, alpha=1.176248,beta=-.568124;
  for(let i=0;i<nc;i++){
    const x=(i+.5)/nc, logk=Math.max(-7,Math.min(7,spline(nodes,vals,x)));
    k.push(((d.kPositive??.025)*(1-x)+.04*x+5*Math.sin(Math.PI*x)**12)*Math.exp(logk));
  }
  const dt=(d.u0+U)/k.reduce((a,b)=>a+b,0);let w=d.w0;
  for(let i=0;i<nc;i++){un.push(un[i]-dt*k[i]);u.push((un[i]+un[i+1])/2);wt.push(w*Math.exp(dt*u[i]/2));w*=Math.exp(dt*u[i]);}
  const speed=x=>-x*Math.sqrt(1-alpha*x*x-beta*x**4), m=nc+Math.max(8,Math.ceil(tail/dt));
  let x=1;
  for(let i=nc;i<m;i++){
    const a=speed(x),b=speed(x+dt*a/2),c=speed(x+dt*b/2),d=speed(x+dt*c);
    const y=x+dt*(a+2*b+2*c+d)/6,uu=speed(y)/y;
    k.push((un[i]-uu)/dt);un.push(uu);u.push((un[i]+uu)/2);wt.push(w*(x+y)/2);x=y;
  }
  return {k,u,wt,un,dt,x,m,nc};
}
function interp(row,phi) {
  const n=row.length,p=(phi/(2*Math.PI)+1)%1*n,j=Math.floor(p),t=p-j;
  const a=row[(j+n-1)%n],b=row[j],c=row[(j+1)%n],d=row[(j+2)%n];
  return b+.5*t*(c-a+t*(2*a-5*b+4*c-d+t*(3*(b-c)+d-a)));
}
function matrices(n,port,mode) {
  const e=2*n-1,o=4*n,Q=mx(o,n),P=mx(o,n-1),H=mx(n-1,o);
  const qa=vec(o),pa=vec(o),cos=vec(o),sin=vec(o);
  for(let a=0;a<o;a++){
    const phi=(a+.5)*Math.PI/o;const orient=phi+2*(port.directionShift||0)*Math.sin(phi),sign=mode==='orthogonal'?-1:1;cos[a]=sign*Math.cos(orient);sin[a]=sign*Math.sin(orient);
    qa[a]=interp(port.q,phi);pa[a]=interp(port.p,phi);
    for(let i=0;i<n;i++){
      Q[a][i]=1/n;
      for(let j=1;j<n;j++)Q[a][i]+=2/n*Math.cos(j*phi)*Math.cos(j*(i+.5)*Math.PI/n);
    }
    for(let i=0;i<n-1;i++)for(let j=1;j<n;j++)P[a][i]+=2/n*Math.sin(j*phi)*Math.sin(j*(i+1)*Math.PI/n);
    for(let j=2;j<=n;j++)H[j-2][a]=2/o*Math.cos(j*phi);
  }
  return {n,e,o,Q,P,H,qa,pa,cos,sin,kl:port.kPositive??.025,qref:Math.sqrt(1-port.u0**2)};
}
function boundary(m,x,lam,mode,jac) {
  const {n,e,o,Q,P,H,qa,pa,cos,sin}=m;
  const r=vec(n-1),J=jac?mx(n-1,e):null;
  const sums=vec(6);let max=0,minq=Infinity;
  for(let a=0;a<o;a++){
    let q=0,p=0;for(let j=0;j<n;j++)q+=Q[a][j]*x[j];
    for(let j=0;j<n-1;j++)p+=P[a][j]*x[n+j];
    minq=Math.min(minq,q);
    const s=(p*p+m.kl)/q,st=(pa[a]*pa[a]+m.kl)/qa[a],mu=(1-cos[a])/2;
    const d=mu*s+(1-mu)*q+sin[a]*p,dt=mu*st+(1-mu)*qa[a]+sin[a]*pa[a];
    const bb=-(s-q)*sin[a]/2-p*cos[a],bt=-(st-qa[a])*sin[a]/2-pa[a]*cos[a];
    sums[0]+=(d-dt)/o;sums[1]+=2*Math.cos((a+.5)*Math.PI/o)*(d-dt)/o;sums[2]+=(bb-bt)**2/o;
    sums[3]+=(q-qa[a])**2/o;sums[4]+=(p-pa[a])**2/o;sums[5]+=(q-qa[a])/o;
    max=Math.max(max,Math.abs(bb-bt));
    for(let i=0;i<n-1;i++){
      const pure=mode==="angular",phi=(a+.5)*Math.PI/o;
      const h=pure?2/o*Math.cos((i+1)*phi):H[i][a], res=pure?q-lam*qa[a]:d-lam*dt-(1-lam)*(mu*m.kl/m.qref+(1-mu)*m.qref);
      r[i]+=h*res;
      if(jac){
        const wq=pure?h:h*(1-mu-mu*s/q),wp=pure?0:h*(sin[a]+2*mu*p/q);
        for(let j=0;j<n;j++)J[i][j]+=wq*Q[a][j];
        for(let j=0;j<n-1;j++)J[i][n+j]+=wp*P[a][j];
      }
    }
  }
  return {r,J,minq,lo:[sums[0],sums[1]],mix:Math.sqrt(sums[2]),max,
          q:Math.sqrt(sums[3]),p:Math.sqrt(sums[4]),mean:sums[5]};
}
function slab(rad,m,i,x,y,jac) {
  const {n,e}=m,u=rad.u[i],k=rad.k[i],w=rad.wt[i],h=rad.dt;
  const fac=4*n/Math.PI,v=vec(e),s=vec(n),b=vec(n);
  for(let j=0;j<e;j++)v[j]=(x[j]+y[j])/2;
  let shape=0,minq=Infinity;
  const F=vec(e),d=jac?mx(e,e):null,ds=jac?mx(n,e):null;
  for(let j=0;j<n;j++){
    const p0=j?v[n+j-1]:0,p1=j<n-1?v[n+j]:0,pc=(p0+p1)/2;
    s[j]=(k+pc*pc)/v[j];b[j]=pc;minq=Math.min(minq,v[j]);
    shape=Math.max(shape,(s[j]+v[j]+Math.hypot(s[j]-v[j],2*pc))/(2*w));
    F[j]=fac*(p1-p0)+u*s[j];
    if(jac){
      ds[j][j]=-s[j]/v[j];
      if(j>0)ds[j][n+j-1]=pc/v[j];
      if(j<n-1)ds[j][n+j]=pc/v[j];
      for(let l=0;l<e;l++)d[j][l]=u*ds[j][l];
      if(j>0)d[j][n+j-1]-=fac;
      if(j<n-1)d[j][n+j]+=fac;
    }
  }
  for(let j=0;j<n-1;j++){
    F[n+j]=fac*(s[j+1]-s[j])-u*v[n+j];
    if(jac){
      for(let l=0;l<e;l++)d[n+j][l]=fac*(ds[j+1][l]-ds[j][l]);
      d[n+j][n+j]-=u;
    }
  }
  const r=Array.from(F,(a,j)=>y[j]-x[j]-h*a);
  return {r,d,shape,minq};
}
function elim(B,Y) {
  const n=B.length,c=Y[0].length;
  for(let i=0;i<n;i++){
    let p=i;
    for(let k=i+1;k<n;k++)if(Math.abs(B[k][i])>Math.abs(B[p][i]))p=k;
    if(Math.abs(B[p][i])<1e-14)throw Error("block rank loss");
    if(i!==p){[B[i],B[p]]=[B[p],B[i]];[Y[i],Y[p]]=[Y[p],Y[i]];}
    const bi=B[i],yi=Y[i];
    for(let k=i+1;k<n;k++){
      const bk=B[k],yk=Y[k],z=bk[i]/bi[i];if(z===0)continue;
      for(let l=i+1;l<n;l++)bk[l]-=z*bi[l];
      for(let l=0;l<c;l++)yk[l]-=z*yi[l];
    }
  }
  for(let i=n-1;i>=0;i--){
    const bi=B[i],yi=Y[i];
    for(let k=i+1;k<n;k++){
      const z=bi[k];if(z===0)continue;
      for(let l=0;l<c;l++)yi[l]-=z*Y[k][l];
    }
    for(let l=0;l<c;l++)yi[l]/=bi[i];
  }
  return Y;
}
function evaluate(rad,m,x,lam,mode,jac) {
  const {n,e}=m,h=rad.dt,M=rad.m;
  const bc=boundary(m,x[0],lam,mode,jac),rr=[...bc.r],sl=[];
  let size=norm(rr),peak=0,min=bc.minq;
  for(let i=0;i<M;i++){
    const s=slab(rad,m,i,x[i],x[i+1],jac);sl.push(s);
    size=Math.max(size,norm(s.r));min=Math.min(min,s.minq);peak=Math.max(peak,s.shape);
  }
  const top=Math.sqrt(1-rad.un[M]**2);
  for(let j=0;j<n;j++)size=Math.max(size,Math.abs(x[M][j]-top));
  if(!jac)return {size,min,peak,bc};
  const rows=[];
  for(let i=0;i<=M;i++){
    const B=mx(e,e),C=mx(e,e+1);
    if(i===0){
      for(let j=0;j<n-1;j++){B[j].set(bc.J[j]);C[j][e]=-bc.r[j];}
    }else{
      const old=sl[i-1],prev=rows[i-1];
      for(let j=0;j<n-1;j++){
        const z=old.d[n+j],bj=B[j],cj=C[j];
        cj[e]=-old.r[n+j];
        for(let l=0;l<e;l++)bj[l]=Number(n+j===l)-h*z[l]/2;
        for(let l=0;l<e;l++){
          const one=Number(n+j===l);
          const v=-one-h*z[l]/2;
          if(v===0)continue;
          for(let k=0;k<e;k++)bj[k]-=v*prev[l][k];
          cj[e]-=v*prev[l][e];
        }
      }
    }
    if(i===M){
      for(let j=0;j<n;j++){B[n-1+j][j]=1;C[n-1+j][e]=top-x[i][j];}
    }else{
      const next=sl[i];
      for(let j=0;j<n;j++){
        const bj=B[n-1+j],cj=C[n-1+j],z=next.d[j];cj[e]=-next.r[j];
        for(let l=0;l<e;l++){const term=-h*z[l]/2,id=Number(j===l);bj[l]=term-id;cj[l]=term+id;}
      }
    }
    rows.push(elim(B,C));
  }
  const dx=[];
  for(let i=M;i>=0;i--){
    const r=rows[i];dx[i]=vec(e);
    for(let j=0;j<e;j++){
      let v=r[j][e];if(i<M)for(let l=0;l<e;l++)v-=r[j][l]*dx[i+1][l];dx[i][j]=v;
    }
  }
  return {size,min,peak,bc,dx};
}
function solution(port,params,n,nc,tail,mode="direction",edge=false) {
  params=params||[2.2825243771163497,-0.012599232334899624,-2.629373543263175,-1.9122196464547287,-2.6901367093175095,0.8478493641136977,-2.2870431522177217,-2.5758819036760414,-2.8030806981879333,-2.535115213471465,-2.830313543676951,-1.6645393571159155];
  const rad=metric(port,nc,tail,params),m=matrices(n,port,mode);
  let x=Array.from(rad.un,u=>Float64Array.from({length:m.e},(_,j)=>j<n?Math.sqrt(1-u*u):0));
  let lam=0,step=.20,history=[];
  function tryStep(old,to){
    let z=old;
    for(let i=0;i<18;i++){
      const b=evaluate(rad,m,z,to,mode,true);
      if(b.size<2e-9)return [z,i,b.size];
      let dl=1;
      for(let t=0;t<z.length;t++)for(let j=0;j<n;j++)if(b.dx[t][j]<0)dl=Math.min(dl,-.8*z[t][j]/b.dx[t][j]);
      let next=null;
      while(dl>5e-7){
        const y=z.map((row,t)=>Float64Array.from(row,(v,j)=>v+dl*b.dx[t][j]));
        const r=evaluate(rad,m,y,to,mode,false);
        if(r.min>0&&r.size<b.size*(1-1e-5*dl)){next=y;break;}
        dl*=.5;
      }
      if(!next)return null;z=next;
    }
    return null;
  }
  const initial=tryStep(x,0);
  if(!initial)throw Error("radial start failed");
  x=initial[0];
  while(lam<1&&step>5e-4){
    const to=Math.min(1,lam+step);const obs=tryStep(x,to);
    history.push([to,obs?obs[1]:null]);if(!obs){step/=2;continue;}
    x=obs[0];lam=to;step=Math.min(.32,step*1.45);
  }
  const r=evaluate(rad,m,x,lam,mode,false);
  return {n,nc,tail,mode,achieved:lam,residual:r.size,minQ:r.min,maxShape:r.peak,
          physicalPRms:r.bc.p,physicalQRms:r.bc.q,meanQ:r.bc.mean,
          lowDirectional:r.bc.lo,mixedRms:r.bc.mix,mixedSup:r.bc.max,
          polarRadius:rad.x,history,...(edge?{qEdge:Array.from(x[0].slice(0,n)),pEdge:Array.from(x[0].slice(n))}:{})};
}

export {solution};
