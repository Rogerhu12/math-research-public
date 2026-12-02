/* Integrate one Cartesian component of the signed physical frame, retaining absolute material axes. */
"use strict";
function hex(x) {
  let m=/^(-?)0x([0-9a-f]+)(?:\.([0-9a-f]*))?p([+-]?\d+)$/i.exec(x);
  if(!m)throw Error("Invalid hexadecimal float: "+x);
  let f=m[3]||"";return (m[1]?-1:1)*parseInt(m[2]+f,16)*2**(Number(m[4])-4*f.length);
}
function radial(w,R,W,coef) {
  const wins=[[50,250],[100,280],[100,280],[18,100],[150,285],[200,285],[30,160],[65,220],[45,120],[120,200],[200,250],[30,70],[240,285]];
  const k=15*W/(8*R),z=w/R,w0=k*w*(1-2*z*z/3+z**4/5),d0=k*(1-z*z)**2;let v=w0,d=d0;
  for(let j=0;j<wins.length;j++){
    const a=wins[j][0]/1000,b=wins[j][1]/1000;if(!(a<w&&w<b))continue;
    const t=(w-a)/(b-a),g=t*(1-t),f=64*g**3,h=192*g*g*(1-2*t)/(b-a);
    if(j===1){v-=coef[j]*w0*f;d-=coef[j]*(d0*f+w0*h);}
    else {v+=coef[j]*f;d+=coef[j]*h;}
  }
  let E=1+v*v;return [E,w*v*d/E,v*d];
}
function lattice(n){
  if((n&(n-1))!==0)throw Error("Radix-two grid required");
  const bit=new Int32Array(n),ct=new Float64Array(n/2),st=new Float64Array(n/2);
  for(let j=1;j<n;j++)bit[j]=(bit[j>>1]>>1)+((j&1)?n/2:0);
  for(let j=0;j<n/2;j++){ct[j]=Math.cos(2*Math.PI*j/n);st[j]=Math.sin(2*Math.PI*j/n);}
  function fft(a,b,inv){
    for(let j=0;j<n;j++){let i=bit[j];if(i>j){let t=a[j];a[j]=a[i];a[i]=t;t=b[j];b[j]=b[i];b[i]=t;}}
    for(let len=2;len<=n;len*=2){
      let h=len/2,ds=n/len;
      for(let i=0;i<n;i+=len)for(let j=0,k=0;j<h;j++,k+=ds){
        const ii=i+j,jj=ii+h,c=ct[k],s=inv?st[k]:-st[k],u=c*a[jj]-s*b[jj],v=s*a[jj]+c*b[jj];
        a[jj]=a[ii]-u;b[jj]=b[ii]-v;a[ii]+=u;b[ii]+=v;
      }
    }
    if(inv)for(let j=0;j<n;j++){a[j]/=n;b[j]/=n;}
  }
  function packed(x,y,order,cut){
    const a=Float64Array.from(x),b=Float64Array.from(y);fft(a,b,false);
    for(let j=0;j<n;j++){let k=j<=n/2?j:j-n;
      if(Math.abs(k)>cut || j===n/2){a[j]=0;b[j]=0;continue;}
      if(order===1){let u=a[j];a[j]=-k*b[j];b[j]=k*u;}
    }
    fft(a,b,true);return [a,b];
  }
  function antiderivative(x){
    const a=Float64Array.from(x),b=new Float64Array(n);fft(a,b,false);
    a[0]=b[0]=a[n/2]=b[n/2]=0;
    for(let j=1;j<n;j++)if(j!==n/2){let k=j<n/2?j:j-n,u=a[j];a[j]=b[j]/k;b[j]=-u/k;}
    fft(a,b,true);let v=a[0];return a.map(x=>x-v);
  }
  return {fft,packed,antiderivative};
}
function solve(raw,geo,options={}){
 const axis=options.axis;
  const {nodes:N=1024,modes:M=144,step=0.00006,stop=.2566,orders=192}=options;
  if(N<=2*(Math.max(...raw.even)+M)||orders>=N/2||!(step>0&&stop>.24&&stop<.280))throw Error("Unresolved angular grid or radial range");
  const R=hex(raw.R_hex),W=hex(raw.W_hex),ER=1+W*W,Z0=hex(raw.z_mean_hex),P=2*Math.PI;
  const co=geo.coefficients_hex.map(hex),lat=lattice(N),c=new Float64Array(N),speed=new Float64Array(N);
  const y=new Float64Array(6*N),arr=()=>new Float64Array(N);
  const rr=Array.from({length:4},()=>Array.from({length:3},arr));
  const names=['x_odd_cos_hex','y_odd_sin_hex','z_even_cos_hex'];
  for(let q=0;q<3;q++){
    const cf=raw[names[q]].map(hex),ks=q===2?raw.even:raw.odd;
    if(q===2)rr[0][q].fill(Z0);
    for(let j=0;j<N;j++){const t=P*j/N;
      for(let i=0;i<ks.length;i++){let k=ks[i],a=cf[i],ct=Math.cos(k*t),st=Math.sin(k*t);
        let d=q===1?[st,ct,-st,-ct]:[ct,-st,-ct,st];
        for(let e=0;e<4;e++){rr[e][q][j]+=a*d[e];a*=k;}
      }
    }
  }
  const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
  for(let j=0;j<N;j++)speed[j]=Math.hypot(...rr[1].map(x=>x[j]));
  const mu=speed.reduce((v,u)=>v+u,0)/N;
  for(let j=0;j<N;j++){
    const [g,b,d,e]=rr.map(z=>z.map(h=>h[j]));c[j]=mu/speed[j];
    let h=cross(b,d),H=dot(h,h),p=dot(b,b),J=dot(h,e),pd=2*dot(b,d),hd=2*dot(h,cross(b,e)),A=3*pd*H-p*hd;
    let Q=ER*mu**2*H-p**3;if(!(Q>0))throw Error("Initial Frenet discriminant");
    y[j]=.5*Math.log(256*Q/(ER*p**3));y[N+j]=ER*mu*p**1.5/H*(J/Math.sqrt(Q)-A/(2*Q));
    const t=b.map(x=>x/speed[j]),bin=h.map(x=>x/Math.sqrt(H)),nf=cross(bin,t),kap=Math.sqrt(H)/p**1.5,a=-1/(mu*kap),bb=-Math.sqrt(ER-a*a);
    const ss=nf.map((x,k)=>(a*x+bb*bin[k])/Math.sqrt(ER));
    const center=axis===2?Z0:0; y[2*N+j]=center+(R/mu)*(g[axis]-center);y[3*N+j]=ss[axis];y[4*N+j]=t[axis];y[5*N+j]=cross(ss,t)[axis];
  }
  const qangle=lat.antiderivative(speed.map(x=>x/mu-1)),theta=qangle.map((v,i)=>P*i/N+v);
  const first=lat.packed(y.subarray(0,N),y.subarray(N,2*N),0,M);
  y.set(first[0],0);y.set(first[1],N);
  const rhs=(r,z)=>{
    let f=z.subarray(0,N),v=z.subarray(N,2*N),[df,dv]=lat.packed(f,v,1,M),fx=arr(),vx=arr(),out=new Float64Array(6*N);
    const [E,q]=radial(r,R,W,co),se=Math.sqrt(E);
    for(let i=0;i<N;i++){
      let p=v[i],n=-Math.exp(f[i])/16,m=n*p,g=q/(n*n),ell=(p*p+g)/E,L=(m*m+q)/(n*se);
      fx[i]=(c[i]*(p*df[i]+dv[i])+ell)/r;vx[i]=(c[i]*(p*dv[i]-g*df[i])+(q-1)*p-p*ell)/r;
      out[2*N+i]=se*z[3*N+i];out[3*N+i]=L*z[5*N+i]/r;
      out[4*N+i]=m*z[5*N+i]/r;out[5*N+i]=-(L*z[3*N+i]+m*z[4*N+i])/r;
    }
    let clean=lat.packed(fx,vx,0,M);out.set(clean[0]);out.set(clean[1],N);return out;
  };
  const tmp=new Float64Array(6*N),records=[];
  if(options.sample) {
    if(!Array.isArray(options.knots)||options.knots.length<2||options.knots[0]!==R||options.knots.at(-1)!==stop||options.knots.some((x,j)=>!Number.isFinite(x)||(j>0&&x>=options.knots[j-1])))throw Error("Sampling requires decreasing physical radii from R to stop.");
    if(axis===2){for(let j=0;j<N;j++)y[2*N+j]=(R/mu)*(rr[0][axis][j]-Z0);}
  }
  const readAt=r=>{
    if(!options.sample)return snapshot(r);
    return options.sample({r,N,axis,y,theta,qangle,speed,mu,lat,physical:radial(r,R,W,co)});
  };
  function trip(z,dr){for(let i=0;i<y.length;i++)tmp[i]=y[i]+dr*z[i];return tmp;}
  function snapshot(r){
    const [E,q,v]=radial(r,R,W,co),se=Math.sqrt(E),h=y.subarray(2*N,3*N),sr=y.subarray(3*N,4*N),tt=y.subarray(4*N,5*N),nu=y.subarray(5*N,6*N),parity=axis===2?0:1;
    const ks=Array.from({length:1+Math.floor((orders-parity)/2)},(_,j)=>2*j+parity),data=Array.from({length:3},()=>Array(ks.length).fill(0));
    for(let j=0;j<N;j++){const n=-Math.exp(y[j])/16,p=y[N+j],L=((n*p)**2+q)/(n*se),d=sr[j]*se,dd=v/E*d+se*L*nu[j]/r;
      for(let k=0;k<ks.length;k++){const f=ks[k],angle=f*theta[j],w=speed[j]/(mu*N)*(f?2:1),z=w*(axis===1?Math.sin(angle):Math.cos(angle));data[0][k]+=z*h[j];data[1][k]+=z*d;data[2][k]+=z*dd;}}
    return {r,ks,data,axis,point:[h[0],h[N/4]],mu};

  }
  let breaks=options.sample?options.knots.slice():[R,.285,.280,.27,.265,.26,.257,stop].filter(r=>r>=stop);
  if(options.sample)records.push(readAt(R));
  if(breaks.at(-1)!==stop)breaks.push(stop);
  for(let k=0;k+1<breaks.length;k++){
    let a=breaks[k],b=breaks[k+1],n=Math.ceil((a-b)/step),d=(b-a)/n;
    for(let j=0;j<n;j++){let t=a+j*d,z1=rhs(t,y),z2=rhs(t+d/2,trip(z1,d/2)),z3=rhs(t+d/2,trip(z2,d/2)),z4=rhs(t+d,trip(z3,d));
      for(let i=0;i<y.length;i++)y[i]+=d*(z1[i]+2*z2[i]+2*z3[i]+z4[i])/6;
    }
    if(options.sample||b<=.280)records.push(readAt(b));
  }
  return {nodes:N,modes:M,max_radial_step:step,stop,mu,records};
}

module.exports={solve};
