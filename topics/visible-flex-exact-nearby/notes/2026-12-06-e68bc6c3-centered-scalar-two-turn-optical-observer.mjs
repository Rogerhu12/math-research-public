/**
 * Full-angle characteristic observations from one actual scalar trial.
 * The evaluator supplies B, W and the residual F on each polar ring.
 * A time window selects a connected negative component. Sampled signs
 * cannot certify the number of negative components of the full metric.
 */
export function scalarOptics(K, trial, {angles=128, parts=6, harmonics=32, phaseOnly=false, keepScalarJets=false,timeWindow=null,tableOnly=false}={}) {
  const ring=K.mesh(trial.data.gamma,trial.data.c).R, mode=3, L=2*Math.PI/mode, N=angles;
  const angle=Float64Array.from({length:N},(_,j)=>j*L/N);
  function source(row,t) {return row.at(t);}
  let origin=0, table=[];
  for(let i=0;i<ring.length;i++) {
    const row=ring[i], zero=source(row,0);
    let cuts=Array.from({length:parts+1},(_,j)=>j/parts);
    for(let j=0;j<parts;j++){
      let a=j/parts,b=(j+1)/parts,fa=source(row,a).k,fb=source(row,b).k;
      if(fa*fb<0){for(let h=0;h<46;h++){const m=(a+b)/2;if(source(row,m).k*fa>0)a=m;else b=m;}cuts.push((a+b)/2);}
    }
    cuts.sort((a,b)=>a-b);
    const adapted=[cuts[0]];
    function refine(a,b,depth){
      const ka=source(row,a).k,kb=source(row,b).k,km=source(row,(a+b)/2).k;
      const v=Math.max(Math.abs(ka-kb),4*Math.abs(km-(ka+kb)/2)),scale=Math.max(.00012,Math.min(Math.abs(ka),Math.abs(kb),Math.abs(km)));
      if(depth<11&&Math.min(ka,kb,km)<0&&v>.07*scale) {
        const h=(a+b)/2;refine(a,h,depth+1);refine(h,b,depth+1);
      } else adapted.push(b);
    }
    for(let j=1;j<cuts.length;j++)refine(cuts[j-1],cuts[j],0);
    let old=0,local=0;
    for(const t of adapted) {
      if(t>old)local+=(t-old)*(source(row,old).dt+4*source(row,(old+t)/2).dt+source(row,t).dt)/6;
      old=t;const met=source(row,t),k=Math.abs(met.k)<2e-11?0:met.k;
      if(k>0||(timeWindow&&(origin+local<timeWindow[0]||origin+local>timeWindow[1])))continue;
      if(table.length&&Math.abs(origin+local-table.at(-1).t)<1e-12)continue;
      const c=new Float64Array(N),iq=new Float64Array(N),H=new Float64Array(N),G=new Float64Array(N),hs=new Float64Array(N),ha=new Float64Array(N),qder=new Float64Array(N),pv=new Float64Array(N),pt=new Float64Array(N),bt=new Float64Array(N);
      const extra=keepScalarJets?{hh:new Float64Array(N),vaa0:new Float64Array(N),bs0:new Float64Array(N),baseF:new Float64Array(N)}:{};
      let minW=Infinity,maxF=0,maxB=-Infinity;
      const saved=trial.circle?trial.circle(i,t,N).fields:null;
      for(let j=0;j<N;j++){
        const f=saved?saved[j]:trial.at(i,t,angle[j]); if(f.vt!==undefined){const w2=met.w**2,ww=f.vt**2+f.va**2;hs[j]=(f.vt-(f.vt*f.vtt+f.va*f.vta)/w2+met.u*ww/w2)/f.W;ha[j]=(f.va-(f.vt*f.vta+f.va*f.vaa)/w2)/f.W;pv[j]=f.vt;pt[j]=f.vtt;bt[j]=f.Btt;}
        if(keepScalarJets){extra.hh[j]=f.v;extra.vaa0[j]=f.va;extra.bs0[j]=f.Bss;extra.baseF[j]=f.F;}
        c[j]=-f.Popt/f.Qopt;iq[j]=1/f.Qopt;H[j]=f.H;G[j]=f.G;
        minW=Math.min(minW,f.W);maxB=Math.max(maxB,f.Btt); maxF=Math.max(maxF,Math.abs(f.F));
        if(!(f.Qopt>0&&f.W>0&&Number.isFinite(f.G)))throw Error('undefined corrected scalar characteristics');
      }
      table.push({i,t:origin+local,k,w:met.w,u:met.u,c,iq,H,G,hs,ha,qder,pv,pt,bt,minW,maxB,maxF,...extra});
    }
    origin+=local;
  }
  return tableOnly?{table,angle}:fitScalarOpticalTable(table,N,harmonics,phaseOnly);
}

