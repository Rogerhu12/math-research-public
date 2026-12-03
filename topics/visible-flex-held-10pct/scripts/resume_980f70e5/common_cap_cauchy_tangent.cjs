/* Exact forward derivative of the original finite raw100 Cauchy/RK4 map. */
"use strict";
const {hex,radial,lattice}=require("./raw100_inward_height.cjs");
function solve(raw,geo,column,options={}){
 const {nodes:N=1024,modes:M=144,step=.00006,stop=.2566,orders=192,unit=1}=options;
 if(N<=2*(Math.max(...raw.even)+M)||orders>=N/2||!(step>0&&stop>.24&&stop<.280)||!Number.isFinite(unit))throw Error("Unresolved original Cauchy grid or tangent unit");
 const initial=(options.initialProvider||require("./analytic_raw_cone_derivatives.cjs").cauchyInitial)(raw,N,M,column);
 const R=hex(raw.R_hex),W=hex(raw.W_hex),co=geo.coefficients_hex.map(hex),lat=lattice(N),arr=()=>new Float64Array(N);
 const {speed,mu,c,y,theta}=initial,dy=initial.dy.map(x=>x*unit),dc=initial.dc.map(x=>x*unit),dspeed=initial.dspeed.map(x=>x*unit),dmu=initial.dmu*unit,dtheta=initial.dtheta.map(x=>x*unit);
 const rhs=(r,z,dz)=>{
  const f=z.subarray(0,N),v=z.subarray(N,2*N),hf=dz.subarray(0,N),hv=dz.subarray(N,2*N);
  const [df,dv]=lat.packed(f,v,1,M),[dhf,dhv]=lat.packed(hf,hv,1,M),fx=arr(),vx=arr(),hfx=arr(),hvx=arr(),out=new Float64Array(6*N),hout=new Float64Array(6*N);
  const [E,q]=radial(r,R,W,co),se=Math.sqrt(E);
  for(let i=0;i<N;i++){
   const p=v[i],n=-Math.exp(f[i])/16,m=n*p,g=q/(n*n),ell=(p*p+g)/E,L=(m*m+q)/(n*se);
   fx[i]=(c[i]*(p*df[i]+dv[i])+ell)/r;vx[i]=(c[i]*(p*dv[i]-g*df[i])+(q-1)*p-p*ell)/r;
   out[2*N+i]=se*z[3*N+i];out[3*N+i]=L*z[5*N+i]/r;
   out[4*N+i]=m*z[5*N+i]/r;out[5*N+i]=-(L*z[3*N+i]+m*z[4*N+i])/r;
   const hp=hv[i],hn=n*hf[i],hm=hn*p+n*hp,hg=-2*g*hf[i],hell=(2*p*hp+hg)/E,hL=2*m*hm/(n*se)-L*hf[i];
   hfx[i]=(dc[i]*(p*df[i]+dv[i])+c[i]*(hp*df[i]+p*dhf[i]+dhv[i])+hell)/r;
   hvx[i]=(dc[i]*(p*dv[i]-g*df[i])+c[i]*(hp*dv[i]+p*dhv[i]-hg*df[i]-g*dhf[i])+(q-1)*hp-hp*ell-p*hell)/r;
   hout[2*N+i]=se*dz[3*N+i];hout[3*N+i]=(hL*z[5*N+i]+L*dz[5*N+i])/r;
   hout[4*N+i]=(hm*z[5*N+i]+m*dz[5*N+i])/r;
   hout[5*N+i]=-(hL*z[3*N+i]+L*dz[3*N+i]+hm*z[4*N+i]+m*dz[4*N+i])/r;
  }
  const clean=lat.packed(fx,vx,0,M),hclean=lat.packed(hfx,hvx,0,M);out.set(clean[0]);out.set(clean[1],N);hout.set(hclean[0]);hout.set(hclean[1],N);return [out,hout];
 };
 const tmp=new Float64Array(6*N),dtmp=new Float64Array(6*N),records=[],drecords=[];
 function trip(pair,dr){for(let i=0;i<y.length;i++){tmp[i]=y[i]+dr*pair[0][i];dtmp[i]=dy[i]+dr*pair[1][i];}return [tmp,dtmp];}
 function snapshot(r){
  const E=radial(r,R,W,co)[0],se=Math.sqrt(E),h=y.subarray(2*N,3*N),dr=y.subarray(3*N,4*N).map(x=>x*se);
  const th=y.subarray(4*N,5*N).map(x=>x*r),nu=y.subarray(5*N,6*N),size=Math.floor(orders/2)+1;
  const hh=dy.subarray(2*N,3*N),hdr=dy.subarray(3*N,4*N).map(x=>x*se),hth=dy.subarray(4*N,5*N).map(x=>x*r);
  const H=new Float64Array(size),D=new Float64Array(size),direct=new Float64Array(size),hH=new Float64Array(size),hD=new Float64Array(size),hdirect=new Float64Array(size);
  let ortho=0,min=1;
  for(let i=0;i<N;i++){
   const m=speed[i]/mu/N,t=theta[i],hm=(dspeed[i]-speed[i]*dmu/mu)/mu/N,ht=dtheta[i];
   min=Math.min(min,nu[i]);ortho=Math.max(ortho,Math.abs(y[3*N+i]**2+y[4*N+i]**2+nu[i]**2-1));
   for(let k=0;k<size;k++){
    const a=2*k*t,cc=Math.cos(a),ss=Math.sin(a),w=m*(k===0?1:2),hw=hm*(k===0?1:2),ha=2*k*ht;
    direct[k]+=w*cc*h[i];H[k]+=k===0?w*h[i]:-w*ss*th[i]/(2*k);D[k]+=w*cc*dr[i];
    hdirect[k]+=hw*cc*h[i]-w*ss*ha*h[i]+w*cc*hh[i];
    hH[k]+=k===0?hw*h[i]+w*hh[i]:-(hw*ss*th[i]+w*cc*ha*th[i]+w*ss*hth[i])/(2*k);
    hD[k]+=hw*cc*dr[i]-w*ss*ha*dr[i]+w*cc*hdr[i];
   }
  }
  let compat=0,hcompat=0;for(let k=1;k<size;k++){compat=Math.max(compat,Math.abs(H[k]-direct[k]));hcompat=Math.max(hcompat,Math.abs(hH[k]-hdirect[k]));}
  records.push({r,height:Array.from(H),radial:Array.from(D),vertical_angular_compatibility:compat,vertical_orthogonality:ortho,minimum_normal_z:min});
  drecords.push({r,height:Array.from(hH),radial:Array.from(hD),vertical_angular_compatibility:hcompat});
 }
 const breaks=[R,.285,.280,.27,.265,.26,.257,stop].filter(r=>r>=stop);if(breaks.at(-1)!==stop)breaks.push(stop);
 for(let k=0;k+1<breaks.length;k++){
  const a=breaks[k],b=breaks[k+1],n=Math.ceil((a-b)/step),d=(b-a)/n;
  for(let j=0;j<n;j++){
   const t=a+j*d,z1=rhs(t,y,dy),z2=rhs(t+d/2,...trip(z1,d/2)),z3=rhs(t+d/2,...trip(z2,d/2)),z4=rhs(t+d,...trip(z3,d));
   for(let i=0;i<y.length;i++){y[i]+=d*(z1[0][i]+2*z2[0][i]+2*z3[0][i]+z4[0][i])/6;dy[i]+=d*(z1[1][i]+2*z2[1][i]+2*z3[1][i]+z4[1][i])/6;}
  }
  if(b<=.280)snapshot(b);
 }
 if(!drecords.every(e=>[...e.height,...e.radial].every(Number.isFinite)))throw Error("Nonfinite original Cauchy tangent");
 return {base:{nodes:N,modes:M,max_radial_step:step,stop,mu,records},derivative:{nodes:N,modes:M,max_radial_step:step,stop,mu:dmu,records:drecords},column,unit,method:"forward derivative of the original projected RK4 map"};
}
module.exports={solve};
