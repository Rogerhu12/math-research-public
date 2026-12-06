/* Finite Fourier/polar Cauchy experiment for the overshooting S4 cap.
   Run with Node.js. There are no npm dependencies.
   All cutoffs are actual approximations. The assembled cap is open unless a
   complete angular and Cartesian seam residual has been controlled.
   Optional positional arguments are J and fixed leading polar Dirichlet value. */

/* Finite frame order at every saved vertex is X, unit meridian S, unit angular
   T, oriented normal nu=T cross S. Cauchy parity rows alone do not measure
   Cartesian closure. world() reports actual sampled Gram, position/frame weld,
   diameter of the two hypothesized copies, and a material-latitude witness.
   Third CLI argument 'frames' includes the mesh and saved world frames as JSON. */
function shape(o){
 let k=o.k||.5,aa=Math.atan(k),ap=k/(1+k*k)**1.5,ad=aa*o.d,C=o.C||2.7,W1=o.W1||Math.max(.08,1.65*Math.abs(aa-ad)/C),W2=o.W2??.5,W3=o.W3||1.55*Math.abs(Math.PI/2-ad)/C,T=W1+W2+W3;
 function angle(x){
 if(x<=W1){let z=x/W1,f=z*z*(3-2*z),fp=6*z*(1-z);return [aa+(ad-aa)*f+W1*ap*z*(1-z)**2, (ad-aa)*fp/W1+ap*(1-z)*(1-3*z)]}
 if(x<=W1+W2)return [ad,0];
 let z=(x-W1-W2)/W3,f=z*z*(3-2*z),fp=6*z*(1-z);return [ad+(Math.PI/2-ad)*f,(Math.PI/2-ad)*fp/W3];
 }
 return {T,angle,force:x=>{let [a,b]=angle(x);return -Math.sin(a)*b}}
}

function linear(o,shape){
 const {angle,T}=shape(o),h=T/(o.steps||600),k=o.k||.5,m=o.m||2;let v=[1,k**2/6,k/6,k/2],C=0;
 let add=(v,b,h)=>v.map((x,i)=>x+b[i]*h),dv=(x,v)=>{
 let [a,b]=angle(x),s=Math.sin(a),c=Math.cos(a),[r,y,d,z]=v;C=Math.max(C,Math.abs(b),s/r);return [c,m*s*d/(r*r),m*r*b*y/(s*s),s]};
 for(let i=0;i<(o.steps||600);i++){
 let x=i*h,A=dv(x,v),B=dv(x+h/2,add(v,A,h/2)),D=dv(x+h/2,add(v,B,h/2)),E=dv(x+h,add(v,D,h));v=v.map((a,i)=>a+h*(A[i]+2*B[i]+2*D[i]+E[i])/6)}
 return {r:v[0],B:v[1]*v[0],A:v[2],z:v[3],T,C,gap:2*v[2]/(2*v[0])};
}

function diam(o,sh){
 let {angle,T}=sh(o),N=600,h=T/N,r=1,z=o.k/2,arr=[];
 for(let i=0;i<=N;i++){arr.push([r,z]);let [a]=angle((i+.5)*h);r+=h*Math.cos(a);z+=h*Math.sin(a)}
 let zf=arr.at(-1)[1],d=zf,cn=o.k;for(let i=0;i<=N;i++){let [r,z]=arr[i],a=angle(i*h);d=Math.max(d,Math.hypot(r,zf-z));cn=Math.max(cn,Math.abs(Math.sin(a[0])/r),Math.abs(a[1]))}for(let i=0;i<=100;i++){let t=i/100;d=Math.max(d,Math.hypot(t,zf-o.k*t*t/2))}
 return {D:2*d,C:cn,cd:2*d*cn,r:arr.at(-1)[0],z:zf};
}

