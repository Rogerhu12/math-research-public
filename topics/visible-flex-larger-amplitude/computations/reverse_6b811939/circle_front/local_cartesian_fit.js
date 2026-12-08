'use strict';
const {support,invariants}=require('./local_cartesian_rows'),Strip=require('./coherent_d2_strip');
const sJet=[0,1,0,2,1,0],qJet=[0,0,1,0,1,2];
function asWorld(base,x,J){let i=0;const rows=[];J.evalWorld(base,x,false,{observe(s,r,w){const old=base.gs[i++];rows.push({...old,pts:w.map(a=>({base:a.a,w:a.w}))});}});return {...base,gs:rows};}
function sample(base,model,opts={}){const {nr=32,na=15,finish=1.56,step=1,Q=128,split=1}=opts,strip=base.strip??Strip.make(base),s0=base.release,times=[];for(let i=0;i<base.gs.length-1;i+=step){const s=base.gs[i].s,e=base.gs[Math.min(i+step,base.gs.length-1)].s;for(let j=0;j<split;j++)times.push(s+(e-s)*j/split);}times.push(base.gs.at(-1).s);
 const points=[];for(let i=0;i<times.length;i++){const t=times[i],o=model.at(t),r=o.r,old=strip.prepare(t),ds=(i?times[i]-times[i-1]:times[1]-t)/2+(i+1<times.length?times[i+1]-t:t-times[i-1])/2;
 for(let j=0;j<=Q/4;j++){const q=j*2*Math.PI/Q,c=Math.cos(q),s=Math.sin(q),a=sJet.map((z,l)=>{const d=qJet[l],v=old(q,z,d),ir=r**-d;return[ir*(c*v[0]+s*v[1]),ir*(-s*v[0]+c*v[1]),ir*v[2]];}),sup=support(t,q,s0,finish,nr,na,r),wt=ds*r*(j===0||j===Q/4?.5:1)*4/Q;points.push({t,q,g:o,a,sup,wt});}}
 return {points,base,nr,na,finish,Q,times:times.length,s0,n:3*(na+1)*nr,band:12*(na+1)};}
function cholesky(H,b,n,B){const W=B+1,Y=b.slice();for(let i=0;i<n;i++){const row=i*W,start=Math.max(0,i-B);for(let j=start;j<=i;j++){let s=H[row+i-j],j0=j*W;for(let k=start;k<j;k++)s-=H[row+i-k]*H[j0+j-k];if(i===j){if(!(s>0))throw Error('nonpositive sparse Cholesky');H[row]=Math.sqrt(s);}else H[row+i-j]=s/H[j0];}}
 for(let i=0;i<n;i++){for(let j=Math.max(0,i-B);j<i;j++)Y[i]-=H[i*W+i-j]*Y[j];Y[i]/=H[i*W];}for(let i=n-1;i>=0;i--){for(let j=i+1;j<Math.min(n,i+B+1);j++)Y[i]-=H[j*W+j-i]*Y[j];Y[i]/=H[i*W];}return Y;}
function evaluate(mesh,x,needs,opts={}){const B=mesh.band,W=B+1,n=mesh.n,H=needs?new Float64Array(n*W):null,b=needs?new Float64Array(n):null;let obj=0,mass=0,G=mesh.base.base.world.Gpre,C=mesh.base.base.world.Cpre,D=mesh.base.base.hardD,S=mesh.base.base.hardS,gp=null,cp=null,peak=[0],connection=[0],s2=0,gr2=0;
 for(const v of mesh.points){const a=v.a.map(z=>z.slice());for(const w of v.sup){const t=x[w.id];if(t)for(let i=0;i<6;i++)for(let j=0;j<3;j++)a[i][j]+=t*w.jets[i][j];}const f=invariants(a,v.g,needs&&v.sup.length>0),xg=f.gram,kg=Math.abs(f.K-v.g.K);if(!(xg>=0&&f.C>=0))return {obj:Infinity};D=Math.max(D,2*Math.hypot(...a[0]));S=Math.min(S,-a[0].reduce((s,z,i)=>s+z*f.N[i],0));if(G<xg){G=xg;gp=[v.t,v.q];}if(C<f.C){C=f.C;cp=[v.t,v.q];}if(kg>peak[0])peak=[kg,v.t,v.q,f.K,v.g.K];
 const cwt=opts.connection??.0028,scale=opts.scale??.045,qw=opts.kw??.00052,ceil=opts.targetC??3.53,cc=Math.max(0,f.C-ceil),weights=[1,2,1,qw,cc>0?opts.cw??1:0,cwt,cwt,cwt,cwt,cwt,cwt],e=f.rows;e[4]=cc;let cost=0;for(let k=0;k<11;k++){cost+=weights[k]*e[k]*e[k];if(k>=5&&Math.abs(e[k])>connection[0])connection=[Math.abs(e[k]),v.t,v.q,k-5];}
 const wt=v.wt*(1+(opts.peakwt??.65)*(xg/scale)**2);mass+=v.wt;obj+=wt*cost;s2+=v.wt*kg*kg;gr2+=v.wt*xg*xg;if(!needs||!v.sup.length)continue;
 const cols=v.sup.map(w=>f.helper(w.jets));for(let i=0;i<cols.length;i++){const I=v.sup[i].id,h=cols[i].map((z,k)=>z*weights[k]*wt);let g=0;for(let k=0;k<11;k++)g+=h[k]*e[k];b[I]-=g;
 for(let j=0;j<=i;j++){const h1=cols[j],idx=I*W+I-v.sup[j].id;let val=0;for(let k=0;k<11;k++)val+=h[k]*h1[k];H[idx]+=val;}}}
 return {obj:obj/mass,H,b,metrics:{G,rmsGram:Math.sqrt(gr2/mass),C,sampleDbar:D,sampleCD:C*D,materialOverDbar:mesh.base.base.world.waistMark*mesh.base.base.world.D/D,sampledSupport:S,peakGram:gp,peakC:cp,peakGauss:peak,rmsGauss:Math.sqrt(s2/mass),connection}};}
function fit(mesh,opts={},onStep=null){const n=mesh.n,W=mesh.band+1,iter=opts.iter??12,history=[];let x=opts.initial?Float64Array.from(opts.initial):new Float64Array(n),damp=opts.damp??.03,accept=0;
 for(let i=0;i<=iter;i++){const r=evaluate(mesh,x,i<iter,opts),m=r.metrics;history.push(m);if(onStep)onStep(i,m);if(i===iter)break;
 for(let j=0;j<n;j++)r.H[j*W]+=damp*(1+r.H[j*W]);const dx=cholesky(r.H,r.b,n,mesh.band);let ok=false;
 for(let h=1;h>=1/256;h/=2){const z=x.map((a,j)=>a+h*dx[j]),v=evaluate(mesh,z,false,opts),t=v.metrics;if(t&&v.obj<r.obj*(1-1e-10)&&t.sampleCD<Math.max(9.985,m.sampleCD+1e-5)&&t.materialOverDbar>(opts.minMark??.201)&&t.sampledSupport>(opts.minSupport??.05)){x=z;ok=true;accept++;damp=Math.max(.00015,.66*damp);break;}}
 if(!ok)damp*=4;if(damp>150)break;}
 return {x:Array.from(x),history,accept};}
module.exports={sample,fit,evaluate,asWorld};
