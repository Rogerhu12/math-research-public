"use strict";
// Rebuild all original raw Fourier derivatives, the arclength normalization and the initial
// Frenet frame on a dyadic grid with fixed-point arithmetic. The returned Cauchy IVP still
// uses the original binary64 RK4, logarithm and spectral derivatives.
function initial(raw,N,bits=144) {
  const scale=1n<<BigInt(bits),mid=scale/2n,toNumber=x=>Number(x)/Number(scale);
  const rd=(a,b)=>{if(b<=0n)throw Error("Positive denominator required");const s=a<0n?-1n:1n;return s*((s*a+b/2n)/b);};
  const mul=(a,b)=>rd(a*b,scale),div=(a,b)=>b<0n?-rd(a*scale,-b):rd(a*scale,b);
  function sqrtn(x){if(x<0n)throw Error("Square root domain");if(!x)return 0n;let a=1n<<BigInt((x.toString(2).length+1)>>1);for(;;){let b=(a+x/a)>>1n;if(b>=a)return a;a=b;}}
  const sqrt=x=>sqrtn(x*scale);
  function word(v){const h=/^(-?)0x([0-9a-f]+)(?:\.([0-9a-f]*))?p([+-]?\d+)$/i.exec(v);if(!h)throw Error(v);const m=(h[1]?-1n:1n)*BigInt("0x"+h[2]+(h[3]||"")),e=bits+Number(h[4])-4*(h[3]||"").length;return e>=0?m<<BigInt(e):rd(m,1n<<BigInt(-e));}
  if((N&(N-1))||N<16||bits<96)throw Error("Dyadic fixed grid required");
  let cos=0n,sin=scale;for(let n=4;n<N;n*=2){sin=sqrt((scale-cos)/2n);cos=sqrt((scale+cos)/2n);}
  const co=Array(N),si=Array(N);let x=scale,y=0n;
  for(let j=0;j<N/4;j++){for(const [t,cs,sn] of [[0,x,y],[1,-y,x],[2,-x,-y],[3,y,-x]]){co[j+t*N/4]=cs;si[j+t*N/4]=sn;}[x,y]=[mul(cos,x)-mul(sin,y),mul(sin,x)+mul(cos,y)];}
  const R=word(raw.R_hex),W=word(raw.W_hex),Z=word(raw.z_mean_hex),ER=scale+mul(W,W),SE=sqrt(ER);
  const J=Array.from({length:N},()=>Array.from({length:4},()=>[0n,0n,0n]));
  const dot=(a,b)=>mul(a[0],b[0])+mul(a[1],b[1])+mul(a[2],b[2]);
  const cross=(a,b)=>[mul(a[1],b[2])-mul(a[2],b[1]),mul(a[2],b[0])-mul(a[0],b[2]),mul(a[0],b[1])-mul(a[1],b[0])];
  for(const jj of J)jj[0][2]=Z;
  for(const [axis,wds] of [raw.x_odd_cos_hex,raw.y_odd_sin_hex,raw.z_even_cos_hex].entries()){
    const freq=axis===2?raw.even:raw.odd;
    for(let i=0;i<freq.length;i++){const k=freq[i],a=word(wds[i]),B=BigInt(k);for(let j=0;j<N;j++){const w=k*j&(N-1),u=mul(a,co[w]),v=mul(a,si[w]),d=axis===1?[v,u*B,-v*B*B,-u*B*B*B]:[u,-v*B,-u*B*B,v*B*B*B];for(let t=0;t<4;t++)J[j][t][axis]+=d[t];}}
  }
  const sp=J.map(z=>sqrt(dot(z[1],z[1]))),mu=rd(sp.reduce((a,b)=>a+b,0n),BigInt(N)),speed=Float64Array.from(sp,toNumber),c=Float64Array.from(sp,x=>toNumber(div(mu,x))),state=new Float64Array(6*N);
  for(let i=0;i<N;i++){
    const [g,b,d,e]=J[i],h=cross(b,d),p=dot(b,b),H=dot(h,h),J3=dot(h,e),A=6n*mul(dot(b,d),H)-2n*mul(p,dot(h,cross(b,e))),P3=mul(mul(p,p),p),Q=mul(mul(ER,mul(mu,mu)),H)-P3;
    if(Q<=0n)throw Error("Nonpositive fixed initial discriminant");
    state[i]=.5*Math.log(toNumber(div(256n*Q,mul(ER,P3))));
    state[N+i]=toNumber(mul(div(mul(mul(ER,mu),mul(p,sp[i])),H),div(J3,sqrt(Q))-div(A,2n*Q)));
    const t=b.map(z=>div(z,sp[i])),bin=h.map(z=>div(z,sqrt(H))),nf=cross(bin,t),kap=div(sqrt(H),mul(p,sp[i])),a=div(-scale,mul(mu,kap)),bb=-sqrt(ER-mul(a,a)),ss=nf.map((v,j)=>div(mul(a,v)+mul(bb,bin[j]),SE));
    state[2*N+i]=toNumber(Z+mul(div(R,mu),g[2]-Z));state[3*N+i]=toNumber(ss[2]);state[4*N+i]=toNumber(t[2]);state[5*N+i]=toNumber(cross(ss,t)[2]);
  }
  return {mu:toNumber(mu),c,speed,y:state};
}
module.exports={initial};
