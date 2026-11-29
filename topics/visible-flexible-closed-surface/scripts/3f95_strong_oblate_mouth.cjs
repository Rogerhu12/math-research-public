'use strict';

// The regular cap is a radial graph over the generating angle, including
// the portion beyond the equator. The physical radial arclength t-derivative
// and angular orbit radius are returned separately by ellgeom.
const {darbouxMeasure,dsolve}=require('./3f95_strong_smyth_darboux_cap.cjs');
function customEllipse(D,f,p,z0=.64){
 const x=D*p/(D*p+f*Math.sqrt(1-p*p)),sn=Math.sqrt(1-x*x),A=f/sn,b=D/(1+x),h=z0+D;
 return {a:A,b,h,c:h-b,C:.24,angle:Math.acos(-x),f,p,D,dist:0};
}

function ellgeom(t,d){
 if(d.turnEvaluate)return d.turnEvaluate(t,d);
 const th=d.angle*t,c=Math.cos(th),s=Math.sin(th),v0=Math.cos(d.angle),dl=1-v0,x=(c-v0)/dl;
 let h=0,h1=0,h2=0;const am=d.profile||[];
 for(const [n,m,v] of am){
 const aa=x**n,ad=n*x**(n-1),add=n*(n-1)*x**(n-2),bb=(1-x)**m,
 bd=m?-m*(1-x)**(m-1):0,bdd=m>=2?m*(m-1)*(1-x)**(m-2):0;
 h+=v*aa*bb;h1+=v*(ad*bb+aa*bd)/dl;h2+=v*(add*bb+2*ad*bd+aa*bdd)/(dl*dl);
 }
 const a=d.a,b=d.b+h1,rz=a*c,zz=-b*s,rzz=-a*s,zzz=-b*c+s*s*h2,
 w=Math.hypot(rz,zz),ae=d.angle*w,B=a*s,l=d.angle*(rz*rzz+zz*zzz)/(w*w),n1=-zz/w,n3=rz/w,
 v1=rz/w,v3=zz/w,z=d.c+d.b*c+h,r=a*s,ht=r*n1+(z-d.C)*n3,
 g1=r*v1+(z-d.C)*v3,kr=(rz*zzz-zz*rzz)/w**3,kt=-b/(a*w);
 return {ae,B,fp:rz/w,l,ht,g1,kr,kt,K:kr*kt,z,r,v1,v3,n1,n3};
}
function ellipseDirs(t,m,J,force,g){
 const k=3*m,x=2*t*t-1,dx=4*t;
 let T=1,T1=0,T2=0,Q=0,Q1=0,Q2=0,out=[];
 for(let j=0;j<(force?1:J);j++){const env=force?1:1-t*t,ev=force?0:-2*t,ea=force?0:-2,tt=force?1:T,tv=force?0:T1,ta=force?0:T2,
  y0=t**k,y1=k?k*t**(k-1):0,y2=k>=2?k*(k-1)*t**(k-2):0,
  y=y0*tt*env,dy=y1*tt*env+y0*(tv*env+tt*ev),
  ddy=y2*tt*env+2*y1*(tv*env+tt*ev)+y0*(ta*env+2*tv*ev+tt*ea),a=g.ae,f=g.B,
  gr=dy/a,ga=t?-k*y/f:0,rr=(ddy-g.l*dy)/(a*a),ra=t?-k*(dy/a-g.fp*y/f)/f:0,aa=t?g.fp*dy/(a*f)-k*k*y/(f*f):rr;
  out.push([y,gr,ga,rr,ra,aa]);const n=j+1,alpha=2,beta=k,z0=2*n+alpha+beta,
 den=n===1?1:2*n*(n+alpha+beta)*(z0-2),
 ax=n===1?(2+alpha+beta)/2:(z0-1)*z0*(z0-2)/den,
 con=n===1?(alpha-beta)/2:(z0-1)*(alpha*alpha-beta*beta)/den,
 back=n===1?0:2*(n+alpha-1)*(n+beta-1)*z0/den,
 z=(ax*x+con)*T-back*Q,v=(ax*x+con)*T1+ax*dx*T-back*Q1,
 w=(ax*x+con)*T2+2*ax*dx*T1+4*ax*T-back*Q2;Q=T;Q1=T1;Q2=T2;T=z;T1=v;T2=w;
 }return out;
}
function ellipseGrid(ts,nu,M,J,amount,d){
 const rows=[],n=(M+1)*J;
 for(const t of ts){const g=ellgeom(t,d),dirs=[],pres=amount.map((mag,i)=>[i+1,mag,ellipseDirs(t,i+1,J,true,g)[0]]);
 for(let m=0;m<=M;m++)dirs.push(...ellipseDirs(t,m,J,false,g));
 for(let i=0;i<=nu;i++){const u=Math.PI*i/(3*nu),an=Array.from({length:M+1},(_,m)=>[Math.cos(3*m*u),Math.sin(3*m*u)]),B=new Float64Array(6*n),base=new Float64Array(6);
 for(let k=0;k<6;k++){const a=k===2||k===4?1:0;for(const [m,v,z] of pres)base[k]+=v*z[k]*an[m][a];for(let j=0;j<n;j++)B[k*n+j]=dirs[j][k]*an[Math.floor(j/J)][a];}
 rows.push({B,base,h:g.ht,gr:[g.g1,0],B0:[g.ht*g.kr,0,g.ht*g.kt],K:g.K,t,u});}}
 return rows;
}
function ellsolve(M,J,amount,d){
 const ts=Array.from({length:4*J+21},(_,i)=>(1-Math.cos(Math.PI*i/(4*J+20)))/2),vs=[0,1,...Array.from({length:4*J+19},(_,i)=>(i+.72)/(4*J+19))],tr=ellipseGrid(ts,3*M+13,M,J,amount,d),ve=ellipseGrid(vs,4*M+15,M,J,amount,d),n=(M+1)*J;
 let x=Array(n).fill(0),hist=[];
 for(let it=0;it<13;it++){const a=darbouxMeasure(tr,x,true),dx=dsolve(a.H,a.g,4e-15);let moved=false;for(const t of [1,.5,.25,.1,.04]){const xx=x.map((v,i)=>v+t*dx[i]),v=darbouxMeasure(tr,xx,false);if(v.rms<a.rms){x=xx;hist.push(v.max);moved=true;break;}}if(!moved)break;}
 const v=darbouxMeasure(ve,x,false);let fieldCurvature=0;
 for(const r of ve){const a=Float64Array.from(r.base);for(let k=0;k<6;k++)for(let j=0;j<n;j++)a[k]+=r.B[k*n+j]*x[j];
 const [z,ur,ut,rr,ru,uu]=a,hh=r.h*r.h+2*z-2*r.gr[0]*ur-ur*ur-ut*ut;
 if(!(hh>0)){fieldCurvature=Infinity;break;}const h=Math.sqrt(hh),l=(rr+r.B0[0])/h,m=(ru+r.B0[1])/h,q=(uu+r.B0[2])/h;
 fieldCurvature=Math.max(fieldCurvature,Math.abs(l+q)*.5+Math.hypot((l-q)/2,m));}
 return {M,J,amount,d,x,err:v.max,mH:v.mH,fieldCurvature,hist};
}
function ellRim(state,nu=64,nr=128,records=24,native=null,rimModes=35){
 const nodes=state.recordNodes||null;if(nodes)records=nodes.length-1;
 const mesh=nodes?[...new Set([...nodes,...(state.breakpoints||[]),...Array.from({length:nr+1},(_,i)=>i/nr)])].sort((a,b)=>a-b):null;
 const rings=Array.from({length:records+1},()=>[]);
 const {M,J,amount,d,x}=state,cache=new Map(),PVA=[],degree=Math.min(nu,rimModes);
 function row(t){if(cache.has(t))return cache.get(t);const g=ellgeom(t,d),s=[];for(let m=0;m<=M;m++){if(state.prepareMode){s.push(state.prepareMode(t,m,g));continue;}const cs=ellipseDirs(t,m,J,false,g),a=new Float64Array(6);for(let j=0;j<J;j++)for(let k=0;k<6;k++)a[k]+=cs[j][k]*x[m*J+j];if(m>0&&m<=amount.length){const v=ellipseDirs(t,m,J,true,g)[0];for(let k=0;k<6;k++)a[k]+=amount[m-1]*v[k];}s.push(a);}
 const r={g,s};cache.set(t,r);return r;}
 const top=d.C+Math.sqrt((d.h-d.C)**2+2*row(0).s[0][0]),h=1/nr;
 let minH=2,maxAbsK=0;
 for(let j=0;j<=nu;j++){const u=j*Math.PI/(3*nu),c=Array.from({length:M+1},(_,m)=>Math.cos(3*m*u)),s=Array.from({length:M+1},(_,m)=>Math.sin(3*m*u));
  function form(t){const {g,s:terms}=row(t),v=new Float64Array(6);for(let m=0;m<=M;m++)for(let k=0;k<6;k++)v[k]+=terms[m][k]*(k===2||k===4?s[m]:c[m]);if(state.addAngular){const z=state.addAngular(t,u,g);for(let k=0;k<6;k++)v[k]+=z[k];}const [w,gr,ga,rr,ra,aa]=v,H=Math.sqrt(g.ht*g.ht+2*w-2*g.g1*gr-gr*gr-ga*ga),kr=(g.ht*g.kr+rr)/H,km=ra/H,ka=(g.ht*g.kt+aa)/H;
  minH=Math.min(minH,H);maxAbsK=Math.max(maxAbsK,Math.abs(kr+ka)/2+Math.hypot((kr-ka)/2,km));return [g.ae,kr,km];}
  function rhs(t,y,z){const [a,r,m]=form(t);for(let i=0;i<3;i++){z[i]=a*y[3+i];z[3+i]=a*r*y[9+i];z[6+i]=a*m*y[9+i];z[9+i]=-a*r*y[3+i]-a*m*y[6+i];}}
  const y=new Float64Array([0,0,top,1,0,0,0,1,0,0,0,1]);rings[0].push([...y,form(0)[1]]);const [a,b,c1,e,tmp]=Array.from({length:5},()=>new Float64Array(12));if(nodes){let rec=1;for(let j=1;j<mesh.length;j++){const t=mesh[j-1],h=mesh[j]-t;rhs(t,y,a);for(let k=0;k<12;k++)tmp[k]=y[k]+h*a[k]/2;
   rhs(t+h/2,tmp,b);for(let k=0;k<12;k++)tmp[k]=y[k]+h*b[k]/2;rhs(t+h/2,tmp,c1);for(let k=0;k<12;k++)tmp[k]=y[k]+h*c1[k];rhs(mesh[j],tmp,e);
   for(let k=0;k<12;k++)y[k]+=h*(a[k]+2*b[k]+2*c1[k]+e[k])/6;
   if(mesh[j]===nodes[rec]){rings[rec].push([...y,form(nodes[rec])[1]]);rec++;}}if(rec!==nodes.length)throw Error('Incomplete nonuniform records');}
  else for(let i=0;i<nr;i++){if(state.breakpoints){const from=i/nr,to=(i+1)/nr,points=[from,...(state.breakpoints||[]).filter(t=>t>from&&t<to),to];
   for(let q=1;q<points.length;q++){const t=points[q-1],h=points[q]-t;rhs(t,y,a);for(let k=0;k<12;k++)tmp[k]=y[k]+h*a[k]/2;
   rhs(t+h/2,tmp,b);for(let k=0;k<12;k++)tmp[k]=y[k]+h*b[k]/2;rhs(t+h/2,tmp,c1);for(let k=0;k<12;k++)tmp[k]=y[k]+h*c1[k];rhs(t+h,tmp,e);
   for(let k=0;k<12;k++)y[k]+=h*(a[k]+2*b[k]+2*c1[k]+e[k])/6;}
   }else{rhs(i/nr,y,a);for(let h0=0;h0<12;h0++)tmp[h0]=y[h0]+h*a[h0]/2;
   rhs((i+.5)/nr,tmp,b);for(let h0=0;h0<12;h0++)tmp[h0]=y[h0]+h*b[h0]/2;rhs((i+.5)/nr,tmp,c1);for(let h0=0;h0<12;h0++)tmp[h0]=y[h0]+h*c1[h0];rhs((i+1)/nr,tmp,e);
   for(let h0=0;h0<12;h0++)y[h0]+=h*(a[h0]+2*b[h0]+2*c1[h0]+e[h0])/6;
   }
   if((i+1)*records%nr===0)rings[(i+1)*records/nr].push([...y,form((i+1)/nr)[1]]);
  }const kr=form(1)[1];PVA.push([Array.from(y.slice(0,3)),Array.from(y.slice(3,6)),Array.from(y.slice(9,12),v=>v*kr)]);
 }const co=Array.from({length:degree+1},()=>Array.from({length:3},()=>[0,0,0]));for(let m=0;m<=degree;m++)for(let i=0;i<=nu;i++){const u=i*Math.PI/(3*nu),w=(m===0||m===nu?1:2)*(i===0||i===nu?.5:1)/nu;for(let c=0;c<3;c++)for(let a=0;a<3;a++)co[m][c][a]+=w*PVA[i][a][c]*(c===1?(m===nu?0:Math.sin(3*m*u)):Math.cos(3*m*u));}
 if(native)return native(rings,nodes?{...state.d,recordNodes:nodes}:state.d);
 let gram=0,where=null;
 for(let i=1;i<rings.length;i++){const rs=rings[i],t=nodes?nodes[i]:i/records,rad=ellgeom(t,d).B;
   if(rs.length!==nu+1)throw Error('Noncommensurate radial rings');
   const ct=Array.from({length:nu+1},(_,m)=>[0,0,0]);for(let m=0;m<=nu;m++)for(let j=0;j<=nu;j++){
    const u=j*Math.PI/(3*nu),w=(m===0||m===nu?1:2)*(j===0||j===nu?.5:1)/nu;
    for(let k=0;k<3;k++)ct[m][k]+=w*rs[j][k]*(k===1?Math.sin(3*m*u):Math.cos(3*m*u));}
   for(let j=0;j<=nu;j++){const u=j*Math.PI/(3*nu),y=rs[j],U=[-y[1],y[0],0];for(let m=1;m<=nu;m++){
    const k=3*m,cs=Math.cos(k*u),sn=Math.sin(k*u);U[0]-=k*sn*ct[m][0];U[1]+=k*cs*ct[m][1];U[2]-=k*sn*ct[m][2];}
    const E=y.slice(3,6).reduce((q,v)=>q+v*v,0)-1,G=U.reduce((q,v)=>q+v*v,0)/rad**2-1,F=U.reduce((q,v,k)=>q+v*y[k+3],0)/rad;
    const op=Math.abs(E+G)/2+Math.hypot((E-G)/2,F);if(op>gram){gram=op;where=[t,u];}
   }
 }return {co,top,minH,maxAbsK,gram,where};
}
function boundaryData(ch,d,n=128,K=8,L=0){
 const mats=Array.from({length:n+1},(_,j)=>{const u=j*Math.PI/(3*n),pv=Array.from({length:3},()=>[0,0,0]);
  for(const {f,comp,c} of ch){const ang=comp===1?Math.sin(f*u):Math.cos(f*u);for(let i=0;i<3;i++)pv[i][comp]+=c[i]*ang;}
  const [X,V,A]=pv,X1=X.map((x,j)=>x+L*V[j]+.5*L*L*A[j]),V1=V.map((x,j)=>x+L*A[j]);X1[2]-=d.C;
  return [X1.reduce((q,p)=>q+.5*p*p,0),-X1.reduce((q,p,j)=>q+p*V1[j],0)];
 });let dat=Array.from({length:K+1},(_,m)=>[0,0]);for(let j=0;j<=n;j++)for(let m=0;m<=K;m++)for(let k=0;k<2;k++)dat[m][k]+=mats[j][k]*Math.cos(m*j*Math.PI/n)*(m?2:1)*(j===0||j===n?.5:1)/n;
 return dat;
}

