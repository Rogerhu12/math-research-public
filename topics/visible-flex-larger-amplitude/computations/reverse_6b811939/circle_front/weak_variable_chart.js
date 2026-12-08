'use strict';
const World=require('./weak_variable_cold_world'),Geo=require('./weak_variable_cold_boundary'),F=require('./local_cartesian_fit'),M=require('./whole_metric_step'),R=require('./local_cartesian_rows');
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),L2=Math.hypot;
function gauge(z,g,opts={}){const nr=opts.nrMap??18,m=opts.angle??7,w=(z.hi-z.lo)/(nr+3),len=z.hi-z.lo,k=2*m+3,n=nr*k;
 function basis(t,q){const v=[],p=(t-z.lo)/w;if(p<=0||t>=z.hi)return v;
 for(let i=Math.max(2,Math.floor(p)-1);i<=Math.min(nr+1,Math.floor(p)+2);i++){const b=R.cubic(p-i);if(!b.some(a=>a))continue;const base=(i-2)*k;
 for(let j=0;j<=2*m;j++){const radial=j<=m,order=radial?j:j-m,f=2*order,off=radial?0:Math.PI/2,theta=f*q-off,D=radial?len:1;const c=Math.cos(theta)*D,h=-f*Math.sin(theta)*D,e=-f*f*c;
 v.push([base+j,radial?0:1,b[0]*c,b[1]/w*c,b[0]*h,b[2]/w**2*c,b[1]/w*h,b[0]*e]);}
 v.push([base+2*m+1,2,b[0],b[1]/w,b[2]/w**2]);v.push([base+2*m+2,3,b[0],b[1]/w,b[2]/w**2]);}return v;}
 function pos(t,q,x,b,jets=false){const u=[t,1,0,0,0,0],v=[q,0,1,0,0,0];for(const r of b){if(r[1]>1)continue;const a=r[1]?v:u,c=x[r[0]];if(c)for(let j=0;j<(jets?6:3);j++)a[j]+=c*r[j+2];}
 const s=u[0],raw=g.at(s),xx=(s-z.lo)/w;let dh=0,ddh=0,dr=0,ddr=0,dddr=0;const mb=[];
 if(s>z.lo&&s<z.hi)for(let i=Math.max(2,Math.floor(xx)-1);i<=Math.min(nr+1,Math.floor(xx)+2);i++){const y=R.cubic(xx-i),a=(i-2)*k+2*m+1,bh=x[a],br=x[a+1];dh+=bh*y[0];ddh+=bh*y[1]/w;dr+=br*y[0];ddr+=br*y[1]/w;dddr+=br*y[2]/w**2;mb.push([a,2,y[0]],[a+1,3,y[0]]);}
 const h=raw.h*Math.exp(dh),r=raw.r*Math.exp(dr),rh=raw.h*raw.p/raw.r,logh=raw.dhLog+ddh,logr=rh+ddr,p=r*logr/h,K=Math.exp(-2*dh)*(raw.K+(ddh*(rh+ddr)+raw.dhLog*ddr-2*rh*ddr-dddr-ddr*ddr)/raw.h**2);return{u,v,mb,logh,logr,g:{r,h,p,K,dhLog:logh}};}
 return{basis,pos,n,nr,m,k};}