/** Recompute the full return after a radial metric perturbation on the same sampled time grid. */
export function fitScalarOpticalTable(table,angles,harmonics,phaseOnly=false) {
  const mode=3,L=2*Math.PI/mode,N=angles;
  const angle=Float64Array.from({length:N},(_,j)=>j*L/N),wrap=x=>x-L*Math.floor(x/L);
  const roots=table.map((v,i)=>v.k===0?i:-1).filter(j=>j>=0);
  if(roots.length!==2||roots[0]!==0||roots[1]!==table.length-1)throw Error('expected one negative band with two boundary roots '+roots);
  for(let i=0;i<table.length;i++){
    const r=table[i],j=Math.min(table.length-2,Math.max(1,i)),a=table[j-1],b=table[j],c=table[j+1],d=b.t-a.t,e=c.t-b.t;
    function slope(x,y,z){const m=((y-x)*e/d+(z-y)*d/e)/(d+e);return i===0?2*(y-x)/d-m:i===table.length-1?2*(z-y)/e-m:m;}
    r.dk=slope(a.k,b.k,c.k);r.dc=b.c.map((v,k)=>slope(a.c[k],v,c.c[k]));r.di=b.iq.map((v,k)=>slope(a.iq[k],v,c.iq[k]));
  }
  function periodic(values,x) {
    const z=wrap(x)*N/L,i=Math.floor(z),v=z-i;
    const at=k=>values[(i+k+N)%N];
    return at(0)+.5*v*(at(1)-at(-1)+v*(2*at(-1)-5*at(0)+4*at(1)-at(2)+v*(3*(at(0)-at(1))+at(2)-at(-1))));
  }
  function lifted(grid,values,x) {
    const lift=grid[0]+wrap(x-grid[0]);let lo=0,hi=N;
    while(lo+1<hi){const h=(lo+hi)>>1;if(grid[h]<=lift)lo=h;else hi=h;}
    let result=0;
    for(let d=-1;d<=2;d++){
      const j=lo+d,q=(j+N)%N,tj=grid[q]+Math.floor(j/N)*L;let wt=1;
      for(let e=-1;e<=2;e++)if(e!==d){const k=lo+e,z=grid[(k+N)%N]+Math.floor(k/N)*L;wt*=(lift-z)/(tj-z);}
      result+=wt*values[q];
    }
    return result;
  }
  function steps(f,fa,fb,sg){
    const T=fb.t-fa.t,ka=Math.sqrt(-fa.k),kb=Math.sqrt(-fb.k);
    const cm=Float64Array.from(fa.c,(v,j)=>(v+fb.c[j])/2+T*(fa.dc[j]-fb.dc[j])/8);
    const qm=Float64Array.from(fa.iq,(v,j)=>(v+fb.iq[j])/2+T*(fa.di[j]-fb.di[j])/8);
    const km=Math.sqrt(Math.max(0,-(fa.k+fb.k)/2-T*(fa.dk-fb.dk)/8));
    const one=(c,iq,r,pt)=>periodic(c,pt)-sg*r*periodic(iq,pt);
    return Float64Array.from(f,x=>{
      const a=one(fa.c,fa.iq,ka,x),b=one(cm,qm,km,x+T*a/2),c=one(cm,qm,km,x+T*b/2),d=one(fb.c,fb.iq,kb,x+T*c);
      return x+T*(a+2*b+2*c+d)/6;
    });
  }
  let p=angle.slice();
  for(let i=1;i<table.length;i++)p=steps(p,table[i-1],table[i],1);
  const g=Float64Array.from(angle,(v,j)=>v-(p[(N-j)%N]-angle[(N-j)%N]));
  const inv=Float64Array.from(angle,(v,j)=>v-g[j]);
  const ret=Float64Array.from(p,x=>x+lifted(g,inv,x));
  const H=harmonics,cols=H+1;
  let col=Array.from({length:cols},(_,j)=>Float64Array.from(angle,(x,i)=>j===H?-1:Math.sin((j+1)*mode*ret[i])-Math.sin((j+1)*mode*x)));
  let rhs=Float64Array.from(angle,(x,i)=>x-ret[i]),Q=[],R=col.map(()=>new Float64Array(cols));
  const dot=(a,b)=>a.reduce((v,x,j)=>v+x*b[j],0);
  for(let j=0;j<cols;j++){
    const z=col[j];
    for(let pass=0;pass<2;pass++)for(let k=0;k<j;k++){let t=dot(Q[k],z);R[k][j]+=t;for(let i=0;i<N;i++)z[i]-=t*Q[k][i];}
    const v=Math.sqrt(dot(z,z));R[j][j]=v;if(v<1e-12)throw Error('singular conjugacy fit');Q.push(z.map(x=>x/v));
  }
  const coeff=Float64Array.from(Q,q=>dot(q,rhs));
  for(let j=H;j>=0;j--){for(let i=j+1;i<cols;i++)coeff[j]-=R[j][i]*coeff[i];coeff[j]/=R[j][j];}
  const omega=coeff[H],T=-omega/2;
  function h(x,der=false){
    let v=der?1:x;for(let j=1;j<=H;j++)v+=der?j*mode*coeff[j-1]*Math.cos(j*mode*x):coeff[j-1]*Math.sin(j*mode*x);return v;
  }
  const h0=Float64Array.from(angle,x=>h(x)),off=Float64Array.from(angle,(v,j)=>v-p[j]);
  const h1=Float64Array.from(angle,x=>h(x+lifted(p,off,x))-T);
  const summary={cells:table.length,angles:N,harmonics:H,omega:omega/L,T,defect:Math.max(...ret.map((v,j)=>Math.abs(h(v)-h(angle[j])-omega))),
    hprime:[Math.min(...angle.map(x=>h(x,true))),Math.max(...angle.map(x=>h(x,true)))],rootw:[table[0].w,table.at(-1).w],
    minW:Math.min(...table.map(r=>r.minW)),maxB:Math.max(...table.map(r=>r.maxB)),maxF:Math.max(...table.map(r=>r.maxF))};
  if(phaseOnly)return summary;
  return {summary,table,h0,h1,angle,ret};
}

