'use strict';
const P=require('./gauss_area_potential');
const step=x=>x<=0?0:x>=1?1:1/(1+Math.exp(1/x-1/(1-x)));
function collar(g,s0){
 const near=.004,far=.014,end=s0+far,ub=-g.at(s0).p,ue=-g.at(end).p,node=new Map;
 return u=>{if(u>=ue)return null;if(node.has(u))return node.get(u);let lo=s0,hi=end;
 for(let j=0;j<54;j++){const sm=(lo+hi)/2;if(-g.at(sm).p<u)lo=sm;else hi=sm;}
 const sm=(lo+hi)/2,f=g.at(sm),o={lambda:1/(f.K*f.r*f.r),weight:step((end-sm)/(far-near))};node.set(u,o);return o;};
}
function solveDense(M,v){let n=v.length,A=M.map((row,j)=>Array.from(row).concat(v[j]));
 for(let j=0;j<n;j++){let h=j;for(let i=j+1;i<n;i++)if(Math.abs(A[i][j])>Math.abs(A[h][j]))h=i;
 [A[h],A[j]]=[A[j],A[h]];if(Math.abs(A[j][j])<1e-18)throw Error('singular finite linear system');
 for(let i=j+1;i<n;i++){let t=A[i][j]/A[j][j];for(let k=j+1;k<=n;k++)A[i][k]-=t*A[j][k];}}
 const x=Array(n);for(let j=n-1;j>=0;j--){let r=A[j][n];for(let i=j+1;i<n;i++)r-=x[i]*A[j][i];x[j]=r/A[j][j];}return x;}
function system(m,p,R,Q,shift,deriv){
 const n=p.length,norm=Array.from({length:n},()=>new Float64Array(n)),rhs=new Float64Array(n),span=m.bd.span;
 let Pmax=0,cost=0,min=[Infinity,Infinity,Infinity,Infinity],sum=0,Hmax=0;
 const p1=p.slice();p1[0]+=1e-6;
 for(let i=0;i<R;i++){const x=(1-Math.cos(Math.PI*(i+shift)/R))/2,u=1-span*x,nom=1-u*u,rows=m.bands(x,p),o=P.basis(x,m.N),phases=Array.from({length:Q},(_,j)=>Math.PI/2*(j+shift)/Q);
 for(let ph of phases){const v=m.coord(x,ph,p,rows),w=v.w,S=v.S,z=v.z,A=v.A,C=v.C,lam=v.lam;
 const ref=1+lam*nom, cs=Math.cos(v.alpha),sn=Math.sin(v.alpha),F=v.P/ref,der=[];
 const ca=-sn*(S*v.buu+lam*v.bpp)+cs*(w*w-v.buu*v.bpp+lam*S),cb=2*z*(cs*v.buu+sn*lam);
 const lc=cs*v.bpp+sn*S,ls=m.lambdaCount,gate=step((u-m.bd.ub-m.lambdaWidth)/.03)*step((1-u)/.12);
 if(deriv){der.push((m.coord(x,ph,p1,rows).P-v.P)/(1e-6*ref));
 for(let j=0;j<m.J;j++){const k=2+2*j,snq=Math.sin(k*ph),csq=Math.cos(k*ph);
 for(let l=0;l<m.N;l++){const [a,dx,dd]=o[l],du=-dx/span;der.push((snq*(ca*(a-u*du)+A*dd/(span*span)-C*k*k*a)+csq*(cb*k*a-2*sn*w*k*du))/ref);}}
 for(let j=0;j<ls;j++)der.push((lc-v.P*nom/ref)*lam*gate*Math.cos(Math.PI*j*x)/ref);
 if(m.freeRim)for(let j=0;j<m.J;j++){const k=2+2*j,kk=2+m.localize*j,snq=Math.sin(k*ph),csq=Math.cos(k*ph),a=span*x**kk*(x-1),du=-(kk*x**(kk-1)*(x-1)+x**kk),dd=(kk*(kk-1)*x**(kk-2)*(x-1)+2*kk*x**(kk-1))/span;der.push((snq*(ca*(a-u*du)+A*dd-C*k*k*a)+csq*(cb*k*a-2*sn*w*k*du))/ref);}
 }
 cost+=F*F;sum++;Pmax=Math.max(Pmax,Math.abs(F));Hmax=Math.max(Hmax,Math.abs(v.P)/Math.sqrt(Math.max(1e-40,S))/Math.max(1e-20,w));
 min=[Math.min(min[0],w),Math.min(min[1],S/nom),Math.min(min[2],A/nom),Math.min(min[3],v.ell/(nom*lam))];
 if(deriv)for(let k=0;k<n;k++){rhs[k]-=F*der[k];const a=norm[k];for(let l=0;l<=k;l++)a[l]+=der[k]*der[l];}
 }}
 if(deriv)for(let k=0;k<n;k++)for(let l=0;l<k;l++)norm[l][k]=norm[k][l];return {cost:cost/sum,rms:Math.sqrt(cost/sum),Pmax,Hmax,min,norm,rhs};}
function fit(m,p,R,Q,steps=12){let progress=[];
 for(let i=0;i<steps;i++){const a=system(m,p,R,Q,.445,true);let best=null;for(let damping of [.000001,.0001,.01,.15]){
 const M=a.norm.map((v,j)=>{const w=Array.from(v);w[j]+=(1e-4+w[j])*damping;return w;});const h=solveDense(M,a.rhs);
 for(let alpha of [1,.5,.25,.1,.04,.01,.003]){const q=p.map((x,j)=>x+alpha*h[j]);if(q.slice(1+m.J*m.N,1+m.J*m.N+m.lambdaCount).some(v=>Math.abs(v)>8))continue;
 const b=system(m,q,R,Q,.445,false);if(b.cost<a.cost&&Math.min(...b.min)>.015){best={q,b,alpha,damping};break;}}if(best)break;}
 if(!best)break;p=best.q;progress.push([i,best.alpha,best.damping,best.b.rms,best.b.Pmax,Math.min(...best.b.min)]);}
 const a=system(m,p,2*R+1,2*Q+1,.197,false);return {p,progress,audit:{rms:a.rms,Pmax:a.Pmax,Hmax:a.Hmax,min:a.min}};}
module.exports={collar,system,fit};
