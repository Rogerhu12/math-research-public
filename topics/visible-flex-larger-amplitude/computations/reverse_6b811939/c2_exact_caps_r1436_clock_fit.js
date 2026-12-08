'use strict';
const J=require('./c2_exact_caps_r1436_clock_jets'),K=require('./c2_polarized_full_kernel');
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],len=x=>Math.hypot(...x),sum=(a,b,j)=>a.map((v,i)=>v+j*b[i]),unit=x=>x.map(v=>v/len(x)),sum0=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),pi=Math.PI;
function trans(x,k){return [Math.cos(k*x),-k*Math.sin(k*x),-k*k*Math.cos(k*x)];}
function scalar(x,i,W){const r=x*(1-x),d=1-2*x,b=64*r**3,db=192*r*r*d,ddb=384*r*(d*d-r),a=2*x-1;
 let T=[1,0,0],U=[a,2,0];if(i===0)U=T;else for(let k=2;k<=i;k++){const n=[2*a*U[0]-T[0],4*U[0]+2*a*U[1]-T[1],8*U[1]+2*a*U[2]-T[2]];T=U;U=n;}
 return [b*U[0],(db*U[0]+b*U[1])/W,(ddb*U[0]+2*db*U[1]+b*U[2])/(W*W)];}
function layout({nr=4,ka=3,nt=2}={}){let out=[];for(let i=0;i<nr;i++)for(let k=0;k<=ka;k++)for(let j=0;j<nt;j++)for(let c=0;c<3;c++){if(k||c!==2)out.push([i,k,2*j+(k%2),c]);}return out;}
function cols(desc,row,W){const {x,q,t}=row,s=Math.sin(q),c=Math.cos(q),v=[[1,0,0],[0,c,s],[0,-s,c]],d=[[0,0,0],v[2],v[1].map(x=>-x)],e=[[0,0,0],v[1].map(x=>-x),v[2].map(x=>-x)];return desc.map(([i,k,n,j])=>{const f=scalar(x,i,W),w=(1-2*t)**n,phi=2*k*q,b=j===2?[Math.sin(phi),2*k*Math.cos(phi),-4*k*k*Math.sin(phi)]:trans(q,2*k),
 Z=v[j].map(u=>u*b[0]*w),Q=v[j].map((u,h)=>(u*b[1]+d[j][h]*b[0])*w),QQ=v[j].map((u,h)=>(u*b[2]+2*d[j][h]*b[1]+e[j][h]*b[0])*w);
 return [[Z,f[0]],[Z,f[1]],[Q,f[0]],[Z,f[2]],[Q,f[1]],[QQ,f[0]]].map(([v,a])=>v.map(u=>u*a));});}
function actual(x){const [F,U,V,A,B,C]=x,E=dot(U,U),M=dot(U,V),G=dot(V,V),c=cross(U,V),det=dot(c,c);if(!(det>1e-8)||!Number.isFinite(det))throw Error('singular');const N=c.map(v=>-v/Math.sqrt(det)),l=dot(N,A),m=dot(N,B),n=dot(N,C),H=(G*l-2*M*m+E*n)/(2*det),K=(l*n-m*m)/det,sp=Math.sqrt(Math.max(0,H*H-K)),val=H+(H<0?-sp:sp),Cmax=Math.abs(val),a=[m-val*M,val*E-l],b=[val*G-n,m-val*M],ta=len(a)>len(b)?a:b,zz=Math.sqrt(ta[0]**2*E+2*ta[0]*ta[1]*M+ta[1]**2*G),u=zz>1e-12?ta[0]/zz:1/Math.sqrt(E),v=zz>1e-12?ta[1]/zz:0,
 T=U.map((x,i)=>x*u+V[i]*v),Fdd=A.map((x,i)=>x*u*u+2*B[i]*u*v+C[i]*v*v),p=(G*dot(Fdd,U)-M*dot(Fdd,V))/det,q=(E*dot(Fdd,V)-M*dot(Fdd,U))/det;
 const Z=A.map((x,j)=>n*x-2*m*B[j]+l*C[j]),z1=(G*dot(Z,U)-M*dot(Z,V))/det,z2=(E*dot(Z,V)-M*dot(Z,U))/det;
 return {F,U,V,E,M,G,C:Cmax,R:len(F),N,det,H,K,der(col){const [x,y,z,a,b,c]=col;return [2*dot(U,y),dot(y,V)+dot(U,z),2*dot(V,z),Math.sign(val)*(u*u*dot(a,N)+2*u*v*dot(b,N)+v*v*dot(c,N)-p*dot(y,N)-q*dot(z,N)-2*val*(u*dot(T,y)+v*dot(T,z))),dot(F,x)/len(F),(n*dot(a,N)-2*m*dot(b,N)+l*dot(c,N)-z1*dot(y,N)-z2*dot(z,N)-K*(2*G*dot(U,y)+2*E*dot(V,z)-2*M*(dot(y,V)+dot(U,z))))/det];}};}
function prep(y,o,spec,settings){const {Q=64,N=28,A=32,times=[0,.125,.25,.375,.5,.625,.75,.875,1]}=settings,desc=layout(settings),pts=J.prepare(y,o,spec,times,Q,N,A),W=y[3],period=pts.length/times.length,wx=settings.storeColumns!==false;
 return {settings,desc,period,pts:pts.map(p=>({...p,cols:wx?cols(desc,p,W):null})),W};}