function polar(k,amp,order=10){
 const b=128, put=(M,i,j,x)=>{if(x){let key=b*i+j;M.set(key,(M.get(key)||0)+x)}},sum=new Map, ds=[];
 const der=(P,a,d)=>{let out=new Map;for(let [ij,v]of P){let i=(ij/b)|0,j=ij%b;if(i<a||j<d)continue;for(let s=0;s<a;s++)v*=i-s;for(let s=0;s<d;s++)v*=j-s;put(out,i-a,j-d,v)}return out};
 function prod(out,a,c,coef,shift=0){for(let [p,x]of a)for(let [q,y]of c){let u=p+q+shift;out.set(u,(out.get(u)||0)+x*y*coef)}}
 for(let w=1;w<=order;w++){
 let P=new Map, rhs=new Map;
 for(let a=1;a<w;a++){
 const X=ds[a],Y=ds[w-a];prod(rhs,X.a,Y.a,1);prod(rhs,X.zz,Y.bb,-1);prod(rhs,X.a,Y.a,k*k,b+1);prod(rhs,X.zz,Y.bb,-k*k,b+1);prod(rhs,X.e,Y.a,-k*k);prod(rhs,X.z,Y.b,k*k);
 }
 for(let [ij,v]of rhs){let i=(ij/b)|0,j=ij%b,coef=-v/(k*(i+1)*(j+1));put(P,i+1,j+1,coef);put(P,Math.max(i-j,0),Math.max(j-i,0),-coef)}
 if(w<=amp.length){put(P,2*w,0,amp[w-1]/2);put(P,0,2*w,amp[w-1]/2)}
 let E=new Map;for(let [ij,v]of P){let i=(ij/b)|0,j=ij%b;put(sum,i,j,v);put(E,i,j,v*(i+j))}
 ds[w]={z:der(P,1,0),b:der(P,0,1),a:der(P,1,1),zz:der(P,2,0),bb:der(P,0,2),e:E};
 }
 return function(q,r=1){
 const t=Math.max(1e-8,r);
 let fr=k*t,fq=0,frq=0,fqq=0,frr=k,f=k*t*t/2;
 for(let [ij,v]of sum){let i=(ij/b)|0,j=ij%b,n=i-j,m=i+j,c=Math.cos(n*q),s=Math.sin(n*q),c0=v*t**m,c1=c0/t,c2=c1/t;
 f+=c0*c;fr+=m*c1*c;frr+=m*(m-1)*c2*c;fq-=n*c0*s;frq-=m*n*c1*s;fqq-=n*n*c0*c;}
 let p=1/Math.hypot(1,k*t),nx=-Math.sqrt(1-p*p*fr*fr-fq*fq/(t*t));
 return {M:p*(frq-fq/t)/nx,N:(fqq+t*p*p*fr)/nx,L:(p*p*frr-k*k*t*p**4*fr)/nx,nx,fr,fq,f};
 }
}

