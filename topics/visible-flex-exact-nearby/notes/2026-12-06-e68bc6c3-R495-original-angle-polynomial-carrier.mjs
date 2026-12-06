import {carrierDft,quintic,carrierWindow,materialPolarStrongTrial} from './2026-12-06-e68bc6c3-R495-material-polar-carrier-trial.mjs';
import {meshPointSource} from './2026-12-06-e68bc6c3-R487-physical-elliptic-collar-impedance.mjs';

/* Fit the phase and the slowly varying amplitude independently in the
 * original Mobius angle. Derivatives of the carrier are then evaluated
 * algebraically, so the integer carrier does not raise the angular degree
 * of the residual numerator. All routines here select a numerical trial. */
function trig(phi,c,s){
 const u=Math.cos(3*phi),v=Math.sin(3*phi);c[0]=1;s[0]=0;
 for(let j=1;j<c.length;j++){c[j]=c[j-1]*u-s[j-1]*v;s[j]=s[j-1]*u+c[j-1]*v;}
}
function atFace(rep,i,theta,y,c,s){
 const {X,Xt,Xtt,U,Ut,Utt,norm,width}=rep;
 let phi=theta;
 for(let it=0;it<12;it++){
  trig(phi,c,s);let h=phi-theta,J=1;
  for(let j=1;j<c.length;j++){h+=X[i][j]*s[j];J+=3*j*X[i][j]*c[j];}
  if(Math.abs(h)<8e-16)break;if(!(J>.04))throw Error('the numerical map lost its inverse');phi-=h/J;
 }
 trig(phi,c,s);let J=1,xx=0,xt=0,xta=0,xtt=0,g=norm[0],gp=0,gpp=0,mis=phi-theta;
 for(let j=1;j<c.length;j++){
  const m=3*j;mis+=X[i][j]*s[j];J+=m*X[i][j]*c[j];xx-=m*m*X[i][j]*s[j];
  xt+=Xt[i][j]*s[j];xta+=m*Xt[i][j]*c[j];xtt+=Xtt[i][j]*s[j];
  g+=norm[j]*c[j];gp-=m*norm[j]*s[j];gpp-=m*m*norm[j]*c[j];
 }
 if(Math.abs(mis)>5e-14||!(J>.04))throw Error('inverting the fitted finite phase failed');
 const pt=-xt/J,ptt=-(xtt+2*xta*pt+xx*pt*pt)/J;
 const out=[[3*phi-y,0],[3*pt,0],[3*ptt,0],[0,0],[0,0],[0,0]];
 for(let j=0;j<=2*width;j++){
  const m=j-width,n=3*m,k=Math.abs(m),co=c[k],si=m<0?-s[k]:s[k],v=U[i][j],t=Ut[i][j],tt=Utt[i][j];
  const r0=g*v,i0=0,r1=g*t+gp*v*pt,i1=n*g*v*pt;
  const r2=g*tt+2*gp*t*pt+(gpp-n*n*g)*v*pt*pt+gp*v*ptt,
   i2=2*n*g*t*pt+2*n*gp*v*pt*pt+n*g*v*ptt;
  for(const [l,r,im] of [[3,r0,i0],[4,r1,i1],[5,r2,i2]]){
   out[l][0]+=r*co-im*si;out[l][1]+=r*si+im*co;
  }
 }
 return out;
}
function nativeFace(rep,i,warp,n,gOrder,aOrder){
 const c=new Float64Array(rep.mapModes+1),s=c.slice(),v=Array.from({length:6},()=>[new Float64Array(n),new Float64Array(n)]);
 for(let j=0;j<n;j++){
  const y=2*Math.PI*j/n,ang=Math.atan2((1-warp*warp)*Math.sin(y),(1+warp*warp)*Math.cos(y)+2*warp),x=ang+2*Math.PI*Math.round((y-ang)/(2*Math.PI));
  const jets=atFace(rep,i,x/3,y,c,s);
  for(let k=0;k<6;k++){v[k][0][j]=jets[k][0];v[k][1][j]=jets[k][1];}
 }
 return v.map(([r,s],k)=>{
  carrierDft(r,s,false);const M=k<3?gOrder:aOrder;
  return Float64Array.from({length:2*M+1},(_,j)=>(k<3?s:r)[(j-M+n)%n]/n);
 });
}
function grid(c,derivative,imaginary,n){
 const r=new Float64Array(n),s=r.slice(),M=(c.length-1)/2;
 for(let j=0;j<c.length;j++){
  const m=j-M,k=(m+n)%n,sign=derivative===2?-m*m:derivative===1?m:1;
  if(imaginary){if(derivative===1)r[k]=-n*sign*c[j];else s[k]=n*sign*c[j];}
  else{if(derivative===1)s[k]=n*sign*c[j];else r[k]=n*sign*c[j];}
 }
 carrierDft(r,s,true);return [r,s];
}
function interpolated(A,B,k,h,t){
 const dst=Array.from({length:3},()=>new Float64Array(A[k].length));
 for(let j=0;j<A[k].length;j++){
  const z=quintic(A[k][j],A[k+1][j],A[k+2][j],B[k][j],B[k+1][j],B[k+2][j],h,t);
  for(let d=0;d<3;d++)dst[d][j]=z[d];
 }
 return dst;
}
export function rawJacobiTerms(v){
 const {C,Y,X,w2,W,k,F,p,va,Fa,Wa,Ctheta,u}=v,K=k/w2,G=2*K*W+3*F,
  H=C*W*Fa-F*W*Ctheta-1.5*F*C*Wa,C2=C*C;
 return [-C*C2*W,2*Y*C2*W,-C*W*(Y*Y+K*W),
  -u*(X-C)*C2*W-G*p*C2,-2*u*Y*C2*W-G*va*C2+H,w2*G*C2];
}
export function nativePolarResidual(runtime,trial,root,side,label,opts={}){
 const rep=materialPolarStrongTrial(runtime,trial,root,side,label,{...opts,representationOnly:true,cubicFaces:true}),warp=runtime.state.warp,n=rep.n,sg=side?1:-1,
  phaseModes=opts.phaseModes??96,envelopeModes=opts.envelopeModes??96,sampling=opts.fitAngles??512,N=opts.residualAngles??2048,
  maxDegree=488+2*phaseModes+envelopeModes+2;
 if(2*Math.max(phaseModes,envelopeModes)+1>=sampling||N<=2*maxDegree)throw Error('insufficient angular grid for the finite numerator');
 const points=Array.from({length:N},(_,j)=>{
  const y=2*Math.PI*j/N,co=Math.cos(y),si=Math.sin(y),theta=Math.atan2((1-warp*warp)*si,(1+warp*warp)*co+2*warp)/3,
   ell=3*(1+warp*warp+2*warp*co)/(1-warp*warp),ey=-6*warp*si/(1-warp*warp);
  return [theta,ell,ey];
 });
 const out={side,harmonic:n,cells:rep.cells,length:rep.L,width:rep.width,phaseModes,envelopeModes,residualAngles:N,
    numeratorDegreeUpper:maxDegree,peakRms:0,peakRmsAt:null,peakFullNumerator:0,peakFullNumeratorAt:null,minPhaseSlope:Infinity,minW:Infinity,maxC:-Infinity};
 let left=nativeFace(rep,0,warp,sampling,phaseModes,envelopeModes);
 for(let i=0;i<rep.cells;i++){
  const right=nativeFace(rep,i+1,warp,sampling,phaseModes,envelopeModes);
  for(const t of opts.fractions??[.1,.5,.9]){
   const T=rep.h*(i+t),G=interpolated(left,right,0,rep.h,t),A=interpolated(left,right,3,rep.h,t),W=carrierWindow(T,rep.L);
   for(let j=0;j<A[0].length;j++){const a=A[0][j],at=A[1][j],att=A[2][j];A[0][j]=W[0]*a;A[1][j]=W[0]*at+W[1]*a;A[2][j]=W[0]*att+2*W[1]*at+W[2]*a;}
   const gd=grid(G[0],1,true,N)[0],gdd=grid(G[0],2,true,N)[0],gt=grid(G[1],0,true,N)[0],gtt=grid(G[2],0,true,N)[0],gtd=grid(G[1],1,true,N)[0],
    qs=[grid(A[0],0,false,N),grid(A[0],1,false,N),grid(A[0],2,false,N),grid(A[1],0,false,N),grid(A[1],1,false,N),grid(A[2],0,false,N)],
    at=meshPointSource(runtime,trial,root+sg*T,true);
   let rms=0,pure=0;
   for(let j=0;j<N;j++){
    const [theta,ell,ey]=points[j],actual=at(theta),[d0,d1,d2,d3,d4,d5]=rawJacobiTerms(actual),
     Ty=1+gd[j],Gt=gt[j],Gtheta=ell*Ty,ell2=ell*ell;
    const a=d0,ty=sg*d1*ell,yy=d2*ell2,at0=sg*d3,ay0=d2*ell*ey+d4*ell,
     at1=n*(2*d0*Gt+sg*d1*Gtheta),ay1=n*(sg*d1*ell*Gt+2*d2*ell*Gtheta),
     ar0=d5-n*n*(d0*Gt*Gt+sg*d1*Gt*Gtheta+d2*Gtheta*Gtheta),
     ai0=n*(d0*gtt[j]+sg*d1*ell*gtd[j]+d2*(ell2*gdd[j]+ell*ey*Ty)+sg*d3*Gt+d4*Gtheta);
    const coeff=[ar0,ay0,yy,at0,ty,a],imag=[ai0,ay1,0,at1,0,0];
    let x=0,y=0;
    for(let h=0;h<6;h++){
     const r=qs[h][0][j],s=qs[h][1][j];x+=coeff[h]*r-imag[h]*s;y+=coeff[h]*s+imag[h]*r;
    }
    const square=x*x+y*y;pure+=square/N;rms+=3*square/(N*ell*(-actual.C)**5*actual.W**3.5);
    out.minPhaseSlope=Math.min(out.minPhaseSlope,Ty);out.minW=Math.min(out.minW,actual.W);out.maxC=Math.max(out.maxC,actual.C);
   }
   rms=Math.sqrt(rms);pure=Math.sqrt(pure);
   if(rms>out.peakRms){out.peakRms=rms;out.peakRmsAt=T;}
   if(pure>out.peakFullNumerator){out.peakFullNumerator=pure;out.peakFullNumeratorAt=T;}
  }
  left=right;
 }
 return out;
}
