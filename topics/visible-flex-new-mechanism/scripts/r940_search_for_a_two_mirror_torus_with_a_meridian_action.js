// Numerical search only. Evaluate with Node or run() in any ES2020 environment.
function model(P=5,Q=4,S=1.6,opts={}){
 const {sqrt,cos,sin,hypot,abs,PI,max,min}=Math,N=Math.ceil((2*P+1)*S),M=2*Math.ceil((Q+1)*S)+1,U=N*M,B=2*Q+1;
 const arr=n=>new Float64Array(n),list=(n,f)=>Array.from({length:n},(_,i)=>f(i));
 let tab=(R,H,fun)=>list(R,i=>list(3,k=>Float64Array.from(list(H,j=>fun(i,k,j)))));


 let C=tab(N,P+1,(i,k,j)=>(j?Math.SQRT2:1)*cos(j*(i+.5)*PI/N+k*PI/2)*(j/2)**k);
 let A=tab(N,P+1,(i,k,j)=>Math.SQRT2*sin((j+.5)*(i+.5)*PI/N+k*PI/2)*((2*j+1)/4)**k);
 let XQ=tab(N,P+1,(i,k,j)=>Math.SQRT2*cos((j+.5)*(i+.5)*PI/N+k*PI/2)*((2*j+1)/4)**k);
 let W=tab(M,B,(i,k,j)=>(j?Math.SQRT2:1)*cos(((j+1)>>1)*2*i*PI/M+(k-(j>0&&!(j%2)?1:0))*PI/2)*(((j+1)>>1)/1.5)**k);

 let ids=[[0,0],[0,0],[0,0]],basis=[],scale=[];
 for(let k=0;k<3;k++){ids[k][0]=basis.length;for(let i=0;i<=P;i++)for(let j=0;j<B;j++)basis.push([k,i,j]);ids[k][1]=basis.length}
 for(let [k,i,j] of basis)scale.push(1/sqrt(.35+((2*i+(k===1?0:1))/4)**2+(((j+1)>>1)/1.5)**2));
 let T=basis.length;
 function seed(R=3.25,r=1.32,h=.55,rz=1.55,tw=PI/2,extra=0,gamma=0,eta=0) {
  let p=arr(T);
  for(let i=0;i<N;i++)for(let j=0;j<M;j++){
   let u=(i+.5)*PI/(2*N),v=2*PI*j/M+PI-tw*cos(2*u)+eta*cos(4*u), z=h*cos(2*u)+rz*sin(v)+extra*(cos(4*u))*(1-cos(v)),rad=R+r*cos(v)+gamma*cos(4*u),x=cos(u)*rad,y=sin(u)*rad;
   for(let k=0;k<T;k++){let [type,s,t]=basis[k];p[k]+=W[j][0][t]*(type===2?y*A[i][0][s]:(type?z*C[i][0][s]:x*XQ[i][0][s]))/(U*scale[k])}
  }
  return p
 }
 const Y=arr(U*6),H=arr(U*6),F=[arr(U*6),arr(U*6),Y],G=[arr(U*6),arr(U*6),H],L=list(3,()=>arr(B)),J=arr(N),E=arr(U),X=arr(U),R=arr(U);
 function table(p){
  for(let type=0;type<3;type++){
   let A0=type===2?A:(type===1?C:XQ),f=F[type];
   for(let i=0;i<N;i++){
    let [l0,l1,l2]=L,[a0,a1,a2]=A0[i];l0.fill(0);l1.fill(0);l2.fill(0);
    for(let k=ids[type][0];k<ids[type][1];k++){
     let [,s,t]=basis[k],u=p[k]*scale[k];
     l0[t]+=u*a0[s];l1[t]+=u*a1[s];l2[t]+=u*a2[s];
    }
    for(let j=0;j<M;j++){
     let [w0,w1,w2]=W[j],z=(i*M+j)*6,b0=0,b1=0,b2=0,b3=0,b4=0,b5=0;
     for(let k=0;k<B;k++){
       b0+=l0[k]*w0[k]; b1+=l1[k]*w0[k]; b2+=l0[k]*w1[k]; b3+=l2[k]*w0[k];b4+=l1[k]*w1[k]; b5+=l0[k]*w2[k];
     }
     f[z]=b0;f[z+1]=b1;f[z+2]=b2;f[z+3]=b3;f[z+4]=b4;f[z+5]=b5;
    }
   }
  }
  let f=F[0],g=F[1];
  J.fill(0);let norm=0;
  for(let i=0;i<U;i++){
   let u=6*i;
   let a=f[u+1],b=Y[u+1],c=g[u+1],d=f[u+2],e=Y[u+2],h=g[u+2];
   norm+=(E[i]=a*a+b*b+c*c);J[(i/M)|0]+=(R[i]=d*d+e*e+h*h)/M;X[i]=a*d+b*e+c*h
  }
  return norm/U
 }
 function err(p,opt={}){
  let {wc=.5,wd=.2,wp=.2,ws=.1,wm=.0,mc=.96,mr=1.05,ml=1.48,ma=4.90,mb=1.01,verbose=false}=opt;
  let norm=table(p),q=arr(T),v=0,e0=0,e1=0,e2=0,e3=0,peak=0,foo=1e99,cur=0,rho=1e99,jmin=1e99,jmax=0,diam=0,sm=0;
  H.fill(0);G[0].fill(0);G[1].fill(0);
  let [f,g]=F,[fx,fz]=G,fy=H;
  for(let i=0;i<U;i++){
   let u=6*i,row=(i/M)|0,jm=J[row],z0=f[u],z1=Y[u],z2=g[u],a=f[u+1],b=Y[u+1],c=g[u+1],d=f[u+2],e=Y[u+2],h=g[u+2];
   let xx=E[i],xy=X[i],yy=R[i],deg=max(1e-15,xx*yy-xy*xy),cc=sqrt(deg),nx=(b*h-c*e)/cc,ny=(c*d-a*h)/cc,nz=(a*e-b*d)/cc;
   let k0=xx-norm,k1=xy,k2=yy-jm;
   e0+=Math.log(norm*jm/deg);
   let tu=1/norm-yy/deg,tv=2*xy/deg,tw=1/jm-xx/deg,iac=0,ibc=0,icc=0;
   let l=f[u+3]*nx+Y[u+3]*ny+g[u+3]*nz,m=f[u+4]*nx+Y[u+4]*ny+g[u+4]*nz,n=f[u+5]*nx+Y[u+5]*ny+g[u+5]*nz;
   for(let o=-1;o<=1;o+=2){
    let t0=o*l-mc*xx,t1=o*m-mc*xy,t2=o*n-mc*yy,del=sqrt((t0-t2)**2+4*t1*t1+1e-18),err=(t0+t2+del)/2;
    if(err>0){let ae=2*err*wc,du=ae*(1+(t0-t2)/del)/2,dv=ae*2*t1/del,dw=ae-du;
     iac+=o*du;ibc+=o*dv;icc+=o*dw;tu-=mc*du;tv-=mc*dv;tw-=mc*dw;e1+=err*err}
    if(verbose){let tr=(o*(l*yy+n*xx-2*m*xy))/deg,kd=(l*n-m*m)/deg;cur=max(cur,(tr+sqrt(max(0,tr*tr-4*kd)))/2)}
   }
   if(iac||ibc||icc){
    let da=iac*f[u+3]+ibc*f[u+4]+icc*f[u+5],db=iac*Y[u+3]+ibc*Y[u+4]+icc*Y[u+5],dc=iac*g[u+3]+ibc*g[u+4]+icc*g[u+5],e0=da*nx+db*ny+dc*nz;
    let jx=(da-e0*nx)/cc,jy=(db-e0*ny)/cc,jz=(dc-e0*nz)/cc;
    fx[u+1]=e*jz-h*jy;fy[u+1]=h*jx-d*jz;fz[u+1]=d*jy-e*jx;
    fx[u+2]=jy*c-jz*b;fy[u+2]=jz*a-jx*c;fz[u+2]=jx*b-jy*a;
    fx[u+3]=iac*nx;fy[u+3]=iac*ny;fz[u+3]=iac*nz;
    fx[u+4]=ibc*nx;fy[u+4]=ibc*ny;fz[u+4]=ibc*nz;
    fx[u+5]=icc*nx;fy[u+5]=icc*ny;fz[u+5]=icc*nz;
   }
   let r=sqrt(z0*z0+z1*z1),ds=sqrt(r*r+z2*z2),dle=max(0,ds-ma),rle=min(0,r-mr);
   e2+=dle*dle+rle*rle;e3+=min(0,z0)**2+min(0,z1)**2;
   let u1=2*wd*dle/ds,u2=2*wd*rle/r;
   fx[u]=(u1+u2)*z0+2*wp*min(0,z0);fy[u]=(u1+u2)*z1+2*wp*min(0,z1);fz[u]=u1*z2;
   let jlow=min(0,jm-(mb/1.5)**2),jtop=max(0,jm-1.75**2);
   e3+=ws/wp*(jlow*jlow+jtop*jtop);tw+=2*ws*(jlow+jtop);
   let nlow=min(0,norm-(3.6/4)**2);e3+=ws/wp*(nlow*nlow);tu+=2*ws*nlow;
   let mlow=min(0,sqrt(norm)-ml/4);sm+=mlow*mlow;tu+=wm*mlow/sqrt(norm);
   fx[u+1]+=2*tu*a+tv*d;fy[u+1]+=2*tu*b+tv*e;fz[u+1]+=2*tu*c+tv*h;
   fx[u+2]+=tv*a+2*tw*d;fy[u+2]+=tv*b+2*tw*e;fz[u+2]+=tv*c+2*tw*h;
   if(verbose){
    peak=max(peak,(abs(k0/norm+k2/jm)+hypot(k0/norm-k2/jm,2*k1/sqrt(norm*jm)))/2);
    foo=min(foo,cc);diam=max(diam,ds);rho=min(rho,r);jmin=min(jmin,sqrt(jm)*1.5);jmax=max(jmax,sqrt(jm)*1.5)
   }
  }
  v=(e0+wc*e1+wd*e2+wp*e3+wm*sm)/U;
  for(let type=0;type<3;type++){
   let A0=type===2?A:(type===1?C:XQ),f=G[type];
   for(let i=0;i<N;i++){
    let [l0,l1,l2]=L,[a0,a1,a2]=A0[i];l0.fill(0);l1.fill(0);l2.fill(0);
    for(let j=0;j<M;j++){
     let [w0,w1,w2]=W[j],z=(i*M+j)*6,b0=f[z],b1=f[z+1],b2=f[z+2],b3=f[z+3],b4=f[z+4],b5=f[z+5];
     for(let k=0;k<B;k++){
       l0[k]+=b0*w0[k]+b2*w1[k]+b5*w2[k];l1[k]+=b1*w0[k]+b4*w1[k];l2[k]+=b3*w0[k]
     }
    }
    for(let k=ids[type][0];k<ids[type][1];k++){
     let [,s,t]=basis[k];
     q[k]+=(l0[t]*a0[s]+l1[t]*a1[s]+l2[t]*a2[s])*scale[k]/U
    }
   }
  }
  return {v,g:q,e:[e0/U,e1/U,e2/U,e3/U],peak,foo,cur,rho,diam,jmin,jmax,l:sqrt(norm)*4}
 }
 function report(p,opt={}){let obj=err(p,{...opt,verbose:true});delete obj.g;return obj}
 return {err,report,seed,basis,scale,T,N,M,F,Y,table}
}
function bfg(p,err,I=300,m=24,eps=1e-13) {
const dot=(a,b)=>{let s=0;for(let i=0;i<a.length;i++)s+=a[i]*b[i];return s},add=(a,b,t)=>{for(let i=0;i<a.length;i++)a[i]+=t*b[i];return a};
let H=[],F=err(p),sc=1;
for(let j=0;j<I;j++){
 let d=F.g.slice();
 for(let i=H.length-1;i>=0;i--){let h=H[i]; h.a=dot(h.s,d)/h.v;add(d,h.y,-h.a)}
 for(let i=0;i<d.length;i++)d[i]*=sc;
 for(let h of H) add(d,h.s,h.a-dot(h.y,d)/h.v);
 let v=dot(d,F.g); if(v<eps)break;
 let t=1,L=null,q;
 for(let i=0;i<25;i++){
  q=add(p.slice(),d,-t); L=err(q);
  if(L.v<=F.v-.0001*v*t)break;
  t*=Math.max(.1,Math.min(.5,v*t/(2*(L.v-F.v+v*t))));
 }
 if(L.v>F.v)break;
 let s=add(q.slice(),p,-1), y=add(L.g.slice(),F.g,-1),w=dot(s,y);
 if(w>1e-17){H.push({s,y,v:w});if(H.length>m)H.shift();sc=Math.max(1e-8,Math.min(1e4,w/dot(y,y)))}
 p=q;F=L;
}
return p
}
function run(){
 const m=model(5,4,1.4),fine=model(5,4,3.5),o={wc:4,wd:3,wp:3,ws:4,mc:.96,mb:1.15};
 const seeds=[[.3,.6,.45,.2,0],[.9,0,.52,.55,0],[.1,.85,.72,.25,.75],[.3,1.24,0,.73,.77],[.4,0,.9,.65,0]];
 return seeds.map(([h,w,e,g,t])=>{
   const s=m.seed(3.2,1.35,h,1.38,w,e,g,t),p=bfg(s,u=>m.err(u,o));
   return {h,w,e,g,t,fit:m.report(p,o),offGrid:fine.report(p,o)}
 })
}
if(typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