function fields(o,shape){
 const {angle,T}=shape(o), J=o.j||5,n=6*J+4,steps=o.steps||150;
 const k=o.k,l=o.l,w=k*Math.sqrt(l*l-1),wz=w/l,p0=1/Math.hypot(1,k);
 const theta=Array.from({length:n},(_,i)=>(i+.5)*Math.PI/(2*n)),vlen=2*J+2;
 const cs=theta.map(q=>Array.from({length:J+1},(_,j)=>Math.cos(2*j*q))),sn=theta.map(q=>Array.from({length:J+1},(_,j)=>Math.sin(2*j*q)));
 const init=new Float64Array(vlen);init[2*J+1]=1;
 for(let i=0;i<n;i++){let c=Math.cos(theta[i]),s=Math.sin(theta[i]),A=Math.sqrt(1-w*w*c*c),B=Math.sqrt(1+wz*wz*s*s),L=-l*k*B*p0/A,G=-k*A*p0/(l*B),M=(G-L)*s*c*p0,N=L*s*s+G*c*c;if(o.polar){let cc=o.polar(theta[i]);M=cc.M;N=cc.N}for(let j=0;j<=J;j++){init[j]+=(j?2:1)*N*cs[i][j]/n;if(j)init[J+j]+=2*M*sn[i][j]/n;}}
 let worst=0,nhi=-99,bad=false;
 function dv(x,v){
 if(o.record)o.record(x,v);let r=v[2*J+1],[a,b]=angle(x),p=Math.cos(a),acc=-Math.sin(a)*b,out=new Float64Array(vlen),Cf=new Float64Array(J+1);
 for(let i=0;i<n;i++){let nn=v[0],mm=0;for(let j=1;j<=J;j++){nn+=v[j]*cs[i][j];mm+=v[J+j]*sn[i][j]}
 nhi=Math.max(nhi,nn/r**2);let L=(mm*mm-r*acc)/nn, cc=Math.abs((L+nn/r**2)/2)+Math.hypot((L-nn/r**2)/2,mm/r);worst=Math.max(worst,cc);
 if(!Number.isFinite(cc)||cc>30||nn>0)bad=true;for(let j=0;j<=J;j++)Cf[j]+=(j?2:1)*L*cs[i][j]/n;
 }
 for(let j=0;j<=J;j++){out[j]=(j?2*j*v[J+j]:0)+r*p*Cf[j]+p/r*v[j];if(j)out[J+j]=-2*j*Cf[j]-p/r*v[J+j]}out[2*J+1]=p;
 return out;
 }
 const add=(v,b,h)=>v.map((a,i)=>a+h*b[i]);let v=init,h=T/steps,stop=T;
 for(let i=0;i<steps;i++){let x=i*h,A=dv(x,v),B=dv(x+h/2,add(v,A,h/2)),C=dv(x+h/2,add(v,B,h/2)),D=dv(x+h,add(v,C,h));v=v.map((a,j)=>a+h*(A[j]+2*B[j]+2*C[j]+D[j])/6);if(bad){stop=x+h;break}}
 const residual=[];for(let j=1;j<=J;j++)residual.push(v[(j%2)?j:J+j]);
 return {bad,stop,T,peak:worst,nhi,r:v[2*J+1],N:Array.from(v.slice(0,J+1)),M:Array.from(v.slice(J+1,2*J+1)),residual};
}

function solve(O,x0,functions){
 let [fi,sh,po]=functions, J=O.j, sc=O.c1, x=Array.from(x0), history=[];
 const loss=(x)=>Math.max(...x.map(Math.abs)), res=(x)=>{const a=[sc,...x.slice(1)], P=po(O.k,a,O.order||8);return fi({...O,l:1,d:x[0],polar:P},sh)};
 const lin=(A,z)=>{let n=z.length,M=A.map((r,i)=>[...r,z[i]]);for(let j=0;j<n;j++){let k=j;for(let i=j+1;i<n;i++)if(Math.abs(M[i][j])>Math.abs(M[k][j]))k=i;[M[j],M[k]]=[M[k],M[j]];let t=M[j][j];if(Math.abs(t)<1e-14)throw Error('singular');for(let k=j;k<=n;k++)M[j][k]/=t;for(let i=0;i<n;i++)if(i!==j){t=M[i][j];for(let k=j;k<=n;k++)M[i][k]-=t*M[j][k]}}
 return M.map(r=>r[n])};
 for(let it=0;it<(O.it||12);it++){
 let F=res(x),err=loss(F.residual);history.push([err,F.peak,F.bad]);if(err<(O.tol||1e-9)||F.bad)break;
 const dx=x.map((v,i)=>i?Math.max(8e-13,Math.abs(v)*2e-5,(Math.abs(sc)**(i+1))*1e-4):1e-5);
 let cols=x.map((v,i)=>{let y=x.slice();y[i]+=dx[i];let a=res(y);return a.residual.map((b,j)=>(b-F.residual[j])/dx[i])});
 let A=cols.map((_,j)=>cols.map(c=>c[j])),dd=lin(A,F.residual.map(v=>-v));
 let accept=false;for(let step=1;step>=1/64;step/=2){let y=x.map((a,i)=>a+step*dd[i]),g=res(y);if(!g.bad&&loss(g.residual)<err){x=y;accept=true;break}}
 if(!accept)break;
 }
 return {x,history,F:res(x)}
}

