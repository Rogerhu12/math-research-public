/* Floating nonlinear positive Dirichlet, geometric Cauchy transport, and full-angle continuation diagnostics. */
import {readFileSync} from "node:fs";
const rgen=readFileSync(new URL("./2026-12-06-e68bc6c3-amplitude-fourmode-riemann-certificate.mjs",import.meta.url),"utf8").split("const rgen=String.raw`")[1].split("`;")[0];

function refCore(x,y){let [p,v,H,E]=y,r=Math.exp(x),t=r*r,a=r*H,F=r**3*p,k=4+v,d=3+v,W=k/E-16,G=W*W*(1-16*F*F)-16*a*a/E*(16-1/E);
 const gamma=16*d*d*((H/E)**2-t*t*p*p*W*W)/G,V=-16*d*(d+t*gamma)/W-k*(k-1),D=16*d*d*(1/E-256*F*F)/G-1;
 return [p*v,V,H*D,2*t*E*gamma];}
function fact(n,nr){
 const E0=3.4,a0=1.573517928122735,b=.121,f=.022,nn=n+1,na=4*n+16,dx=-Math.log(.016)/(nr-1),m=Array.from({length:nn},(_,j)=>4*j),
 co=Array.from({length:na},(_,j)=>m.map((k)=>Math.cos(k*2*Math.PI*j/na/4))),si=co.map((_,j)=>m.map(k=>Math.sin(k*2*Math.PI*j/na/4))),
 mat=()=>new Float64Array(nn*nn),vec=()=>new Float64Array(nn),
 dot=(x,y)=>{let s=0;for(let j=0;j<nn;j++)s+=x[j]*y[j];return s;},mv=(A,v)=>{let y=vec();for(let i=0;i<nn;i++)for(let j=0;j<nn;j++)y[i]+=A[i*nn+j]*v[j];return y;},
 mm=(A,B)=>{let C=mat();for(let i=0;i<nn;i++)for(let k=0;k<nn;k++){let a=A[i*nn+k];if(a)for(let j=0;j<nn;j++)C[i*nn+j]+=a*B[k*nn+j];}return C;};
 function inv(A){let C=A.slice(),I=mat();for(let j=0;j<nn;j++)I[j*nn+j]=1;
  for(let j=0;j<nn;j++){let p=j;for(let i=j+1;i<nn;i++)if(Math.abs(C[i*nn+j])>Math.abs(C[p*nn+j]))p=i;if(p!==j)for(let k=0;k<nn;k++){let x=C[j*nn+k];C[j*nn+k]=C[p*nn+k];C[p*nn+k]=x;x=I[j*nn+k];I[j*nn+k]=I[p*nn+k];I[p*nn+k]=x;}let v=C[j*nn+j];for(let k=0;k<nn;k++){C[j*nn+k]/=v;I[j*nn+k]/=v;}for(let i=0;i<nn;i++)if(i!==j){let v=C[i*nn+j];for(let k=0;k<nn;k++){C[i*nn+k]-=v*C[j*nn+k];I[i*nn+k]-=v*I[j*nn+k];}}}return I;}
 let Y=Array(nr);Y[nr-1]=[f,b/f-4,a0,E0];for(let i=nr-1;i>0;i--){let x=(i-nr+1)*dx,y=Y[i],s=refCore(x,y),t=refCore(x-dx/2,y.map((v,k)=>v-dx*s[k]/2)),u=refCore(x-dx/2,y.map((v,k)=>v-dx*t[k]/2)),v=refCore(x-dx,y.map((v,k)=>v-dx*u[k]));Y[i-1]=y.map((z,k)=>z-dx*(s[k]+2*t[k]+2*u[k]+v[k])/6);}
 let iz=[],bi=[],lo=[],geom=[];
 for(let i=0;i<nr;i++){let A=mat(),B=mat(),C=mat();if(i===0){for(let j=0;j<nn;j++){B[j*nn+j]=-1/dx-m[j];C[j*nn+j]=1/dx;}}else if(i===nr-1){for(let j=0;j<nn;j++)B[j*nn+j]=1;}else{
 let x=(i-nr+1)*dx,r=Math.exp(x),[p,v,H,E]=Y[i],dy=refCore(x,Y[i]),F=r**4*p,z0=r*H,z1=F*(4+v)/r,gam=dy[3]/(2*r*E),K=gam/(r*E);geom[i]=[r,E,gam,K];
 for(let i0=0;i0<na;i0++){let c=co[i0][1],s=si[i0][1],zr=z0+z1*c,zt=-4*F*s,l=(H+dy[2]+F/r**2*((3+v)*(4+v)+dy[1])*c-gam*zr)/E,cc=zr/(r*E)-16*F*c/r**2,mix=-4*(z1-F/r)*s/(r*Math.sqrt(E));
 for(let j=0;j<nn;j++){let aa=cc/E*co[i0][j],bb=(l-cc*(1+r*gam)+2*K*r*zr)/E*co[i0][j]+2*mix/Math.sqrt(E)*si[i0][j]*m[j],dd=-l*co[i0][j]*m[j]*m[j]-(2*mix/Math.sqrt(E)+2*K*zt)*si[i0][j]*m[j];
 for(let k=Math.max(0,j-1);k<=Math.min(n,j+1);k++){let cf=(k?2:1)*co[i0][k]/na;
 A[k*nn+j]+=cf*(aa/dx**2-bb/(2*dx));B[k*nn+j]+=cf*(dd-2*aa/dx**2);C[k*nn+j]+=cf*(aa/dx**2+bb/(2*dx));}}}}
 if(i){let D=mm(A,bi[i-1]);for(let k=0;k<D.length;k++)B[k]-=D[k];}
 lo.push(A);iz.push(inv(B));bi.push(mm(iz[i],C));}
 function solve(rhs){let y=[];for(let i=0;i<nr;i++){let v=rhs[i].slice();if(i){let k=mv(lo[i],y[i-1]);for(let j=0;j<nn;j++)v[j]-=k[j];}y.push(mv(iz[i],v));}
 for(let i=nr-2;i>=0;i--){let v=mv(bi[i],y[i+1]);for(let j=0;j<nn;j++)y[i][j]-=v[j];}return y;}
 function nonlinear(c){let H=Array.from({length:nr},vec),rhs=Array.from({length:nr},vec);rhs[nr-1]=Float64Array.from(c);let lin=solve(rhs);H=lin;let err=10,it=0;
 for(;it<16&&err>2e-15;it++){for(let i=1;i<nr-1;i++){let hx=vec(),hh=vec(),vv=vec(),ww=vec(),vw=vec(),[r,E,gam,K]=geom[i];for(let j=0;j<nn;j++){hx[j]=(H[i+1][j]-H[i-1][j])/(2*dx);hh[j]=(H[i+1][j]-2*H[i][j]+H[i-1][j])/(dx*dx);vv[j]=-m[j]*H[i][j];ww[j]=-(m[j]**2)*H[i][j];vw[j]=-m[j]*(hx[j]-H[i][j]);}
 rhs[i].fill(0);for(let l=0;l<na;l++){let px=dot(hx,co[l]),pt=dot(vv,si[l]),axx=dot(hh,co[l])-(1+r*gam)*px,att=dot(ww,co[l])+px/E,amt=dot(vw,si[l]);let R=(axx*att-amt*amt)/(E*r*r)+K*(px*px/E+pt*pt);for(let j=0;j<nn;j++)rhs[i][j]-=(j?2:1)*co[l][j]*R/na;}}
 let H1=solve(rhs);err=0;for(let i=1;i<nr;i++)for(let j=0;j<nn;j++)err=Math.max(err,Math.abs(H1[i][j]-H[i][j]));H=H1;if(!Number.isFinite(err)||err>.2)throw Error("nonlinear positive iteration failed");}
 const d=vec(),dl=vec();for(let j=0;j<nn;j++){for(const [l,w] of [[1,25],[2,-48],[3,36],[4,-16],[5,3]]){d[j]+=w*H[nr-l][j]/(12*dx);dl[j]+=w*lin[nr-l][j]/(12*dx);}}return {d:Array.from(d),dl:Array.from(dl),err,it};}
 return nonlinear;
}

