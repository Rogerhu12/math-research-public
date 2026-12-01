'use strict';
const base=require('./3f95_short_waist_d2_periodic_cauchy_positions.cjs');
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
function rr(t,j,L) {
 if(j>=10) {
    const ell=[.045,.11,.25,.5][Math.floor((j-10)/2)],mu=L/ell,side=j%2?-1:1;
    const Q=4*t*(1-t),Qp=4-8*t,Qpp=-8,W=Q**3,wp=3*Q**2*Qp,wpp=6*Q*Qp*Qp+3*Q**2*Qpp;
    const a=Math.exp(-mu*t),b=Math.exp(-mu*(1-t)),z=a+side*b,zp=mu*(-a+side*b),zpp=mu*mu*z;
    const norm=(4*3/mu)**3*Math.exp(-3);
    return [W*z/norm,(wp*z+W*zp)/(L*norm),(wpp*z+2*wp*zp+W*zpp)/(L*L*norm)];
 }
 const w=4*t*(1-t),wd=4*(1-2*t), dd=-8, W=w**3,W1=3*w*w*wd,W2=6*w*wd*wd+3*w*w*dd;
 const z=j*Math.PI, c=Math.cos(z*t),s=Math.sin(z*t);
 return [W*c,(W1*c-W*z*s)/L,(W2*c-2*W1*z*s-W*z*z*c)/(L*L)];
}
function aa(u,axis,k) {
 const er=[Math.cos(u),Math.sin(u),0],et=[-er[1],er[0],0],ez=[0,0,1],zero=[0,0,0];
 const e=[er,et,ez][axis],ep=[et,er.map(x=>-x),zero][axis],epp=axis===2?zero:e.map(x=>-x);
 const a=(axis===1?Math.sin(k*u):Math.cos(k*u)),b=(axis===1?Math.cos(k*u):-Math.sin(k*u))*k;
 return [e.map(x=>a*x),e.map((x,i)=>b*x+a*ep[i]),e.map((x,i)=>-k*k*a*x+2*b*ep[i]+a*epp[i])];
}
function prepare(pack,m=6,kr=10,nu=48,offset=0) {
 const cols=[];
 for(let j=0;j<=kr;j++)for(let k=0;k<=m;k++)for(let axis=0;axis<3;axis++) {
    if((k===0&&axis===1)||((j+k+Number(axis===2))%2!==0))continue;
    cols.push({j,k,axis});
 }
 const du=base.derivative(nu),A=Array.from({length:nu},(_,i)=>cols.map(c=>aa(2*Math.PI*(i+offset)/nu,c.axis,c.k)));
 const data=[];
 for(const row of pack.tables) {
   const b=cols.map(c=>rr(row.s/pack.S,c.j,pack.S)),ps=row.positions,
     u=[0,1,2].map(a=>du(Float64Array.from(ps,x=>x[0][a]))),mix=[0,1,2].map(a=>du(Float64Array.from(ps,x=>x[1][a]))),d=u.map(du);
   for(let i=0;i<nu;i++)data.push({s:row.s,v:row.v,chart:row.chart,n:i,theta:2*Math.PI*(i+offset)/nu,sgn:row.sgn,rad:row.r,e:row.e,g:row.g,
     P:ps[i][0],V:ps[i][1],U:u.map(x=>x[i]),Pss:ps[i][2],Psu:mix.map(x=>x[i]),Puu:d.map(x=>x[i]),B:b,A:A[i]});
 }
 return {data,cols,L:pack.S};
}
function mark(site,h) {
 const hits=site.chart===4?[[0,1],[2*Math.PI/3,2],[4*Math.PI/3,3]]:site.chart===1?[[0,4]]:[];
 if(!hits.length||Math.abs(site.rad-1.01)>.00301)return null;
 for(const [phase,rank] of hits) {
  const u=site.theta+h,co=Math.cos(u-phase),si=Math.sin(u-phase),r=site.rad,r2=.003**2;
  const q=((r-1.01*co)**2+(1.01*si)**2)/r2;if(q<=0||q>=1)continue;
  const G=1+rank/12,w=1-q,amp=1e-7,phi=amp*q**G*w**6,fd=amp*q**(G-1)*w**5*(G*w-6*q);
  const dd=amp*q**(G-2)*w**4*(G*(G-1)*w*w-12*G*q*w+30*q*q);
  const vs=2*(r-1.01*co)*site.sgn/r2,vu=2*1.01*r*si/r2;
  return [phi,fd*vs,fd*vu,dd*vs*vs+2*fd/r2,dd*vs*vu+2*fd*1.01*site.sgn*si/r2,dd*vu*vu+2*fd*1.01*r*co/r2];
 }
 return null;
}
function sample(site,c,h=0) {
 const p=[...site.P],v=[...site.V],u=[...site.U],ss=[...site.Pss],su=[...site.Psu],uu=[...site.Puu];
 for(let j=0;j<c.length;j++){const t=c[j];if(!t)continue;const [a,ap,app]=site.A[j],[b,bp,bpp]=site.B[j];
   for(let l=0;l<3;l++){p[l]+=t*b*a[l];v[l]+=t*bp*a[l];u[l]+=t*b*ap[l];ss[l]+=t*bpp*a[l];su[l]+=t*bp*ap[l];uu[l]+=t*b*app[l]}
 }
 const bump=mark(site,h);
 let eg=site.e,fg=0,gg=site.g;
 if(bump){[p,v,u,ss,su,uu].forEach((x,i)=>{x[2]+=bump[i]});eg+=bump[1]**2;fg=bump[1]*bump[2];gg+=bump[2]**2;}
 const E=dot(v,v),F=dot(v,u),G=dot(u,u);
 const gap=gg-fg*fg/eg, A=E/eg-1,H=(F-fg*E/eg)/Math.sqrt(eg*gap),C=(G-2*fg*F/eg+fg*fg*E/(eg*eg))/gap-1;
 const gram=(Math.abs(A+C)+Math.hypot(A-C,2*H))/2;
 const normal=v.map((_,i)=>v[(i+1)%3]*u[(i+2)%3]-v[(i+2)%3]*u[(i+1)%3]);
 const w=Math.hypot(...normal),nn=normal.map(x=>x/w),l=dot(nn,ss),m=dot(nn,su),n=dot(nn,uu),det=E*G-F*F;
 const tr=(l*G+n*E-2*m*F)/det,prod=(l*n-m*m)/det;
 return {v,u,ss,su,uu,p,nn,w,E,F,G,l,m,n,gram,y:[A,Math.SQRT2*H,C],K:(Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-4*prod)))/2,
   norm:Math.hypot(...p)};
}
function score(P,c,h=0) {let gram=0,K=0,norm=0,loss=0,siteK,siteG;
 for(const site of P.data){const p=sample(site,c,h),s=[site.chart,site.v,site.n];
 if(p.gram>gram){gram=p.gram;siteG=s}if(p.K>K){K=p.K;siteK=s}norm=Math.max(norm,p.norm);loss+=p.y.reduce((z,y)=>z+y*y,0)}
 return {gram,K,D:2*norm,rms:Math.sqrt(loss/P.data.length),siteK,siteG};
}
function curvatureRow(x,sign) {
 const gap=x.G-x.F*x.F/x.E, d11=x.l/x.E, d12=(x.m-x.F*d11)/Math.sqrt(x.E*gap),
   d22=(x.n-2*x.F*x.m/x.E+x.F*x.F*d11/x.E)/gap;
 const th=.5*Math.atan2(sign*2*d12,sign*(d11-d22)), a=Math.cos(th)/Math.sqrt(x.E)-Math.sin(th)/Math.sqrt(gap)*x.F/x.E,b=Math.sin(th)/Math.sqrt(gap);
 const acc=x.ss.map((s,i)=>a*a*s+2*a*b*x.su[i]+b*b*x.uu[i]),lambda=dot(acc,x.nn),
  tangent=acc.map((v,i)=>v-lambda*x.nn[i]), unit=x.v.map((v,i)=>a*v+b*x.u[i]);
 const cross=(v,w)=>v.map((_,i)=>v[(i+1)%3]*w[(i+2)%3]-v[(i+2)%3]*w[(i+1)%3]);
 const dv=cross(x.u,tangent).map((v,i)=>v/x.w-2*lambda*a*unit[i]),
   du=cross(tangent,x.v).map((v,i)=>v/x.w-2*lambda*b*unit[i]);
 return {lambda,a,b,dv,du,sign};
}
function fit(P,c,old,reg=2e-4,peak=2) {
 const N=c.length,H=new Float64Array(N*N),goal=new Float64Array(N),jac=[0,1,2].map(()=>new Float64Array(N));
 for(const s of P.data){
    const x=sample(s,c);const w=1+16*(x.gram/old.gram)**peak;
    const gw=1/Math.sqrt(s.e*s.g);
    for(let j=0;j<N;j++){
     const [a,b]=s.A[j],[R,Rp]=s.B[j];
     jac[0][j]=2*Rp*dot(x.v,a)/s.e;
     jac[1][j]=Math.SQRT2*(Rp*dot(x.u,a)+R*dot(x.v,b))*gw;
     jac[2][j]=2*R*dot(x.u,b)/s.g;
    }
    for (const sign of [-1,1]) {
       const ray=curvatureRow(x,sign),excess=ray.sign*ray.lambda-2.605;
       if (excess<=0) continue;
       const row=new Float64Array(N);
       for (let j=0;j<N;j++) {
          const [ang,ad,add]=s.A[j],[r,rd,rdd]=s.B[j],{a,b,dv,du}=ray;
          row[j]=sign*(a*a*rdd*dot(x.nn,ang)+2*a*b*rd*dot(x.nn,ad)+b*b*r*dot(x.nn,add)+rd*dot(dv,ang)+r*dot(du,ad));
       }
       for (let j=0;j<N;j++){
         const t=.22*row[j];goal[j]-=t*excess;for(let h=0;h<=j;h++)H[j*N+h]+=t*row[h];
       }
    }
    if(x.norm>1.882) {
       const row=s.B.map((b,i)=>b[0]*dot(x.p,s.A[i][0])/x.norm);
       for(let j=0;j<N;j++){const t=24*row[j];goal[j]-=t*(x.norm-1.882);for(let h=0;h<=j;h++)H[j*N+h]+=t*row[h]}
    }
    for(let j=0;j<N;j++){
      const z0=w*jac[0][j],z1=w*jac[1][j],z2=w*jac[2][j];
      goal[j]-=z0*x.y[0]+z1*x.y[1]+z2*x.y[2];
      for(let k=0;k<=j;k++)H[j*N+k]+=z0*jac[0][k]+z1*jac[1][k]+z2*jac[2][k];
    }
 }
 const sampled=P.data.length;
 for(let j=0;j<N;j++){
    const {j:r,k}=P.cols[j];H[j*N+j]+=sampled*reg*(1+(r>=10?1/[.045,.11,.25,.5][Math.floor((r-10)/2)] : r*Math.PI/P.L)**2+k*k)**2;
    for(let k=0;k<=j;k++){
       let z=H[j*N+k];for(let t=0;t<k;t++)z-=H[j*N+t]*H[k*N+t];
       H[j*N+k]=j===k?Math.sqrt(z):z/H[k*N+k];
    }
 }
 for(let i=0;i<N;i++){let z=goal[i];for(let j=0;j<i;j++)z-=H[i*N+j]*goal[j];goal[i]=z/H[i*N+i]}
 for(let i=N-1;i>=0;i--){let z=goal[i];for(let j=i+1;j<N;j++)z-=H[j*N+i]*goal[j];goal[i]=z/H[i*N+i]}
 return goal;
}
function run(data,steps,c0=null) {
 let c=c0?Float64Array.from(c0):new Float64Array(data.cols.length),old=score(data,c),history=[old];
 for(let j=0;j<steps;j++){
   const dx=fit(data,c,old,5e-5,2+Math.min(6,j));
   let picked=null;
   for(const scale of [1,.65,.35,.15,.06]){
      const t=c.map((v,i)=>v+scale*dx[i]), s=score(data,t);
      const loss=x=>x.gram+.19*Math.max(0,x.K-2.62)+.22*Math.max(0,x.D-3.78);
      if(loss(s)<loss(old)&&(!picked||loss(s)<loss(picked.s)))picked={s,t,scale};
   }
   if(!picked)break;
   old=picked.s;c=picked.t;history.push({...old,step:picked.scale});
 }
 return {c:Array.from(c),history};
}
const fixed={h:[.2842,.083,.001],z:[.003,.0002],cosine:false,sourceAngles:32,sourcePanels:120,
  angles:32,junctions:16,flatSamples:20,delta:-.45,flatEnd:0,decay1:.15,decay2:.22};
