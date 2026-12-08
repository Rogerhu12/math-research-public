'use strict';

// Uniform angles, increasing radial nodes. Fields are row arrays in (t,theta).
// A=g_tt=g_qq, At=d_t A, Aq=d_theta A; each P is [Re,Im] in zeta=t+i theta.
// Return BOTH signs of every retained winding, including the complex mean.
function transform(values, k, imaginary) {
  const N=values.length;
  let re=0, im=0;
  for(let j=0;j<N;j++){
    const angle=2*Math.PI*k*j/N, c=Math.cos(angle), s=Math.sin(angle);
    const a=values[j], b=imaginary ? imaginary[j] : 0;
    re+=c*a+s*b;
    im+=c*b-s*a;
  }
  return [re/N,im/N];
}

function weights(length, rate) {
  const x=length*rate, e=Math.exp(-x);
  if(x<0.001){
    const left=length*(0.5+x*(-1/3+x*(1/8+x*(-1/30+x/144))));
    const right=length*(0.5+x*(-1/6+x*(1/24+x*(-1/120+x/720))));
    return [e,left,right];
  }
  const u=-Math.expm1(-x);
  return [e,length*(u-x*e)/(x*x),length*(x-u)/(x*x)];
}

function recover(input,modes) {
  const {t,A,At,Aq,H,pNorth,pSouth}=input;
  const last=t.length-1, N=H[0].length;
  if(last<1 || t.some((x,i)=>i>0 && x<=t[i-1])) throw Error('radial nodes');
  if(new Set(modes).size!==modes.length || modes.some(k=>!Number.isInteger(k)||2*Math.abs(k)>=N)) throw Error('angular modes');
  const AH=A.map((row,i)=>row.map((value,j)=>value*H[i][j]));
  const real=At.map((row,i)=>row.map((value,j)=>-0.5*value*H[i][j]));
  const imag=Aq.map((row,i)=>row.map((value,j)=>0.5*value*H[i][j]));
  const out=[];
  for(const k of modes){
    const ah=AH.map(row=>transform(row,k));
    const src=real.map((row,i)=>transform(row,k,imag[i]).map((v,l)=>v+k*ah[i][l]));
    const rim=(p,index)=>transform(p.map(v=>v[0]),k,p.map(v=>v[1])).map((v,l)=>v-ah[index][l]/2);
    const north=rim(pNorth,0), south=rim(pSouth,last);
    const d=new Array(last+1), step=k>0 ? -1 : 1;
    let i=k>0 ? last : 0;
    const end=k>0 ? 0 : last;
    d[i]=k>0 ? south : north;
    while(i!==end){
      const j=i+step, [e,w0,w1]=weights(Math.abs(t[j]-t[i]),Math.abs(k));
      d[j]=d[i].map((v,l)=>e*v+step*(w0*src[i][l]+w1*src[j][l]));
      i=j;
    }
    const other=k>0 ? north : south;
    out.push({k,P:d.map((v,j)=>v.map((w,l)=>w+ah[j][l]/2)),
      mismatch:d[end].map((v,l)=>v-other[l])});
  }
  return out;
}

// An exact nonradial conformal cone tests complex signs, both branches and k=0.
// w=zeta+epsilon exp(3zeta), R=exp(p Re w), II in w has diagonal (0,bR).
function cone(nr,N=96) {
  const p=0.4,b=Math.sqrt(1-p*p),eps=.007,L=.4;
  const t=Array.from({length:nr+1},(_,i)=>L*i/nr);
  const A=[],At=[],Aq=[],H=[],P=[];
  for(const x of t){
    const aRow=[],atRow=[],aqRow=[],hRow=[],pRow=[];
    for(let j=0;j<N;j++){
      const angle=6*Math.PI*j/N, scale=eps*Math.exp(3*x);
      const u=scale*Math.cos(angle), v=scale*Math.sin(angle);
      const wr=1+3*u, wi=3*v, norm=wr*wr+wi*wi;
      const R=Math.exp(p*(x+u)), a=R*R*norm;
      const tr=9*(u*wr+v*wi)/norm, ti=9*(v*wr-u*wi)/norm;
      aRow.push(a); atRow.push(2*a*(p*wr+tr)); aqRow.push(-2*a*(p*wi+ti));
      hRow.push(b/(2*R)); pRow.push([-b*R*(wr*wr-wi*wi)/4,-b*R*wr*wi/2]);
    }
    A.push(aRow); At.push(atRow); Aq.push(aqRow); H.push(hRow); P.push(pRow);
  }
  const modes=[-12,-9,-6,-3,0,3,6,9,12];
  const result=recover({t,A,At,Aq,H,pNorth:P[0],pSouth:P[nr]},modes);
  let maxP=0,maxRim=0;
  for(const row of result){
    maxRim=Math.max(maxRim,Math.hypot(...row.mismatch));
    for(let j=0;j<=nr;j++){
      const exact=transform(P[j].map(v=>v[0]),row.k,P[j].map(v=>v[1]));
      maxP=Math.max(maxP,Math.hypot(exact[0]-row.P[j][0],exact[1]-row.P[j][1]));
    }
  }
  return {nr,N,maxP,maxRim};
}

// Use increments about the measured exact reference. Fourier truncation errors
// in the increment and chart errors still belong to the caller.
function gaussIncrement(A,H0,P0,dH,recovered) {
  return A.map((row,i)=>row.map((a,j)=>{
    let pr=0,pi=0;
    for(const mode of recovered){
      const ang=2*Math.PI*mode.k*j/row.length,c=Math.cos(ang),s=Math.sin(ang);
      const [re,im]=mode.P[i]; pr+=re*c-im*s; pi+=re*s+im*c;
    }
    const [u,v]=P0[i][j],h=dH[i][j],inv=1/(a*a);
    const linear=2*H0[i][j]*h-8*inv*(u*pr+v*pi);
    const quadratic=h*h-4*inv*(pr*pr+pi*pi);
    return {linear,quadratic,finite:linear+quadratic};
  }));
}

if(require.main===module) for(const n of [16,32,64,128,256]) console.log(JSON.stringify(cone(n)));
module.exports={recover,gaussIncrement,cone};
