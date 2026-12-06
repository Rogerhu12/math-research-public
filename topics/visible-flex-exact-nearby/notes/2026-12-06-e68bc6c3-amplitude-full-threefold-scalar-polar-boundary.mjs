const vec=n=>new Float64Array(n),mx=(r,c)=>Array.from({length:r},()=>vec(c));

function curvatureFactory(jn,north,N,T,iters){
 const dt=T/N,alpha=.835,beta=-.3975,S=Math.acosh(Math.exp(4)/.998);
 function cap(t){if(!north){const s=S-t,u=Math.tanh(s),q=1/Math.cosh(s);return {u,e:0,T:q*q/.998};}
 const v=5.2-t,X=1/(alpha/2+(1-alpha/2)*Math.cosh(2*v)+.75*Math.sinh(2*v)),h=alpha+beta*X;return {u:Math.sqrt(1-X*h),e:beta*X/h,T:X*Math.sqrt(h)};}
 const tab=Array.from({length:N+1},(_,i)=>cap((i-N)*dt)),m=4*jn+12;
 const C=Array.from({length:m},(_,i)=>Array.from({length:jn},(_,j)=>Math.cos(Math.PI*(i+.5)*(j+1)/m))),V=Array.from({length:m},(_,i)=>Array.from({length:jn},(_,j)=>Math.sin(Math.PI*(i+.5)*(j+1)/m)));

 const ga=[.0694318442029737,.330009478207572,.669990521792428,.930568155797026],wg=[.173927422568727,.326072577431273,.326072577431273,.173927422568727];
 const integ=Array.from({length:N},(_,i)=>ga.map((x,h)=>{const z=cap((i+x-N)*dt),ix=Math.max(0,Math.min(i-1,N-3)),p=i+x-ix,ww=[];
  for(let q=0;q<=3;q++){let w=1;for(let k=0;k<=3;k++)if(k!==q)w*=(p-k)/(q-k);ww.push(w);}
  return {u:z.u,wt:z.T*wg[h]*dt,ix,ww,forwardN:Array.from({length:jn},(_,j)=>Math.exp(-3*(j+1)*(1-x)*dt)),backN:Array.from({length:jn},(_,j)=>Math.exp(-3*(j+1)*x*dt))};
 }));
 function run(A,linear=null,weights=false){
 const Q=mx(N+1,jn),M=mx(N+1,jn),H=vec(N+1),G=mx(N+1,jn+1);
  for(let i=0;i<=N;i++)for(let j=0;j<jn;j++)Q[i][j]=2*A[j]*Math.exp(3*(j+1)*(i-N)*dt)*tab[N].T/tab[i].T;
 let drift=0;for(let iter=0;iter<iters;iter++){for(let i=0;i<=N;i++){const g=G[i];g.fill(0);let e=tab[i].e;for(let l=0;l<m;l++){let a=H[i],b=0;for(let j=0;j<jn;j++){a+=(Q[i][j]+M[i][j])*C[l][j]/2;b+=(Q[i][j]-M[i][j])*V[l][j]/2;}const y=linear?linear.ga[i][l]*a+linear.gb[i][l]*b:(b*b+(1+e)*a*a)/(1+a)-e*a;g[0]+=y/m;for(let j=0;j<jn;j++)g[j+1]+=2*y*C[l][j]/m;}}
  const old=M[N].slice();
  for(let i=0;i<N;i++){H[i+1]=H[i]*tab[i].T/tab[i+1].T;for(let j=0;j<jn;j++)M[i+1][j]=M[i][j]*Math.exp(-3*(j+1)*dt)*tab[i].T/tab[i+1].T;
   for(const x of integ[i]){for(let j=0;j<=jn;j++){let g=0;for(let k=0;k<4;k++)g+=x.ww[k]*G[x.ix+k][j];const v=x.wt/tab[i+1].T*g;if(!j)H[i+1]+=x.u*v;else M[i+1][j-1]+=x.forwardN[j-1]*(x.u+3*j)*v;}}}
  for(let j=0;j<jn;j++)Q[N][j]=2*A[j]-M[N][j];for(let i=N-1;i>=0;i--){for(let j=0;j<jn;j++)Q[i][j]=Q[i+1][j]*Math.exp(-3*(j+1)*dt)*tab[i+1].T/tab[i].T;
   for(const x of integ[i])for(let j=1;j<=jn;j++){let g=0;for(let k=0;k<4;k++)g+=x.ww[k]*G[x.ix+k][j];Q[i][j-1]+=x.backN[j-1]*(3*j-x.u)*x.wt/tab[i].T*g;}}
  drift=Math.max(...old.map((v,j)=>Math.abs(v-M[N][j])));
 }const out={mean:H[N],db:Array.from(M[N],v=>-v),drift};if(weights){const ga=mx(N+1,m),gb=mx(N+1,m);for(let i=0;i<=N;i++)for(let l=0;l<m;l++){let a=H[i],b=0;for(let j=0;j<jn;j++){a+=(Q[i][j]+M[i][j])*C[l][j]/2;b+=(Q[i][j]-M[i][j])*V[l][j]/2;}let e=tab[i].e;ga[i][l]=((1+e)*(2*a+a*a)-b*b)/(1+a)**2-e;gb[i][l]=2*b/(1+a);}out.tangent=dir=>run(dir,{ga,gb},false);}return out;}
 return run;
}

