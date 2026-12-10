'use strict'
// This file is also usable without a filesystem: call belt and price directly.
// The three-dimensional row is [k,m,X(3),T(3),V(3),N(3)] after the ramp.
function belt(opt){
const {R,c=.306,seat=.826,amp=.04,pow=6,n=512,a=.42,delta=1/8192,d=.5,target=.8845,save=false}=opt
const {sqrt,sin,cos,PI,abs,atan2,asin,cosh,sinh,exp,hypot,max,min,tan}=Math, Q=PI/2,dc=seat/R
const smooth=x=>x<=0?0:x>=1?1:x**4*(35+x*(-84+x*(70-20*x)))
function rho(t,u){
 let x=Q-t
 let T=smooth((x-dc)/(u-dc))
 return c+(R-c)*(1-T)+T*(amp*sin(t)**pow+(opt.drop||0)*cos(t)**4)
}
const l=8192,ht=Q/l
function axis(u,N){
 let m=Q/N,z=0
 for(let i=0;i<N;i++){
    let t=(i+.5)*m
    z+=rho(t,u)*(sin(t)-cos(t))
 }
 return z*m
}
let lo=dc,hi=dc+.45
if(axis(lo,2048)>target||axis(hi,2048)<target)return {opt,miss:'area'}
for(let j=0;j<48;j++){
 let u=(lo+hi)/2
 if(axis(u,l)<target)lo=u;else hi=u
}
let u=(lo+hi)/2
let U=new Float64Array(l+1),X=new Float64Array(l+1),Y=new Float64Array(l+1)
for(let i=0;i<l;i++){
 let t=(i+.5)*ht,v=ht*rho(t,u)
 U[i+1]=U[i]+v;X[i+1]=X[i]+v*sin(t);Y[i+1]=Y[i]+v*cos(t)
}
let ax=X[l],ay=Y[l],per=4*U[l],h=per/n,n0=n/4,sz=14
const arr=()=>new Float64Array(n*sz)
let y=arr(),w=arr(),total=arr(),dv=arr()
let trans=(u-dc)*R
if(seat<per/8+.012||d*R*sinh(d*(a+delta))>=.994)return {opt,miss:'seat or Cauchy',ax,ay,per,u}
let j=0
for(let i=0;i<=n0;i++){
 let s=i*h
 while(j<l-1&&U[j+1]<s)j++
 let f=(s-U[j])/(U[j+1]-U[j]),t=ht*(j+f),v=rho(t,u),ct=cos(t),st=sin(t)
 let x0=ax-X[j]-f*(X[j+1]-X[j]),y0=Y[j]+f*(Y[j+1]-Y[j])
 for(let [id,ex,ey] of [[i,1,1],[2*n0-i,-1,1],[2*n0+i,-1,-1],[(n-i)%n,1,-1]]){
    y.set([v,v,ex*x0,ey*y0,0,-ey*st,ex*ct,0,0,0,1,ex*ct,ey*st,0],id*sz)
 }
}

const turns=Math.ceil(a*d*R/(h*.62)),all=n*sz
let maxfocus=0,maxrad=0,minflow=1e3,minV=1,kn=1e3
let J=1,D=0
const Z=new Float64Array(n)
function slope(x,z,regular,stepJ,stepD,check){
 let K=regular?-d*d:-d*d*(1-z**4),J0=regular?cosh(d*z):stepJ,D0=regular?d*sinh(d*z):stepD
 let beta=D0/J0,hh=1/(12*h*J0)
 if(!regular)for(let i=0;i<n;i++){
    let I=i*sz;Z[i]=(K+x[I+1]**2)/x[I]
 }
 for(let i=0;i<n;i++){
   let I=i*sz,hm=i==0?all-sz:I-sz,hp=i==n-1?0:I+sz,h2m=hm==0?all-sz:hm-sz,h2p=hp==all-sz?0:hp+sz
   let A=x[I],B=x[I+1],k,m,f
   if(regular){
    let aa=(8*(x[hp]-x[hm])+x[h2m]-x[h2p])*hh
    let bb=(8*(x[hp+1]-x[hm+1])+x[h2m+1]-x[h2p+1])*hh
    dv[I]=B*(-d*aa+beta*(1+d*d*A*A))
    dv[I+1]=A*(d*bb+beta*(1+d*d*B*B))
    k=2/(A+B);m=d*(A-B)/(A+B);f=-d*d*A*B*k
   }else{
    k=A;m=B;f=Z[i]
    dv[I]=(8*(x[hp+1]-x[hm+1])+x[h2m+1]-x[h2p+1])*hh+beta*(f-k)
    dv[I+1]=(8*(Z[hp/sz]-Z[hm/sz])+Z[h2m/sz]-Z[h2p/sz])*hh-2*beta*m
   }
   for(let b=0;b<3;b++){
    let H=I+b
    dv[H+2]=x[H+8];dv[H+5]=-m*x[H+11];dv[H+8]=-f*x[H+11];dv[H+11]=m*x[H+5]+f*x[H+8]
   }
   if(check){
    maxfocus=max(maxfocus,(abs(k+f)+sqrt((k-f)**2+4*m*m))*.5)
    maxrad=max(maxrad,x[I+2]**2+x[I+3]**2+x[I+4]**2)
    minV=min(minV,x[I+10]);kn=min(kn,k)
    minflow=min(minflow,(x[I+2]-.295*x[I+11])*x[I+11]+(x[I+3]-.295*x[I+12])*x[I+12]+.05*(x[I+4]-.295*x[I+13])*x[I+13])
   }
 }
 return [D0,-K*J0]
}

function rk(z,t,step,reg){
 let [j0,d0]=slope(y,z,reg,J,D,true)
 for(let i=0;i<all;i++) {let a=.5*t*dv[i];total[i]=a;w[i]=y[i]+a}
 let [j1,d1]=slope(w,z+.5*step,reg,J+.5*t*j0,D+.5*t*d0,false)
 for(let i=0;i<all;i++) {let a=.5*t*dv[i];total[i]+=2*a;w[i]=y[i]+a}
 let [j2,d2]=slope(w,z+.5*step,reg,J+.5*t*j1,D+.5*t*d1,false)
 for(let i=0;i<all;i++) {let a=t*dv[i];total[i]+=a;w[i]=y[i]+a}
 let [j3,d3]=slope(w,z+step,reg,J+t*j2,D+t*d2,false)
 for(let i=0;i<all;i++) y[i]+=(total[i]+.5*t*dv[i])/3
 if(!reg){J+=t*(j0+2*j1+2*j2+j3)/6;D+=t*(d0+2*d1+2*d2+d3)/6}
}
for(let i=0;i<turns;i++)rk(a*i/turns,a/turns,a/turns,true)
slope(y,a,true,1,0,true)
J=cosh(d*a);D=d*sinh(d*a)
for(let I=0;I<all;I+=sz){
 let A=y[I],B=y[I+1]
 y[I]=2/(A+B);y[I+1]=d*(A-B)/(A+B)
}
for(let i=0;i<8;i++)rk(i/8,delta/8,1/8,false)
slope(y,1,false,J,D,true)
let r=.295,xx=y[2]-r*y[11],xz=y[4]-r*y[13],xt=Q-asin(y[13])
let j0=sz*n0,yx=y[j0+3]-r*y[j0+12],yz=y[j0+4]-r*y[j0+13],yt=Q-asin(y[j0+13])
let P=per/(2*PI),Rlim=target/.6,maxY=0,minpair=1e5,minloc=[],jetErr=0
let cx=Array.from({length:n},(_,i)=>[0,1,2].map(j=>y[i*sz+j+2]-r*y[i*sz+j+11]))
for(let i=0;i<=n0;i++){
 let I=i*sz
 maxY=max(maxY,hypot(...cx[i]))

 for(let j=0;j<n;j++)if(i!=j){
    let a=cx[i],b=cx[j]
    let ratio=((a[0]-b[0])*y[I+11]+(a[1]-b[1])*y[I+12]+(a[2]-b[2])*y[I+13])/(1-cos(2*PI*(j-i)/n))
    if(ratio<minpair){minpair=ratio;minloc=[i,j]}
 }
 for(let d0=0;d0<3;d0++){
   let row=i=>y[((i+n)%n)*sz+2+d0],diff=(8*(row(i+1)-row(i-1))+row(i-2)-row(i+2))/(12*h)
   jetErr=max(jetErr,abs(diff-J*y[I+5+d0]))
 }
}
let best=-1e3,win
for(let i=0;i<300;i++){
 let zz=.65+i*.0018,s=sin(yt),c0=cos(yt),dep=(zz-yz)/s,v=yx-c0*dep,don=hypot(v,zz)
 if(don+r>=Rlim-.001||dep<0)continue
 let Lx=r*xt+hypot(xx,zz-xz),Ly=r*yt+v+dep
 if(Ly-Lx>best){best=Ly-Lx;win={zz,Lx,Ly,don,v}}
}
let res={opt,u,ax,ay,per,trans,margin:seat-per/8-.012,turns,L:J*P,initial_slope:D*P,focus:r*maxfocus,rad:sqrt(maxrad),maxY,minpair,minloc,minflow,minV,kn,jetErr,xx,xz,xt,yx,yz,yt,best,win}
if(save)res.ring=Array.from(y)
return res
}