/** Evaluate the average subphase on both sides of a single corrected scalar band. */
export function phaseFromScalarOptics(optical, fractions=[.01,.003,.001],options={}) {
 const {table,angle,h0,h1,summary}=optical,N=angle.length,L=2*Math.PI/3,edge=(.75*summary.T)**(2/3);
 if((N&(N-1))!==0)throw Error('FFT length must be a power of two');
 function fft(r,i,inv=false){
   const n=r.length;
   for(let a=1,j=0;a<n;a++){
     let k=n>>1;for(;j&k;k>>=1)j^=k;j^=k;if(a<j){[r[a],r[j]]=[r[j],r[a]];[i[a],i[j]]=[i[j],i[a]];}
   }
   for(let k=2;k<=n;k*=2){
     const t=(inv?2:-2)*Math.PI/k,cr=Math.cos(t),si=Math.sin(t);
     for(let a=0;a<n;a+=k){let u=1,v=0;for(let p=0;p<k/2;p++){
       const j=a+p,h=j+k/2,x=r[h]*u-i[h]*v,y=i[h]*u+r[h]*v;
       r[h]=r[j]-x;i[h]=i[j]-y;r[j]+=x;i[j]+=y;let nu=u*cr-v*si;v=u*si+v*cr;u=nu;
     }}
   }
   if(inv)for(let a=0;a<n;a++){r[a]/=n;i[a]/=n;}
 }
 function dth(a,two=false){
   const r=Float64Array.from(a),i=new Float64Array(N);
   fft(r,i);
   for(let j=0;j<N;j++){const q=3*(j<=N/2?j:j-N);
     if(two){r[j]*=-q*q;i[j]*=-q*q;}else {const v=j===N/2?0:q,x=-v*i[j];i[j]=v*r[j];r[j]=x;}
   }
   fft(r,i,true);return r;
 }
 function interpPh(ph,values,k){
   const x=ph[0]+(angle[k]-ph[0]-L*Math.floor((angle[k]-ph[0])/L));
   let ll=0,rr=N;
   while(ll+1<rr){const j=(ll+rr)>>1;if(ph[j]<=x)ll=j;else rr=j;}
   let sum=0;
   for(let j=ll-1;j<=ll+2;j++){const xj=ph[(j+N)%N]+Math.floor(j/N)*L;let b=1;
     for(let z=ll-1;z<=ll+2;z++)if(z!==j){const xz=ph[(z+N)%N]+Math.floor(z/N)*L;b*=(x-xz)/(xj-xz);}
     sum+=b*values[(j+N)%N];
   }
   return sum;
 }
 function derivative(x,y,i){
   if(i===0)i=1;if(i===x.length-1)i=x.length-2;
   const a=x[i]-x[i-1],b=x[i+1]-x[i];
   return ((y[i]-y[i-1])*b/a+(y[i+1]-y[i])*a/b)/(a+b);
 }
 function half(side){
   const d=side?table.slice().reverse():table,sg=side?-1:1,r=d[0],t=d.map(v=>sg*(v.t-r.t)),q=d.map(v=>v.k);
   const kr=q.map((v,i)=>i?v/t[i]:0),ji=t.findIndex(x=>x>.00004),jj=t.findIndex(x=>x>.0001);
   const i1=Math.max(1,ji),i2=Math.max(i1+1,jj);
   const k1=(kr[i2]-kr[i1])/(t[i2]-t[i1]),k0=kr[i1]-k1*t[i1];kr[0]=k0;
   const h=side?h1:h0;let A=Float64Array.from(h,(x,j)=>x-angle[j]),B=new Float64Array(N);
   const hp=dth(A).map(x=>1+x),qpp=dth(r.pv,true),d0=r.iq.map(x=>Math.sqrt(-k0)*x),c0=r.c.map(x=>sg*x);
   const ps0=d0.map((x,j)=>(2/3)*x*hp[j]),A1=c0.map((x,j)=>-x*hp[j]),A1p=dth(A1),ps0p=dth(ps0);
   const d1=d0.map((v,j)=>{
     const Bp=(qpp[j]-r.k*r.pv[j]+r.u*r.pt[j]-2*r.u*r.w**2)/r.w**2-2*r.u*r.bt[j];
     const logQ=sg*(r.u+Bp/r.bt[j]-r.hs[j]);return v*(.5*k1/k0-logQ);
   });
   const ps1=d0.map((v,j)=>(2/5)*(v*A1p[j]+d1[j]*hp[j]-c0[j]*ps0p[j]));
   const l0=ps0.map((v,j)=>.25*Math.log(-k0)-.5*Math.log(r.w)-Math.log(r.H[j])-Math.log(1.5*v)/6),lp0=dth(l0);
   const lam=d0.map((v,j)=>(v*hp[j])**(2/3));
   const le=lam.map((v,j)=>(.25*k1/k0-.5*sg*r.u-sg*r.hs[j]-ps1[j]/(6*ps0[j])+c0[j]*lp0[j])/v);
   const pe=lam.map((v,j)=>r.G[j]*v/(k0*hp[j]**2));
   const l1=angle.map((_,j)=>interpPh(h,le,j)),p0=angle.map((_,j)=>interpPh(h,pe,j));
   const arr=[];let cmin=Infinity;
   for(let ii=1;ii<d.length;ii++){
     const x0=t[ii-1],x1=t[ii],z0=Math.sqrt(x0),z1=Math.sqrt(x1),r0=d[ii-1],r1=d[ii];
     const adv=Math.max(...r0.c.map((x,j)=>Math.abs(x)+Math.sqrt(-r0.k)*r0.iq[j]),...r1.c.map((x,j)=>Math.abs(x)+Math.sqrt(-r1.k)*r1.iq[j]));
     const ns=Math.max(1,Math.ceil((x1-x0)*N*3*adv/2.2)),dz=(z1-z0)/ns;
     const add=(a,b,t)=>a.map((x,j)=>x+t*b[j]);
     function step(z,a,b){
       const f=(z*z-x0)/(x1-x0),ap=dth(a).map(x=>1+x),bp=dth(b),m0=kr[ii-1]+f*(kr[ii]-kr[ii-1]),kd=z*Math.sqrt(Math.max(0,-m0)),da=new Float64Array(N),db=new Float64Array(N);
       for(let j=0;j<N;j++){const c=sg*(r0.c[j]+f*(r1.c[j]-r0.c[j])),e=kd*(r0.iq[j]+f*(r1.iq[j]-r0.iq[j])); da[j]=2*z*(-c*ap[j]+e*bp[j]);db[j]=2*z*(-c*bp[j]+e*ap[j]);}return [da,db];
     }
     for(let j=0;j<ns;j++){
       const z=z0+j*dz,[a1,b1]=step(z,A,B),[a2,b2]=step(z+dz/2,add(A,a1,dz/2),add(B,b1,dz/2)),
       [a3,b3]=step(z+dz/2,add(A,a2,dz/2),add(B,b2,dz/2)),[a4,b4]=step(z+dz,add(A,a3,dz),add(B,b3,dz));
       for(let p=0;p<N;p++){A[p]+=dz/6*(a1[p]+2*a2[p]+2*a3[p]+a4[p]);B[p]+=dz/6*(b1[p]+2*b2[p]+2*b3[p]+b4[p]);}
     }
     const ap=dth(A).map(x=>1+x),bp=dth(B),X=new Float64Array(N),LX=X.slice(),LP=X.slice(),V=X.slice(),ph=angle.map((v,j)=>v+A[j]);
     for(let j=0;j<N;j++){
       const c=sg*r1.c[j],e=Math.sqrt(-r1.k)*r1.iq[j],bs=-c*bp[j]+e*ap[j],as=-c*ap[j]+e*bp[j],x=(1.5*B[j])**(2/3);
       X[j]=x;const xs=bs/Math.sqrt(x),xa=bp[j]/Math.sqrt(x),J=e*(ap[j]**2-bp[j]**2)/Math.sqrt(x);
       cmin=Math.min(cmin,ap[j]-Math.abs(bp[j]));if(!(x>0&&J>0))throw Error('singular computed angular characteristic coordinates');
       const ls=.25*derivative(t,kr,ii)/kr[ii]-.5*sg*r1.u-sg*r1.hs[j]-(bs/B[j]-1.5/x1)/6,la=-r1.ha[j]-bp[j]/(6*B[j]);
       LX[j]=(ls*ap[j]-la*as)/J;LP[j]=(xs*la-xa*ls)/J;V[j]=r1.G[j]*(x/r1.k)/(ap[j]**2-bp[j]**2);
     }
     arr.push([X,LX,LP,V].map(v=>angle.map((_,j)=>interpPh(ph,v,j))));
     if(Math.min(...X)>edge*1.05)break;
   }
   const vals=[];
   for(const frac of fractions){
     let total=[0,0,0,0];
     for(let j=0;j<N;j++){
       const lo=edge*frac,pts=[];let prev=null;
       for(const rr of arr){
         const p=rr.map(v=>v[j]);if(prev&&p[0]>prev[0]){
           if(prev[0]<=lo&&p[0]>lo){const a=(lo-prev[0])/(p[0]-prev[0]);pts.push(p.map((v,k)=>prev[k]+a*(v-prev[k])));}
           if(p[0]>=edge&&prev[0]<edge){const a=(edge-prev[0])/(p[0]-prev[0]);pts.push(p.map((v,k)=>prev[k]+a*(v-prev[k])));break;}
           if(p[0]>lo&&p[0]<edge)pts.push(p);
         }
         prev=p;
       }
       if(pts.length<3||Math.abs(pts[0][0]-lo)>1e-8)throw Error('insufficient turning quadrature');
       function terms(p){return [-(p[1]-l1[j])/p[0],-2*p[1]**2,2*p[0]*p[2]**2,2*p[3]];}
       const y0=Math.sqrt(lo),first=terms(pts[0]),last=pts.at(-1);
       const ts=[(l1[j]-last[1])/Math.sqrt(edge)+first[0]*y0,-2*l1[j]**2*y0,first[2]*y0/3,2*y0*(2*p0[j]+pts[0][3])/3];
       for(let k=1;k<pts.length;k++){const z=(Math.sqrt(pts[k][0])-Math.sqrt(pts[k-1][0]))/2,a=terms(pts[k-1]),b=terms(pts[k]);for(let v=0;v<4;v++)ts[v]+=z*(a[v]+b[v]);}
       for(let v=0;v<4;v++)total[v]+=ts[v]/N;
     }
     vals.push(total);
   }

   const steps=options.radialSamples??Math.max(80,Math.floor(N*1.25)), zbeg=Math.sqrt(edge*(options.firstFraction??.002)), zend=Math.sqrt(edge*(options.lastFraction??.997));
   const zs=Array.from({length:steps+1},(_,i)=>zbeg+(zend-zbeg)*i/steps), xs=zs.map(z=>z*z);
   const fields=xs.map(()=>[new Float64Array(N),new Float64Array(N),new Float64Array(N)]);
   for(let j=0;j<N;j++){
     let k=0;
     for(let i=0;i<=steps;i++){const x=xs[i];while(k+1<arr.length-1&&arr[k+1][0][j]<x)k++;
       const f=(x-arr[k][0][j])/(arr[k+1][0][j]-arr[k][0][j]);
       for(let h=0;h<3;h++)fields[i][h][j]=arr[k][h+1][j]+f*(arr[k+1][h+1][j]-arr[k][h+1][j]);
     }
   }
   if(options.onAirySlices)options.onAirySlices({side,edge,x:xs,field:fields,trace:{l1,p0},angles:angle});
   const ledger=[];let peak=[0,0],last=null,sums=[0,0,0,0,0];
   for(let i=1;i<steps;i++){
     const d=fields[i],pp=dth(d[1]),a=xs[i]-xs[i-1],b=xs[i+1]-xs[i];const vr=new Float64Array(N),vi=new Float64Array(N);
     for(let j=0;j<N;j++){
       const lxx=((d[0][j]-fields[i-1][0][j])*b/a+(fields[i+1][0][j]-d[0][j])*a/b)/(a+b);
       vr[j]=-lxx-d[0][j]**2+xs[i]*(pp[j]+d[1][j]**2)+d[2][j];
     }
     fft(vr,vi);
     let s0=Math.abs(vr[0])/N,u0=0,u1=0,u2=0,head=0;
     for(let j=1;j<N;j++){const m=3*Math.min(j,N-j),v=Math.hypot(vr[j],vi[j])/N;
       u0+=v;u1+=v*(1+m)**.5;u2+=v*(1+m)**1.5;if(m<=18)head+=v;
     }
     const row=[s0,u0,u1,u2,head],wgt=2*(zend-zbeg)/steps;
     if(last)for(let j=0;j<5;j++)sums[j]+=wgt*(row[j]+last[j])/2;
     if(u0>peak[0])peak=[u0,xs[i]/edge];last=row;
   }
   return {sampledCosts:sums,sampledOffPeak:peak,vals,rootSlope:k0,rootLogDerivative:[Math.min(...le),Math.max(...le)],minLabelDerivative:cmin};
 }
 if(options.side===0||options.side===1)return half(options.side);
 const a=half(0),b=half(1),sum=v=>v.reduce((x,y)=>x+y,0);
 return {optics:summary,left:a,right:b,phase:fractions.map((frac,i)=>({frac,b:-(.5*(sum(a.vals[i])+sum(b.vals[i]))-5/(18*summary.T))/(3*Math.PI)}))};
}

