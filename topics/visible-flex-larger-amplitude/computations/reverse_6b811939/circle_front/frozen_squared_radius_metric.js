'use strict';
const {basis}=require('./squared_radius_gauss_band');
const tau=2*Math.PI;
function horner(c,x){let a=0,b=0,d=0;for(let k=c.length-1;k>=0;k--){d=x*d+2*b;b=x*b+a;a=x*a+c[k];}return [a,b,d];}
function smooth(t){
  if(t<=0)return [0,0,0];if(t>=1)return [1,0,0];
  return horner([0,0,0,10,-15,6],t);
}
function product(a,b){return [a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]];}
function freeze(trace,defs,a,flat=.012,width=.045) {
  const t0=trace[0].s,t1=trace.at(-1).s,L=t1-t0;
  return old=>{
    const t=old.s,r0=[old.r,old.p,-old.r*old.K];
    if(t<=t0+flat||t>=t1-flat)return {r:old.r,rp:old.p,A:1,logAp:0,K:old.K};
    let lo=0,hi=trace.length-1;
    while(hi-lo>1){const k=(lo+hi)>>1;if(trace[k].s<=t)lo=k;else hi=k;}
    const p=trace[lo],z=trace[hi],dt=z.s-p.s,x=(t-p.s)/dt;
    const H=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5]];
    let radial=[0,0,0];
    for(let l=0;l<3;l++){
      const A=horner(H[l],x),B=horner(H[l],1-x);
      for(let j=0;j<=2;j++)radial[j]+=dt**(l-j)*(A[j]*[p.r,p.p,p.rpp][l]+(-1)**(l+j)*B[j]*[z.r,z.p,z.rpp][l]);
    }
    const l=smooth((t-t0-flat)/width).map((x,i)=>x/width**i);
    const r=smooth((t1-flat-t)/width).map((x,i)=>x/(-width)**i),chi=product(l,r);
    const mix=product(chi,radial.map((u,k)=>u-r0[k])).map((u,k)=>u+r0[k]);
    const ell=[0,0,0];
    for(let k=0;k<defs.length;k++)if(defs[k][0]==='A'){
      const z=basis((t-t0)/L,L,defs[k][1]);for(let j=0;j<3;j++)ell[j]+=a[k]*z[j];
    }
    const v=product(chi,ell),A=Math.exp(v[0]);
    return {r:mix[0],rp:mix[1],A,logAp:v[1],K:-(mix[2]-v[1]*mix[1])/(A*A*mix[0])};
  };
}
function correction(rad,q,j){
  const k=2*j,c=Math.cos(k*q),d=-k*Math.sin(k*q),e=-k*k*c;
  return [rad[0]*c,rad[1]*c,rad[0]*d,rad[2]*c,rad[1]*d,rad[0]*e];
}
function problem(raw,metric,seed,defs0,nr,nj,skip=1){
  const t0=seed[0].s,t1=seed.at(-1).s,L=t1-t0,points=[],defs=[];
  for(let i=0;i<nr;i++)for(let j=0;j<=nj;j++)defs.push([i,j]);
  for(const row of raw){const g=metric(row),t=(row.s-t0)/L,Q=row.xy.length;
    const b=defs.map(([i])=>basis(t,L,i));
    for(let j=0;j<Q;j+=skip){
      const q=tau*j/Q,w=row.xy[j].slice(0,6);
      for(const [i,k,c] of defs0){const v=correction(basis(t,L,i),q,k);for(let n=0;n<6;n++)w[n]+=v[n]*c;}
      const cache=raw.length*Math.ceil(Q/skip)*defs.length<280000;
      const d=cache?defs.map(([,k],i)=>correction(b[i],q,k)):null;points.push({w,d,b,g,q,s:row.s});
    }
  }
  return function evalAt(x,normal=false,o={}){
    const n=x.length,M=normal?Array.from({length:n},()=>new Float64Array(n)):null,h=normal?new Float64Array(n):null;
    let cost=0,maxE=0,maxKgamma=0,Cformal=0,minD=1,diam=0,sum=0,where,Cwhere,invalid=0;
    const eta=o.power??.5,minimum=o.margin??.015,penalty=o.curvWeight??1,Ccap=o.Ccap??3.49;
    for(const point of points){const {w,g,q,s}=point;
      const d=point.d||defs.map(([,k],i)=>correction(point.b[i],q,k));const f=w.slice();
      for(let j=0;j<n;j++)if(x[j]!==0)for(let k=0;k<6;k++)f[k]+=x[j]*d[j][k];
      const [v,t,p,tt,tp,pp]=f,{r,rp,A,logAp,K}=g,ar=1/(A*A),rr=1/(r*r);
      const H=2*v-t*t*ar-p*p*rr,del=H/(2*v),l=ar*(tt-logAp*t)-1,m=(tp-rp/r*p)/(A*r),b=rr*(pp+rp*t*ar*r)-1;
      const e=l*b-m*m-K*H,da=Math.max(.002,del),u=e/da**eta,sh=Math.sqrt(Math.max(.002,H)),he=(l+b)/2,ha=(l-b)/2,hm=Math.hypot(ha,m),cv=(Math.abs(he)+hm)/sh;
      const cp=penalty*Math.max(0,cv-Ccap);
      if(del<=0)invalid++;if(Math.abs(e)>maxE){maxE=Math.abs(e);where=[s,q];}
      if(cv>Cformal){Cformal=cv;Cwhere=[s,q];}
      minD=Math.min(minD,del);maxKgamma=Math.max(maxKgamma,Math.abs(e)/da**2);diam=Math.max(diam,2*Math.sqrt(2*v));
      cost+=u*u+cp*cp;sum+=e*e;
      if(!normal)continue;
      const c=new Float64Array(n),fC=new Float64Array(n);
      for(let j=0;j<n;j++){
        const [v0,t0,p0,t2,tq,q2]=d[j],dh=2*(v0-t*t0*ar-p*p0*rr),dl=ar*(t2-logAp*t0),dm=(tq-rp*p0/r)/(A*r),db=rr*(q2+rp*t0*ar*r);
        const de=dl*b+l*db-2*m*dm-K*dh,dd=(dh-2*del*v0)/(2*v);
        c[j]=(de-eta*e*dd/da)/da**eta;
        if(cp>0)fC[j]=penalty*((Math.sign(he)*(dl+db)/2+(hm>1e-12?(ha*(dl-db)/2+m*dm)/hm:0))/sh-cv*dh/(2*H));
        h[j]-=c[j]*u+fC[j]*cp;
      }
      for(let j=0;j<n;j++)for(let k=0;k<=j;k++)M[j][k]+=c[j]*c[k]+fC[j]*fC[k];
    }
    return {M,h,summary:{count:points.length,cost:cost/points.length,rms:Math.sqrt(sum/points.length),maxE,maxKgamma,
      Cformal,Cwhere,minD,invalid,diam,where,acceptable:minD>minimum&&Cformal<(o.Cmax??3.65)}};
  };
}
function optimize(E,x,steps,o={}) {
  let b=x.slice(),mu=o.mu??.005,cur=E(b,false,o),hist=[cur.summary];
  for(let it=0;it<steps;it++){
    const {M,h}=E(b,true,o),n=b.length;
    for(let j=0;j<n;j++){
      for(let k=0;k<j;k++)M[k][j]=M[j][k];M[j][j]+=mu*(M[j][j]+.1);
    }
    for(let j=0;j<n;j++)for(let i=j+1;i<n;i++){
      const l=M[i][j]/M[j][j];for(let k=j+1;k<n;k++)M[i][k]-=l*M[j][k];h[i]-=l*h[j];
    }
    for(let j=n-1;j>=0;j--){for(let k=j+1;k<n;k++)h[j]-=M[j][k]*h[k];h[j]/=M[j][j];}
    let yes=false;
    for(const t of [1,.5,.25,.125,.0625,.03125,.015625]){const a=b.map((v,j)=>v+t*h[j]),r=E(a,false,o);
      if(r.summary.acceptable&&r.summary.cost<cur.summary.cost){cur=r;b=a;mu=Math.max(.000001,mu*.7);hist.push({...cur.summary,f:t});yes=true;break;}}
    if(!yes){mu*=8;if(mu>1000)break;}
  }
  return {x:b,hist};
}
module.exports={freeze,problem,optimize};