function cosProduct(a,b){const n=a.length-1,r=vec(n+1);for(let i=0;i<=n;i++)for(let j=0;j<=n;j++){
 const v=a[i]*b[j]*.5;if(i+j<=n)r[i+j]+=v;r[Math.abs(i-j)]+=v;}return r;}
function sinCos(a,b){const n=a.length-1,r=vec(n+1);for(let i=1;i<=n;i++)for(let j=0;j<=n;j++){
 const v=a[i]*b[j]*.5;if(i+j<=n)r[i+j]+=v;if(i>j)r[i-j]+=v;else if(i<j)r[j-i]-=v;}return r;}
const plus=(a,b)=>a.map((v,j)=>v+b[j]), meanProd=(a,b)=>a.reduce((t,x,j)=>t+x*b[j]*(j?.5:1),0);
function geometry(w,u,r,A,d,cr,dA=null,xi=0,dc=null){
 const n=A.length,zero=vec(n+1),q=Float64Array.of(1+cr.mean,...A),B=Float64Array.of(0,...A.map((v,i)=>v+cr.db[i])),ddA=dA||vec(n);
 const dq=Float64Array.of(dc?dc.mean:0,...ddA),dB=Float64Array.of(0,...ddA.map((v,i)=>v+(dc?dc.db[i]:0)));
 let D=zero.slice(),dD=zero.slice(),L,phi,h,vth,dL,dphi,dh,dvth;
 for(let k=0;k<6;k++){
 let cf=D.slice();cf[0]=1;const ad=cosProduct(q,D),bd=sinCos(B,cf),dad=plus(cosProduct(dq,D),cosProduct(q,dD)),dbd=plus(sinCos(dB,cf),sinCos(B,dD));
 L=zero.slice();phi=zero.slice();h=zero.slice();vth=zero.slice();dL=zero.slice();dphi=zero.slice();dh=zero.slice();dvth=zero.slice();
 h[0]=(w/d+r*(q[0]+ad[0]))/u;dh[0]=(-w/d*xi+r*(dq[0]+dad[0]))/u;
 for(let j=1;j<=n;j++){let f=3*j;L[j]=A[j-1]+ad[j]+u*bd[j]/f;phi[j]=L[j]/(u*u-f*f);vth[j]=-f*phi[j];h[j]=u*r*phi[j]-r*bd[j]/f;
 dL[j]=ddA[j-1]+dad[j]+u*dbd[j]/f;dphi[j]=dL[j]/(u*u-f*f);dvth[j]=-f*dphi[j];dh[j]=u*r*dphi[j]-r*dbd[j]/f;}
 if(k===5)break;
 const bh=sinCos(B,h),ap=sinCos(vth,q),dbh=plus(sinCos(dB,h),sinCos(B,dh)),dap=plus(sinCos(dvth,q),sinCos(vth,dq));
 D=D.map((v,j)=>j?(r*bh[j]+r*r*ap[j])/(3*j):0);dD=dD.map((v,j)=>j?(r*dbh[j]+r*r*dap[j])/(3*j):0);
 }
 const vw=phi.map(y=>w*r*d*y),pw=h.map(y=>w*d*y),dv=dphi.map((y,j)=>w*r*d*(y+xi*phi[j])),dp=dh.map((y,j)=>w*d*(y+xi*h[j]));
 const cf=D.slice();cf[0]=1;vw[0]=d*d/2*(meanProd(h,h)+r*r*meanProd(vth,vth)+meanProd(cf,cf));
 dv[0]=2*xi*vw[0]+d*d*(meanProd(h,dh)+r*r*meanProd(vth,dvth)+meanProd(cf,dD));
 return {v:vw,p:pw,dv,dp,L,phi,D,h};
}
function invert(mat){const n=mat.length,m=mat.map((row,i)=>{const r=vec(2*n);r.set(row);r[n+i]=1;return r;});for(let k=0;k<n;k++){
 let piv=k;for(let j=k+1;j<n;j++)if(Math.abs(m[j][k])>Math.abs(m[piv][k]))piv=j;if(Math.abs(m[piv][k])<1e-14)throw Error('singular normalized scalar port');
 [m[piv],m[k]]=[m[k],m[piv]];let d=m[k][k];for(let j=k;j<2*n;j++)m[k][j]/=d;for(let i=0;i<n;i++)if(i!==k){let f=m[i][k];for(let j=k;j<2*n;j++)m[i][j]-=f*m[k][j];}}
 return m.map(row=>row.slice(n));}
