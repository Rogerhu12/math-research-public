/* Original projected Cauchy/RK4 map: one common shape tangent, all three Cartesian components. */
"use strict";
const {hex,radial,lattice}=require("./raw100_inward_height.cjs");
const {cauchyInitial}=require("./analytic_raw_cone_derivatives.cjs");
function solve(raw,geo,column,options={}){
 const {nodes:N=1024,modes:M=224,step=.000035,stop=.2566,orders=224,unit=1,lastOnly=true}=options;
 if(N<=2*(Math.max(...raw.even)+M)||orders>=N/2||!(step>0&&stop>.24&&stop<.280)||!Number.isFinite(unit))throw Error("Unresolved original Cartesian Cauchy direction");
 const init=(options.initialProvider||cauchyInitial)(raw,N,M,column),{rr,drr,speed,dspeed,mu,dmu,c,dc,theta,dtheta,frame,dframe}=init;
 const R=hex(raw.R_hex),W=hex(raw.W_hex),Z0=hex(raw.z_mean_hex),co=geo.coefficients_hex.map(hex),lat=lattice(N),arr=()=>new Float64Array(N);
 const y=new Float64Array(14*N),dy=new Float64Array(14*N);
 y.set(init.y.subarray(0,2*N));dy.set(init.dy.subarray(0,2*N).map(v=>v*unit));
 for(let ax=0;ax<3;ax++)for(let j=0;j<N;j++){
  const off=(2+4*ax)*N,center=ax===2?Z0:0;
  y[off+j]=center+(R/mu)*(rr[0][ax][j]-center);
  dy[off+j]=unit*(R/mu)*(drr[0][ax][j]-(rr[0][ax][j]-center)*dmu/mu);
  for(const [k,name]of ["s","t","n"].entries()){y[off+(k+1)*N+j]=frame[name][ax][j];dy[off+(k+1)*N+j]=unit*dframe[name][ax][j];}
 }
 // Retain the exact vertical initialization and derivative used in R274.
 y.set(init.y.subarray(2*N),10*N);dy.set(init.dy.subarray(2*N).map(v=>v*unit),10*N);
 const rhs=(r,z,dz)=>{
  const f=z.subarray(0,N),v=z.subarray(N,2*N),hf=dz.subarray(0,N),hv=dz.subarray(N,2*N);
  const [df,dv]=lat.packed(f,v,1,M),[dhf,dhv]=lat.packed(hf,hv,1,M),fx=arr(),vx=arr(),hfx=arr(),hvx=arr(),out=new Float64Array(14*N),hout=new Float64Array(14*N);
  const [E,q]=radial(r,R,W,co),se=Math.sqrt(E);
  for(let i=0;i<N;i++){
   const p=v[i],n=-Math.exp(f[i])/16,m=n*p,g=q/(n*n),ell=(p*p+g)/E,L=(m*m+q)/(n*se);
   fx[i]=(c[i]*(p*df[i]+dv[i])+ell)/r;vx[i]=(c[i]*(p*dv[i]-g*df[i])+(q-1)*p-p*ell)/r;
   const hp=hv[i],hn=n*hf[i],hm=hn*p+n*hp,hg=-2*g*hf[i],hell=(2*p*hp+hg)/E,hL=2*m*hm/(n*se)-L*hf[i];
   hfx[i]=(unit*dc[i]*(p*df[i]+dv[i])+c[i]*(hp*df[i]+p*dhf[i]+dhv[i])+hell)/r;
   hvx[i]=(unit*dc[i]*(p*dv[i]-g*df[i])+c[i]*(hp*dv[i]+p*dhv[i]-hg*df[i]-g*dhf[i])+(q-1)*hp-hp*ell-p*hell)/r;
   for(let ax=0;ax<3;ax++){
    const off=(2+4*ax)*N;
    out[off+i]=se*z[off+N+i];out[off+N+i]=L*z[off+3*N+i]/r;
    out[off+2*N+i]=m*z[off+3*N+i]/r;out[off+3*N+i]=-(L*z[off+N+i]+m*z[off+2*N+i])/r;
    hout[off+i]=se*dz[off+N+i];hout[off+N+i]=(hL*z[off+3*N+i]+L*dz[off+3*N+i])/r;
    hout[off+2*N+i]=(hm*z[off+3*N+i]+m*dz[off+3*N+i])/r;
    hout[off+3*N+i]=-(hL*z[off+N+i]+L*dz[off+N+i]+hm*z[off+2*N+i]+m*dz[off+2*N+i])/r;
   }
  }
  const clean=lat.packed(fx,vx,0,M),hclean=lat.packed(hfx,hvx,0,M);out.set(clean[0]);out.set(clean[1],N);hout.set(hclean[0]);hout.set(hclean[1],N);return [out,hout];
 };
 const tmp=new Float64Array(14*N),dtmp=new Float64Array(14*N),records=[],drecords=[];
 function trip(pair,dr){for(let i=0;i<y.length;i++){tmp[i]=y[i]+dr*pair[0][i];dtmp[i]=dy[i]+dr*pair[1][i];}return [tmp,dtmp];}
 function snapshot(r){
  const [E,q,v]=radial(r,R,W,co),se=Math.sqrt(E),faces=[],dfaces=[];
  for(let ax=0;ax<3;ax++){
   const off=(2+4*ax)*N,h=y.subarray(off,off+N),sr=y.subarray(off+N,off+2*N),nu=y.subarray(off+3*N,off+4*N),parity=ax===2?0:1;
   const dh=dy.subarray(off,off+N),dsr=dy.subarray(off+N,off+2*N),dnu=dy.subarray(off+3*N,off+4*N);
   const ks=Array.from({length:1+Math.floor((orders-parity)/2)},(_,j)=>2*j+parity),data=Array.from({length:3},()=>Array(ks.length).fill(0)),ddata=Array.from({length:3},()=>Array(ks.length).fill(0));
   for(let j=0;j<N;j++){
    const n=-Math.exp(y[j])/16,p=y[N+j],m=n*p,L=(m*m+q)/(n*se),dn=n*dy[j],dp=dy[N+j],dm=dn*p+n*dp,dL=2*m*dm/(n*se)-L*dy[j];
    const d=sr[j]*se,dd=v/E*d+se*L*nu[j]/r,hd=dsr[j]*se,hdd=v/E*hd+se*(dL*nu[j]+L*dnu[j])/r;
    for(let k=0;k<ks.length;k++){
     const f=ks[k],angle=f*theta[j],w=speed[j]/(mu*N)*(f?2:1),tr=ax===1?Math.sin(angle):Math.cos(angle),z=w*tr;
     const dw=unit*(dspeed[j]-speed[j]*dmu/mu)/(mu*N)*(f?2:1),dtr=(ax===1?Math.cos(angle):-Math.sin(angle))*f*unit*dtheta[j],dz=dw*tr+w*dtr;
     data[0][k]+=z*h[j];data[1][k]+=z*d;data[2][k]+=z*dd;
     ddata[0][k]+=dz*h[j]+z*dh[j];ddata[1][k]+=dz*d+z*hd;ddata[2][k]+=dz*dd+z*hdd;
    }
   }
   faces.push({r,ks,data,axis:ax,point:[h[0],h[N/4]],mu});dfaces.push({r,ks,data:ddata,axis:ax,point:[dh[0],dh[N/4]],mu:unit*dmu});
  }
  const h=y.subarray(10*N,11*N),dr=y.subarray(11*N,12*N).map(x=>x*se),th=y.subarray(12*N,13*N).map(x=>x*r),nu=y.subarray(13*N,14*N),size=Math.floor(orders/2)+1;
  const hh=dy.subarray(10*N,11*N),hdr=dy.subarray(11*N,12*N).map(x=>x*se),hth=dy.subarray(12*N,13*N).map(x=>x*r);
  const H=new Float64Array(size),D=new Float64Array(size),direct=new Float64Array(size),hH=new Float64Array(size),hD=new Float64Array(size),hdirect=new Float64Array(size);let ortho=0,min=1;
  for(let i=0;i<N;i++){
   const m=speed[i]/mu/N,t=theta[i],hm=unit*(dspeed[i]-speed[i]*dmu/mu)/mu/N,ht=unit*dtheta[i];
   min=Math.min(min,nu[i]);ortho=Math.max(ortho,Math.abs(y[11*N+i]**2+y[12*N+i]**2+nu[i]**2-1));
   for(let k=0;k<size;k++){
    const a=2*k*t,cc=Math.cos(a),ss=Math.sin(a),w=m*(k===0?1:2),hw=hm*(k===0?1:2),ha=2*k*ht;
    direct[k]+=w*cc*h[i];H[k]+=k===0?w*h[i]:-w*ss*th[i]/(2*k);D[k]+=w*cc*dr[i];
    hdirect[k]+=hw*cc*h[i]-w*ss*ha*h[i]+w*cc*hh[i];
    hH[k]+=k===0?hw*h[i]+w*hh[i]:-(hw*ss*th[i]+w*cc*ha*th[i]+w*ss*hth[i])/(2*k);hD[k]+=hw*cc*dr[i]-w*ss*ha*dr[i]+w*cc*hdr[i];
   }
  }
  let compat=0,hcompat=0;for(let k=1;k<size;k++){compat=Math.max(compat,Math.abs(H[k]-direct[k]));hcompat=Math.max(hcompat,Math.abs(hH[k]-hdirect[k]));}
  records.push({r,height:Array.from(H),radial:Array.from(D),vertical_angular_compatibility:compat,vertical_orthogonality:ortho,minimum_normal_z:min,faces});
  drecords.push({r,height:Array.from(hH),radial:Array.from(hD),vertical_angular_compatibility:hcompat,faces:dfaces});
 }
 const breaks=[R,.285,.280,.27,.265,.26,.257,stop].filter(r=>r>=stop);if(breaks.at(-1)!==stop)breaks.push(stop);
 for(let k=0;k+1<breaks.length;k++){
  const a=breaks[k],b=breaks[k+1],n=Math.ceil((a-b)/step),d=(b-a)/n;
  for(let j=0;j<n;j++){
   const t=a+j*d,z1=rhs(t,y,dy),z2=rhs(t+d/2,...trip(z1,d/2)),z3=rhs(t+d/2,...trip(z2,d/2)),z4=rhs(t+d,...trip(z3,d));
   for(let i=0;i<y.length;i++){y[i]+=d*(z1[0][i]+2*z2[0][i]+2*z3[0][i]+z4[0][i])/6;dy[i]+=d*(z1[1][i]+2*z2[1][i]+2*z3[1][i]+z4[1][i])/6;}
  }
  if(b<=.280&&(!lastOnly||b===stop))snapshot(b);
 }
 if(!drecords.every(q=>[...q.height,...q.radial,...q.faces.flatMap(f=>f.data.flat())].every(Number.isFinite)))throw Error("Nonfinite Cartesian Cauchy tangent");
 return {base:{nodes:N,modes:M,max_radial_step:step,stop,mu,records},derivative:{nodes:N,modes:M,max_radial_step:step,stop,mu:unit*dmu,records:drecords},column,unit,method:"forward derivative of all original Cartesian projected RK4 components"};
}
module.exports={solve};
