'use strict';
const d=.93,F0=.546,Q=2.6,c=1.296,w=.11,L=.332,R=.292,flow=.015;
// node r940_verify_the_negative_waist_and_its_supporting_center_curve.js
// This run only uses the elementary Taylor polynomials below.
function sin(a){if(Math.abs(a)>3.2)throw Error('sine domain');let x=-a*a;return a*(1+x*(1/6+x*(1/120+x*(1/5040+x*(1/362880+x*(1/39916800+x*(1/6227020800+x*(1/1307674368000+x*(1/355687428096000+x*(1/121645100408832000+x*(1/51090942171709440000+x*(1/25852016738884976640000+x/15511210043330985984000000))))))))))))}
function cos(a){if(Math.abs(a)>3.2)throw Error('cosine domain');let x=-a*a;return 1+x*(1/2+x*(1/24+x*(1/720+x*(1/40320+x*(1/3628800+x*(1/479001600+x*(1/87178291200+x*(1/20922789888000+x*(1/6402373705728000+x*(1/2432902008176640000+x*(1/1124000727777607680000+x*(1/620448401733239439360000+x/403291461126605635584000000))))))))))))}
function sinh(a){if(Math.abs(a)>.31)throw Error('sinh domain');let x=a*a;return a*(1+x*(1/6+x*(1/120+x*(1/5040+x*(1/362880+x*(1/39916800+x*(1/6227020800+x/1307674368000)))))))}
function tan(a){return sin(a)/cos(a)}
function initial(M){
 const N=4*M,h=Q/N,r=new Float64Array(N+1),k=new Float64Array(N+1);
 let a=F0,b=0;
 for(let i=0;i<=N;i++){
  const x=i*h,t=Math.min(1,Math.max(0,(x-c)/w+.5));r[i]=a;k[i]=t*t*t*(10+t*(-15+6*t));
  const p=d*d*sin(a),q=d*d*b*cos(a),u=d*d*(p*cos(a)-b*b*sin(a)),v=d*d*(q*cos(a)-(3*b*p)*sin(a)-b**3*cos(a));
  a+=h*(b+h*(p/2+h*(q/6+h*u/24)));b+=h*(p+h*(q/2+h*(u/6+h*v/24)));
 }
 function total(t){
   let z=0;for(let i=0;i<N;i+=2){let f=j=>d*sin((r[j]+(t-r[j])*k[j])*.5);z+=(f(i)+4*f(i+1)+f(i+2))*h/3;}return z
 }
 let lo=2.56,hi=2.62;
 for(let j=0;j<35;j++){let a=.5*(lo+hi);if(total(a)<Math.PI/2)lo=a;else hi=a;}
 const f=new Float64Array(M+1),x=f.slice(),y=f.slice(),a1=f.slice(),t=(lo+hi)*.5,alpha=i=>r[i]+(t-r[i])*k[i];
 let xx=0,yy=0,p=0,l=0;
 for(let i=0;i<=N;i+=2){
  if(i%4===0){let m=i/4;f[m]=alpha(i);x[m]=xx;y[m]=yy;a1[m]=p;}
  if(i===N)break;
  const r1=alpha(i)/2,r2=alpha(i+1)/2,r3=alpha(i+2)/2,b1=d*sin(r1),b2=d*sin(r2),b3=d*sin(r3),v1=cos(r1)*h/3,v2=4*cos(r2)*h/3,v3=cos(r3)*h/3,dp=(b1+4*b2+b3)*h/3,ph=p+(5*b1+8*b2-b3)*h/12;
  xx+=v1*cos(p)+v2*cos(ph)+v3*cos(p+dp);
  yy+=v1*sin(p)+v2*sin(ph)+v3*sin(p+dp);p+=dp;l+=v1+v2+v3;
 }
 for(let i=0;i<=M;i++)y[i]-=yy;
 return {f,x,y,a:a1,z:{upper:t,turn:p,quarter:l,x:xx,y:yy,amp:xx-yy,strong:d*tan(t*.5),weak:d/tan(F0*.5),valid:[total(t-2e-6),total(t+2e-6)]}};
}