function carry(c,d,nn=512,mm=144){
const a0=1.573517928122735,b=.121,f=.022,E=3.4,g=Math.sqrt(E),R=1.55,k=.39,tk=.029802354237958587;
 let Jmin=Infinity,nmin=1,dermin=Infinity;
 function ray(v){
 let cc=Math.cos(v),ss=Math.sin(v),zr=a0+b*cc,zt=-4*f*ss,ztt=-16*f*cc,zttt=64*f*ss,zrt=-4*b*ss,zrtt=-16*b*cc;
 for(let j=0;j<c.length;j++){let m=4*j,s=Math.sin(j*v),co=Math.cos(j*v);
 zr+=d[j]*co;zt-=c[j]*m*s;ztt-=c[j]*m*m*co;zttt+=c[j]*m*m*m*s;zrt-=d[j]*m*s;zrtt-=d[j]*m*m*co;}
 let D=zr/E+ztt,U=(zrt-zt)/g,dt=zrt/E+zttt,du=(zrtt-ztt)/g,den=D*D+U*U,cb=D/Math.sqrt(den),sb=-U/Math.sqrt(den),be=Math.atan2(sb,cb),nz=Math.sqrt(1-zr*zr/E-zt*zt);
 let bt=(U*dt-D*du)/den,ell=g*(Math.sqrt(cb*cb+R*R-1)-cb),delta=Math.atan2(ell*sb,g+ell*cb),bn=be-delta,J=cb+ell*(1/g+bt);
 Jmin=Math.min(Jmin,J);nmin=Math.min(nmin,nz);if(!(D>0&&J>0&&nz>0))throw Error("input rim failed, J="+J);
 let cn=Math.cos(bn),sn=Math.sin(bn),Q=R*D*cn*cn/(nz*cb*J),P=-Q*sn/cn;return [v+4*g*delta,(P+k)/Q];}
 let initialA=new Float64Array(nn);for(let j=0;j<nn;j++){let th=2*Math.PI*j/nn,lo=0,hi=2*Math.PI;for(let p=0;p<43;p++){let m=(lo+hi)/2;if(ray(m)[0]>th)hi=m;else lo=m;}initialA[j]=ray((lo+hi)/2)[1];}
 let src=rgen.replace("K=144,J=12,N=1024","K="+mm+",J=12,N="+nn);let e=new Function("y","T",src+'let nt=420;for(let j=0;j<nt;j++)step(j*T/nt,y,T/nt);let q=[],p=[];for(let j=0;j<N;j++){let a=y[j],b=-y[(N-j)%N];q.push(2*kap/(a-b));p.push(kap*(a+b)/(a-b));}let dr=Float64Array.from(p),im=new Float64Array(N),ir=new Float64Array(N),ii=new Float64Array(N);fft(dr,im);for(let j=0;j<N;j++){let k=4*(j<=N/2?j:j-N),v=dr[j],x=im[j];dr[j]=-k*x;im[j]=k*v;if(k){ir[j]=x/k;ii[j]=-v/k;}}fft(dr,im,true);fft(ir,ii,true);return {q,p,dp:Array.from(dr),ip:Array.from(ir),w:w0*Math.exp(u0*T+kap*kap*T*T/2),u:u0+kap*kap*T};')(initialA,tk);
 e.info={Jmin,nmin};return e;
}function lens(d){let n=d.p.length;let src=rgen.replace('K=144,J=12,N=1024','K=144,J=12,N='+n);const deriv=new Function('a',src+'let r=Float64Array.from(a),im=new Float64Array(N);fft(r,im);for(let i=0;i<N;i++){let k=4*(i<N/2?i:i-N),w=r[i];r[i]=-k*im[i];im[i]=k*w;}fft(r,im,true);return r;');const V=d.p.map((v,j)=>v/d.q[j]),dr=deriv(V);function jac(t,i){let x=V[i]/Math.hypot(1,V[i]),z=Math.exp(-d.u*t);return 1-(Math.hypot(1,V[i])-z/Math.sqrt(1-x*x*z*z))*dr[i]/(d.u*(1+V[i]**2)**1.5);}let best=10,jj=0;for(let j=0;j<n;j++)if(jac(3,j)<0){let l=0,h=3;for(let k=0;k<40;k++){let t=(l+h)/2;if(jac(t,j)<0)h=t;else l=t;}if(h<best){best=h;jj=j;}}return [best,jj,Math.min(...d.q),Math.max(...d.q),dr[0],d.info.Jmin];}function ruled(d,times){
 const n=d.q.length,V=d.p.map((v,j)=>v/d.q[j]),be=V.map(v=>-Math.atan(v));let src=rgen.replace('K=144,J=12,N=1024','K=144,J=12,N='+n);const deriv=new Function('a',src+'let r=Float64Array.from(a),im=new Float64Array(N);fft(r,im);for(let i=0;i<N;i++){let k=4*(i<N/2?i:i-N),w=r[i];r[i]=-k*im[i];im[i]=k*w;}fft(r,im,true);return r;');let db=deriv(be);
 return times.map(t=>{let R=Math.exp(d.u*t),w=d.w*R,mq=1e9,Mq=-1,kp=0,minJ=20,Qx,Qy;for(let i=0;i<n;i++){let cb=Math.cos(be[i]),sb=Math.sin(be[i]),sb1=sb/R,cb1=Math.sqrt(1-sb1*sb1),ell=d.w/d.u*(R*cb1-cb),J=d.w*cb+ell*(d.u+db[i]),q=R*d.q[i]*d.w*cb1**2/(cb*J);minJ=Math.min(minJ,J);mq=Math.min(mq,q);Mq=Math.max(Mq,q);kp=Math.max(kp,q/(w*cb1**2));if(i===0)Qx=q;if(i===n/2)Qy=q;}return [t,w,minJ,mq,Mq,kp,Qx,Qy];});}
const n=Number(process.argv[2]||22),nr=Number(process.argv[3]||430),nn=Number(process.argv[4]||512),mm=Number(process.argv[5]||144);
const solve=fact(n,nr);
for(const height of [0,-1e-6,-3e-6,-1e-5,-1.5e-5]){const c=Array(n+1).fill(0);c[5]=height;const hh=solve(c),d=carry(c,hh.d,nn,mm);const obs={height,iterations:hh.it,update:hh.err,Jmin:d.info.Jmin,axes:[d.q[0],d.q[nn/2]],caustic:lens(d),ruled:ruled(d,[.025,.05,.075,.1])};console.log(JSON.stringify(obs));}
