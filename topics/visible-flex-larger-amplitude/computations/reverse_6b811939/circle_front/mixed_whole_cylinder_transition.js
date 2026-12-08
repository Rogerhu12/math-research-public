'use strict';
const L=220, end=7.04, period=8*Math.PI, edge=3.5, Z=[.01,1,100];
function tail(n,k,t){let s=0,b=1;for(let j=0;j<=n;j++){if(j>=k)s+=b*t**j*(1-t)**(n-j);b=b*(n-j)/(j+1);}return s;}
function gate(v){
 const e=.25;if(v>=e)return [v,1];if(v<=-e)return [0,0];
 const t=(e+v)/(2*e),d=tail(9,5,t);
 return [2*e*(t*d-tail(10,6,t)/2),d];
}
function axis(u){
 let x=u-4*Math.PI*Math.floor((u+2*Math.PI)/(4*Math.PI)),c=Math.cos(x),s=Math.sin(x),v=Math.abs(x);
 if(v<=Math.PI/2)return [Math.SQRT2*s,Math.SQRT2*c];if(v>=3*Math.PI/2)return [0,0];
 const [p,d]=gate(Math.sin(v));return [Math.SQRT2*Math.sign(x)*p,Math.SQRT2*d*c];
}
function coeff(t,xi,slim){const u=(t+xi)/2,v=(t-xi)/2,[H,Hp]=axis(u);let [k,kp]=axis(v);
 if(slim){const x=v-4*Math.PI*Math.floor((v+2*Math.PI)/(4*Math.PI)),a=Math.abs(x),p=(a-.2)/.3,eta=p<=0?0:p>=1?1:tail(9,5,p),ep=p>0&&p<1?630*p**4*(1-p)**4/.3:0;
  k=.0001*Math.SQRT2*Math.sin(x)*(1-eta);kp=.0001*Math.SQRT2*(Math.cos(x)*(1-eta)-Math.sign(x)*Math.sin(x)*ep);}
 return [u,v,-H,-Hp,k,kp];}