function exercise() {
 const model=require('./3f95_short_waist_d2_full_complement.cjs');
 const p=model.full(fixed), low=prepare(p,4,8,32), first=run(low,7);
 const high=prepare(p,4,17,32),start=new Float64Array(high.cols.length);
 start.set(first.c);const second=run(high,5,start);
 const hi={...fixed,angles:64,junctions:50,flatSamples:48,offset:.231,radialOffset:.31};
 const independent=prepare(model.full(hi),4,17,hi.angles,hi.offset),zero=new Float64Array(high.cols.length);
 const phases=[0,.273,Math.PI/2];
 return {configuration:fixed,complement_arclength:p.S,first_positions:first.history,
   second_positions:second.history,
   independent_bare_and_marked:phases.map(h=>({h,parent:score(independent,zero,h),
     final:score(independent,second.c,h)})),coefficients:second.c};
}
if(require.main===module) {
 const {createHash}=require('node:crypto');
 const result=exercise();
 const bytes=Buffer.alloc(result.coefficients.length*8);
 result.coefficients.forEach((v,i)=>bytes.writeDoubleLE(v,i*8));
 result.position_coefficients_sha256=createHash('sha256').update(bytes).digest('hex');
 if(process.argv[2])require('node:fs').writeFileSync(process.argv[2],bytes);
 delete result.coefficients;
 console.log(JSON.stringify(result,null,2));
}
module.exports={prepare,sample,score,fit,run,exercise,fixed};
