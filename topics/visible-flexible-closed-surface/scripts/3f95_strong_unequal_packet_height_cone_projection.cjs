"use strict";
const cardinal=function cardinal(x,lo,hi,n){const d=(x-lo)/(hi-lo)*n,j=Math.max(0,Math.min(n-1,Math.floor(d))),u=d-j,v=1-u,h=(hi-lo)/n;
 return [j-1,[v*v*v/6,(3*u**3-6*u*u+4)/6,(-3*u**3+3*u*u+3*u+1)/6,u**3/6],[-v*v/2,1.5*u*u-2*u,-1.5*u*u+u+.5,u*u/2].map(t=>t/h),[v,3*u-2,1-3*u,u].map(t=>t/(h*h))];};
const dot=(a,b)=>a.reduce((s,q,k)=>s+q*b[k],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
function basis(x,y,n,m){const ranges=[[-.0388,.0046172],[.0050828,.0388]],s=y<ranges[0][1]?0:y>ranges[1][0]?1:-1,ax=Math.abs(x),sg=x<0?-1:1;if(ax<=.111||ax>=.420||s<0||y<=-.0388||y>=.0388)return [];
 const p=cardinal(ax,.111,.420,n),q=cardinal(y,...ranges[s],m),out=[];for(let i=0;i<4;i++)for(let j=0;j<4;j++){const k=p[0]+i,l=q[0]+j;if(k<2||k>n-2||l<2||l>m-2)continue;
 out.push([s*(n-3)*(m-3)+(k-2)*(m-3)+l-2,p[1][i]*q[1][j],sg*p[2][i]*q[1][j],p[1][i]*q[2][j],p[3][i]*q[1][j],sg*p[2][i]*q[2][j],p[1][i]*q[3][j]]);}
 return out;}
function eigenRows(e,f,g,h,sg){const s=g-f*f/e,p=f/e,a=sg*h[0]/e,b=sg*(h[1]-p*h[0])/Math.sqrt(e*s),c=sg*(h[2]-2*p*h[1]+p*p*h[0])/s,tr=(a+c)/2,r=Math.hypot((a-c)/2,b),t=.5*Math.atan2(2*b,a-c);
 return [[tr-r,t+Math.PI/2],[tr+r,t]].map(([val,t])=>{const y=Math.sin(t)/Math.sqrt(s),x=Math.cos(t)/Math.sqrt(e)-p*y;return {val,x,y};});}
function step(phase,D,n=24,m=54,opt={}){
 const sites=[],size=2*(n-3)*(m-3),di=new Float64Array(size),grad=new Float64Array(size),ridge=opt.ridge||.002;
 let energy=0,nactive=0,hard=0,peak=0;
 for(let i=0;i<D.x.length;i++){const x=D.x[i],Y=D.y,all=phase.sample(x,Y);for(let j=0;j<Y.length;j++){const k=D.kg[i][j],y=Y[j],B=basis(x,y,n,m);if(!B.length)continue;
 const J=all[j],[P,V,U,A,Q,C]=J,R=D.m[j][i],[e,f,g]=R,E=dot(V,V),F=dot(V,U),G=dot(U,U),det=E*G-F*F,normal=cross(V,U),norm=Math.hypot(...normal),N=normal.map(q=>q/norm);
 const I2=[A,Q,C].map(T=>dot(T,N)),gam=[A,Q,C].flatMap(T=>{const v=dot(T,V),u=dot(T,U);return [(G*v-F*u)/det,(E*u-F*v)/det];});
 const gamma=R.slice(5,11),z=V[2],u=U[2],hz=[A[2],Q[2],C[2]].map((v,h)=>v-gamma[2*h]*z-gamma[2*h+1]*u),sg=opt.sign?.(x,y)??(Math.sign(I2[2])||1);
 const w=((D.x[Math.min(i+1,D.x.length-1)]-D.x[Math.max(0,i-1)])/2)*((Y[Math.min(j+1,Y.length-1)]-Y[Math.max(0,j-1)])/2);
 const id=B.map(b=>b[0]),rows=[];
 function addRow(wt,rhs,coeff){
  const c=B.map(v=>coeff.reduce((s,q,j)=>s+q*v[j+2],0)),o={c,w:w*wt};rows.push(o);
  for(let l=0;l<c.length;l++){di[id[l]]+=o.w*c[l]**2;grad[id[l]]+=o.w*c[l]*rhs;}
 }
 if(opt.orientation&&k>.001){const d=V[0]*U[1]-V[1]*U[0],ax=C[1]*U[0]-C[0]*U[1],ay=C[0]*V[1]-C[1]*V[0],val=d*C[2]+ax*V[2]+ay*U[2],L=[ax,ay,0,0,d];addRow(opt.orientation**2/(Math.abs(val)+.0005)**2,0,L);}
 const hess=(q,Gamma,sign=1,nu=1,metricMultiplier=0)=>{
   const {x,y}=q,cc=[x*x,2*x*y,y*y],a=cc.reduce((s,v,j)=>s+v*Gamma[2*j],0),b=cc.reduce((s,v,j)=>s+v*Gamma[2*j+1],0),v=2*metricMultiplier*(x*z+y*u);
   return [sign*(-nu*a-v*x),sign*(-nu*b-v*y),...cc.map(v=>sign*nu*v)];
 };
 if(k>.001){const [lo,hi]=eigenRows(e,f,g,hz,sg),floor=k/(opt.cap||9.03),def=Math.max(0,floor-lo.val);
  if(def>0){addRow(1,def,hess(lo,gamma,sg));energy+=w*def*def;nactive++;peak=Math.max(peak,def);}
  if(opt.area){const det=e*g-f*f,nz=Math.sqrt(Math.max(.01,1-(g*z*z-2*f*z*u+e*u*u)/det)),z1=(g*z-f*u)/det,z2=(e*u-f*z)/det;
   const st=Math.sqrt(k),lambda=Math.min((opt.cap||9.03)/st,Math.sqrt(Math.max(st,hi.val)/Math.max(1e-8,lo.val))),a=Math.max(1,lambda),needed=2*st*nz-a*lo.val-hi.val/a;
   if(needed>0){const aa=hess(lo,gamma,sg),bb=hess(hi,gamma,sg),cc=aa.map((v,j)=>a*v+bb[j]/a);cc[0]+=2*st*z1/nz;cc[1]+=2*st*z2/nz;
    addRow(opt.area/(a*a),needed,cc);}
  }
 }
 for(const q of eigenRows(E,F,G,I2,1)){const threshold=opt.guard||8.87;if(opt.wall&&Math.abs(q.val)>7.5){addRow(opt.wall**2/Math.max(.04,9.024-Math.abs(q.val))**2,0,hess(q,gam,1,N[2],q.val));}if(Math.abs(q.val)>threshold){const s=Math.sign(q.val);addRow(opt.kWeight||4,threshold-Math.abs(q.val),hess(q,gam,s,N[2],q.val));hard++;}}
 addRow(ridge,0,[0,0,1,0,0]);addRow(2*ridge,0,[0,0,0,1,0]);addRow(ridge,0,[0,0,0,0,1]);
 if(opt.metric){const e0=(E-e)/e,f0=(F-f-f*e0)/Math.sqrt(e*(g-f*f/e)),g0=(G-g-(f/e)*(2*(F-f)-f*e0))/(g-f*f/e),z0=[2*z/e,0],zp=[(u-2*f*z/e)/Math.sqrt(e*(g-f*f/e)),z/Math.sqrt(e*(g-f*f/e))],zg=[(-2*f*u/e+2*f*f*z/e**2)/(g-f*f/e),2*(u-f*z/e)/(g-f*f/e)];for(const [row,r,v] of [[z0,e0,1],[zp,f0,2],[zg,g0,1]])addRow(v*opt.metric,-r,[...row,0,0,0]);}
 sites.push({id,rows});
 }}
 const inner=(a,b)=>a.reduce((s,q,k)=>s+q*b[k],0),H=p=>{const o=Float64Array.from(p,(v,k)=>v*(di[k]*1e-8+1e-14));for(const {id,rows} of sites)for(const r of rows){const {c,w}=r;let a=0;for(let i=0;i<id.length;i++)a+=c[i]*p[id[i]];a*=w;for(let i=0;i<id.length;i++)o[id[i]]+=a*c[i];}return o;};
 const pre=v=>Float64Array.from(v,(q,k)=>q/(di[k]+1e-14)),C=new Float64Array(size),r=grad.slice();let p=pre(r),rz=inner(r,p),start=rz,it=0;
 for(;it<(opt.steps||180)&&rz>start*1e-12;it++){const q=H(p),den=inner(p,q);if(!(den>0))break;const a=rz/den;for(let i=0;i<size;i++){C[i]+=a*p[i];r[i]-=a*q[i];}const z=pre(r),next=inner(r,z),b=next/rz;for(let i=0;i<size;i++)p[i]=z[i]+b*p[i];rz=next;}
 function delta(x,y){const b=basis(x,y,n,m);return [1,2,3,4,5,6].map(j=>b.reduce((s,v)=>s+v[j]*C[v[0]],0));}
 return {delta,energy,nactive,hard,peak,it,relative:Math.sqrt(rz/start),amplitude:Math.max(...C.map(Math.abs))};
}
function moved(p,q,alpha){return {...p,sample(x,ys){const J=p.sample(x,ys);return J.map((r,j)=>{const d=q.delta(x,ys[j]);return r.map((v,k)=>[v[0],v[1],v[2]+alpha*d[k]]);});}};}
module.exports={step,moved};