function price(result,steps=160,top=1.04){
const {sin,cos,sqrt,hypot,max,min,abs,PI}=Math, r=.295, {opt:{n},ring:g,per,L}=result,sz=14
const dt=2*PI*L/n
let y=Array.from({length:n},(_,i)=>[0,1,2].map(l=>g[i*sz+2+l]-r*g[i*sz+11+l]))
let nn=Array.from({length:n},(_,i)=>g.slice(i*sz+11,i*sz+14))
let tangent=Array.from({length:n},(_,i)=>[0,1,2].map(l=>(1-r*g[i*sz])*g[i*sz+5+l]-r*g[i*sz+1]*g[i*sz+8+l]))
let yp=(i,j)=>(nn[j][0]-nn[i][0])*tangent[j][0]+(nn[j][1]-nn[i][1])*tangent[j][1]+(nn[j][2]-nn[i][2])*tangent[j][2]
let sup=(i,x)=>nn[i][0]*x[0]+nn[i][1]*x[1]+nn[i][2]*x[2]
let ker=1e5,far=1e5,gap=1e5,pos=[]
for(let i=0;i<=n/4;i++){
   for(let step of [-1,1]){
      let v=0,prev=0
      for(let j=1;j<=n/2;j++){
        let b=(i+step*j+n)%n
        let next=yp(i,b)
        v+=dt*step*(prev+next)*.5;prev=next
        let den=1-cos(2*PI*j/n),a=(sup(i,y[i])-sup(i,y[b]))/den
        if(j>n/128)far=min(far,a)
        if(v/den<ker){ker=v/den;pos=[i,b]}
        gap=min(gap,sup(i,y[i]))
      }
   }
}

let many=[],emin=1e3;for(let q=0;q<=160;q++){
let z=.515+q*(top-.515)/160,mY=10
for(let i=0;i<n;i++)if(nn[i][1]>1.e-6)mY=min(mY,(sup(i,y[i])-.002-z*nn[i][2])/nn[i][1])
let b=min(mY,sqrt((1.4705-r)**2-z*z)),clear=1e3
for(let i=0;i<n;i++)clear=min(clear,sup(i,y[i])-z*nn[i][2]-abs(nn[i][1])*b)
if(b>0&&clear>.00199){many.push([b,z]);emin=min(clear,emin)}}
if(!many.length)return {diff:1e3}; let full=[],z=many.at(-1)[1],b=many.at(-1)[0],clear=emin
for(let j of [0,1]){
   let U=j==0?result.xt:result.yt,i=j*n/4,dl=y[i][j]*nn[i][2]-y[i][2]*nn[i][j]
   let bare=dl,don=dl,mixed=dl
   for(let l=0;l<steps;l++){
      let t=PI/2-U+(l+.5)*U/steps,x=cos(t),v=sin(t),s=-1e5
      for(let k=0;k<n;k++)s=max(s,x*y[k][j]+v*y[k][2])
      bare+=U/steps*(r+s)
      let sup1=s;for(let [w,h] of many)sup1=max(sup1,h*v+j*w*x);don+=U/steps*(r+sup1)
      mixed+=U/steps*(r+max(s,z*v))
   }
   full.push({bare,don,mixed})
}
let diff=full[0].don-full[1].don,base=full[0].mixed-full[1].mixed
return {ker,far,gap,pos,z,b,clear,full,diff,base,ratio:base/(base-diff)}
}