function evaluate(p,word,need,settings={}){const {pts,desc,period,W}=p,m=word.length,base=[],A=need?Array.from({length:m},()=>new Float64Array(m)):null,b=need?new Float64Array(m):null,reg=settings.reg??.022,wC=settings.wC??2.8,Cgoal=settings.Cgoal??1.095,Rgoal=settings.Rgoal??4.48;let loss=0,maxG=0,peakC=0,R0=0,support=Infinity,off=Infinity,cmp=0,peakDt=0,loc={};
 function row(v,d){loss+=v*v;if(!need)return;for(let j=0;j<m;j++){const a=d[j];if(a===0)continue;b[j]-=a*v;for(let k=0;k<=j;k++)A[j][k]+=a*d[k];}}
 for(let id=0;id<pts.length;id++){const x=pts[id],at=[x.x,x.q,x.t],vstate=p.state?p.state(x,need):null,jets=(vstate?vstate.jet:x.jet).map(a=>a.slice()),co=vstate?vstate.cols:(x.cols||cols(desc,x,W));for(let h=0;h<m;h++){const v=word[h]*(vstate?.scales?vstate.scales[h]:1);if(v===0)continue;const e=co[h];for(let k=0;k<6;k++)for(let j=0;j<3;j++)jets[k][j]+=v*e[k][j];}const z=actual(jets),der=need?co.map((c,j)=>vstate?.scales?z.der(c).map(u=>u*vstate.scales[j]):z.der(c)):null;
 if(z.C>peakC){peakC=z.C;loc.C=at;}if(x.t===0&&z.R>R0){R0=z.R;loc.R=at;}support=Math.min(support,dot(z.F,z.N));off=Math.min(off,z.N.reduce((s,v,i)=>s+(i?1:.55)*v*(z.F[i]-.9*v),0));
 if(settings.extra)settings.extra(jets,z,co,need,vstate?.scales||null,row);
 if(settings.nearNegative&&x.x>.015&&x.x<.31&&z.K>0){const cut=Math.min(1,(x.x-.015)/.05,(.31-x.x)/.07),ww=settings.nearNegative*cut;row(ww*z.K,need?der.map(c=>ww*c[5]):null);}
 if(z.C>Cgoal)row(wC*(z.C-Cgoal),need?der.map(a=>wC*a[3]):null);
 if(z.R>Rgoal)row(2*(z.R-Rgoal),need?der.map(a=>2*a[4]):null);
 if(id<period){base.push([z,der]);continue;}const [a,ad]=base[id%period],da=z.E-a.E,db=z.M-a.M,dc=z.G-a.G,tt=(da*a.G+dc*a.E-2*db*a.M)/a.det,det=(da*dc-db*db)/a.det,gg=Math.abs(tt/2)+Math.sqrt(Math.max(0,tt*tt/4-det));if(gg>maxG){maxG=gg;loc.G=at;}
 if(settings.wSign){const sz=z.K>0?Math.sign(z.H):0,sa=a.K>0?Math.sign(a.H):0;row(settings.wSign*(sz*z.K-sa*a.K),need?der.map((d,j)=>settings.wSign*(sz*d[5]-sa*ad[j][5])):null);}
 if(settings.wGauss)row(settings.wGauss*(z.K-a.K),need?der.map((d,j)=>settings.wGauss*(d[5]-ad[j][5])):null);
 for(let j=0;j<3;j++){const norm=j===0?a.E:j===1?Math.sqrt(a.E*a.G):a.G,val=[da,db,dc][j]/norm,w=j===1?1.35:1;const d=need?der.map((c,k)=>{const dlog=j===0?ad[k][0]/a.E:j===2?ad[k][2]/a.G:.5*(ad[k][0]/a.E+ad[k][2]/a.G);return w*((c[j]-ad[k][j])/norm-val*dlog);}):null;const shift=settings.focus?val/settings.focus:0,eta=Math.sqrt(1+shift*shift);row(w*val*eta,need?d.map(z=>z*(1+2*shift*shift)/eta):null);}}
 for(let j=0;j<m;j++){const w=reg*(1+desc[j][0]+desc[j][1])*.5;loss+=(w*word[j])**2;if(need){A[j][j]+=w*w;b[j]-=w*w*word[j];for(let k=0;k<j;k++)A[k][j]=A[j][k];}}
 return {A,b,report:{loss,maxG,peakC,R0,D0Shoulder:2*R0,CD0Shoulder:2*R0*peakC,support,offset:off,loc}};}
function fit(p,options={},emit=()=>{}){let w=options.word||p.desc.map(()=>0),mu=.003,x=evaluate(p,w,false,options),accepted=0,attempts=0;for(let it=0;it<(options.iters??14);it++){
 const f=evaluate(p,w,true,options);let succ=false;for(let j=0;j<4&&!succ;j++){const v=K.chol(f.A.map((r,i)=>Array.from(r,(x,k)=>x+(i===k?mu*(1+x):0))))(Array.from(f.b)),c=1/Math.max(1,...v.map(u=>Math.abs(u)/.17));for(let a of [1,.55,.27,.12,.05,.018]){const w1=w.map((u,k)=>u+c*a*v[k]);let v1;attempts++;try{v1=evaluate(p,w1,false,options);}catch{continue;}if(v1.report.loss<x.report.loss*(1-1e-10)){w=w1;x=v1;succ=true;accepted++;mu=Math.max(1e-6,mu*.66);emit({it,accepted,...x.report});break;}}
 if(!succ)mu*=6;}if(!succ)break;}return {word:w,accepted,attempts,...x.report};}
module.exports={actual,layout,cols,prep,evaluate,fit};