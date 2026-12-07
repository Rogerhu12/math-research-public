'use strict';
/* All-angle nonlinear Darboux collocation of the fixed circumferential-g bridge.
 * Real four-roll and regular it2 height are kept through both two-jets. A single
 * vertical placement of the positive exterior is free. Interior residuals are
 * raw physical Gaussian curvature, without division by n at the flat rim.
 */
const I=require('./four_roll_receiver');
const P=require('./four_roll_positive_port');
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
function product(a,b){return [a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]];}
function poly(t,c){let a=[0,0,0];for(let j=c.length-1;j>=0;j--){a=[t*a[0]+c[j],a[0]+t*a[1],2*a[1]+t*a[2]];}return a;}
function lift(h,b){
 let [z,zr,zq,zrr,zrq,zqq]=b;
 return [h[0]*z,h[1]*z+h[0]*zr,h[0]*zq,h[2]*z+2*h[1]*zr+h[0]*zrr,h[1]*zq+h[0]*zrq,h[0]*zqq];
}
function features(t,q,nrad,J){
 const env=poly(t,[0,0,0,0,1,-4,6,-4,1]),h=poly(t,[0,0,0,0,35,-84,70,-20]);
 let a=[1,0,0],b=[2*t-1,2,0],arr=[[h[0],h[1],0,h[2],0,0]];
 for(let k=0;k<nrad;k++){
   let v=product(env,a);
   for(let j=0;j<=J;j++){const m=2*j,c=Math.cos(m*q),s=-Math.sin(m*q)*m;
     arr.push([v[0]*c,v[1]*c,v[0]*s,v[2]*c,v[1]*s,-m*m*v[0]*c]);}
   let z=product([4*t-2,4,0],b).map((e,i)=>e-a[i]);a=b;b=z;
 }
 return arr;
}
function rollJet(r,q,input){
 // Smooth scalar height extrapolation. Its world is used only for r<=rho.
 const a=input.a*input.rho,b=input.rho-a,c=Math.cos(q),s=Math.sin(q);
 function one(x,k){let t=(Math.abs(x)-a)/b;
   if(t<=0)return [0,0,0];
   let angle=u=>k*b*Math.exp(1-1/u),p=angle(t);
   return [b*gauss(u=>Math.sin(angle(u)),0,t),Math.sign(x)*Math.sin(p),k*Math.exp(1-1/t)*Math.cos(p)/(t*t)];}
 let [u,ux,uxx]=one(r*c,input.kx),[v,vy,vyy]=one(r*s,input.ky);
 return [u+v,ux*c+vy*s,r*(-ux*s+vy*c),uxx*c*c+vyy*s*s,
   -ux*s+vy*c+r*c*s*(vyy-uxx),r*r*(uxx*s*s+vyy*c*c)-r*(ux*c+vy*s)];
}
function gauss(f,l,r){const x=[.09501250983763744,.2816035507792589,.4580167776572274,.6178762444026437,.755404408355003,.8656312023878318,.9445750230732326,.9894009349916499],
 w=[.1894506104550685,.1826034150449236,.16915651939500254,.14959598881657673,.12462897125553387,.09515851168249278,.06225352393864789,.027152459411754095];
 let s=0;for(let b=0;b<3;b++){let h=(r-l)/6,mid=l+(2*b+1)*h;for(let i=0;i<8;i++)s+=h*w[i]*(f(mid+h*x[i])+f(mid-h*x[i]));}return s;}