function capDesign(ch,op){
 const {D,dp=0,C=.24,neg=0,decay=12,extra=[],K=5,modes=9,bands=9,material=0}=op,
 d=customEllipse(D,op.input.f,op.input.p);d.C=C;const data=boundaryData(ch,d,256,K,0);
 const z=C+Math.sqrt(2*data[0][0]-d.f*d.f);d.h=z+D;d.c=d.h-d.b;
 const g=ellgeom(1,d),c0=Math.cos(d.angle),ss=Math.sin(d.angle),w=g.ae/d.angle,mu2=op.input.mu2;
 const e=(d.b+(-mu2/g.kt)*w**3/d.a)/(c0*ss*ss)*(1-c0)**2/2;
 d.profile=[[2,decay,e*neg],...extra];
 const beta=data.slice(1).map(q=>q[0]),s=ellsolve(modes,bands,beta,d),g1=ellgeom(1,d),pred=[];
 for(let m=0;m<=modes;m++){const bs=ellipseDirs(1,m,bands,false,g1);let rho=m===0?g1.g1:0;
  for(let j=0;j<bands;j++)rho+=bs[j][1]*s.x[m*bands+j];if(m&&m<=K)rho+=ellipseDirs(1,m,bands,true,g1)[0][1]*beta[m-1];pred.push(rho);}
 const err=pred.map((x,j)=>x-(data[j]?.[1]||0)),ks=Array.from({length:101},(_,i)=>ellgeom(i/100,d)),maxK=Math.max(...ks.map(g=>Math.max(Math.abs(g.kr),Math.abs(g.kt))));
 return {d,beta,s,e,pred,err,maxK,rimK:g1.K,minK:Math.min(...ks.map(g=>g.K)),minSupport:Math.min(...ks.map(g=>g.ht))};
}
function weightedTraces(inlet,capRim,C,n=256,allModes=false){
 const left=inlet.map(q=>({m:q.f/3,c:q.comp,p:q.c[0],v:-q.c[1]})),right=[];
 for(let m=0;m<capRim.length;m++)for(let c=0;c<3;c++){if(!m&&c===1)continue;right.push({m,c,p:capRim[m][c][0],v:capRim[m][c][1]});}
 const degree=2*Math.max(...left.map(q=>q.m),...right.map(q=>q.m));if(n<=degree)throw Error('Angular trace degree aliases');
 function sample(field,u){const P=[0,0,-C],V=[0,0,0];for(const z of field){const s=z.c===1?Math.sin(3*z.m*u):Math.cos(3*z.m*u);P[z.c]+=z.p*s;V[z.c]+=z.v*s;}
 return [.5*P.reduce((t,x)=>t+x*x,0),P.reduce((t,x,i)=>t+x*V[i],0),P,V];}
 const raw=[],spatial=[0,0];
 for(let j=0;j<=n;j++){const u=Math.PI*j/(3*n),a=sample(left,u),b=sample(right,u);
 raw.push([b[0]-a[0],b[1]-a[1]]);for(let k=0;k<2;k++)spatial[k]=Math.max(spatial[k],Math.hypot(...a[k+2].map((x,i)=>x-b[k+2][i])));}
 const sums=[[0,0,0],[0,0]],low=[],all=[];
 for(let m=0;m<=degree;m++){const co=[0,0];for(let j=0;j<=n;j++){const w=(m?2:1)*(j===0||j===n?.5:1)*Math.cos(m*Math.PI*j/n)/n;co[0]+=w*raw[j][0];co[1]+=w*raw[j][1];}
  for(let a=0;a<2;a++)for(let b=0;b<sums[a].length;b++)sums[a][b]+=Math.abs(co[a])*(3*m)**b;
  if(m<=8)low.push(co);if(allModes)all.push(co);}
 return {all,degree,halfSector:n,coefficientL1Derivatives:sums,lowPhysicalCoefficients:low,physicalPositionVelocityMax:spatial};
}


module.exports={weightedTraces,customEllipse,ellgeom,ellipseDirs,ellsolve,ellRim,boundaryData,capDesign};
