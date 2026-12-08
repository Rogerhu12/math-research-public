'use strict';
// Finite-station GB shooting only: station K and maxKgamma are formal.
// Freeze one continuous metric and differentiate it independently before
// using its actual K(g); Cformal is not reconstructed-world curvature.
// D3-style polar Fourier tooling is not used. Input actual D2 native rows with
// old physical 6-jets of w as in the strong half-sphere producer. The first
// 2 angular entries are cos(2*j*q) with j=0 the angular mean.
const tau=2*Math.PI;
function basis(x,L,i){
  const z=2*x-1,u=x*(1-x),w=64*u**3,d=192*u*u*(1-2*x),e=384*u*((1-2*x)**2-u);
  let a=[1,0,0],b=[z,2,0];
  for(let k=2;k<=i;k++){const c=[z*b[0],2*b[0]+z*b[1],4*b[1]+z*b[2]].map((v,j)=>((2*k-1)*v-(k-1)*a[j])/k);a=b;b=c;}
  const p=i?b:[1,0,0];return [w*p[0],(d*p[0]+w*p[1])/L,(e*p[0]+2*d*p[1]+w*p[2])/L**2];
}
function make(raw,defs,stride=1){
  const Q=raw[0].xy.length,L=raw.at(-1).s-raw[0].s,chs=[];
  for(let j=0;j<Q;j+=stride){const q=tau*j/Q;chs.push(defs.map(([,i,k=0])=>[Math.cos(2*k*q),-2*k*Math.sin(2*k*q),-4*k*k*Math.cos(2*k*q)]));}
  const bs=raw.map(z=>defs.map(([,i])=>basis((z.s-raw[0].s)/L,L,i)));
  return function evalu(a,opt={}){
    const rows=[],N=chs.length,wt=tau/N,sub=opt.sub||2;
    for(let i=0;i<raw.length;i++){
      const t=raw[i],c=bs[i].map((v,k)=>v.map(y=>y*a[k])),pts=[];
      let logA=0,lder=0;
      for(let u=0;u<defs.length;u++)if(defs[u][0]==='A'){logA+=c[u][0];lder+=c[u][1];}
      const lapse=Math.exp(logA);
      for(let j=0,g=0;j<Q;j+=stride,g++){
        const x=t.xy[j];let w=x[0],ws=x[1],wq=x[2],wss=x[3],wsq=x[4],wqq=x[5];
        for(let u=0;u<defs.length;u++)if(defs[u][0]==='w'){
          const [b,d,e]=c[u],[v,p,q]=chs[g][u];w+=b*v;ws+=d*v;wq+=b*p;wss+=e*v;wsq+=d*p;wqq+=b*q;}
        const rho=Math.sqrt(2*w),rq=wq/rho;
        pts.push([rho,ws/rho,rq,(wqq-rq*rq)/rho,ws,wq,wss,wsq,wqq]);
      }
      rows.push({pts,lapse,lder,s:t.s});
    }
    function evalJ(i,f,r){
      const a=rows[i],b=rows[Math.min(i+1,rows.length-1)],A=a.lapse+f*(b.lapse-a.lapse);
      let I=0,J=0,V=0,min=1;
      for(let j=0;j<N;j++){
        const x=a.pts[j],y=b.pts[j],z=x[0]+f*(y[0]-x[0]),u=x[1]+f*(y[1]-x[1]),v=x[2]+f*(y[2]-x[2]),q=x[3]+f*(y[3]-x[3]),d=1-(u/A)**2-(v/r)**2;
        if(!(d>.00001&&r>.1))throw Error('lost physical support');const h=Math.sqrt(d),inv=wt/(A*h);
        min=Math.min(min,d);I+=inv;J+=inv*r*u*(q/(r*r-v*v)-1/z);V+=wt*A*r*h/(z*z);
      }
      return [I,J,V,min];
    }
    const trace=opt.trace?[]:undefined;
    const start=evalJ(0,0,raw[0].r),goal=evalJ(raw.length-1,0,raw.at(-1).r);
    let Y=[raw[0].r,-start[0]*raw[0].p-start[1]],res=[],pen=[],maxE=0,ss=0,peakC=0,minD=1,mxw=0,loc=null,kJump=0,maxKgamma=0;
    for(let i=0;i<raw.length;i++){
      const rr=rows[i],r=Y[0],A=rr.lapse,z=evalJ(i,0,r),rp=(-Y[1]-z[1])/z[0];
      minD=Math.min(minD,z[3]);
      let num=0,den=0;const p=[];
      for(const [rho,rs,rq,rqq,ws,wq,wss,wsq,wqq] of rr.pts){
        const d=1-(rs/A)**2-(rq/r)**2;
        const H=rho*rho*d,l=(wss-rr.lder*ws)/(A*A)-1,m=(wsq-rp*wq/r)/(A*r),n=wqq/(r*r)+rp*ws/(A*A*r)-1;
        const Z=l*n-m*m,ww=1/(rho*rho*d*Math.sqrt(d));
        num+=ww*Z;den+=ww*H;const C=(Math.abs((l+n)/2)+Math.hypot((l-n)/2,m))/Math.sqrt(H);
        peakC=Math.max(peakC,C);mxw=Math.max(mxw,rho);p.push([Z,H,C,d]);
      }
      const K=num/den;if(trace)trace.push({s:rr.s,r,p:rp,rpp:rp*rr.lder-A*A*r*K,A,logAprime:rr.lder,K});if(i===0||i===raw.length-1)kJump=Math.max(kJump,Math.abs(raw[i].K-K));
      for(let j=0;j<N;j++){const [Z,H,C,d]=p[j],e=Z-K*H;
        maxKgamma=Math.max(maxKgamma,Math.abs(e)/(d*d));
        res.push(e/Math.max(.02,d)**(opt.weightPower||0));ss+=e*e;if(Math.abs(e)>maxE){maxE=Math.abs(e);loc=[rr.s,tau*j/N];}
        if(opt.curvWeight)pen.push(opt.curvWeight*Math.max(0,C-(opt.Ccap||3.55)));
      }
      if(i===raw.length-1)break;
      const dt=(rows[i+1].s-rr.s)/sub;
      const add=(a,b,f)=>[a[0]+f*b[0],a[1]+f*b[1]];
      function rhs(f,y){const p=evalJ(i,f,y[0]);minD=Math.min(minD,p[3]);return [(-y[1]-p[1])/p[0],p[2]];}
      for(let k=0;k<sub;k++){
        const f=k/sub,v=.5/sub,a=rhs(f,Y),b=rhs(f+v,add(Y,a,dt/2)),c=rhs(f+v,add(Y,b,dt/2)),d=rhs(f+2*v,add(Y,c,dt));
        Y=Y.map((v,j)=>v+dt*(a[j]+2*b[j]+2*c[j]+d[j])/6);
      }
    }
    const count=res.length,dr=Y[0]-raw.at(-1).r,dS=Y[1]+goal[0]*raw.at(-1).p+goal[1],w=(opt.endWeight||10)*Math.sqrt(count);
    res.push(...pen,w*dr,w*dS/tau);
    let cost=0;for(const v of res)cost+=v*v/count;
    return {residual:res,trace,summary:{stationMeanCurvatureUsed:true,frozenMetricCurvatureVerified:false,count,dr,dS,minD,maxKgamma,KendJump:kJump,maxE,loc,rms:Math.sqrt(ss/count),Cformal:peakC,radiusDiameter:2*mxw,cost}};
  };
}
function fit(E,x,maxit=6,opt={}){
  let b=x.slice(),mu=opt.mu??.001,v=E(b,opt),history=[v.summary];
  for(let it=0;it<maxit;it++){
    const n=x.length,J=[],H=Array.from({length:n},()=>new Float64Array(n)),g=new Float64Array(n);
    for(let k=0;k<n;k++){
      const z=b.slice();z[k]+=opt.eps||.000002;const r=E(z,opt).residual;J.push(r.map((y,j)=>(y-v.residual[j])/(opt.eps||.000002)));
    }
    for(let i=0;i<n;i++)for(let j=0;j<=i;j++) {
      let h=0,d=0;for(let k=0;k<J[i].length;k++){h+=J[i][k]*J[j][k];if(j===0)d+=J[i][k]*v.residual[k];}
      H[i][j]=H[j][i]=h;if(j===0)g[i]=-d;
    }
    for(let i=0;i<n;i++)H[i][i]+=mu*(H[i][i]+.01);
    for(let i=0;i<n;i++)for(let k=i+1;k<n;k++){
      const a=H[k][i]/H[i][i];for(let j=i;j<n;j++)H[k][j]-=a*H[i][j];g[k]-=a*g[i];
    }
    for(let i=n-1;i>=0;i--){for(let j=i+1;j<n;j++)g[i]-=H[i][j]*g[j];g[i]/=H[i][i];}
    let took=false;
    for(const t of [1,.5,.25,.125,.0625,.03125,.015625]){
      const z=b.map((p,i)=>p+t*g[i]);let tmp;try{tmp=E(z,opt);}catch{continue;}
      if(tmp.summary.cost<v.summary.cost && tmp.summary.Cformal<=(opt.Cmax??Infinity) && tmp.summary.minD>=(opt.dmin??-Infinity)){
        b=z;v=tmp;history.push({...v.summary,step:t});mu=Math.max(.000001,mu*.7);took=true;break;
      }
    }
    if(!took){mu*=10;if(mu>100)break;}
  }
  return {coeff:b,history};
}

module.exports={basis,make,fit};