// C(s)=s^2 B_{i,d}(s) is one nonnegative Cartesian height-curvature basis.
// Its integrals give a true developable inner disk, with no finite angular ansatz.
function choose(n,k){let a=1;for(let i=1;i<=k;i++)a*=((n-i+1)/i);return a;}
// Every basis curvature is nonnegative and C^3 across the flat face and
// the outer extension. Twenty-point Gauss is exact for the degree <=37
// curvature/first moment on each transition when degree <=4.
const RX=[.07652652113349733,.22778585114164508,.37370608871541956,.5108670019508271,.636053680726515,.7463319064601508,.8391169718222188,.9122344282513259,.9639719272779138,.9931285991850949];
const RW=[.15275338713072585,.14917298647260375,.14209610931838205,.13168863844917663,.11819453196151842,.10193011981724044,.08327674157670475,.06267204833410906,.04060142980038694,.01761400713915212];
const smoothing=.025,rollMoments=new Map();
function rollKernel(j,d){
 let key=j+':'+d;if(rollMoments.has(key))return rollMoments.get(key);
 if(d>4)throw Error('curvature quadrature degree');
 let a=smoothing,b=1-a,c=1+a,cf=choose(d,j);
 function value(t){
  if(t<=0)return 0;if(t>=c)return j===d?1:0;
  let z=t;if(t>b){const s=(t-b)/(2*a);z=b+2*a*(s-s**4*(2.5+s*(-3+s)));}
  let h=1;if(t<a){let s=t/a;h=s**3*(10+s*(-15+6*s));}
  return cf*z**(j+2)*(1-z)**(d-j)*h;
 }
 function int(l,u){
  const m=(l+u)/2,h=(u-l)/2;let f=0,g=0;
  for(let i=0;i<RX.length;i++)for(let sign of [-1,1]){let t=m+sign*h*RX[i],v=h*RW[i]*value(t);f+=v;g+=t*v;}
  return [f,g];
 }
 let ends=[0,a,b,c],pre=[[0,0]];for(let i=0;i<3;i++){let v=int(ends[i],ends[i+1]);pre.push([pre[i][0]+v[0],pre[i][1]+v[1]]);}
 const fn=t=>{
  if(t<=0)return [0,0,0];let k=t<a?0:t<b?1:t<c?2:3,v0=pre[k][0],v1=pre[k][1];
  if(k===3){let dt=t-c,C=j===d?1:0;return [c*v0-v1+dt*v0+.5*dt*dt*C,v0+dt*C,C];}
  let v=int(ends[k],t);v0+=v[0];v1+=v[1];return [t*v0-v1,v0,value(t)];
 };
 rollMoments.set(key,fn);return fn;
}
function integralRoll(x,rho,cut,j,d){
 const b=rho*(1-cut),t=(Math.abs(x)-rho*cut)/b,v=rollKernel(j,d)(t);
 return [b*b*v[0],Math.sign(x)*b*v[1],v[2]];
}
function rollBasisJet(r,q,input,axis,j,d){
 const c=Math.cos(q),s=Math.sin(q),dx=axis==='x'?c:s,dq=axis==='x'?-s:c,cut=axis==='x'?input.a:Math.sqrt(1-input.a**2);
 let [V,S,G]=integralRoll(r*dx,input.rho,cut,j,d);
 return [V,S*dx,r*S*dq,G*dx*dx,S*dq+r*G*dx*dq,r*r*G*dq*dq-r*S*dx];}