// alpha solves sine-Gordon. Integrate on the two half-cones, restoring the
// physical and hyperbolic frames after removing their common angle eta.
function model(M,trace){
 const {sqrt,abs,max,min,hypot}=Math;
 const {f,x,y,a,z}=initial(M),h=Q/M,h2=h*h,D=d*d*h2/48,goal=sinh(d*L),T=1.27,J=Math.floor(T/h);
 const v=()=>new Float64Array(M+1),ss=f.map(t=>sin(t)),R1=v(),L1=v(),R0=v(),L0=v(),A=v(),E=v(),stack=new Float64Array(15*(M+1)),end=Array.from({length:M+1},()=>[]);
 let prev=ss.slice(),now=ss.slice(),fp=f.slice(),ep=v(),diagR=v(),diagL=v(),triR=v(),triL=v();
 for(let i=0;i<=M;i++){
  const j=i*15;stack[j]=x[i];stack[j+1]=y[i];stack[j+3]=cos(a[i]);stack[j+4]=sin(a[i]);stack[j+8]=1;stack[j+9]=sin(a[i]);stack[j+10]=-cos(a[i]);stack[j+14]=1;
 }
 function sample(i,Y,g,e){
  const j=i*15,t=stack.slice(j,j+15),ce=cos(e),se=sin(e),V=t[14],U=t[13],m=sqrt(U*U+V*V),c=V/m,s=U/m,u=c*ce-s*se,b=s*ce+c*se,p=d*tan(g/2),z=-d*d/p,k=u*u*p+b*b*z,q=u*b*(p-z),n=u*u*z+b*b*p;
  let r=t.slice();for(let l=0;l<3;l++){r[3+l]=c*t[3+l]-s*t[6+l];r[6+l]=s*t[3+l]+c*t[6+l];}
  return [...r,Y,g,e,k,q,n,u]
 }
 let lmin=99,amin=99,amax=-99,rad=0,flowmin=99,N=0,tail=0,finish=99,az=99,yAlias=0,minor=99,small=99;
 for(let j=1;j<=J;j++){
  let S=v(),B=v(),r2=v(),l2=v();
  for(let i=0;i<=M;i++){
   let li=i-j,ri=i+j;if(li<0)li=-li;if(ri>M)ri=2*M-ri;
   let left=f[li]*.5-D*L1[i],right=f[ri]*.5-D*R1[i];
   A[i]=right+left;E[i]=(right-left)*.5;S[i]=sin(A[i]);
   amin=min(amin,A[i]);amax=max(amax,A[i]);
  }
  for(let i=0;i<=M;i++){
   let l=i===0?1:i-1,r=i===M?M-1:i+1;
   B[i]=S[i]-(S[l]-2*S[i]+S[r]+(j===1?0:S[i]-2*now[i]+prev[i]))/12;
  }
  for(let i=0;i<=M;i++){
   let l=i===0?1:i-1,r=i===M?M-1:i+1;
   const tr=5*ss[i]+3*(ss[r]+B[i])+B[r],tl=5*ss[i]+3*(ss[l]+B[i])+B[l];
   triR[i]=tr;triL[i]=tl;R0[i]+=diagR[i]+tr;L0[i]+=diagL[i]+tl;
  }
  for(let i=0;i<=M;i++){
   let l=i===0?1:i-1,r=i===M?M-1:i+1;
   r2[i]=(i===M?diagL[r]+triL[r]:diagR[r]+triR[r])+ss[i]+3*(ss[r]+B[i])+5*B[r];
   l2[i]=(i===0?diagR[l]+triR[l]:diagL[l]+triL[l])+ss[i]+3*(ss[l]+B[i])+5*B[l];
   R1[i]=R0[i]+r2[i];L1[i]=L0[i]+l2[i];
  }
  diagR=r2;diagL=l2;ss.set(B);prev=now;now=S;
  for(let i=0;i<=M;i++){
   const j0=i*15,q=stack,y=j*h,g=.25*(A[i]+fp[i]),e=.5*(E[i]+ep[i]),si=sin(g),co=cos(g),sn=sin(e),cs=cos(e),ag=d*h*co,at=d*h*si;
   const a=sin(ag),b=-2*sin(ag*.5)**2,r=cos(ag),v=sinh(at),w=2*sinh(at*.5)**2,RX=h*si*(1-ag*ag/6),NX=h*si*ag*.5;
   for(let u=j0;u<j0+3;u++){
    let ne=q[u+9],t=-sn*q[u+3]+cs*q[u+6],de=b*t+a*ne;
    q[u]+=RX*t+NX*ne;q[u+3]-=sn*de;q[u+6]+=cs*de;q[u+9]=r*ne-a*t;
   }
   let y0=q[j0+12],p=q[j0+13],g0=q[j0+14],zz=-sn*p+cs*g0,de=w*zz+v*y0;
   q[j0+12]+=w*y0+v*zz;q[j0+13]-=sn*de;q[j0+14]+=cs*de;
   const c0=cos(E[i]),s0=sin(E[i]),V=c0*q[j0+14]-s0*q[j0+13];
   lmin=min(lmin,V);if(j===J)finish=min(finish,q[j0+12]);if(q[j0+12]<goal+.001){
    if(i*h+y>2.12)yAlias=max(yAlias,y);
    if(abs(i*h+y-1.383)<.002||abs(i*h-y-1.383)<.002){
      minor=min(minor,A[i]);
      if(abs(i*h+y-1.383)<.002&&abs(i*h-y-1.383)<.002)small=min(small,A[i]);
    }
    let xx=q[j0]-R*q[j0+9],yy=q[j0+1]-R*q[j0+10],z0=q[j0+2]-R*q[j0+11];
    rad=max(rad,sqrt(xx*xx+yy*yy+z0*z0)+R);flowmin=min(flowmin,xx*q[j0+9]+yy*q[j0+10]+flow*z0*q[j0+11]);
    if(abs(q[j0+12]-goal)<=.00032){end[i].push(sample(i,y,A[i],E[i]));N++;tail=y;}
   }
  }
  fp.set(A);ep.set(E);
 }
 let tg=99,ga=99,exp=99,nz=-1;
 for(let qq of end)for(let q of qq){
  let k=q[18],m=q[19];tg=min(tg,k);ga=min(ga,k-R*(k*k+m*m));nz=max(nz,q[11]);az=min(az,k*q[8]-m*q[5]);
 }
 return {z,lmin,amin,amax,rad,flowmin,N,tail,tg,ga,nz,az,finish,goal,yAlias,minor,small,weak:end[0][0],strong:end[M][0],end:trace?end:null}
}

