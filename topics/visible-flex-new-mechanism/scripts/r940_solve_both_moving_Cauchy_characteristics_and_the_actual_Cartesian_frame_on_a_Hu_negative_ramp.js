'use strict';
function solveHuMovingCauchyCore(base,balanced,beta,t,N,steps,station=.63){
 // Compute both real incoming characteristics, and transport the Cartesian frame on their moving strip.
 if(N<8||steps<1||!(t>0&&t<1))throw Error('invalid Cauchy grid or opening time');
 const k=base.elbow,R=.270259,L=base.bend*.3,end=station*L,dv=end/steps,old=balanced.make(0,22);
 const stride=14,sz=(N+1)*stride,last=sz+1,grid=new Float64Array(sz+2);
 const jet=(v)=>{const ring=old.ring(base.straight+v),J=1-k*ring.x;return [J,-k*ring.c,k*ring.s*ring.curvature[0]/J];};
 const A=s=>beta===0?k*(1-t)*s:k*(s-Math.log1p(t*Math.expm1(beta*s))/beta);
 const cur=s=>k*(1-t)/(1+t*Math.expm1(beta*s)),z0=old.ring(base.straight).z;
 const nodes=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],weights=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 for(let i=0;i<=N;i++){
  const s=-.4+.8*i/N,phi=A(s);let x=0,y=0;
  for(let j=0;j<4;j++)for(const sign of [-1,1])for(let q=0;q<4;q++){const ang=A(s*((q+.5)/4+sign*nodes[j]/8));x+=s*weights[j]*Math.cos(ang)/8;y+=s*weights[j]*Math.sin(ang)/8;}
  grid.set([cur(s),0,x,y,z0,0,0,1,Math.cos(phi),Math.sin(phi),0,-Math.sin(phi),Math.cos(phi),0],i*stride);
 }
 grid[sz]=-.4;grid[last]=.4;
 const tmp=new Float64Array(grid.length),rk=Array.from({length:4},()=>new Float64Array(grid.length)),n=new Float64Array(N+1),m=n.slice(),l=n.slice();
 // Fourth-order interior differences and one-sided polynomial derivatives on both moving boundary rows.
 function deriv(a,i){
  if(i===0)return (-25*a[0]+48*a[1]-36*a[2]+16*a[3]-3*a[4])/12;
  if(i===1)return (-3*a[0]-10*a[1]+18*a[2]-6*a[3]+a[4])/12;
  if(i===N)return (25*a[N]-48*a[N-1]+36*a[N-2]-16*a[N-3]+3*a[N-4])/12;
  if(i===N-1)return (3*a[N]+10*a[N-1]-18*a[N-2]+6*a[N-3]-a[N-4])/12;
  return (a[i-2]-8*a[i-1]+8*a[i+1]-a[i+2])/12;
 }
 function ode(state,out,geom){
  const [J,jp,c2]=geom,c=Math.sqrt(Math.max(0,c2)),start=state[sz],stop=state[last],invd=N/(stop-start);
  if(!(stop>start+1.e-4))throw Error('the two incoming characteristics meet');
  for(let i=0;i<=N;i++){const b=i*stride;n[i]=state[b];m[i]=state[b+1];if(!(n[i]>1.e-7&&n[i]<100))throw Error('positive longitudinal normal curvature lost');l[i]=(m[i]*m[i]-c2)/n[i];}
  out[sz]=(c-m[0])/(J*n[0]);out[last]=(-c-m[N])/(J*n[N]);
  for(let i=0;i<=N;i++){
   const b=i*stride,xi=i/N,v=(1-xi)*out[sz]+xi*out[last],d1=deriv(n,i)*invd,d2=deriv(m,i)*invd;
   out[b]=v*d1+(d2+jp*(l[i]-n[i]))/J;out[b+1]=v*d2+(deriv(l,i)*invd-2*jp*m[i])/J;
   const aa=v*jp,bb=l[i]+v*J*m[i],cc=m[i]+v*J*n[i];
   for(let h=0;h<3;h++){const e=state[b+5+h],f=state[b+8+h],Nrm=state[b+11+h];
    out[b+2+h]=e+v*J*f;out[b+5+h]=aa*f+bb*Nrm;out[b+8+h]=-aa*e+cc*Nrm;out[b+11+h]=-bb*e-cc*f;}
  }
 }
 const path=[];let maxGram=0,maxCoframe=0,peak=[0],corePeak=[0],maxOrtho=0;
 function price(v,geom){
  const [J,jp,c2]=geom,lo=grid[sz],hi=grid[last],pos=[0,1,2].map(h=>Array.from({length:N+1},(_,i)=>grid[i*stride+2+h]));let maxHere=[0],least=Infinity;
  for(let i=0;i<=N;i++){
   const b=i*stride,s=lo+(hi-lo)*i/N,n=grid[b],m=grid[b+1],l=(m*m-c2)/n,K=R*(Math.abs(n+l)+Math.hypot(n-l,2*m))/2;if(K>maxHere[0])maxHere=[K,s];if(K>peak[0])peak=[K,v,s];if(s>lo+.02&&s<hi-.02&&K>corePeak[0])corePeak=[K,v,s];least=Math.min(least,n);
   const D=pos.map(p=>deriv(p,i)*N/((hi-lo)*J));
   let E=-1,F=0,G=-1;for(let q=0;q<3;q++){E+=D[q]*D[q];F+=D[q]*grid[b+5+q];G+=grid[b+5+q]**2;maxCoframe=Math.max(maxCoframe,Math.abs(D[q]-grid[b+8+q]));}
   maxGram=Math.max(maxGram,.5*(Math.abs(E+G)+Math.hypot(E-G,2*F)));
   for(let h=0;h<3;h++)for(let j=h;j<3;j++){let dot=-(j===h);for(let q=0;q<3;q++)dot+=grid[b+5+3*h+q]*grid[b+5+3*j+q];maxOrtho=Math.max(maxOrtho,Math.abs(dot));}
  }
  path.push([v/L,lo,hi,least,...maxHere]);
 }
 let done=0,halt=null;
 for(let j=0;j<steps;j++){const p0=jet(j*dv),pm=jet((j+.5)*dv),p1=jet((j+1)*dv);try{
  ode(grid,rk[0],p0);for(let r=1;r<4;r++){const h=r===3?dv:dv/2;for(let z=0;z<grid.length;z++)tmp[z]=grid[z]+h*rk[r-1][z];ode(tmp,rk[r],r===3?p1:pm);}
  for(let z=0;z<grid.length;z++)grid[z]+=dv*(rk[0][z]+2*rk[1][z]+2*rk[2][z]+rk[3][z])/6;
  done=j+1;if(j%Math.max(1,Math.floor(steps/30))===0||j===steps-1)price(done*dv,p1);
 }catch(e){halt=String(e);break;}}
 const crossSection=[];for(let i=0;i<=N;i+=Math.max(1,Math.floor(N/20))){const b=i*stride;crossSection.push([grid[sz]+(grid[last]-grid[sz])*i/N,...grid.subarray(b,b+stride)]);}
 return {corePeak,crossSection,beta,t,N,steps,station,reached:done*dv/L,halt,peak,maxGram,maxCoframe,maxOrtho,path};
}
module.exports=solveHuMovingCauchyCore;
if(require.main===module){
 const base=require('./r940_bend_a_complete_closed_section_of_the_Hu_groove_through_its_true_material_axial_sliding_and_price_every_spatial_jet.js');
 const balanced=require('./r940_balance_each_Hu_groove_curvature_birth_inside_its_own_ramp_and_keep_two_complete_width_sectors_exact.js')(base);
 const N=Number(process.argv[2]||160),beta=Number(process.argv[3]||6),t=Number(process.argv[4]||.5);
 const out=solveHuMovingCauchyCore(base,balanced,beta,t,N,8*N);
 if(process.argv[5])require('fs').writeFileSync(process.argv[5],JSON.stringify(out));
 console.log(JSON.stringify({reached:out.reached,halt:out.halt,peak:out.peak,corePeak:out.corePeak,maxGram:out.maxGram,maxCoframe:out.maxCoframe,last:out.path.at(-1)}));
}