function rowFactory(cap,input,nrad,J,nr,nq,held=false,physical=null){
 const rho=input.span||input.rho,inner=input.rho,coll=I.collar(input),old=I.oldPolar(input);
 function original(r){let lo=0,hi=.2;for(let j=0;j<52;j++){let x=(lo+hi)/2;if(old(x).r<r)lo=x;else hi=x;}return old((lo+hi)/2);}
 const scaled=z=>[z[0]/rho**2,z[1]/rho,z[2]/rho**2,z[3],z[4]/rho,z[5]/rho**2];
 let ret=[];
 for(let i=0;i<nr;i++){
   let t=(i+(held?.37:.5))/nr,u=t+inner/rho,r=u*rho,G=coll(r),o=original(r),h=poly(t,[0,0,0,0,35,-84,70,-20]);
   let ref=[gauss(x=>coll(x).w,inner,r),G.w,0,G.Er/(2*G.w),0,0];
   let orig=[gauss(x=>{let a=original(x);return a.sin/a.p;},0,r),o.sin/o.p,0,r*o.K/(o.sin*o.p**3),0,0];
   const port=P.wrap(cap,r,32);
   for(let j=0;j<nq;j++){
     let q=(j+.5)*Math.PI/(2*nq),p=port(q),raw=[p.z,p.zr,p.zq,p.zrr,p.zrq,p.zqq];
     let d=scaled(raw.map((z,k)=>z-orig[k])),R=scaled(rollJet(r,q,input));
     let left=lift([1-h[0],-h[1],-h[2]],R),right=lift(h,d),base=scaled(ref).map((z,k)=>z+left[k]+right[k]);
     let basis=features(t,q,nrad,J);
     if(physical)for(let axis of physical.axes)for(let j=0;j<=physical.deg;j++)
       basis.push(lift([1-h[0],-h[1],-h[2]],scaled(rollBasisJet(r,q,input,axis,j,physical.deg))));
     ret.push({t,u,r,G,base,B:basis,rho,targetE:physical?.frozenE?physical.frozenE(r):undefined,ceiling:physical?.ceiling||0,penalty:physical?.penalty||0,localWeight:physical?.localWeight??1,worldWeight:physical?.worldWeight||0,peakScale:physical?.peakScale||Infinity});
   }
 }
 return ret;
}
function fixedEvaluate(rows,x,normal){
 const N=x.length,A=normal?Array.from({length:N},()=>new Float64Array(N)):null,c=new Float64Array(N);
 let peak=0,sum=0,nz=1;
 for(let row of rows){
   const {u,G,B,rho}=row,{E,Er,K}=G,g=Er*rho/(2*E),y=row.base.slice();
   for(let j=0;j<N;j++)for(let k=0;k<6;k++)y[k]+=x[j]*B[j][k];
   let [z,zr,zq,zrr,zrq,zqq]=y;
   let H=zrr-g*zr,L=zrq-zq/u,C=zqq+u*zr/E,D=1-rho*rho*(zr*zr/E+zq*zq/(u*u)),den=E*u*u;
   let e=(H*C-L*L)/den-K*D;peak=Math.max(peak,Math.abs(e));sum+=e*e;nz=Math.min(nz,D);
   if(normal){let J=B.map(b=>((b[3]-g*b[1])*C+H*(b[5]+u*b[1]/E)-2*L*(b[4]-b[2]/u))/den+
       2*K*rho*rho*(zr*b[1]/E+zq*b[2]/(u*u)));
     for(let j=0;j<N;j++){c[j]-=J[j]*e;for(let k=0;k<=j;k++)A[j][k]+=J[j]*J[k];}}
 }
 if(A)for(let j=0;j<N;j++)for(let k=0;k<j;k++)A[k][j]=A[j][k];
 return {peak,sum,rms:Math.sqrt(sum/rows.length),minNz2:nz,A,c};
}
const evaluate=require("./four_roll_period").evaluate;
function solve(A,b,mu){let n=b.length,C=A.map((r,i)=>{let a=r.slice();a[i]+=mu*(a[i]+1e-10);return a;}),v=b.slice();
 for(let j=0;j<n;j++){let k=j;for(let t=j+1;t<n;t++)if(Math.abs(C[t][j])>Math.abs(C[k][j]))k=t;
 if(Math.abs(C[k][j])<1e-26)return null;[C[k],C[j]]=[C[j],C[k]];[v[k],v[j]]=[v[j],v[k]];
 for(let i=j+1;i<n;i++){let w=C[i][j]/C[j][j];v[i]-=w*v[j];for(let k=j+1;k<n;k++)C[i][k]-=w*C[j][k];}}
 for(let j=n-1;j>=0;j--){for(let k=j+1;k<n;k++)v[j]-=C[j][k]*v[k];v[j]/=C[j][j];}return v;}