/**
 * Numerical full-polar graph for R484, in physical cos(3j theta) coefficients.
 * The input includes its mean at index zero. w is the actual metric cut radius.
 * On the north p is already negated to the common bridge material clock.
 * The returned J uses the same in/out coefficient convention, including mean.
 * Pad extends the solved angular chart with exactly zero requested v coefficients.
 * This is a finite numerical evaluation of the proved Banach-space graph.
 */
export function scalarPolarPort(v,opts={}){
 if(v.length<2||!(opts.w>0))throw Error('supply the scalar cosine trace and positive cut radius w');
 const north=!!opts.north,w=opts.w,pad=opts.pad??5,n=v.length-1+pad,e=opts.volterraSteps??120,tm=opts.volterraTime??14,it=opts.volterraIterations??5,sig=opts.sign??-1;
 const y=.835/2+(1-.835/2)*Math.cosh(10.4)+.75*Math.sinh(10.4),r=north?Math.sqrt(.835/y-.3975/(y*y)):.998*Math.exp(-4),u=Math.sqrt(1-r*r);
 const curve=curvatureFactory(n,north,e,tm,it),V=vec(n+1);V.set(v);let d=-w*r+sig*u*Math.sqrt(2*v[0]-w*w),A=vec(n),acc=Infinity,g,cap;
 for(let pass=0;pass<10;pass++){cap=curve(A);g=geometry(w,u,r,A,d,cap);let dm=(V[0]-g.v[0])/d;acc=Math.abs(dm/d);const next=A.map((a,j)=>{let f=3*(j+1),da=((u*u-f*f)*V[j+1]/(w*r*d)-g.L[j+1])/(1+u/f);acc=Math.max(acc,Math.abs(da));return a+da;});if(acc<3e-15)break;A=next;d+=dm;}
 cap=curve(A,null,!!opts.jacobian);g=geometry(w,u,r,A,d,cap);
 const sg=north?-1:1,out={p:Array.from(g.p.slice(0,v.length),x=>sg*x),pFull:Array.from(g.p,x=>sg*x),vCheck:Array.from(g.v),d0:d,A:Array.from(A),a0:cap.mean,B:Array.from(A,(a,i)=>a+cap.db[i]),u,rho:r,w,north,normalizedDefect:acc,volterraChange:cap.drift};
 if(!opts.jacobian)return out;
 const Vx=mx(n+1,n+1),Px=mx(v.length,n+1),S=Float64Array.from({length:n+1},(_,j)=>j?(u*u-9*j*j)/(w*r*d*(1+u/(3*j))):1/(d*d));
 for(let j=0;j<=n;j++){const dir=vec(n);if(j)dir[j-1]=1;const dc=j?cap.tangent(dir):null,k=geometry(w,u,r,A,d,cap,dir,j?0:1,dc);
 for(let i=0;i<=n;i++)Vx[i][j]=S[i]*k.dv[i];for(let i=0;i<v.length;i++)Px[i][j]=sg*k.dp[i];}
 const Q=invert(Vx);out.J=Array.from({length:v.length},(_,i)=>Array.from({length:v.length},(_,j)=>{let s=0;for(let k=0;k<=n;k++)s+=Px[i][k]*Q[k][j];return s*S[j];}));return out;
}