function boxes(){
 const F=10n**21n,nn=32768n,pi=1570796326794896619231n,del=21n*F/106n
 function trig(x,cosine){
   let t=cosine?F:x,u=t
   for(let k=1n;k<15n;k++){
     const j=2n*k+(cosine?0n:1n)
     t=-t*x*x/(F*F*j*(j-1n));u+=t
   }
   return u
 }
 function run(k0){
   const U=k0*F/10000n
   let q=0n,ax=0n,ay=0n
   for(let i=0n;i<=nn;i++){
      const x=i*pi/nn,s=trig(x,false),c=trig(x,true)
      const t=x<del?0n:x>U?F:(x-del)*F/(U-del)
      const T=t**4n*(35n*F**3n-84n*F**2n*t+70n*F*t*t-20n*t**3n)/(F**6n)
      const h=(4240n*(F-T)+322n*T+27n*T*c**6n/F**6n)/1000n
      const weight=i==0n||i==nn?1n:2n
      ax+=weight*h*c;ay+=weight*h*s;q+=weight*h
   }
   const val=x=>Number(x)/Number(2n*nn*F**2n)*Number(pi)/Number(F)
   return [val(ax),val(ay),val(ax-ay),val(q*F)]
 }
 return [run(3268n),run(3275n)]
}