function world(O,zero,functions){
 const [fi,sh,po]=functions,J=O.j,n=O.nq||48,nr=O.nr||64,cap=po(O.k,[O.c1,...zero.slice(1)],O.order),g=sh({...O,d:zero[0]}),T=g.T,h=T/O.steps;
 let stages=[];const fs=fi({...O,l:1,d:zero[0],polar:cap,record:(x,v)=>stages.push(v.slice())},sh);
 let F=new Float64Array(12*n),theta=Array.from({length:n},(_,i)=>2*Math.PI*i/n), x0=cap(0,0).f;
 for(let i=0;i<n;i++){let q=theta[i];F.set([x0,0,0,0,Math.cos(q),Math.sin(q),0,-Math.sin(q),Math.cos(q),-1,0,0],12*i)}
 const up=(B,j,L,m,sc,A)=>{for(let d=0;d<3;d++){A[j+d]=sc*B[j+3+d];A[j+3+d]=sc*L*B[j+9+d];A[j+6+d]=sc*m*B[j+9+d];A[j+9+d]=-sc*(L*B[j+3+d]+m*B[j+6+d])}};
 const add=(v,dv,step)=>v.map((a,i)=>a+step*dv[i]);
 const advance=(v,era,step)=>{let A=era(0,v),B=era(1,add(v,A,step/2)),C=era(2,add(v,B,step/2)),D=era(3,add(v,C,step));
 return v.map((a,i)=>a+step*(A[i]+2*B[i]+2*C[i]+D[i])/6)};
 let gram=0,capGram=0,complete=[],frames=[],maxC=0,maxCg=0;
 const weights=theta.map((_,j)=>{let z=0;for(let m=1;m<n/2;m++)z-=2*m*Math.sin(m*theta[j])/n;return z});
 function measure(R,side){
 let ring=[];for(let i=0;i<n;i++){let qq=[0,0,0];for(let j=0;j<n;j++){let v=weights[(n+i-j)%n];for(let d=0;d<3;d++)qq[d]+=F[12*j+d]*v}
 let a=0,b=0,c=0;for(let d=0;d<3;d++){a+=F[12*i+3+d]**2;b+=qq[d]**2/(R*R);c+=qq[d]*F[12*i+3+d]/R}
 let e=Math.abs((a+b-2)/2)+Math.hypot((a-b)/2,c);if(side)gram=Math.max(gram,e);else capGram=Math.max(capGram,e);
 ring.push(Array.from(F.slice(12*i,12*i+3)));
 }complete.push(ring);if(O.full)frames.push({side:side?"shoulder":"disk",radius:R,X_S_T_nu:Array.from(F)})}
 complete.push([[x0,0,0]]);
 const absc=[0,.5,.5,1];
 for(let i=0;i<nr;i++){
 F=advance(F,(p,B)=>{let r=(i+absc[p])/nr,A=new Float64Array(B.length),s=Math.hypot(1,O.k*r);
 for(let j=0;j<n;j++){let z=cap(theta[j],r),R=Math.max(1e-8,r),m=z.M/R,nn=z.N/(R*R),L=z.L;
 maxCg=Math.max(maxCg,Math.abs((L+nn)/2)+Math.hypot((L-nn)/2,m));up(B,12*j,L,m,s,A)}return A},1/nr);
 if(i%Math.max(1,Math.floor(nr/15))===0||i+1===nr)measure((i+1)/nr,0);
 }
 let cs=theta.map(q=>Array.from({length:J+1},(_,m)=>Math.cos(2*m*q))),sn=theta.map(q=>Array.from({length:J+1},(_,m)=>Math.sin(2*m*q)));
 let r=1;
 for(let i=0;i<stages.length/4;i++){
 F=advance(F,(p,B)=>{let v=stages[4*i+p],R=v[2*J+1],a=g.angle((i+absc[p])*h),acc=-Math.sin(a[0])*a[1],A=new Float64Array(B.length);
 for(let j=0;j<n;j++){let M=0,N=v[0];for(let m=1;m<=J;m++){N+=v[m]*cs[j][m];M+=v[J+m]*sn[j][m]}let L=(M*M-R*acc)/N,m=M/R,nn=N/(R*R);maxC=Math.max(maxC,Math.abs((L+nn)/2)+Math.hypot((L-nn)/2,m));up(B,j*12,L,m,1,A)}return A},h);
 r=i+1<stages.length/4?stages[4*(i+1)][2*J+1]:fs.r;
 if(i%Math.max(1,Math.floor(O.steps/42))===0||i+1===stages.length/4)measure(r,1);
 }
 const rim=complete.at(-1),xc=rim.reduce((a,p)=>a+p[0],0)/n,map=p=>[2*xc-p[0],p[2],-p[1]],lin=p=>[-p[0],p[2],-p[1]],vec=(i,block)=>Array.from(F.slice(12*i+3*block,12*i+3*block+3));
 let weld=[0,0,0,0];for(let i=0;i<n;i++)for(let b=0;b<4;b++){let p=vec(i,b),q=vec((i+n/4)%n,b),z=b?lin(q):map(q);
 if(b===1)z=z.map(v=>-v);weld[b]=Math.max(weld[b],Math.hypot(...p.map((v,j)=>v-z[j])))}
 let marks=0,markIndex=[];for(let i=0;i<complete.length;i++){let a=complete[i].map(p=>[Math.abs(p[0]-xc),Math.hypot(p[1],p[2])]);for(let j=0;j<a.length;j++)for(let k=0;k<j;k++){let m=Math.hypot(a[j][0]-a[k][0],a[j][1]-a[k][1]);if(m>marks){marks=m;markIndex=[i,j,k]}}}
 let X=complete.flat(1),both=[...X,...X.map(map)],D2=0;for(let j=0;j<both.length;j++)for(let k=0;k<j;k++){let A=both[j],B=both[k];let d=(A[0]-B[0])**2+(A[1]-B[1])**2+(A[2]-B[2])**2;if(d>D2)D2=d}
 return {gram,capGram,weld,xc,marks,markIndex,Dsample:Math.sqrt(D2),Csample:Math.max(maxC,maxCg),rimH:(rim[0][0]-rim[n/4][0])/2,rings:O.full?complete:undefined,frames:O.full?frames:undefined};
}function referenceAndThreeModeShot(J=3,c1=.001,full=false) {
  const O={k:.4,C:2.1,W2:.35,j:J,c1,steps:420,order:10,tol:1e-9,it:15};
  const initial=[2.4565/Math.atan(O.k),...Array(J-1).fill(0)];
  let output, prev=c1/Math.ceil(c1/.00005), x=initial;
  for(let a=prev;a<=c1*(1+1e-12);a=Math.min(c1,a*1.35)){
    output=solve({...O,c1:a},x.map((v,j)=>j?v*(a/prev)**(j+1):v),[fields,shape,polar]);
    if(output.F.bad||output.history.at(-1)[0]>1e-7)break;
    x=output.x;prev=a;if(a===c1)break;
  }
  const observed={...O,d:output.x[0]};
  return {parameters:observed,ap:observed.d*Math.atan(O.k),linear:linear(observed,shape),
      reference:diam(observed,shape),finite:output,world:world({...observed,nq:48,nr:52,full},output.x,[fields,shape,polar])};
}
if(typeof require==='function'&&require.main===module) {
 const J=Number(process.argv[2]||3),c1=Number(process.argv[3]||.001);
 if(!Number.isInteger(J)||J<1||J>10||!(c1>0&&c1<.2))throw Error('Require integer J in [1,10] and c1 in (0,.2).');
 console.log(JSON.stringify(referenceAndThreeModeShot(J,c1,process.argv[4]==='frames'),null,2));
}
