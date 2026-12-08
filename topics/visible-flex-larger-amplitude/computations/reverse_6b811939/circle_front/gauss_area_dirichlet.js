'use strict';
const {collar}=require('./gauss_area_fit'),A=require('./gauss_area_potential');
function matrix(n){return Array.from({length:n},()=>new Float64Array(n));}
function solver(B){const n=B.length,piv=[];for(let k=0;k<n;k++){let h=k;for(let i=k+1;i<n;i++)if(Math.abs(B[i][k])>Math.abs(B[h][k]))h=i;if(Math.abs(B[h][k])<1e-17)throw Error('singular radial block');piv.push(h);[B[h],B[k]]=[B[k],B[h]];for(let i=k+1;i<n;i++){const v=B[i][k]/B[k][k];B[i][k]=v;for(let j=k+1;j<n;j++)B[i][j]-=v*B[k][j];}}
 return x=>{for(let k=0;k<n;k++){let h=piv[k];[x[k],x[h]]=[x[h],x[k]];}for(let k=0;k<n;k++){for(let i=k+1;i<n;i++)x[i]-=B[i][k]*x[k];}for(let k=n-1;k>=0;k--){for(let j=k+1;j<n;j++)x[k]-=B[k][j]*x[j];x[k]/=B[k][k];}return x;};}
function radialRows(bd,g,s0,J,R,Q,lambdaWidth=.032,logs=[]){const S=bd.span,x=Array.from({length:R+1},(_,j)=>{const f=j/R,v=1-f;return 1-(.985*v**4*(1+4*f)+.015*v*v*(1+2*f));}),
 fake=A.makeModel(bd,{J:0,N:0,lambdaCount:logs.length,lambdaWidth,collar:collar(g,s0)}),pars=[0,...logs],lambda=u=>fake.lambda(u,pars),
 trig=Array.from({length:Q},(_,h)=>{const f=(h+.5)*Math.PI/(2*Q);return Array.from({length:J},(_,j)=>[Math.sin((2*j+2)*f),Math.cos((2*j+2)*f)]);});
 function st(Y,i){const left=x[i]-x[i-1],right=x[i+1]-x[i],total=left+right,dx=[-right/(total*left),(right-left)/(left*right),left/(right*total)].map(a=>-a/S),d2=[2/(left*total),-2/(left*right),2/(total*right)].map(a=>a/(S*S)),u=1-S*x[i],lm=lambda(u),nom=1-u*u;
 const vals=Array.from({length:J},(_,j)=>{const k=2*j+2,a=Y[i][j],b=dx.reduce((s,t,l)=>s+t*Y[i+l-1][j],0),c=d2.reduce((s,t,l)=>s+t*Y[i+l-1][j],0);return [a,b,k*a,-k*k*a,k*b,c]});return {u,lm,nom,dx,d2,vals};}
 function assemble(Y,jac=true){let max=0,rms=0,least=[1e6,1e6,1e6,1e6],previous=null,RHS=[],UP=[];
 for(let i=1;i<R;i++){let M=jac?[matrix(J),matrix(J),matrix(J)]:null,rhs=new Float64Array(J);const {u,lm,nom,dx,d2,vals}=st(Y,i),ref=1+lm*nom;
 for(let h=0;h<Q;h++){const t=trig[h],v=[0,0,0,0,0,0];for(let j=0;j<J;j++){const [s,c]=t[j],v0=vals[j];for(let k=0;k<6;k++)v[k]+=v0[k]*(k===2||k===4?c:s);}
 const [b,bu,bp,bpp,bup,buu]=v,z=u-bp,Sz=1-z*z,w=1-bup,al=b-u*bu,c=Math.cos(al),s=Math.sin(al),ax=Sz*buu+lm*bpp,ay=w*w-buu*bpp+lm*Sz,P=(c*ax+s*ay)/ref,aa=c*Sz-s*bpp,cc=lm*c-s*buu,ab=-s*ax+c*ay,ap=2*z*(c*buu+lm*s);
 max=Math.max(max,Math.abs(P));rms+=P*P;least=[Math.min(least[0],w),Math.min(least[1],Sz/nom),Math.min(least[2],aa/nom),Math.min(least[3],(aa*cc-s*s*w*w)/(nom*lm))];
 for(let j=0;j<J;j++)rhs[j]-=2*t[j][0]*P/Q;
 if(jac)for(let k=0;k<J;k++){const kk=2*k+2,sn=t[k][0],cs=t[k][1];for(let d=0;d<3;d++){const a=d===1?1:0,val=((ab*(a-u*dx[d])+aa*d2[d]-cc*kk*kk*a)*sn+(ap*kk*a-2*s*w*kk*dx[d])*cs)/ref;
 for(let j=0;j<J;j++)M[d][j][k]+=2*t[j][0]*val/Q;}}}
 if(jac){const [lo,mid,hi]=M;
 if(previous)for(let j=0;j<J;j++)for(let k=0;k<J;k++){const v=lo[j][k];rhs[j]-=v*RHS.at(-1)[k];for(let l=0;l<J;l++)mid[j][l]-=v*previous[k][l];}
 const sol=solver(mid);sol(rhs);for(let j=0;j<J;j++){const c=sol(Float64Array.from(hi.map(v=>v[j])));for(let k=0;k<J;k++)hi[k][j]=c[k];}RHS.push(rhs);UP.push(hi);previous=hi;}}
 if(jac){for(let i=R-3;i>=0;i--)for(let j=0;j<J;j++)for(let k=0;k<J;k++)RHS[i][j]-=UP[i][j][k]*RHS[i+1][k];}
 return {max,rms:Math.sqrt(rms/(Q*(R-1))),least,h:RHS};}
 return {x,R,J,Q,lambda,assemble,st};}
