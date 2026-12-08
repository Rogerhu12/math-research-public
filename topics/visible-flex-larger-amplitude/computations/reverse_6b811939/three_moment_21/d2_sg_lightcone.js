'use strict';
// Periodic sine-Gordon collar followed by true normal geodesics of constant Fermi s.
// The full waist is reconstructed with exactly the public R1402 input coefficients.
// Numerical audits refer to the computed immersed open collar, with outward II.
const pi=Math.PI;
function solver(c=.18){
function readControls(text){
 const data=text.slice(text.indexOf('NATIVE = ('),text.indexOf('def waist():')).match(/'[-]?[0-9]+\/[0-9]+'/g).map(v=>{const [a,b]=v.slice(1,-1).split('/');return Number(a)/Number(b);});
 if(data.length!==36)throw Error('waist controls');
 const e=Array(12).fill(0);e[0]=1;for(let j=0;j<10;j++){e[j]+=data[26+j];e[j+2]-=data[26+j];}
 const X=[new Float64Array(49),new Float64Array(49)];for(let h=0;h<2;h++)for(let j=0;j<13;j++)for(let l=0;l<12;l++){const k=2*j+1,z=data[13*h+j]*e[l]/2;X[h][k+2*l]+=z;X[h][Math.abs(k-2*l)]+=(h||k>2*l?1:-1)*z;}return X;
}
function native(C,v){let y=0,z=0,dy=0,dz=0,yy=0,zz=0;for(let j=1;j<C[0].length;j+=2){const a=C[0][j],b=C[1][j],cs=Math.cos(j*v),sn=Math.sin(j*v);y+=a*sn;z+=b*cs;dy+=a*j*cs;dz-=b*j*sn;yy-=a*j*j*sn;zz-=b*j*j*cs;}
 const speed=Math.hypot(dy,dz),curv=(dy*zz-dz*yy)/speed**3;return [y,z,dy/speed,dz/speed,speed,curv];}
function inputs(C,N){if(C&&typeof C.provider==='function')return C.provider(N);
 const h=pi/(2*N),sig=new Float64Array(N+1),u=new Float64Array(N+1);
 let last=native(C,0);for(let i=0;i<N;i++){const mid=native(C,h*(i+.5)),end=native(C,h*(i+1)),du=a=>a[4]*Math.hypot(c,a[5]);
  sig[i+1]=sig[i]+h*(last[4]+4*mid[4]+end[4])/6;u[i+1]=u[i]+h*(du(last)+4*du(mid)+du(end))/6;last=end;}
 const cubic=(a,z,f)=>{
  let l=0,r=N;while(r-l>1){let m=(l+r)>>1;if(a[m]<=z)l=m;else r=m;}
  const A=a[l],B=a[r],p=(z-A)/(B-A),p2=p*p,p3=p*p2;
  // Invert the map by cubic Hermite, using its actual two analytic endpoint derivatives.
  const v0=l*h,v1=r*h,aa=f(native(C,v0)),bb=f(native(C,v1));
  return (2*p3-3*p2+1)*v0+(p3-2*p2+p)*(B-A)/aa+(-2*p3+3*p2)*v1+(p3-p2)*(B-A)/bb;
 };
 function material(q){const xi=cubic(sig,Math.max(0,Math.min(sig[N],q*sig[N]/(pi/2))),a=>a[4]),L=Math.min(N-1,Math.floor(xi/h)),a=native(C,L*h),b=native(C,xi),m=native(C,(xi+L*h)/2);const uu=t=>t[4]*Math.hypot(c,t[5]);return [u[L]+(xi-L*h)*(uu(a)+4*uu(m)+uu(b))/6,b];}
 return {P:4*u[N],r0:2*sig[N]/pi,material,w0:t=>2*Math.atan(native(C,cubic(u,Math.max(0,Math.min(u[N],t)),a=>a[4]*Math.hypot(c,a[5])))[5]/c)};
}
function makeWave(pr,fullNu,maxV){
 if(fullNu%4)throw Error('fullNu multiple of four');const N=fullNu/4,du=pr.P/fullNu,nv=Math.ceil(maxV/du)+5,p=P=>((P%(2*N)+2*N)%(2*N)),fold=x=>{x=p(x);return x>N?2*N-x:x;};
 // Exactly represent the homogeneous part of the wave at the Courant-one latitude grid.
 // Neumann reflection at both quarter endpoints follows from the two real material mirrors.
 const w=Array.from({length:nv+1},()=>new Float64Array(N+1));
 for(let j=0;j<=N;j++)w[0][j]=pr.w0(j*du);
 for(let j=0;j<=N;j++)w[1][j]=(w[0][fold(j-1)]+w[0][fold(j+1)]-du*du*Math.sin(w[0][j]))/2;
 for(let n=1;n<nv;n++){let a=w[n-1],b=w[n],o=w[n+1];
  for(let j=1;j<N;j++)o[j]=b[j-1]+b[j+1]-a[j]-du*du*Math.sin(b[j]);
  o[0]=2*b[1]-a[0]-du*du*Math.sin(b[0]);o[N]=2*b[N-1]-a[N]-du*du*Math.sin(b[N]);}
 function weights(t){const f=[],d=[];for(let i=-2;i<=3;i++){let z=1,dd=0;for(let j=-2;j<=3;j++)if(j!==i)z*=(t-j)/(i-j);
  for(let a=-2;a<=3;a++)if(a!==i){let zz=1/(i-a);for(let b=-2;b<=3;b++)if(b!==i&&b!==a)zz*=(t-b)/(i-b);dd+=zz;}
  f.push(z);d.push(dd);}return [f,d];}
 function evalAt(u,v){const uu=p(u/du),vv=v/du,ih=Math.floor(uu),iv=Math.floor(vv);
  if(iv+3>nv||iv< -1)throw Error('left SG rectangle at v='+v);
  const [x,xd]=weights(uu-ih),[y,yd]=weights(vv-iv);let W=0,U=0,V=0;
  const ii=[];for(let i=0;i<6;i++)ii[i]=fold(ih+i-2);
  for(let j=0;j<6;j++){const row=w[Math.abs(iv+j-2)];let value=0,der=0;for(let i=0;i<6;i++){value+=x[i]*row[ii[i]];der+=xd[i]*row[ii[i]];}
   W+=y[j]*value;U+=y[j]*der;V+=yd[j]*value;}return [W,U/du,V/du];}
 return {evalAt,du,nv,N};
}
function shape(w,z){const [u,v,b]=z,[W,wu,wv]=w.evalAt(u,v),a=W/2,k1=-c*Math.tan(a),k2=c/Math.tan(a),sb=Math.sin(b),cb=Math.cos(b),us=c*sb/Math.cos(a),vs=c*cb/Math.sin(a);
 return [us,vs,(wv*us+wu*vs)/2,k1*sb*sb+k2*cb*cb,(k1-k2)*sb*cb,k1*cb*cb+k2*sb*sb];}
function ellipseControls(){return [[0,-.59420442193033],[0,1.11260912664531]];}
function rhs(w,z){const [u,v,b,l,m]=shape(w,z),r=[u,v,b];
 for(let h=0;h<3;h++)r[3+h]=z[6+h];for(let h=0;h<3;h++){r[6+h]=l*z[12+h];r[9+h]=m*z[12+h];r[12+h]=-l*z[6+h]-m*z[9+h];}return r;}
function weightStencil(d){const order=10,n=11,rows=[];for(let k=0;k<n;k++){const a=[];for(let i=-5;i<=5;i++)a.push(i**k);a.push(k===d?(d===1?1:2):0);rows.push(a);}
 for(let i=0;i<n;i++){let j=i;for(let a=i+1;a<n;a++)if(Math.abs(rows[a][i])>Math.abs(rows[j][i]))j=a;[rows[i],rows[j]]=[rows[j],rows[i]];const den=rows[i][i];for(let z=i;z<=n;z++)rows[i][z]/=den;for(let b=0;b<n;b++)if(b!==i){const f=rows[b][i];for(let z=i;z<=n;z++)rows[b][z]-=f*rows[i][z];}}
 return rows.map(r=>r[n]);}
function run(C,opt={}){
 const pr=inputs(C,opt.native||16384),w=makeWave(pr,opt.nu||8192,opt.vmax||.13),Q=opt.Q||256,steps=opt.steps||90,depth=opt.depth||.025,dq=pi/(2*Q),h=depth/steps,wd=weightStencil(1),wdd=weightStencil(2);
 const states=Array.from({length:Q+1},(_,i)=>{const [u,[y,z,ty,tz]]=pr.material(i*dq);return [u,0,0,0,y,z,1,0,0,0,ty,tz,0,tz,-ty];});
 const step=(z,a,f)=>z.map((v,i)=>v+a*f[i]),dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
 let maxG=0,maxC=0,stages=[];let lastshape=null;
 for(let it=0;it<=steps;it++){
  const s=h*it,r=pr.r0*Math.cosh(c*s),p=pr.r0*c*Math.sinh(c*s),buf=[];
  if(it%(opt.auditStride||1)===0||it===steps){let G=0,Kmax=0,maxv=0,minn=1e9,maxn=-1e9,maxm=0,maxl=0,near=0,dev=0;
   const get=(k,i,base)=>{if(k<0)return states[-k][base+i]*(i===1?-1:1);if(k>Q)return states[2*Q-k][base+i]*(i===2?-1:1);return states[k][base+i];};
   for(let j=0;j<states.length;j++){
    const z=states[j],ss=shape(w,z),[l,m,n]=ss.slice(3);minn=Math.min(minn,n);if(maxn<n){maxn=n;near=j*dq;}maxm=Math.max(maxm,Math.abs(m));maxl=Math.max(maxl,Math.abs(l));maxv=Math.max(maxv,z[1]);
    const U=z.slice(6,9),V=[],B=[],M=[];for(let i=0;i<3;i++){let v=0,b=0,mm=0;for(let k=-5;k<=5;k++){const f=get(j+k,i,3)-z[3+i];v+=wd[k+5]*f;b+=wdd[k+5]*f;mm+=wd[k+5]*(get(j+k,i,6)-z[6+i]);}V[i]=v/(dq*r);B[i]=b/(dq*r)**2;M[i]=mm/(dq*r);}
    const N=cross(V,U),det=dot(N,N),E=dot(U,U),F=dot(U,V),g=dot(V,V),ell=l*dot(N,z.slice(12,15))/Math.sqrt(det),mx=dot(N,M)/Math.sqrt(det),nx=dot(N,B)/Math.sqrt(det),H=(ell*g+nx*E-2*mx*F)/(2*det),cv=Math.abs(H)+Math.sqrt(Math.max(0,H*H-(ell*nx-mx*mx)/det));
    G=Math.max(G,Math.abs((E+g-2)/2)+Math.hypot((E-g)/2,F));Kmax=Math.max(Kmax,cv);dev=Math.max(dev,Math.hypot(...V.map((v,i)=>v-z[9+i])));if(it===steps&&opt.keep)buf.push([...z.slice(3),l,m,n]);
   }
   maxG=Math.max(maxG,G);maxC=Math.max(maxC,Kmax);
   if(it===steps||it%(Math.max(1,Math.floor(steps/4)))===0)stages.push({s,r,p,G,actualC:Kmax,n:[minn,maxn],near,maxm,maxl,maxv,dev,axes:[states[0].slice(3,6),states[Q].slice(3,6)]});
   if(it===steps)lastshape=buf;
  }
  if(it===steps)break;
  for(let j=0;j<states.length;j++){const z=states[j],a=rhs(w,z),b=rhs(w,step(z,h/2,a)),d=rhs(w,step(z,h/2,b)),e=rhs(w,step(z,h,d));states[j]=z.map((v,i)=>v+h*(a[i]+2*b[i]+2*d[i]+e[i])/6);}
 }
 return {opt,period:pr.P,r0:pr.r0,du:w.du,vSteps:w.nv,maxG,maxC,stages,...(opt.keep?{rim:lastshape}:{})};
}
return {readControls,ellipseControls,inputs,makeWave,shape,rhs,run};}
const defaultSolver=solver(.18);if(typeof module!=='undefined')module.exports={...defaultSolver,solver};
if(typeof require!=='undefined'&&require.main===module){const fs=require('fs'),c=process.argv[2]==='ellipse'?defaultSolver.ellipseControls():defaultSolver.readControls(fs.readFileSync(process.argv[2],'utf8')),o=JSON.parse(process.argv[3]||'{}'),r=defaultSolver.run(c,o);if(process.argv[4])fs.writeFileSync(process.argv[4],JSON.stringify(r));delete r.rim;console.log(JSON.stringify(r));}
