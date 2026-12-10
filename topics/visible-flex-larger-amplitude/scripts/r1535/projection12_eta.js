function fourMarkFullEtaContinuation(cfg) {
  const rho = 0.4, eps = 0.005, tau = 2*Math.PI, sqrt2 = Math.sqrt(2);
  const {nq,nv} = cfg, count = nq*nv, dofs = 3*count;
  const pinned = new Uint8Array(count);
  for (const iq of [0,nq/2]) for (const iv of [0,nv/2]) pinned[iq*nv+iv] = 1;
  const free = [];
  for (let i=0;i<dofs;i++) if (!pinned[Math.floor(i/3)]) free.push(i);
  const nf = free.length;

  function cardinal(n,x,j) {
    const v=x-tau*j/n, k=n/2;
    let value=1+Math.cos(k*v), first=-k*Math.sin(k*v);
    for(let a=1;a<k;a++){value+=2*Math.cos(a*v);first-=2*a*Math.sin(a*v);}
    return [value/n,first/n];
  }
  const alphaStar=Math.acos(4/17), shapeA=1-Math.cos(alphaStar), n=1024;
  let cn=1;
  const fourier=new Float64Array(n+1);fourier[0]=1;
  for(let j=1;j<=n;j++){
    cn*=(2*j-1)/(2*j);
    fourier[j]=fourier[j-1]*(n-j+1)/(n+j);
  }
  const k=1/((2*n+1)*cn), rs=(.73-k)/(1-k), gamma=shapeA*(1-rs);
  const W0=u=>Math.sqrt(1+.0001*Math.cos(2*u)**2);
  const nodes=[-.8611363115940526,-.3399810435848563,.3399810435848563,.8611363115940526];
  const weights=[.34785484513745385,.6521451548625461,.6521451548625461,.34785484513745385];
  function integral(fn,end,pieces){
    let sum=0;
    const delta=end/pieces;
    for(let i=0;i<pieces;i++)for(let j=0;j<4;j++){
      sum+=weights[j]*fn((i+.5+.5*nodes[j])*delta);
    }
    return sum*delta/2;
  }
  function S0(u){return integral(W0,u,32);}
  const L=S0(tau), sPrime=L/tau;
  function initialU(s){
    let u=s/sPrime;
    for(let k=0;k<5;k++)u-=(S0(u)-s)/W0(u);
    return u;
  }
  function planarU(th){
    const c=Math.cos(2*th),si=Math.sin(2*th);
    let x=1,y=0,sum=0;
    for(let j=1;j<=n;j++){
      const nx=x*c-y*si;
      y=x*si+y*c;x=nx;sum+=fourier[j]*y/j;
    }
    return th+gamma*sum;
  }
  function radius(th){return 1-gamma+gamma*Math.cos(th)**(2*n)/cn;}
  function inversePlanarU(u){
    let lo=0,hi=tau;
    for(let j=0;j<53;j++){const mid=(lo+hi)/2;if(planarU(mid)<u)lo=mid;else hi=mid;}
    return (lo+hi)/2;
  }
  const stations=new Map(),shift=Math.PI/4,shiftS=S0(shift);
  function station(q){
    if(stations.has(q))return stations.get(q);
    const s=sPrime*q, u0=initialU(s),u=initialU(s+shiftS)-shift;
    const th=inversePlanarU(u),first=1/radius(th);
    const h=-.01*Math.sin(2*u),hu=-.02*Math.cos(2*u),W=Math.hypot(1,h);
    const h0=.01*Math.cos(2*u0),hu0=-.02*Math.sin(2*u0),Winit=Math.hypot(1,h0);
    const P0=.5*Math.asin(.01*Math.sin(2*u0)/Math.sqrt(1.0001));
    const P=integral(t=>{
      const v=planarU(t),z=-.01*Math.sin(2*v);return z/Math.hypot(1,z);
    },th,Math.max(1,Math.ceil(th*cfg.bishopCells/tau)));
    const st={th,first,h,hu,W,h0,hu0,Winit,P0,P};
    stations.set(q,st);return st;
  }
  let eta=0;
  function reference(q,v){
    const z=station(q),co=Math.cos(z.th),si=Math.sin(z.th);
    const c=Math.cos(v+alphaStar-z.P),sn=Math.sin(v+alphaStar-z.P);
    const H=1-rho*(z.first*c/z.W**2+z.hu*sn/z.W**3);
    const H0=1-rho*(Math.cos(v-z.P0)/z.Winit**2+z.hu0*Math.sin(v-z.P0)/z.Winit**3);
    const factor=H/H0;
    return {A:[-factor*si/z.W,factor*co/z.W,factor*z.h/z.W],
      B:[co*sn+z.h*si*c/z.W,si*sn-z.h*co*c/z.W,c/z.W],scaleQ:sPrime*H0,H:H0,Hstar:H};
  }
  function grid(Q,V,offQ,offV) {
    const gs=[];
    for(let i=0;i<Q;i++) for(let j=0;j<V;j++) {
      const q=tau*(i+offQ)/Q, v=tau*(j+offV)/V;
      const ref=reference(q,v), bq=[], bv=[];
      for(let a=0;a<nq;a++) bq.push(cardinal(nq,q,a));
      for(let b=0;b<nv;b++) bv.push(cardinal(nv,v,b));
      const dq=new Float64Array(count), dv=new Float64Array(count);
      for(let a=0;a<nq;a++) for(let b=0;b<nv;b++) {
        const z=a*nv+b;
        dq[z]=bq[a][1]*bv[b][0]/ref.scaleQ;
        dv[z]=bq[a][0]*bv[b][1]/rho;
      }
      gs.push({dq,dv,A:ref.A,B:ref.B,H:ref.H,Hstar:ref.Hstar,v});
    }
    gs.Q=Q;gs.V=V;return gs;
  }
  const train=grid(...cfg.training), audit=grid(...cfg.audit), fine=grid(39,107,.43,.27);
  function evaluate(U,gs,linearize) {
    const nLow=2*cfg.mode+1, countRows=2*gs.length+gs.Q*nLow;
    const J=linearize?new Float64Array(countRows*nf):null;
    const f=new Float64Array(countRows);
    let sumFull=0,peak=0,transPeak=0,mixedPeak=0,speedPeak=0,projectPeak=0;
    for(let k=0;k<gs.length;k++) {
      const g=gs[k],A=g.A.slice(),B=g.B.slice(),iq=Math.floor(k/gs.V);
      for(let j=0;j<count;j++)for(let c=0;c<3;c++){
        const value=U[j*3+c];A[c]+=g.dq[j]*value;B[c]+=g.dv[j]*value;
      }
      const normA=Math.hypot(A[0],A[1],A[2]);
      const aa=normA*normA-1,bb=dot(B,B)-1,ab=dot(A,B);
      const hh=normA*g.H-((1-eta)*g.Hstar+eta*g.H);
      sumFull+=aa*aa+2*ab*ab+bb*bb;
      peak=Math.max(peak,(Math.abs(aa+bb)+Math.hypot(aa-bb,2*ab))/2);
      transPeak=Math.max(transPeak,Math.abs(bb));mixedPeak=Math.max(mixedPeak,Math.abs(ab));
      speedPeak=Math.max(speedPeak,Math.abs(hh));
      f[2*k]=sqrt2*ab;f[2*k+1]=bb;
      const first=2*gs.length+iq*nLow;
      const coeff=[1];
      for(let l=1;l<=cfg.mode;l++)coeff.push(sqrt2*Math.cos(l*g.v),sqrt2*Math.sin(l*g.v));
      // Normalized Fourier coefficients repeated in L2 with the same weight as a full row.
      for(let b=0;b<nLow;b++)f[first+b]+=hh*coeff[b]/Math.sqrt(gs.V);
      if(linearize)for(let l=0;l<nf;l++){
        const idx=free[l],j=Math.floor(idx/3),c=idx%3;
        J[(2*k)*nf+l]=sqrt2*(B[c]*g.dq[j]+A[c]*g.dv[j]);
        J[(2*k+1)*nf+l]=2*B[c]*g.dv[j];
        const grad=g.H*A[c]*g.dq[j]/normA/Math.sqrt(gs.V);
        for(let b=0;b<nLow;b++)J[(first+b)*nf+l]+=coeff[b]*grad;
      }
    }
    for(let k=2*gs.length;k<f.length;k++)projectPeak=Math.max(projectPeak,Math.abs(f[k])/Math.sqrt(gs.V));
    let maxProjectL2=0;
    for (let iq=0;iq<gs.Q;iq++) {
      const first=2*gs.length+iq*nLow;
      let sumSquares=0;
      for (let b=0;b<nLow;b++) sumSquares+=f[first+b]*f[first+b];
      maxProjectL2=Math.max(maxProjectL2,Math.sqrt(sumSquares/gs.V));
    }
    const sum=dot(f,f);
    return {sum,maxProjectL2,peak,rms:Math.sqrt(sum/gs.length),fullRms:Math.sqrt(sumFull/gs.length),transPeak,mixedPeak,speedPeak,projectPeak,J,f};
  }
  function dot(a,b){let z=0;for(let i=0;i<a.length;i++)z+=a[i]*b[i];return z;}
  function step(J,f,damping) {
    const rows=f.length,diag=new Float64Array(nf),rhs=new Float64Array(nf);
    function transpose(a){
      const b=new Float64Array(nf);
      for(let i=0;i<rows;i++){
        const off=i*nf, v=a[i];
        for(let j=0;j<nf;j++)b[j]+=J[off+j]*v;
      }
      return b;
    }
    for(let i=0;i<rows;i++){
      const o=i*nf;
      for(let j=0;j<nf;j++){
        const v=J[o+j];diag[j]+=v*v;rhs[j]-=v*f[i];
      }
    }
    const d=new Float64Array(nf),r=rhs.slice(),z=new Float64Array(nf);
    let p;
    for(let i=0;i<nf;i++)z[i]=r[i]/(diag[i]*(1+damping)+1e-14);
    p=z.slice();let rz=dot(r,z),start=rz;
    for(let it=0;it<cfg.cg && rz>start*1e-16;it++){
      const w=new Float64Array(rows);
      for(let i=0;i<rows;i++){let u=0,off=i*nf;for(let j=0;j<nf;j++)u+=J[off+j]*p[j];w[i]=u;}
      const ap=transpose(w);
      for(let j=0;j<nf;j++)ap[j]+=damping*diag[j]*p[j];
      const den=dot(p,ap);
      if(!(den>0))break;
      const alpha=rz/den;
      for(let j=0;j<nf;j++){
        d[j]+=alpha*p[j];r[j]-=alpha*ap[j];z[j]=r[j]/(diag[j]*(1+damping)+1e-14);
      }
      const next=dot(r,z),beta=next/rz;
      for(let j=0;j<nf;j++)p[j]=z[j]+beta*p[j];
      rz=next;
    }
    return d;
  }
  let U=new Float64Array(dofs),prevEta=0;
  const rows=[],words=[];
  function receipt(stage,accepted,rejected) {
    const a=evaluate(U,train,false),b=evaluate(U,audit,false),c=evaluate(U,fine,false);
    rows.push({eta:stage,trainObjective:a.rms,auditObjective:b.rms,auditPeak:b.peak,
      auditRms:b.fullRms,trans:b.transPeak,mixed:b.mixedPeak,speed:b.speedPeak,maxFourierCoefficient:b.projectPeak,trainProjL2:a.maxProjectL2,auditProjL2:b.maxProjectL2,
      fineProjL2:c.maxProjectL2,fineGramPeak:c.peak,accepted,rejected});
    words.push(Array.from(U));
  }
  receipt(0,0,0);
  for(eta of cfg.etas) {
    if(prevEta>0)for(let j=0;j<dofs;j++)U[j]*=eta/prevEta;
    let damping=cfg.damping,accepted=0,rejected=0;
    for(let it=0;it<cfg.iter;it++){
      const data=evaluate(U,train,true), du=step(data.J,data.f,damping);
      let improved=false;
      for(let back=0;back<cfg.back;back++){
        const trial=U.slice(), scale=2**(-back);
        for(let j=0;j<nf;j++)trial[free[j]]+=scale*du[j];
        const next=evaluate(trial,train,false);
        if(next.sum<data.sum*(1-1e-13)){
          U=trial;damping=Math.max(1e-9,damping*.5);accepted++;improved=true;break;
        }
      }
      if(!improved){rejected++;damping=Math.min(10,damping*8);}
    }
    receipt(eta,accepted,rejected);prevEta=eta;
  }
  return {rows,words};
}

const cfg={nq:8,nv:12,mode:12,bishopCells:512,training:[15,29,.17,.31],audit:[39,53,.43,.27],cg:35,iter:10,back:7,damping:.0005,etas:[.005,.015,.04,.08,.16,.30,.50,.70,.85,1]};
const out=fourMarkFullEtaContinuation(cfg);
process.stdout.write(JSON.stringify(out.rows)+"\n");
if(process.argv[2])require("node:fs").writeFileSync(process.argv[2],JSON.stringify(out.words));
