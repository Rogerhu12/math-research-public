/* Signed vertical Cauchy jets for the changed 9ce5 material curve on its own positive-curvature inner circle. */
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
    y[2*N+j]=Z0+(R/mu)*(g[2]-Z0);y[3*N+j]=ss[2];y[4*N+j]=t[2];y[5*N+j]=cross(ss,t)[2];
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
  function trip(z,dr){for(let i=0;i<y.length;i++)tmp[i]=y[i]+dr*z[i];return tmp;}
  function snapshot(r){
    const E=radial(r,R,W,co)[0],se=Math.sqrt(E),h=y.subarray(2*N,3*N),dr=y.subarray(3*N,4*N).map(x=>x*se);
    const th=y.subarray(4*N,5*N).map(x=>x*r),nu=y.subarray(5*N,6*N),size=Math.floor(orders/2)+1;
    const H=new Float64Array(size),D=new Float64Array(size),direct=new Float64Array(size);
    let ortho=0,min=1;
    for(let i=0;i<N;i++){
      const m=speed[i]/mu/N,t=theta[i];
      min=Math.min(min,nu[i]);ortho=Math.max(ortho,Math.abs(y[3*N+i]**2+y[4*N+i]**2+nu[i]**2-1));
      for(let k=0;k<size;k++){let a=2*k*t,cc=Math.cos(a),ss=Math.sin(a),w=m*(k===0?1:2);
        direct[k]+=w*cc*h[i];H[k]+=k===0?w*h[i]:-w*ss*th[i]/(2*k);D[k]+=w*cc*dr[i];
      }
    }
    let compat=0;for(let k=1;k<size;k++)compat=Math.max(compat,Math.abs(H[k]-direct[k]));
    return {r,height:Array.from(H),radial:Array.from(D),vertical_angular_compatibility:compat,vertical_orthogonality:ortho,minimum_normal_z:min};
  }
  let breaks=[R,.285,.280,.27,.265,.26,.257,stop].filter(r=>r>=stop);
  if(breaks.at(-1)!==stop)breaks.push(stop);
  for(let k=0;k+1<breaks.length;k++){
    let a=breaks[k],b=breaks[k+1],n=Math.ceil((a-b)/step),d=(b-a)/n;
    for(let j=0;j<n;j++){let t=a+j*d,z1=rhs(t,y),z2=rhs(t+d/2,trip(z1,d/2)),z3=rhs(t+d/2,trip(z2,d/2)),z4=rhs(t+d,trip(z3,d));
      for(let i=0;i<y.length;i++)y[i]+=d*(z1[i]+2*z2[i]+2*z3[i]+z4[i])/6;
    }
    if(b<=.280)records.push(snapshot(b));
  }
  return {nodes:N,modes:M,max_radial_step:step,stop,mu,records};
}
if(typeof module!=="undefined"&&require.main===module){
  const fs=require("fs"),crypto=require("crypto");
  const [raw,geo,settings,out]=process.argv.slice(2),read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>crypto.createHash("sha256").update(fs.readFileSync(p)).digest("hex");
  if(sha(raw)!=="9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7"||sha(geo)!=="acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5")throw Error("Changed raw curve or physical metric");
  let r=solve(read(raw),read(geo),JSON.parse(settings));r.inputs=[sha(raw),sha(geo)];r.source=sha(__filename);fs.writeFileSync(out,JSON.stringify(r)+"\n");
}
if(typeof module!=="undefined")module.exports={solve,radial,hex,lattice};