function pack(mesh,x){return mesh.points.map(v=>{const a=v.a.map(r=>r.slice());for(const c of v.sup){const val=x[c.id];if(val)for(let i=0;i<6;i++)for(let j=0;j<3;j++)a[i][j]+=val*c.jets[i][j];}const r=v.g.r;return{t:v.t,q:v.q,w:v.wt,r:v.g.r,h:v.g.h,E:dot(a[1],a[1]),F:r*dot(a[1],a[2]),G:r*r*dot(a[2],a[2]),KX:R.invariants(a,v.g).K};});}
function evaluate(rows,map,x,need=false,opt={}){const n=map.n,H=need?new Float64Array(n*n):null,b=need?new Float64Array(n):null;let G=0,K=0,ss=0,kk=0,mass=0,cost=0,Jmin=1;
 for(const p of rows){const s=map.pos(p.t,p.q,x,p.bas),{u,v,g}=s,h=g.h,r=g.r,J=u[1]*v[2]-v[1]*u[2];Jmin=Math.min(Jmin,J);if(J<=.16)return{cost:Infinity,Jmin};const a=[h*u[1],h*u[2]],d=[r*v[1],r*v[2]],gt=a[0]**2+d[0]**2,gx=a[0]*a[1]+d[0]*d[1],gq=a[1]**2+d[1]**2;
 const de=p.E-gt,df=p.F-gx,dg=p.G-gq,tr=(gq*de+gt*dg-2*gx*df)/(h*r*J)**2,det=(de*dg-df**2)/(h*r*J)**2,gram=Math.abs(tr/2)+Math.sqrt(Math.max(0,tr*tr/4-det)),off=Math.abs(g.K-p.KX);
 G=Math.max(G,gram);K=Math.max(K,off);ss+=p.w*gram**2;kk+=p.w*off**2;mass+=p.w;const e=[de/p.h**2,Math.SQRT2*df/(p.h*p.r),dg/p.r**2],weight=p.w*(1+(opt.peakwt??1)*(gram/(opt.scale??.055))**2);cost+=weight*dot(e,e);if(!need)continue;
 const cols=[];for(const c of p.bas.concat(s.mb)){const [i,k,f,ft,fq]=c;if(k>1&&c.length>3)continue;const uu=k===0,pp=k===1,ax=k===2?f:uu?s.logh*f:0,bx=k===3?f:uu?s.logr*f:0,at=a[0]*ax+(uu?h*ft:0),aq=a[1]*ax+(uu?h*fq:0),bt=d[0]*bx+(pp?r*ft:0),bq=d[1]*bx+(pp?r*fq:0);
 cols.push([i,2*(at*a[0]+bt*d[0])/p.h**2,Math.SQRT2*(at*a[1]+aq*a[0]+bt*d[1]+bq*d[0])/(p.h*p.r),2*(aq*a[1]+bq*d[1])/p.r**2]);}
 for(let j=0;j<cols.length;j++){const c=cols[j],i=c[0];b[i]+=weight*(c[1]*e[0]+c[2]*e[1]+c[3]*e[2]);for(let l=0;l<=j;l++){const d=cols[l],ix=Math.max(i,d[0])*n+Math.min(i,d[0]);H[ix]+=weight*(c[1]*d[1]+c[2]*d[2]+c[3]*d[3]);}}}return{G,K,grms:Math.sqrt(ss/mass),krms:Math.sqrt(kk/mass),Jmin,cost:cost/mass,H,b};}
function solve(H,b,n,damp){for(let i=0;i<n;i++){H[i*n+i]+=damp*(H[i*n+i]+.1);for(let j=0;j<=i;j++){let s=H[i*n+j];for(let k=0;k<j;k++)s-=H[i*n+k]*H[j*n+k];H[i*n+j]=i===j?Math.sqrt(s):s/H[j*n+j];}for(let j=0;j<i;j++)b[i]-=H[i*n+j]*b[j];b[i]/=H[i*n+i];}for(let i=n-1;i>=0;i--){for(let j=i+1;j<n;j++)b[i]-=H[j*n+i]*b[j];b[i]/=H[i*n+i];}return b;}
function optimize(raw,map,opt={}){const rows=raw.map(v=>({...v,bas:map.basis(v.t,v.q)})),n=map.n;let x=new Float64Array(n),damp=.035,accept=0,i=0,z=evaluate(rows,map,x,false,opt);
 for(;i<(opt.steps??16);i++){const r=evaluate(rows,map,x,true,opt),dx=solve(r.H,r.b,n,damp);let yes=false;
 for(let a=1;a>=1/256;a/=2){const y=x.map((v,j)=>v+a*dx[j]),f=evaluate(rows,map,y,false,opt);if(f.cost<z.cost*(1-1e-8)&&f.G<z.G*1.025&&f.Jmin>.6){x=y;z=f;accept++;damp=Math.max(.0012,.67*damp);yes=true;break;}}
 if(!yes)damp*=4;if(damp>150)break;}return{x:Array.from(x),accept,attempt:i,z};}
function recover(o,cur){const z=Geo.build(o.input||{},o.hardQ??256,o.hardN??260);let g=o.smooth?require('./weak_variable_smooth_radius').radial(z,typeof o.smooth==='number'?o.smooth:.025):z.g;for(const h of cur.hist){const M1=M.family(g,{start:z.lo,finish:z.hi,modes:9}),mx=h.mx;g={at:t=>M1.at(t,mx)};}return{z,g};}
function clean(r){const {H,b,...x}=r;return x;}
function fitFrom(prior,o={}){const {z,g}=recover(o,prior),map=gauge(z,g,o),N=o.N??100,Q=o.Q??128,nr=o.nr??16,na=o.na??12,pts=pack(World.mesh(z,g,{N,Q,nr,na}),prior.x),res=optimize(pts,map,o),test=pack(World.mesh(z,g,{N:o.fineN??179,Q:o.fineQ??160,nr,na}),prior.x).map(v=>({...v,bas:map.basis(v.t,v.q)}));return{x:res.x,attempt:res.attempt,accept:res.accept,train:clean(res.z),fine:clean(evaluate(test,map,res.x))};}
module.exports={gauge,pack,evaluate,optimize,recover,clean,fitFrom};