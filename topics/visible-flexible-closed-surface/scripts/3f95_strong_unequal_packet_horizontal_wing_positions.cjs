"use strict";
function cardinal(x,lo,hi,n){const d=(x-lo)/(hi-lo)*n,j=Math.max(0,Math.min(n-1,Math.floor(d))),u=d-j,v=1-u,h=(hi-lo)/n;
 return [j-1,[v*v*v/6,(3*u**3-6*u*u+4)/6,(-3*u**3+3*u*u+3*u+1)/6,u**3/6],[-v*v/2,1.5*u*u-2*u,-1.5*u*u+u+.5,u*u/2].map(t=>t/h),[v,3*u-2,1-3*u,u].map(t=>t/(h*h))];}
// One horizontal position component. Its support is the union of two whole wings.
// The outer three cardinal controls are zero on each side of every support box.
function fit(phase,D,nx=18,ny=24,power=2){
 const XX=D.x,YY=D.y,x0=.111,x1=.420,edges=[[-.0388,.0046172],[.0050828,.0388]],shape=(nx-3)*(ny-3),n=2*shape;
 const pts=[],grad=new Float64Array(n),diag=new Float64Array(n),dp=(u,v)=>u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
 for(let i=0;i<XX.length;i++){const x=XX[i],xq=cardinal(x,x0,x1,nx),jets=phase.sample(x,YY);for(let j=0;j<YY.length;j++){
  const y=YY[j],side=y<edges[0][1]?0:y>edges[1][0]?1:-1;if(side<0)continue;
  const yq=cardinal(y,...edges[side],ny),[,v,u]=jets[j],[e,f,g]=D.m[j][i],s=g-f*f/e,phi=f/e,whiteE=(dp(v,v)-e)/e,whiteF=(dp(v,u)-f-f*whiteE)/Math.sqrt(e*s),whiteG=(dp(u,u)-g-phi*(2*(dp(v,u)-f)-f*whiteE))/s;
  const r=[whiteE,Math.SQRT2*whiteF,whiteG],peak=(Math.abs(whiteE+whiteG)+Math.hypot(whiteE-whiteG,2*whiteF))/2;
  const wy=(YY[Math.min(j+1,YY.length-1)]-YY[Math.max(j-1,0)])/2,wx=(XX[Math.min(i+1,XX.length-1)]-XX[Math.max(i-1,0)])/2;
  const ids=[],a=[],b=[],c=[],w=wx*wy*(1+Math.pow(peak/6e-5,power));
  for(let l=0;l<4;l++)for(let h=0;h<4;h++){const k=xq[0]+l,m=yq[0]+h;if(k<2||k>nx-2||m<2||m>ny-2)continue;
   const z=side*shape+(k-2)*(ny-3)+m-2,ds=xq[2][l]*yq[1][h],du=xq[1][l]*yq[2][h],ex=2*v[0]*ds/e,fe=(u[0]*ds+v[0]*du-f*ex)/Math.sqrt(e*s),ge=(2*u[0]*du-phi*(2*(u[0]*ds+v[0]*du)-f*ex))/s;
   ids.push(z);a.push(ex);b.push(Math.SQRT2*fe);c.push(ge);grad[z]-=w*(a.at(-1)*r[0]+b.at(-1)*r[1]+c.at(-1)*r[2]);diag[z]+=w*(ex*ex+2*fe*fe+ge*ge);
  }
  if(ids.length)pts.push({ids,a,b,c,w});
 }}
 const reg=1e-6,inner=(a,b)=>a.reduce((s,q,k)=>s+q*b[k],0),hess=p=>{const d=Float64Array.from(p,(v,k)=>v*(diag[k]*reg+1e-10));for(const r of pts){const {ids,a,b,c,w}=r;let f0=0,f1=0,f2=0;for(let j=0;j<ids.length;j++){const q=p[ids[j]];f0+=a[j]*q;f1+=b[j]*q;f2+=c[j]*q;}for(let j=0;j<ids.length;j++)d[ids[j]]+=w*(a[j]*f0+b[j]*f1+c[j]*f2);}return d;};
 const pre=v=>Float64Array.from(v,(q,i)=>q/(diag[i]*(1+reg)+1e-10)),C=new Float64Array(n),r=grad.slice();let p=pre(r),rz=inner(r,p),first=rz,it=0;
 for(;it<170&&rz>first*1e-14;it++){const q=hess(p),den=inner(p,q);if(!(den>0))break;const a=rz/den;for(let i=0;i<n;i++){C[i]+=a*p[i];r[i]-=a*q[i];}const z=pre(r),next=inner(r,z),b=next/rz;for(let i=0;i<n;i++)p[i]=z[i]+b*p[i];rz=next;}
 function delta(x,y){const ax=Math.abs(x),side=y<edges[0][1]?0:y>edges[1][0]?1:-1;if(ax<=x0||ax>=x1||side<0||y<=-.0388||y>=.0388)return [0,0,0,0,0,0];
 const xq=cardinal(ax,x0,x1,nx),yq=cardinal(y,...edges[side],ny),sg=x<0?-1:1;
 return [[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]].map(([a,b])=>{let out=0;for(let l=0;l<4;l++)for(let h=0;h<4;h++){const k=xq[0]+l,m=yq[0]+h;if(k>=2&&k<=nx-2&&m>=2&&m<=ny-2)out+=xq[a+1][l]*yq[b+1][h]*C[side*shape+(k-2)*(ny-3)+m-2];}return out*sg*(a===1?sg:1);});}
 return {delta,iterations:it,preconditioned_norm_ratio:Math.sqrt(rz/first),control_linf:Math.max(...C.map(Math.abs)),n};}
function physical(parent,D,t,alpha=1,nx=18,ny=24,power=2){
 const p=parent.phase(t),q=fit(p,D,nx,ny,power);
 return {...p,solver:{iterations:q.iterations,residual_ratio:q.preconditioned_norm_ratio,control_linf:q.control_linf},
  sample(x,ys){const b=p.sample(x,ys);return b.map((row,j)=>{const d=q.delta(x,ys[j]);return row.map((u,k)=>[u[0]+alpha*d[k],u[1],u[2]]);});}};
}
module.exports={fit,physical};