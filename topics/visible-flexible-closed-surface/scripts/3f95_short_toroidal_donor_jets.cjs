'use strict';
// Exact native radial Hermite pieces, all 960 angular harmonics, and the
// R351 mathematical curve in a rotating orthonormal cylindrical frame.
function donor(K,nodes,read,nu,centerOnly){
 const {pt,U,pi}=K,domain={centerOnly},N=2*nu,nm=961,epsilon=2**-45;
 if(!Number.isInteger(nu)||nu<512||nu>32768||(nu&(nu-1)))throw Error('Invalid certified material angle resolution');
 const mark=(a,b)=>{const e=epsilon*Math.max(Math.abs(a),Math.abs(b))+1e-295;return[a-e,b+e]};
 const plus=(a,b)=>mark(a[0]+b[0],a[1]+b[1]),minus=(a,b)=>mark(a[0]-b[1],a[1]-b[0]);
 const times=(a,b)=>{const v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return mark(Math.min(...v),Math.max(...v))};
 const ratio=(a,b)=>{if(!(b[0]>0))throw Error('Nonpositive native denominator');return times(a,mark(1/b[1],1/b[0]))};
 const unit=pt(1),zero=pt(0),mag=a=>Math.max(-a[0],a[1]),hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])];
 const bin=[[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1],[1,5,10,10,5,1]];
 const gamma=K.angular(nu,1,centerOnly),rad=K.dec(.45);
 const gam=gamma.map(([p,q,d])=>[[K.add(unit,K.div(p[0],rad)),K.div(p[1],rad),zero],
     [K.div(q[0],rad),K.add(unit,K.div(q[1],rad)),zero],[K.sub(K.div(d[0],rad),unit),K.div(d[1],rad),zero]]);
 const table=Array.from({length:2*N},(_,k)=>{
  const [s,c]=K.sincos(K.scale(k/N,pi));
  if(Math.max(s[1]-s[0],c[1]-c[0])>3e-11)throw Error('twiddle ball too wide');
  return [(c[0]+c[1])/2,(s[0]+s[1])/2];
 });
 const rev=new Int32Array(N);for(let i=1;i<N;i++)rev[i]=(rev[i>>1]>>1)|((i&1)*(N/2));
 function fft(A,ax,b){
  const real=new Float64Array(N),imag=new Float64Array(N);
  let norm=0,variation=0,rads=0;
  for(let k=0;k<nm;k++){
   const m=3*k,[l,h]=A[k],a=(l+h)/2,wi=m**b,bound=Math.max(-l,h);
   norm+=bound*wi;variation+=bound*wi*m;rads+=(Math.max(a-l,h-a)+epsilon*bound)*wi;
   // Positive material frequencies; the requested physical angle is the
   // half-step plus 2*pi*j/N. The FFT is intentionally unnormalized.
   let [c,s]=table[k],p=a*wi;
   if(b===1)[c,s]=[-s,c];if(b===2){c=-c;s=-s}
   real[rev[k]]=c*p;imag[rev[k]]=s*p;
  }
  for(let len=2;len<=N;len*=2){
   for(let j=0;j<len/2;j++){
    const [co,si]=table[2*N/len*j];
    for(let i=j;i<N;i+=len){
     const h=i+len/2,a=real[h],b=imag[h],x=co*a-si*b,y=si*a+co*b;
     const u=real[i],v=imag[i];real[i]=u+x;imag[i]=v+y;real[h]=u-x;imag[h]=v-y;
    }
   }
  }
  // One initial phase and <=16 butterfly levels. Each computed unit
  // twiddle differs in complex norm by <5e-11; each product/add costs
  // <2e-14 times its path l1 norm. Their telescoping bound is <2e-9.
  const delta=(2e-9*norm+rads+(domain.centerOnly?0:U[1]/(2*nu)*variation))*(1+4e-12)+1e-278;
  const vals=ax===1?imag:real;
  return Array.from({length:nu},(_,j)=>mark(vals[j]-delta,vals[j]+delta));
 }

 const cache=new Map();
 function controls(i){
  if(cache.has(i))return cache.get(i);
  const h=minus(pt(nodes[i+1]),pt(nodes[i])),h5=ratio(h,pt(5)),h2=ratio(times(h,h),pt(20));
  const rows=Array.from({length:3},(_,axis)=>Array.from({length:nm},(_,k)=>{
   const p=pt(read(i,0,axis,k)),q=pt(read(i+1,0,axis,k)),v=times(h5,pt(read(i,1,axis,k))),w=times(h5,pt(read(i+1,1,axis,k)));
   const left=plus(p,v),right=minus(q,w),r=[[p,left,plus(plus(left,v),times(h2,pt(read(i,2,axis,k)))),
      plus(minus(right,w),times(h2,pt(read(i+1,2,axis,k)))),right,q]];
   while(r.length<4){const prev=r.at(-1),mult=ratio(pt(prev.length-1),h);
     r.push(prev.slice(1).map((x,j)=>times(mult,minus(x,prev[j]))))}
   return r;
  }));
  if(cache.size>2)cache.delete(cache.keys().next().value);const value={rows,h};cache.set(i,value);return value;
 }
 function sample(sig){
  if(sig[0]<nodes[0]||sig[1]>nodes.at(-1))throw Error('Original native range exceeded');
  let modes=null;
  for(let i=0;i<nodes.length-1;i++){
   if(sig[1]<nodes[i]||sig[0]>nodes[i+1])continue;
   const {rows,h}=controls(i),lo=Math.max(sig[0],nodes[i]),hi=Math.min(sig[1],nodes[i+1]);
   const center=lo+(hi-lo)/2,dist=mark(0,Math.max(center-lo,hi-center))[1];
   let x=ratio(minus(pt(center),pt(nodes[i])),h);
   x=[Math.max(0,x[0]),Math.min(1,x[1])];const y=minus(unit,x);
   const xp=[unit],yp=[unit];for(let k=1;k<=5;k++){xp.push(times(xp.at(-1),x));yp.push(times(yp.at(-1),y))}
   const weights=Array.from({length:3},(_,a)=>bin[5-a].map((b,k)=>times(pt(b),times(xp[k],yp[5-a-k]))));
   const piece=Array.from({length:3},(_,a)=>rows.map(axis=>axis.map(r=>{
    const z=r[a].reduce((v,c,j)=>plus(v,times(c,weights[a][j])),zero);
    const err=times(pt(dist),pt(Math.max(...r[a+1].map(mag))))[1];
    return mark(z[0]-err,z[1]+err);
   })));
   modes=modes?modes.map((axis,a)=>axis.map((v,j)=>v.map((q,k)=>hull(q,piece[a][j][k])))):piece;
  }
  if(modes===null)throw Error('No original positive radial element');
  const keys=[[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]],D={};
  for(const [a,b] of keys)D[a+','+b]=modes[a].map((v,axis)=>fft(v,axis,b));
  return keys.map(([a,b])=>Array.from({length:3},(_,axis)=>Array.from({length:nu},(_,j)=>{
   let z=D[a+','+b][axis][j],P=D[a+',0'];
   if(b===1&&axis===0)z=minus(z,P[1][j]);if(b===1&&axis===1)z=plus(z,P[0][j]);
   if(b===2&&axis<2)z=minus(plus(z,times(pt(axis===0?-2:2),D[a+',1'][1-axis][j])),P[axis][j]);
   if(a===0)z=plus(z,gam[j][b][axis]);
   if(b===0&&axis===2&&a<2)z=plus(z,a===0?sig:unit);
   return z;
  })));
 }
 return sample;
}
module.exports={donor};
