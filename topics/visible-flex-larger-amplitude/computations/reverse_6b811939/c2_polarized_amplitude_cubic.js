'use strict';
const R=require('./c2_polarized_radius'),A=require('./c2_polarized_amplitude_price'),V=require('./c2_polarized_continuation');
const pi=Math.PI,dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],keys=['X','U','W','A','M','N'];
function deriv(x,y,i){const first=Math.min(x.length-5,Math.max(0,i-2));let d=0,dd=0;for(let k=first;k<first+5;k++){let a=1,b=0,c=0;for(let t=first;t<first+5;t++)if(k!==t){const v=x[k]-x[t],r=(x[i]-x[t])/v;c=c*r+2*b/v;b=b*r+a/v;a*=r;}d+=(y[k]-y[i])*b;dd+=(y[k]-y[i])*c;}return [d,dd];}
function solve(w,n,j,base,nq=16){const a=base||A.solve(w,n),N=a.N,s=a.g.map(t=>t.s),g=a.g,z=a.z,lo=Array(N).fill(0),hi=Array(N).fill(0),diag=Array(N).fill(1),f=Array(N).fill(0),bump=Array(N).fill(0),A0=Array(N).fill(0),D0=Array(N).fill(0),L0=Array(N).fill(0),wterm=j*j-1;let im=1;
 for(let i=1;i<N-1;i++){if(g[i].B>g[im].B)im=i;const t=g[i],model={...t,zbias:t.dir>0?0:a.m.w.H};for(let l=0;l<nq;l++){const q=pi*l/nq,c=Math.cos(j*q),st=Math.sin(j*q),ap=R.geom(model,1,q,1),bt=R.geom(model,0,q,1),az=ap.U.map((v,k)=>(v-bt.U[k])/t.w),aq=ap.W.map((v,k)=>v-bt.W[k]),y=A.field(a,i,q),yz=y[1].map(v=>v/t.w),yq=y[2];
 A0[i]-=2*c*dot(aq,yq)/(nq*t.r);D0[i]-=2*c*dot(az,yz)/nq;L0[i]-=2*st*(dot(az,yq)+dot(aq,yz))/nq;}}
 for(let i=1;i<N-1;i++){const t=g[i],v=-t.K/(t.r*t.w**3),left=z[i]-z[i-1],right=z[i+1]-z[i];lo[i]=2/(left*(left+right));hi[i]=2/(right*(left+right));diag[i]=wterm*v-lo[i]-hi[i];
 f[i]=j*v*A0[i]+j*D0[i]/t.r+deriv(z,L0,i)[0]/t.r;const x=(s[i]-s[im])/(.17*a.m.L);bump[i]=Math.abs(x)<1?(1-x*x)**4:0;}
 function td(rhs,fix){let b=diag.slice(),h=hi.slice(),v=rhs.slice();if(fix){b[im]=1;h[im]=0;v[im]=0;}
 for(let i=1;i<N;i++){const k=(fix&&i===im?0:lo[i])/b[i-1];b[i]-=k*h[i-1];v[i]-=k*v[i-1];}
 let y=Array(N).fill(0);for(let i=N-1;i>=0;i--)y[i]=(v[i]-(i+1<N?h[i]*y[i+1]:0))/b[i];return y;}
 let q=td(f,j===2),coef=0,work=0;const op=x=>lo[im]*x[im-1]+diag[im]*x[im]+hi[im]*x[im+1];
 if(j===2){const y=td(bump,true);coef=(f[im]-op(q))/(op(y)-bump[im]);q=q.map((t,i)=>t+coef*y[i]);for(let i=1;i<N-1;i++)work+=coef*bump[i]*g[i].B*(z[i+1]-z[i-1])/2;}
 const rr=Array(N).fill(0),vv=Array(N).fill(0);for(let i=1;i<N-1;i++){const t=g[i],p=t.dir*t.p/t.w;rr[i]=A0[i]-j*q[i];vv[i]=(t.r*deriv(z,q,i)[0]-L0[i]+wterm*p*q[i]-j*p*A0[i])/j;}
 return {j,coef,work,max:[rr,q,vv].map(x=>Math.max(...x.map(Math.abs))),prof:[rr,q,vv].map(arr=>arr.map((v,i)=>[v,...deriv(s,arr,i)]))};}
function field(doc,i,q){const j=doc.j,P=doc.prof[0][i],Q=doc.prof[1][i],W=doc.prof[2][i],c=Math.cos(j*q),s=Math.sin(j*q),
 a=k=>[P[k]*c,Q[k]*s,W[k]*c],d=k=>[-(j*P[k]+Q[k])*s,(P[k]+j*Q[k])*c,-j*W[k]*s];return [a(0),a(1),d(0),a(2),d(1),[-((j*j+1)*P[0]+2*j*Q[0])*c,-((j*j+1)*Q[0]+2*j*P[0])*s,-j*j*W[0]*c]];}
function audit(w,n,bs,nq=20,nt=12){const a=A.solve(w,n),x=solve(w,n,2,a),y=solve(w,n,6,a),b=w.b*bs;let G=0,C=0,at,ct,min=Infinity;
 for(let i=1;i<a.N-1;i++){const t=a.g[i],model={...t,zbias:t.dir>0?0:a.m.w.H};for(let l=0;l<nq;l++){
 const q=pi*l/nq,ref=R.geom(model,b,q,1),E=dot(ref.U,ref.U),FF=dot(ref.U,ref.W),GG=dot(ref.W,ref.W),D=E*GG-FF*FF,h=A.field(a,i,q),p=field(x,i,q),v=field(y,i,q);
 for(let k=1;k<nt;k++){const u=Math.cos(pi*k/nt),f=R.geom(model,b,q,u),sc=b*b*(1-u*u),J=keys.map((key,j)=>f[key].map((z,i)=>z+sc*(h[j][i]+b*u*(p[j][i]+v[j][i])))),[,U,V,l,m,n]=J,e=dot(U,U),ff=dot(U,V),g=dot(V,V),er=e-E,fr=ff-FF,gr=g-GG,tr=(GG*er+E*gr-2*FF*fr)/(2*D),eps=Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-(er*gr-fr*fr)/D)),c=cross(U,V),det=dot(c,c),no=c.map(t=>t/Math.sqrt(det)),ll=dot(no,l),mm=dot(no,m),nn=dot(no,n),H=(e*nn+g*ll-2*ff*mm)/(2*det),K=(ll*nn-mm*mm)/det,Cp=Math.abs(H)+Math.sqrt(Math.max(0,H*H-K));
 if(!(det>0&&Number.isFinite(Cp+eps)))throw Error('invalid cubic world');if(eps>G){G=eps;at=[t.s,q,u];}if(Cp>C){C=Cp;ct=[t.s,q,u];}min=Math.min(min,det/D);
 }}}
 return {n,bs,nq,nt,G,C,min,at,ct,projection:x.coef,work:x.work,k2Max:x.max,k6Max:y.max};}
module.exports={solve,field,audit};