function angular(q){
 const a=[]
 for(let i=0;i<=q.opt.n/4;i++){
  const r=q.ring.slice(i*14,i*14+14)
  const w=[0,1,2].map(j=>q.L*(r[0]*r[8+j]-r[1]*r[5+j])-q.initial_slope*r[11+j])
  const tx=q.L*r[5]-w[1]*r[4]+w[2]*r[3]
  a.push([i,...w,tx])
 }
 const lo=a.filter(x=>x[2]<0),hi=a.filter(x=>x[2]>0)
 return {xmin:a[0],yend:a.at(-1),minY:a.reduce((x,y)=>x[2]<y[2]?x:y),
    negY:lo.length,minTx:a.reduce((x,y)=>x[4]<y[4]?x:y),
    low:Math.max(...hi.map(x=>x[4]/x[2])),high:Math.min(...lo.map(x=>x[4]/x[2]))}
}
if(typeof require!=="undefined"&&require.main===module){
 const fs=require('node:fs'),crypto=require("node:crypto")
 const c=JSON.parse(fs.readFileSync(process.argv[2],"utf8"))
 fs.mkdirSync("reversed",{recursive:true})
 for(const choice of c.screen){
  const q=belt({...c.profile,...choice,save:true})
  const {ring,...data}=q
  const rec={q:data,angular:angular(q)}
  if(choice.selected){
   const r=price(q,c.steps,c.top);rec.donors=r
   const str=JSON.stringify({q,r})+'\n'
   fs.writeFileSync('reversed/new-ring.json',str)
   const config={...c,sha:crypto.createHash("sha256").update(str).digest("hex"),input:'reversed/new-ring.json'}
   delete config.id;delete config.zip
   fs.writeFileSync('reversed/actual.json',JSON.stringify(config))
  }
  console.log("REVERSED",JSON.stringify(rec))
 }
}
