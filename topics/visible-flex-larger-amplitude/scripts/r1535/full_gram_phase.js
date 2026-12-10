function fourMarkContinuation(cfg) {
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
  function reference(q,v) {
    const co=Math.cos(q), si=Math.sin(q), h=.01*Math.cos(2*q), hp=-.02*Math.sin(2*q);
    const W=Math.sqrt(1+h*h), P=.5*Math.asin(.01*Math.sin(2*q)/Math.sqrt(1.0001));
    const c=Math.cos(v-P),s=Math.sin(v-P);
    const H=1-rho*(c/(W*W)+hp*s/(W*W*W));
    // Unit directions in the initial metric, using the exact Bishop frame.
    const A=[-si/W,co/W,h/W];
    const B=[co*s+h*si*c/W,si*s-h*co*c/W,c/W];
    return {A,B,scaleQ:W*H};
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
      gs.push({dq,dv,A:ref.A,B:ref.B});
    }
    return gs;
  }
  const train=grid(...cfg.training), audit=grid(...cfg.audit);
  function evaluate(U,gs,linearize) {
    const J=linearize?new Float64Array(3*gs.length*nf):null;
    const f=linearize?new Float64Array(3*gs.length):null;
    let sum=0,peak=0;
    for(let k=0;k<gs.length;k++) {
      const g=gs[k], A=g.A.slice(), B=g.B.slice();
      for(let j=0;j<count;j++) for(let c=0;c<3;c++){
        const value=U[3*j+c];
        A[c]+=g.dq[j]*value;
        B[c]+=g.dv[j]*value;
      }
      const aa=A[0]*A[0]+A[1]*A[1]+A[2]*A[2]-1;
      const bb=B[0]*B[0]+B[1]*B[1]+B[2]*B[2]-1;
      const ab=A[0]*B[0]+A[1]*B[1]+A[2]*B[2];
      sum+=aa*aa+bb*bb+2*ab*ab;
      peak=Math.max(peak, (Math.abs(aa+bb)+Math.hypot(aa-bb,2*ab))/2);
      if(linearize) {
        const row=3*k;
        f[row]=aa;f[row+1]=sqrt2*ab;f[row+2]=bb;
        for(let l=0;l<nf;l++){
          const idx=free[l], j=Math.floor(idx/3), c=idx%3;
          J[row*nf+l]=2*A[c]*g.dq[j];
          J[(row+1)*nf+l]=sqrt2*(B[c]*g.dq[j]+A[c]*g.dv[j]);
          J[(row+2)*nf+l]=2*B[c]*g.dv[j];
        }
      }
    }
    return {sum,peak,rms:Math.sqrt(sum/gs.length),J,f};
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
  function hard(U,alpha) {
    const x=1-Math.cos(alpha), u=rho*Math.sin(alpha);
    for(const iq of [0,nq/2]) for(const iv of [0,nv/2]){
      const sg=iq===0?1:-1,dl=iv===0?1:-1,j=3*(iq*nv+iv);
      U[j]=sg*(-.27+dl*rho)*x;U[j+1]=0;U[j+2]=dl*u;
    }
  }
  let U=new Float64Array(dofs),prevAlpha=0;
  const rows=[],words=[];
  for(const alpha of cfg.alphas) {
    if(prevAlpha>0) for(let j=0;j<dofs;j++)U[j]*=alpha/prevAlpha;
    hard(U,alpha);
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
    const a=evaluate(U,train,false),b=evaluate(U,audit,false);
    rows.push({alpha,trainPeak:a.peak,trainRms:a.rms,auditPeak:b.peak,auditRms:b.rms,accepted,rejected});
    words.push(Array.from(U));prevAlpha=alpha;
  }
  return {rows,words};
}

const cfg={nq:8,nv:8,training:[15,15,.17,.31],audit:[39,41,.43,.27],cg:45,iter:12,back:7,damping:.0005,alphas:[.025,.05,.1,.2,.35,.55,.8,1.05,1.2,Math.acos(4/17)]};
const out=fourMarkContinuation(cfg);
process.stdout.write(JSON.stringify(out.rows)+"\n");
if(process.argv[2])require("node:fs").writeFileSync(process.argv[2],JSON.stringify(out.words));