function boundedStep(A,b,mu,x,nf){
 const n=b.length,active=new Set();for(let attempt=0;attempt<2*(n-nf+1)+4;attempt++){
   const free=Array.from({length:n},(_,i)=>i).filter(i=>!active.has(i));
   let bx=free.map(i=>{let w=b[i];for(let j of active)w+=A[i][j]*x[j];return w;});
   let a=free.map(i=>Float64Array.from(free.map(j=>A[i][j]))),v=solve(a,Float64Array.from(bx),mu);if(!v)return null;
   let ret=new Float64Array(n);for(let j of active)ret[j]=-x[j];free.forEach((j,i)=>ret[j]=v[i]);
   let fail=-1,small=-1e-13;for(let j=nf;j<n;j++)if(!active.has(j)&&x[j]+ret[j]<small){fail=j;small=x[j]+ret[j];}
   if(fail>=0){active.add(fail);continue;}
   let remove=-1;small=-1e-12;for(let j of active){let grad=-b[j]+mu*(A[j][j]+1e-10)*ret[j];for(let k=0;k<n;k++)grad+=A[j][k]*ret[k];if(grad<small){small=grad;remove=j;}}
   if(remove<0)return ret;active.delete(remove);
 }
 return solve(A,b,mu);
}
function liftWord(x,n1,j1,n2,j2){const off=1+n1*(j1+1),t=new Float64Array(1+n2*(j2+1)+x.length-off);t[0]=x[0];
 for(let k=0;k<Math.min(n1,n2);k++)for(let j=0;j<=Math.min(j1,j2);j++)t[1+k*(j2+1)+j]=x[1+k*(j1+1)+j];for(let i=off;i<x.length;i++)t[1+n2*(j2+1)+i-off]=x[i];return t;}
function run(cap,opt={},emit=console.log){
 const {nrad=6,J=6,nr=20,nq=24,steps=15,roll=1,touch=true,initial=null,physical=null}=opt;
 const inp={...I.INPUT,span:physical?.span||I.INPUT.rho,a:physical?physical.cut:touch?Math.SQRT1_2:I.INPUT.a,kx:I.INPUT.kx*roll,ky:I.INPUT.ky*roll};
 const makeRows=opt.makeRows||rowFactory;
 const rows=makeRows(cap,inp,nrad,J,nr,nq,false,physical),test=makeRows(cap,inp,nrad,J,nr+5,nq+7,true,physical);
 const nf=features(.5,0,nrad,J).length;
 let x=initial||new Float64Array(rows[0].B.length),mu=1e-3,hist=[];if(!initial&&physical)x.fill(.04,nf);
 for(let it=0;it<=steps;it++){let R=evaluate(rows,x,true),s=evaluate(test,x,false),record={it,peak:R.peak,rms:R.rms,independentPeak:s.peak,independentRMS:s.rms,minNz2:s.minNz2,minK:s.minK,maxK:s.maxK,maxEChange:s.maxEChange,maxC:s.maxC,gram:s.gramMax};
   hist.push(record);if(it===0||it===steps)emit(record);if(it===steps)break;let ok=false;
   for(let z=0;z<11;z++){let dx=boundedStep(R.A,R.c,mu,x,nf);if(dx){let v=x.map((a,i)=>i>=nf?Math.max(0,a+dx[i]):a+dx[i]),c=evaluate(rows,v,false);
     if(c.sum<R.sum&&c.minNz2>0){x=v;mu=Math.max(1e-12,mu/3);ok=true;break;}}mu*=6;}
   if(!ok)break;
 }
 return {x,hist,nrad,J,nr,nq,steps,roll,touch,physical,k:Array.from(x.slice(nf))};
}
if(typeof module!=='undefined')module.exports={features,rollJet,rowFactory,evaluate,run,integralRoll,rollBasisJet,gauss,lift,poly,liftWord};
if(typeof require!=='undefined'&&require.main===module){
 const [chart='m',roll='1',nr='6',j='6',steps='15']=process.argv.slice(2);
 const d=P.positiveCap(chart,7,16);run(d.cap,{roll:+roll,nrad:+nr,J:+j,steps:+steps});
}