function run(bd,g,s0,J=12,R=64,Q=48,opts={}){
 const v=radialRows(bd,g,s0,J,R,Q,opts.width||.032,opts.logs||[]),S=bd.span,Y=v.x.map(()=>Array(J).fill(0)),hist=[];let last=0;
 for(let scale of (opts.scales||[.15,.35,.6,.8,1])){for(let j=0;j<J;j++){Y[R][j]=scale*bd.ib[j];for(let i=1;i<R;i++)Y[i][j]+=(scale-last)*bd.ib[j]*v.x[i]**(1+j);}last=scale;
 for(let it=0;it<14;it++){const a=v.assemble(Y,true);let accepted=false,pr=Math.max(...a.h.map(w=>Math.max(...w.map(Math.abs))));if(pr<5e-12)break;
 for(let k=0;k<10;k++){const f=2**-k,p=Y.map((row,i)=>i===0||i===R?row:row.map((x,j)=>x+f*a.h[i-1][j])),b=v.assemble(p,false);
 if(Math.min(...b.least.slice(0,3))>.008){for(let i=1;i<R;i++)Y[i]=p[i];accepted=true;break;}}
 if(!accepted)break;}const a=v.assemble(Y,false);hist.push([scale,a.rms,a.max,a.least]);}
 const m=v.x[R]-v.x[R-1],n=v.x[R]-v.x[R-2],d=[(n+m)/(n*m),-n/(m*(n-m)),m/(n*(n-m))];
 const ret=Y[R].map((_,j)=>d.reduce((a,z,k)=>a+z*Y[R-k][j],0)/S),gap=ret.map((v,j)=>v-bd.qb[j]);let qGap=0;for(let k=0;k<1024;k++)qGap=Math.max(qGap,Math.abs(gap.reduce((a,v,j)=>a+v*Math.sin(2*(j+1)*k*Math.PI/1024),0)));
 return {J,R,Q,hist,qGap,qGapRms:Math.hypot(...gap)/Math.SQRT2,lowGap:gap.slice(0,6),ret,Y,x:v.x};}
module.exports={run,radialRows};