function forms(r,s,h,k,z){
 const h1=h*Math.sqrt(z/(2*r)),h2=-k/Math.sqrt(2*s*z),w=Math.sqrt(1-h1*h1-h2*h2);
 if(!(w>0))throw Error('inadmissible physical root');
 return [[r*(1-2*h1*h1),-2*r*h1*h2,2*r*w*h1],[-2*s*h1*h2,s*(1-2*h2*h2),2*s*w*h2]];
}
function curv(r,s,ru,rv,su,sv,h,hp,k,kp,z){
 const p=Math.sqrt(z/(2*r)),q=-1/Math.sqrt(2*s*z),a=p*h,b=q*k,w=Math.sqrt(1-a*a-b*b);
 const U=[1-2*a*a,-2*a*b,2*w*a],V=[-2*a*b,1-2*b*b,2*w*b],dot=(x,y)=>x[0]*y[0]+x[1]*y[1]+x[2]*y[2];
 const deriv=(d,e)=>{let wj=-(a*d+b*e)/w;return [-2*(w*d+a*wj),-2*(w*e+b*wj),-4*(a*d+b*e)];};
 const nu=deriv(p*hp-a*ru/2,-b*su/2),nv=deriv(-a*rv/2,q*kp-b*sv/2);
 const l=dot(U,nu)/r,n=dot(V,nv)/s,m=(dot(V,nu)/r+dot(U,nv)/s)/2;
 return Math.abs((l+n)/2)+Math.hypot((l-n)/2,m);
}
function run(n=256,slim=false){
 if(!Number.isInteger(n)||n<128)throw Error('n>=128 required');
 const T=slim?4.08:end,V=slim?.55:edge,dx=period/n,ns=Math.ceil(T/(.46*dx)),dt=T/ns,dim=2+3*Z.length,size=dim*n;
 const temp=()=>new Float64Array(size),Y=temp(),w=temp(),a=temp(),b=temp(),c=temp(),d=temp(),init=new Float64Array((dim-2)*n);
 const idx=(i,j)=>(i+j+n)%n,xi=i=>(i-n/2)*dx;
 const der=(Y,j,i)=>(8*(Y[j*n+idx(i,1)]-Y[j*n+idx(i,-1)])-(Y[j*n+idx(i,2)]-Y[j*n+idx(i,-2)]))/(12*dx);
 for(let i=0;i<n;i++){
  const [u,v,h,hp,k,kp]=coeff(0,xi(i),slim),r=L-hp*kp,RS=r*(1+Math.sqrt(1-(h*k/r)**2));
  Y[i]=Y[n+i]=Math.log(RS/(2*L));
  for(let j=0;j<Z.length;j++){const [U,V]=forms(r,r,h,k,Z[j]);for(let l=0;l<3;l++)init[(3*j+l)*n+i]=(U[l]-V[l])/2;}
 }
 const out=Z.map(z=>({z,gram:0,Cfield:0,flatGram:0,cylinderGram:0}));let stations=0,can=Infinity,core=0,rv=[1e9,0,1e9,0],corner=0,side=0;
 function rhs(y,t,outVec,observe=false){for(let i=0;i<n;i++){
  const [u,v,h,hp,k,kp]=coeff(t,xi(i),slim),R=2*L*Math.exp(y[i]),S=2*L*Math.exp(y[n+i]),rr=Math.sqrt(S/R),m=h*k*rr/R,d=h*k/(rr*S),px=der(y,0,i),py=der(y,1,i),
  xt=((1-m)*px+2*hp*k*rr/R)/(1+m),yt=(-(1-d)*py+2*h*kp/(rr*S))/(1+d),e=(h*k)**2/(R*S),r=R*(1+e)/2,s=S*(1+e)/2;
  outVec[i]=xt;outVec[n+i]=yt;
  const accept=observe&&Math.abs(u)<=edge&&Math.abs(v)<=V;
  if(accept){stations++;rv=[Math.min(rv[0],r),Math.max(rv[1],r),Math.min(rv[2],s),Math.max(rv[3],s)];can=Math.min(can,2*r-100*Math.max(h*h,k*k*r/s)-.01*Math.min(h*h,k*k*r/s));
   if(h===0&&k===0)corner++;else if(h===0||k===0)side++;
   if(Math.abs(u)<(slim?.15:3*Math.PI/4)&&Math.abs(v)<.101){const ref=L+(slim?.0002:2)*Math.cos(u)*Math.cos(v);core=Math.max(core,Math.abs(r-ref),Math.abs(s-ref));}
  }
  for(let j=0;j<Z.length;j++){const [U,V]=forms(r,s,h,k,Z[j]),off=2+3*j,F=[],G=[];for(let l=0;l<3;l++){const ft=(U[l]+V[l])/2;outVec[(off+l)*n+i]=ft;if(accept){const fx=init[(3*j+l)*n+i]+der(y,off+l,i);F.push(ft+fx);G.push(ft-fx);}}
   if(accept){let ru=xt+px,rvv=xt-px,su=yt+py,sv=yt-py,eu=(2*h*hp*k*k/(R*S)-e*(ru+su))/(1+e),ev=(2*k*kp*h*h/(R*S)-e*(rvv+sv))/(1+e);
    const C=curv(r,s,ru+eu,rvv+ev,su+eu,sv+ev,h,hp,k,kp,Z[j]),P=out[j],dot=(x,y)=>x[0]*y[0]+x[1]*y[1]+x[2]*y[2],
    gram=Math.max(Math.abs(dot(F,F)/r**2-1),Math.abs(dot(G,G)/s**2-1),Math.abs(dot(F,G)/(r*s)));
    P.Cfield=Math.max(P.Cfield,C);P.gram=Math.max(P.gram,gram);if(h===0||k===0)P.cylinderGram=Math.max(P.cylinderGram,gram);if(h===0&&k===0)P.flatGram=Math.max(P.flatGram,gram);
   }
  }
 }}
 for(let it=0;it<ns;it++){let t=it*dt;rhs(Y,t,a,true);for(let j=0;j<size;j++)w[j]=Y[j]+dt*a[j]/2;
  rhs(w,t+dt/2,b);for(let j=0;j<size;j++)w[j]=Y[j]+dt*b[j]/2;rhs(w,t+dt/2,c);for(let j=0;j<size;j++)w[j]=Y[j]+dt*c[j];
  rhs(w,t+dt,d);for(let j=0;j<size;j++)Y[j]+=dt*(a[j]+2*b[j]+2*c[j]+d[j])/6;
 }
 rhs(Y,T,a,true);return {n,ns,end:T,edge,V,slim,stations,corner,side,minmax:rv,minUniformBOverZ:can,retainedMetricDifference:core,out};
}
module.exports={run,axis,forms,coeff};
if(require.main===module)console.log(JSON.stringify(run(Number(process.argv[2]||256),Number(process.argv[3]||0)!==0)));