/** Integrated coefficients in the physical conformal time; floating samples. */
export function centralTransportCosts(optical, trims=[.01,.02,.04,.08]) {
  const {table,angle}=optical, N=angle.length, spacing=2*Math.PI/(3*N);
  function rowCost(row) {
    const sqrt=Math.sqrt(-row.k), radial=.25*row.dk/row.k-.5*row.u;
    const cmax=[0,0], speedSlope=[0,0], cross=[0,0];
    let Vfac=0,hInv=0;
    for(let j=0;j<N;j++){
      const jm=(j+N-1)%N,jp=(j+1)%N, H=row.H[j], h=sqrt/(row.w*H*H);
      const v=row.G[j]/(row.w**4*H*row.bt[j]);
      Vfac=Math.max(Vfac,Math.abs(row.w**2*v)/Math.sqrt(h));hInv=Math.max(hInv,1/Math.sqrt(h));
      for(let b=0;b<2;b++){
        const s=2*b-1,c=row.c[j]+s*sqrt*row.iq[j],cL=row.c[jm]+s*sqrt*row.iq[jm],cR=row.c[jp]+s*sqrt*row.iq[jp];
        cmax[b]=Math.max(cmax[b],Math.abs(c));
        speedSlope[b]=Math.max(speedSlope[b],Math.abs(cR-cL)/(2*spacing));
        cross[b]=Math.max(cross[b],Math.abs(radial-row.hs[j]-c*row.ha[j]));
      }
    }
    return [Math.abs(radial),Math.max(...cross),Math.max(...speedSlope)/2,Vfac*hInv,Math.max(...cmax)];
  }
  return trims.map(trim=>{
    const start=table[0].t+trim,end=table.at(-1).t-trim;
    const rows=table.filter(row=>row.t>=start&&row.t<=end);
    let costs=[0,0,0,0,0],last=null;
    for(const row of rows){const values=rowCost(row);if(last)for(let j=0;j<costs.length;j++)costs[j]+=(row.t-last.t)*(values[j]+last.values[j])/2;last={t:row.t,values};}
    return {trim,time:[rows[0].t,rows.at(-1).t],w:[rows[0].w,rows.at(-1).w],costs};
  });
}

if (typeof process !== 'undefined' && process.argv[1]) {
  const {pathToFileURL} = await import('node:url');
  if (import.meta.url === pathToFileURL(process.argv[1]).href) {
    const {readFile} = await import('node:fs/promises');
    const {createSmoothKernel} = await import('./2026-12-06-e68bc6c3-amplitude-smooth-turning-pair-kernel.mjs');
    const {makeFrozenScalarTrial} = await import('./2026-12-06-e68bc6c3-frozen-scalar-fourier-quintic-evaluator.mjs');
    const input=JSON.parse(await readFile(new URL('./2026-12-06-e68bc6c3-frozen-threefold-scalar-32-input.json',import.meta.url),'utf8'));
    const angles=Number(process.argv[2]||128), parts=Number(process.argv[3]||(angles===128?8:12));
    const K=createSmoothKernel(3), T=makeFrozenScalarTrial(K,input);
    const observation=scalarOptics(K,T,{angles,parts,harmonics:angles/4});
    const fractions=angles===128?[.012,.004,.0015,.0008]:[.002,.0008,.00025];
    const phase=phaseFromScalarOptics(observation,fractions);
    console.log(JSON.stringify({phase,physical:centralTransportCosts(observation)},null,2));
  }
}
