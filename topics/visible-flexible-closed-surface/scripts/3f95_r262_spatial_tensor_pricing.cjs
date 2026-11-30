"use strict";
// Position-based signed Rayleigh pricing for the exact-transverse field.
function priceTensorDirections(bank,par,rot){
 const n=(par.sx-1)*(par.sy-1),nx=par.sx-1,ny=par.sy-1;
 function base(t,N,L){const k=[...Array(6).fill(0),...Array.from({length:N-1},(_,i)=>(i+1)/N),...Array(6).fill(1)];
 let b=k.slice(0,-1).map((w,j)=>w<=t&&t<k[j+1]?1:0),d=[];
 for(let m=1;m<=5;m++){const bb=[],dd=[];for(let j=0;j<b.length-1;j++){const v=k[j+m]-k[j],w=k[j+m+1]-k[j+1];bb.push((v?b[j]*(t-k[j])/v:0)+(w?b[j+1]*(k[j+m+1]-t)/w:0));dd.push(((v?m*b[j]/v:0)-(w?m*b[j+1]/w:0))/L);}b=bb;d=dd;}
 return [b.slice(3,-3),d.slice(3,-3)];}
 function row(s,z,h){const [, ,vx,vy,vz,ux,uy,uz,E,F,G,Y]=z,t=bank.phases[h],x=.111+.309*s,[b,bx]=rot.at(x,t),co=Math.cos(b),si=Math.sin(b),
 ve=co*vx-si*vz,ue=co*ux-si*uz,vj=-si*vx-co*vz,uj=-si*ux-co*uz,m=ue/uy,hv=(ve-m*vy)/(1+m*m),ratio=F/E,d=G-F*ratio,ds=Math.sqrt(E*d);
 const [vr,dr]=base((s-par.ax)/(par.bx-par.ax),par.sx,.309*(par.bx-par.ax)),[vc,dc]=base((Y+.0388)/.0776,par.sy,.0776);
 const ind=[],de=[],df=[];if(s>par.ax&&s<par.bx)for(let i=0;i<nx;i++)for(let j=0;j<ny;j++){const v=vr[i]*vc[j],p=dr[i]*vc[j]+vr[i]*dc[j]*vy,q=vr[i]*dc[j]*uy;
 const e=.2*(ve*p+bx*vj*v),f=.1*(ue*p+bx*uj*v+hv*q);if(Math.abs(e)+Math.abs(f)>1e-14){ind.push(i*ny+j);de.push(e);df.push(f);}}
 return {ind,de,df,E,d,ratio,ds,re:(vx*vx+vy*vy+vz*vz-E)*1e6,rf:(vx*ux+vy*uy+vz*uz-F)*1e6,s,Y};
 }
 function residual(r,z,branch){let e=r.re,f=r.rf;for(let q=0;q<r.ind.length;q++){e+=r.de[q]*z[r.ind[q]];f+=r.df[q]*z[r.ind[q]];}
 const E=e/r.E,M=(f-r.ratio*e)/r.ds,G=(r.ratio*r.ratio*e-2*r.ratio*f)/r.d,t=(E+G)/2,h=Math.hypot((E-G)/2,M);
 if(!branch)return Math.abs(t)+h;const a=Math.atan2(2*M,E-G)/2,I=[];
 for(const [sg,theta] of [[1,a],[-1,a+Math.PI/2]]){const cs=Math.cos(theta),sn=Math.sin(theta),cE=sg*(cs*cs/r.E-2*cs*sn*r.ratio/r.ds+sn*sn*r.ratio**2/r.d),
 cF=sg*(2*cs*sn/r.ds-2*sn*sn*r.ratio/r.d);I.push({r:sg*t+h,ind:r.ind,val:r.de.map((v,j)=>cE*v+cF*r.df[j])});}return I;}
 function cholesky(A){for(let i=0;i<n;i++){for(let j=0;j<i;j++){let s=A[i][j];for(let k=0;k<j;k++)s-=A[i][k]*A[j][k];A[i][j]=s/A[j][j];}
 let d=A[i][i];for(let k=0;k<i;k++)d-=A[i][k]**2;if(!(d>0))throw Error("Riesz rank");A[i][i]=Math.sqrt(d);}
 return v=>{const w=new Float64Array(n);for(let j=0;j<v.ind.length;j++)w[v.ind[j]]=v.val[j];for(let i=0;i<n;i++){let s=w[i];for(let j=0;j<i;j++)s-=A[i][j]*w[j];w[i]=s/A[i][i];}
 for(let i=n-1;i>=0;i--){let s=w[i];for(let j=i+1;j<n;j++)s-=A[j][i]*w[j];w[i]=s/A[i][i];}return w;};}
 const dot=(r,b)=>r.ind.reduce((s,i,j)=>s+r.val[j]*b[i],0),peak=(rows,z)=>rows.reduce((m,v)=>Math.max(m,residual(v,z,false)),0);
 function price(rows,z,top){const rays=rows.flatMap(v=>residual(v,z,true)).sort((a,b)=>b.r-a.r).slice(0,top),H=Array.from({length:n},()=>new Float64Array(n));for(let i=0;i<n;i++)H[i][i]=.003;
 for(const r of rows){const c=1/rows.length;for(let i=0;i<r.ind.length;i++)for(let j=0;j<=i;j++)H[r.ind[i]][r.ind[j]]+=c*(r.de[i]*r.de[j]+2*r.df[i]*r.df[j]);}
 const solve=cholesky(H),dirs=rays.map(solve),K=rays.map(r=>dirs.map(d=>dot(r,d)));
 const out=[];for(const t of [.03,.15,.75,3,15]){const N=rays.length,v=new Float64Array(N),grad=new Float64Array(N);v[0]=1;for(let i=0;i<N;i++)grad[i]=rays[i].r-t*K[i][0];
 for(let k=0;k<360;k++){let hi=0,lo=-1;for(let i=0;i<N;i++){if(grad[i]>grad[hi])hi=i;if(v[i]>1e-12&&(lo<0||grad[i]<grad[lo]))lo=i;}if(lo<0||grad[hi]-grad[lo]<1e-10)break;
 const a=Math.min(v[lo],(grad[hi]-grad[lo])/(t*Math.max(1e-20,K[hi][hi]+K[lo][lo]-2*K[hi][lo])));v[hi]+=a;v[lo]-=a;
 for(let i=0;i<N;i++)grad[i]-=t*a*(K[i][hi]-K[i][lo]);}
 const p=new Float64Array(n);for(let i=0;i<N;i++)if(v[i])for(let j=0;j<n;j++)p[j]-=t*v[i]*dirs[i][j];out.push(p);}return out;}
 const results=[];for(let h=0;h<bank.phases.length;h++){const tables=[bank.tr,bank.te].map(v=>v.flatMap(([s,rows])=>rows[h].map(z=>row(s,z,h)))),rows=tables.flat(),z=new Float64Array(n),old=tables.map(v=>peak(v,z)),log=[];
 let before=old;for(let it=0;it<7;it++){let best;for(const p of price(rows,z,96)){const bound=Math.max(...p.map(Math.abs));for(const sc of [1,.5,.25,.125]){const f=sc*Math.min(1,1.2/Math.max(bound,1e-16)),trial=z.map((v,i)=>v+f*p[i]),goal=tables.map(v=>peak(v,trial)),score=Math.max(...goal);
 if(goal.every((v,j)=>v<before[j]-1e-5)&&(!best||score<best.score))best={score,goal,trial};}}
 if(!best)break;z.set(best.trial);before=best.goal;log.push(before);}
 results.push({old,last:before,log,controls:par.controls[h].map((v,i)=>v+Math.round(1e-7*2**48*z[i]))});}
 return {params:{...par,controls:results.map(v=>v.controls)},log:results.map(v=>[v.old,v.last,v.log.length])};
}
function grid(){const ys=[.005,-.00278,.009594,.0096,...Array.from({length:57},(_,i)=>-.0388+.0776*((i+.31)/57))];for(const sign of [-1,1])for(let j=0;j<4;j++)for(const u of [.00714,.16,.46,.5,.524,.68,.99286])ys.push(sign*.0097*(j+u));ys.sort((a,b)=>a-b);
 return {ys,phases:Array.from({length:9},(_,j)=>j*Math.PI/8),ng:3,held:false};}
function run(){const parent=require("./3f95_r262_spatial_tensor_section.cjs"),child=require("./3f95_r262_spatial_tensor_priced_section.cjs"),rot=require("./3f95_r262_spatial_wing_ring_rotations.cjs"),req=grid(),r=parent.build(req),bank={...req,tr:[],te:[]};
 for(let j=0;j<47;j++){const s=(j+.46)/47,x=.111+.309*s,v=r.ring(x);bank[j%2?"te":"tr"].push([s,v.jets.map(z=>z.map(([P,V,U],i)=>[P[0]-x,P[2],...V,...U,...v.target[i],P[1]]))]);}
 const fit=priceTensorDirections(bank,parent.parameters,rot);if(fit.params.controls.some((row,j)=>row.some((v,i)=>v!==parent.parameters.controls[j][i]+child.difference[j][i])))throw Error("different optimization controls");
 return {counts:[24,23,117,9],log:fit.log,physical:child.frozen};}
module.exports={priceTensorDirections,grid,run};
if(require.main===module)console.log(JSON.stringify(run()));