function ring(end){
 const {sqrt,min,max}=Math,r=.292;
 const cut=(x,y=x)=>[x-1e-10,y+1e-10],iv=(x,e)=>cut(x-e,x+e),sc=x=>[x,x],add=([a,b],[c,d])=>cut(a+c,b+d),sub=([a,b],[c,d])=>cut(a-d,b-c),mul=([a,b],[c,d])=>cut(min(a*c,a*d,b*c,b*d),max(a*c,a*d,b*c,b*d)),inv=([a,b])=>{if(!(a>0))throw Error("den");return cut(1/b,1/a)};
 const dot=(x,y)=>x.map((t,i)=>mul(t,y[i])).reduce(add),vec=(x,t,y,s)=>x.map((a,i)=>add(mul(a,t),mul(y[i],s)));
 const hull=(a,b)=>a.map(([x,y],j)=>[min(x,b[j][0]),max(y,b[j][1])]);
 function box(q){
  let [x,y,z,tx,ty,tz,vx,vy,vz,nx,ny,nz,w,u,v,h,F,e]=q;
  const T=[tx,ty,tz].map(x=>iv(x,.0017)),V=[vx,vy,vz].map(x=>iv(x,.0017)),N=[nx,ny,nz].map(x=>iv(x,.00028)),Y=[x-r*nx,y-r*ny,z-r*nz].map(x=>iv(x,.00048));
  const sn=(u*cos(e)+v*sin(e))/sqrt(u*u+v*v),b=iv(sn,.0038),c=iv(q[21],.0038);
  const p=cut(d*tan(F*.5-.0032),d*tan(F*.5+.0032)),a=mul(sc(d*d),inv(p)),m=mul(mul(b,c),add(p,a)),k=sub(mul(mul(c,c),p),mul(mul(b,b),a));
  const dn=vec(T,k,V,m),dy=vec(T,sub(sc(1),mul(sc(r),k)),V,mul(sc(-r),m));
  const az=sub(mul(k,V[2]),mul(m,T[2])),g=sub(k,mul(sc(r),add(mul(k,k),mul(m,m))));
  const pt=dot(N,Y.map((a,i)=>sub(a,i===2?sc(1.024):i===1?[-.53,.53]:sc(0))));
  return [...N,...Y,...dn,...dy,az,g,k,pt,add(Y[2],mul(sc(.604),Y[0]))]
 }
 const all=end.map(q=>q.map(box).reduce(hull)),n=all.length;
 const tree=(i,j)=>{if(i===j)return {i,j,a:all[i]};let m=(i+j)>>1,l=tree(i,m),r=tree(m+1,j);return {i,j,a:hull(l.a,r.a),l,r}};
 let root=tree(0,n-1),s=0,b=0;
 function get(t,i,j){
   if(t.i>=i&&t.j<=j)return t.a;
   if(t.l.j<i)return get(t.r,i,j);
   if(t.r.i>j)return get(t.l,i,j);
   return hull(get(t.l,i,j),get(t.r,i,j))
  }
  function test(i,j){
    let n=j-i+1,step=max(1,Math.ceil(n/32)),tmp=[];
    for(let a=i;a<=j;a+=step)tmp.push(get(root,a,min(a+step-1,j)));
    for(let a of tmp)for(let b of tmp)if(dot(a.slice(6,9),b.slice(9,12))[0]<=0)return false;
    return true
  }
  function pairs(p,q){
  let x=p.a,y=q.a,m=get(root,min(p.i,q.i),max(p.j,q.j)),dp=dot(m.slice(6,9),m.slice(9,12));
  if(dp[0]>0||((p.j-p.i)+(q.j-q.i)<128&&test(min(p.i,q.i),max(p.j,q.j)))){s++;return}
  if(p.i>q.j||q.i>p.j){
   let v=x.slice(3,6).map((t,i)=>sub(t,y[i+3])),d1=dot(x.slice(0,3),v),d2=dot(y.slice(0,3),v);
   if(d1[0]>0&&d2[1]<0){b++;return}
  }
  if(p===q&&p.l){pairs(p.l,p.l);pairs(p.l,p.r);pairs(p.r,p.r);return}
  if(p.j-p.i>=q.j-q.i&&p.l){pairs(p.l,q);pairs(p.r,q);return}
  if(q.l){pairs(p,q.l);pairs(p,q.r);return}
  throw Error('pair '+[p.i,q.i,dp]);
 }
 const middle=(n-1)>>1;
 let lo=all.slice(0,middle+1).reduce(hull),hi=all.slice(middle).reduce(hull);
 let check=[lo[9][0],hi[10][0],hi[3][0],-lo[4][1]];
 let info={data:root.a,check};
 pairs(root,root);
 return {...info,s,b}
}

