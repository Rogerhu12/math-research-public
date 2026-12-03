"use strict";
const {coneAxes}=require("./terminal_cone_axis_derivative.cjs");
const {freeGeometry}=require("./free_equator_geometry.cjs");
function equatorAxes(eq,y,directions,cols,hex){
 const K=(y.length-1)/2,n=y.slice(K),J=[1,...eq.core_frequencies.map((k,i)=>(1-k*k)*hex(eq.core_coefficients_hex[i]))];
 const original=freeGeometry(eq,y,[],hex),shift=original.mean_shift;
 const dshift=cols.map((_,j)=>-directions[K][j]-n.slice(1).reduce((s,_,k)=>s+(J[k+1]||0)*directions[K+1+k][j]/2,0));
 function product(v){
  const b=Array(J.length+v.length-1).fill(0);
  v.forEach((x,k)=>J.forEach((w,h)=>{b[k+h]+=x*w/2;b[Math.abs(k-h)]+=x*w/2;}));return b;
 }
 n[0]+=shift;const B=product(n),left=cols.map((_,j)=>{const v=n.map((_,k)=>directions[K+k][j]);v[0]+=dshift[j];return product(v);});
 const wx=new Float64Array(B.length),wy=new Float64Array(B.length);
 const nodes=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],weights=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763],panels=256;
 for(let p=0;p<panels;p++)for(let k=0;k<4;k++)for(const sign of [-1,1]){
  const t=(p+.5+sign*nodes[k]/2)*Math.PI/(2*panels),sf=B.map((_,h)=>h?Math.sin(2*h*t)/(2*h):0);
  const phi=t-B.reduce((s,x,h)=>s+x*sf[h],0),jac=J.reduce((s,x,h)=>s+x*Math.cos(2*h*t),0);
  const w=weights[k]*Math.PI/(4*panels)*jac;
  for(let h=1;h<B.length;h++){wx[h]-=w*Math.cos(phi)*sf[h];wy[h]+=w*Math.sin(phi)*sf[h];}
 }
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
 return {position:[original.x0,original.y0],dx:[left.map(v=>dot(v,wx)),left.map(v=>dot(v,wy))],shift,dshift};
}
function runAxes({K,grid,y,eq,raw,hex,radius},directions,cols,at,sub=3){
 if(![1,2,3,4,6,8,12].includes(sub))throw Error("Invalid meridian quadrature");
 const ng=12*K+32,d=2*K+1,n=cols.length;
 const left=equatorAxes(eq,y[0],directions,cols,hex),freq=eq.core_frequencies,c=eq.core_coefficients_hex.map(hex);
 const angles=Array.from({length:ng},(_,i)=>{
  const t=2*Math.PI*(i+.37)/ng;
  const C=Array.from({length:K+1},(_,k)=>Math.cos(2*k*t)),S=C.slice(1).map((_,k)=>Math.sin(2*(k+1)*t));
  const w=Array.from({length:2},(_,axis)=>C.reduce((s,x,k)=>s+(k?2:1)*(axis&&k%2?-1:1)*x/ng,0));
  return {C,S,w,p0:freq.reduce((s,k,i)=>s+(1-k*k)*c[i]*Math.sin(k*t)/k,0),
    p1:freq.reduce((s,k,i)=>s+(1-k*k)*c[i]*Math.cos(k*t),0)};
 });
 const rows=y.map((row,j)=>{
  const val=[new Float64Array(n+1),new Float64Array(n+1)],slope=val.map(v=>v.slice()),gradient=[new Float64Array(d),new Float64Array(d)];
  for(let a=0;a<2;a++)for(let k=0;k<=K;k++){
   const sign=a&&k%2?-1:1;val[a][0]+=sign*row[K+k];
   for(let h=0;h<n;h++)val[a][h+1]+=sign*directions[j*d+K+k][h];
  }
  for(let a=0;a<2;a++){val[a][0]+=left.shift;for(let h=0;h<n;h++)val[a][h+1]+=left.dshift[h];}
  const t=grid[j],u=Math.max(0,Math.min(1,t/.8)),eta=1-u**3*(10-15*u+6*u*u),ep=-30*u*u*(1-u)**2/.8,[r,rp,rpp]=at(t);
  for(const {C,S,w,p0,p1}of angles){
   let M=0,N=row[K],Mt=0,Nt=0;for(let k=1;k<=K;k++){M+=row[k-1]*S[k-1];Mt+=2*k*row[k-1]*C[k];N+=row[K+k]*C[k];Nt-=2*k*row[K+k]*S[k-1];}
   const inv=1/(1+eta*p1),v=ep*p0,L=(M*M-r*rpp)/N,rp2=r*rp,lam=rp/r;
   const fn=(Mt+v*Nt)*inv+rp2*L+lam*N;
   for(let a=0;a<2;a++){
    slope[a][0]+=w[a]*fn;
    gradient[a][K]+=w[a]*(lam-rp2*L/N);
    for(let k=1;k<=K;k++){
     gradient[a][k-1]+=w[a]*(2*k*C[k]*inv+rp2*2*M*S[k-1]/N);
     gradient[a][K+k]+=w[a]*(-v*2*k*S[k-1]*inv+(lam-rp2*L/N)*C[k]);
    }
   }
  }
  for(let a=0;a<2;a++)for(let k=0;k<d;k++)for(let h=0;h<n;h++)slope[a][h+1]+=gradient[a][k]*directions[j*d+k][h];
  return {val,slope};
 });
 const cone=coneAxes(raw,cols,radius,hex);
 const values=[0,1].map(a=>{
  let beta=new Float64Array(n+1),rho=Float64Array.from([left.position[a],...left.dx[a]]),z=new Float64Array(n+1);
  for(let j=0;j<grid.length-1;j++){
   const H=grid[j+1]-grid[j],parts=Math.max(sub,Math.ceil(H/(.003/sub))),dt=H/parts;
   function rate(w){
    const [r,,rpp]=at(grid[j]+w*H),a0=(1-w)**2*(1+2*w),a1=w*(1-w)**2*H,b0=w*w*(3-2*w),b1=-w*w*(1-w)*H;
    const N=rows[j].val[a].map((x,k)=>a0*x+a1*rows[j].slope[a][k]+b0*rows[j+1].val[a][k]+b1*rows[j+1].slope[a][k]);
    const base=N[0],rr=r*rpp;if(!(base<0))throw Error("Lost original negative N on an axis");
    return N.map((x,k)=>k?rr*x/(base*base):-rr/base);
   }
   function update(weight,k,step){
    const angle=beta[0]+step*k[0],s=Math.sin(angle),c=Math.cos(angle);
    rho[0]+=weight*s;z[0]+=weight*c;
    for(let h=1;h<=n;h++){const v=beta[h]+step*k[h];rho[h]+=weight*c*v;z[h]-=weight*s*v;}
   }
   let prev=rate(0);
   for(let i=0;i<parts;i++){
    const mid=rate((i+.5)/parts),end=rate((i+1)/parts);
    update(dt/6,prev,0);update(dt/3,prev,dt/2);update(dt/3,mid,dt/2);update(dt/6,mid,dt);
    for(let h=0;h<=n;h++)beta[h]+=dt*(prev[h]+4*mid[h]+end[h])/6;
    prev=end;
   }
  }
  return [rho,z,beta].map((v,k)=>Array.from(v,(x,h)=>x-(h?cone[a].gradients[h-1][k]:[cone[a].rho,cone[a].z,cone[a].beta][k])));
 });
 const columnScale=cols.map(([t,k])=>k<64?(t==='z'?1e-9:1e-11):(t==='z'?1e-13:1e-14));
 const jac=[values[0][0],values[1][0],values[0][1].map((x,i)=>x-values[1][1][i]),values[0][2],values[1][2]];
 return {labels:["radius_x","radius_y","vertical_x_minus_y","angle_x","angle_y"],at_zero:jac.map(a=>a[0]),
    columns:cols,columnScale,jacobian:jac.map(a=>a.slice(1)),scaled_jacobian:jac.map(a=>a.slice(1).map((v,i)=>v*columnScale[i])),
    free_mean_shift:left.shift,maximum_mean_shift_variation:Math.max(0,...left.dshift.map(Math.abs)),sub};
}
module.exports={runAxes,equatorAxes};
