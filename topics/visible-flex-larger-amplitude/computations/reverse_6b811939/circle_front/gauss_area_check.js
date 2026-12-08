'use strict';
const {radialRows}=require('./gauss_area_dirichlet'),world=require('./gauss_area_world');
function model(z,bd,g,s0,o){
 const grid=radialRows(bd,g,s0,z.J,z.R,z.Q,o.width,o.logs),y=z.Y,x=z.x||grid.x,J=z.J,R=z.R,s=bd.span;
 const d1=[],d2=[];for(let i=0;i<=R;i++){let d=Array(J).fill(0),t=Array(J).fill(0),lo=Math.min(Math.max(0,i-2),R-4);
 for(let l=lo;l<lo+5;l++){let a=1,b=0,c=0;for(let k=lo;k<lo+5;k++)if(k!==l){const h=x[l]-x[k],v=(x[i]-x[k])/h;c=c*v+2*b/h;b=b*v+a/h;a*=v;}
 for(let j=0;j<J;j++){d[j]+=b*y[l][j];t[j]+=c*y[l][j];}}
 d1.push(d);d2.push(t);}
 function bands(f){let l=0,h=R;while(h-l>1){const ii=(h+l)>>1;if(f>=x[ii])l=ii;else h=ii;}const dx=x[h]-x[l],t=(f-x[l])/dx,V=[[],[],[]];for(let j=0;j<J;j++){
 const a=y[l][j],b=d1[l][j]*dx,c=d2[l][j]*dx*dx/2,v=y[h][j]-a-b-c,m=d1[h][j]*dx-b-2*c,n=d2[h][j]*dx*dx-2*c,e=10*v-4*m+n/2,k=-15*v+7*m-n,f=6*v-3*m+n/2;
 V[0][j]=a+t*(b+t*(c+t*(e+t*(k+t*f))));V[1][j]=-(b+t*(2*c+t*(3*e+t*(4*k+5*t*f))))/(dx*s);V[2][j]=(2*c+t*(6*e+t*(12*k+20*t*f)))/(dx*dx*s*s);}return V;}
 function coord(x,f,p,rows){const b=rows||bands(x),u=1-s*x;let v=0,du=0,buu=0,bp=0,bpp=0,bup=0;
 for(let j=0;j<J;j++){const k=2*j+2,t=k*f,S=Math.sin(t),C=Math.cos(t);v+=b[0][j]*S;bp+=k*b[0][j]*C;bpp-=k*k*b[0][j]*S;du+=b[1][j]*S;bup+=k*b[1][j]*C;buu+=b[2][j]*S;}
 const w=1-bup,q=f-du,z=u-bp,S=1-z*z,alpha=v-u*du,sa=Math.sin(alpha),ca=Math.cos(alpha),lm=grid.lambda(u),A=ca*S-sa*bpp,
 P=ca*(S*buu+lm*bpp)+sa*(w*w-buu*bpp+lm*S);
 return {u,w,q,z,S,alpha,P,A,buu,bpp,lam:lm,normalized:P/(1+lm*(1-u*u))};}
 return {bd,lambda:grid.lambda,bands,coord,pole:d1[0].map(v=>v/s)};}
function check(z,bd,g,s0,pre,o={}){
 const m=model(z,bd,g,s0,o),N=o.rad||160,Q=o.angles||128,r=world.develop(m,[0],pre,N,Q);
 let sup=0,rms=0,min=[Infinity,Infinity,Infinity],cnt=0,worst=[];for(let i=0;i<z.R;i++){const x=z.x[i]+.366*(z.x[i+1]-z.x[i]),a=m.bands(x);for(let j=0;j<2*z.Q;j++){const q=(j+.377)*Math.PI/(4*z.Q),v=m.coord(x,q,[],a),n=1-v.u*v.u,F=Math.abs(v.normalized);cnt++;rms+=F*F;if(F>sup){sup=F;worst=[x,q,v.P];}min=[Math.min(min[0],v.w),Math.min(min[1],v.S/n),Math.min(min[2],v.A/n)];}}
 const e=m.pole[0],poleDef=Math.max(...m.pole.map((v,j)=>Math.abs(v-e**(j+1)/(j+1))));return {sup,rms:Math.sqrt(rms/cnt),worst,min,pole:e,poleDef,gap:z.qGap,...r};}
module.exports={model,check};