function report(s){
 const {z,lmin,amin,amax,rad,flowmin,N,tail,finish,goal,end}=s;
 const b=ring(end),v=b.data;
 function demand(ok){if(!ok)throw Error("enclosure failed")}
 demand(z.upper>2.5911627 && z.upper<2.5911628 && z.valid[0]<1.57079601 && z.valid[1]>1.57079664);
 demand(z.x>1.37909 && z.x<1.37910 && z.y>.49568 && z.y<.49569 && z.quarter>1.57643 && z.quarter<1.57645);
 demand(amin>.54599 && amax<2.59117 && lmin>.89241 && finish>.32453);
 demand(rad<1.45165 && flowmin>.20368);
 demand(b.check.every(x=>x>.046));
 demand(v[0][0]>-.001 && v[1][1]<.001 && v[2][0]>-.894 && v[2][1]<-.088);
 demand(v[3][1]<1.1034 && v[4][0]>-.5302 && v[5][0]>.3567 && v[5][1]<.5301);
 demand(v[12][0]>.114 && v[13][0]>.096 && v[14][0]>.255 && v[15][0]>.303 && v[16][1]<1.0246);
 return {z,lmin,amin,amax,rad,flowmin,N,tail,finish,goal,ring:b};
}
module.exports={model,report,sin,cos,tan,d};
if(require.main===module)console.log(JSON.stringify(report(model(8192,true))));
