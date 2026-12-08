'use strict';
const C=require('./c3_local_shape_curvature'),P=require('./c3_polar_pair_redesign'),{FFT}=require('./r389_receiver_core');
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(u,v)=>[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]];
function controls(L,K,J){
 const h=L/(K+3),d=2+3*J;
 function radial(s){const a=[];for(let i=0;i<K;i++){const g=s/h-i-2,t=Math.abs(g);if(t>=2)continue;const v=t<1?[(4-6*t*t+3*t**3)/6,(-12*t+9*t*t)/6, -2+3*t]:[(2-t)**3/6,-((2-t)**2)/2,2-t];a.push([i*d,v[0],Math.sign(g)*v[1]/h,v[2]/(h*h)]);}return a;}
 function angular(q){const a=[[1,0,0,0,1,0,-1,0,0],[0,0,1,0,0,0,0,0,0]];for(let j=1;j<=J;j++){let k=3*j,c=Math.cos(k*q),s=Math.sin(k*q);
  a.push([c,0,0,-k*s,c,0,-(k*k+1)*c,-2*k*s,0],[0,s,0,-s,k*c,0,-2*k*c,-(k*k+1)*s,0],[0,0,c,0,0,-k*s,0,0,-k*k*c]);
 }return a;}
 function apply(z){return (s,L,q,world)=>{const rad=radial(s);for(let j=0;j<q.length;j++){const t=q[j],a=angular(t),co=Math.cos(t),sn=Math.sin(t);for(let k=0;k<3;k++){let r=0,y=0,v=0;for(const p of rad)for(let u=0;u<d;u++){const w=p[k+1]*z[p[0]+u];r+=w*a[u][0];y+=w*a[u][1];v+=w*a[u][2];}world[j][k][0]+=co*r-sn*y;world[j][k][1]+=sn*r+co*y;world[j][k][2]+=v;}}};}
 return {radial,angular,apply,n:K*d,d};
}
function prep(x,y,read,o){
 const Q=o.Q,fft=new FFT(Q),rows=[],A=C.prep(x,read,{Q:64,rad:36,steps:75,dirs:y.dirs}),prior=A.local(y.z),sig='if(o.capture)o.capture(r.s,L,world);',rd=n=>{let s=read(n);return n==='c3_finite_pair_rich'?s.replace(sig,'o.local(r.s,L,angles,world);'+sig):s;};
 const w=P.setup({q:Q,rad:o.rad,steps:o.steps,N:120,wave:true,local:prior,collect:a=>rows.push(...a)},rd)(x).w,L=rows.at(-1).s,model=controls(L,o.K||10,o.J||6),{n,d}=model;
 const ast=Array.from({length:Q},(_,j)=>model.angular(2*Math.PI*j/Q)),rotate=(q,v)=>[Math.cos(q)*v[0]+Math.sin(q)*v[1],-Math.sin(q)*v[0]+Math.cos(q)*v[1],v[2]];
 for(const row of rows){const v=row.y,dq=[0,1,2].map(k=>fft.op(v.map(y=>y[0][k]),1)),dd=dq.map(a=>fft.op(a,1)),sq=[0,1,2].map(k=>fft.op(v.map(y=>y[1][k]),1));row.rad=model.radial(row.s);row.idx=row.rad.flatMap(r=>Array.from({length:d},(_,i)=>r[0]+i));row.e=v.map((y,j)=>{const u=dq.map(v=>v[j]),qa=sq.map(v=>v[j]),speed=Math.hypot(...u);return {base:[y[1],u,y[2],qa,dd.map(v=>v[j])].map(v=>rotate(2*Math.PI*j/Q,v)),speed,vs:dot(qa,u)/speed};});
 const R=row.e.reduce((s,t)=>s+t.speed/Q,0),Rs=row.e.reduce((s,t)=>s+t.vs/Q,0),du=fft.op(row.e.map(v=>v.vs-v.speed*Rs/R),-1);row.e.forEach((r,i)=>{r.ds=(du[i]-du[0])/r.speed;r.dq=R/r.speed;r.w=r.speed/(R*Q);});}
 function evaluate(z,lin=false){
  const H=lin?Array.from({length:n},()=>new Float64Array(n)):null,b=lin?new Float64Array(n):null,ctarget=o.target||1.990,goal=o.goal||.042,cw=o.cw||9;let loss=0,worst=0,Cmax=Math.max(w.cn,w.cs),disp=0,rms=0,minDet=Infinity,where=[],cwhere=[];
  for(const row of rows){const ps=row.rad,id=row.idx,ns=id.length,cp=[];let A=0,B=0;
   const dA=new Float64Array(ns),dB=new Float64Array(ns);
   for(let j=0;j<Q;j++){const t=row.e[j],a=ast[j],dirs=t.base.map(v=>v.slice()),up=dirs[0],vq=dirs[1];let off=0,mov=[0,0,0];
    for(const [start,f,fs,fss] of ps)for(let i=0;i<d;i++,off++){const zc=z[start+i],v=a[i];for(let k=0;k<3;k++){mov[k]+=zc*f*v[k];up[k]+=zc*fs*v[k];vq[k]+=zc*f*v[3+k];dirs[2][k]+=zc*fss*v[k];dirs[3][k]+=zc*fs*v[3+k];dirs[4][k]+=zc*f*v[6+k];}}
    disp=Math.max(disp,Math.hypot(...mov));const U=up.map((v,k)=>v-t.ds*vq[k]),V=vq.map(v=>t.dq*v),e=dot(U,U),f=dot(U,V),g=dot(V,V);A+=t.w*e;B+=t.w*g;
    const m={e,f,g,U,V,dirs,t};cp.push(m);
    if(lin){m.de=new Float64Array(ns);m.df=new Float64Array(ns);m.dg=new Float64Array(ns);let h=0;
     for(const [start,f,fs] of ps)for(let i=0;i<d;i++,h++){const v=a[i];let de=0,df=0,dg=0;for(let k=0;k<3;k++){let vq=f*v[k+3],u=fs*v[k]-t.ds*vq,y=t.dq*vq;de+=2*U[k]*u;dg+=2*V[k]*y;df+=U[k]*y+V[k]*u;}m.de[h]=de;m.dg[h]=dg;m.df[h]=df;dA[h]+=t.w*de;dB[h]+=t.w*dg;}
    }
   }
   const denom=Math.sqrt(A*B);for(let j=0;j<Q;j++){let v=cp[j],e=v.e/A-1,f=v.f/denom,g=v.g/B-1,mean=(e+g)/2,l=(e-g)/2,rad=Math.hypot(l,f),p=Math.abs(mean)+rad,ex=Math.max(0,p-goal),t=v.t,w0=.045,wx=3,wq=t.w,quad=e*e+2*f*f+g*g;loss+=wq*(w0*quad+wx*ex*ex);rms+=wq*quad;
    if(p>worst){worst=p;where=[row.s,j,Q];}
    if(lin){const s=.5*Math.sign(mean),re=s+(rad>1e-15?l/(2*rad):0),rg=2*s-re,rf=rad>1e-15?f/rad:0,vx=new Float64Array(ns);
     for(let i=0;i<ns;i++){v.de[i]=(v.de[i]-(1+e)*dA[i])/A;v.dg[i]=(v.dg[i]-(1+g)*dB[i])/B;v.df[i]=v.df[i]/denom-.5*f*(dA[i]/A+dB[i]/B);vx[i]=re*v.de[i]+rf*v.df[i]+rg*v.dg[i];}
     for(let h=0;h<ns;h++){const i=id[h],de=v.de[h],df=v.df[h],dg=v.dg[h],dx=vx[h],hr=H[i];b[i]-=wq*(w0*(de*e+2*df*f+dg*g)+wx*ex*dx);for(let k=0;k<=h;k++)hr[id[k]]+=wq*(w0*(de*v.de[k]+2*df*v.df[k]+dg*v.dg[k])+(ex>0?wx*dx*vx[k]:0));}
    }
    const [u,q,ss,sq,qq]=v.dirs,E=dot(u,u),F=dot(u,q),G=dot(q,q),det=E*G-F*F,N=cross(u,q).map(z=>z/Math.sqrt(det)),l0=dot(ss,N),m0=dot(sq,N),n0=dot(qq,N),du=1/Math.sqrt(E),dv=1/Math.sqrt(G-F*F/E),dk=-dv*F/E,aa=l0/E,bb=du*(dk*l0+dv*m0),cc=dk*dk*l0+2*dk*dv*m0+dv*dv*n0,phi=.5*Math.atan2(2*bb,aa-cc),hh=(aa+cc)/2,hr=Math.hypot((aa-cc)/2,bb);minDet=Math.min(minDet,det);
    for(let h=0;h<2;h++){const kap=hh+(h?-hr:hr),ab=Math.abs(kap),price=ab-ctarget;if(ab>Cmax){Cmax=ab;cwhere=[row.s,j,Q];}if(price<=0)continue;loss+=cw*price*price*wq;if(!lin)continue;
     const cs=Math.cos(phi+Math.PI*h/2),sn=Math.sin(phi+Math.PI*h/2),vs=du*cs+dk*sn,vq=dv*sn,T=u.map((x,k)=>vs*x+vq*q[k]),Z=ss.map((x,k)=>vs*vs*x+2*vs*vq*sq[k]+vq*vq*qq[k]),U=dot(u,Z),V=dot(q,Z),gu=(G*U-F*V)/det,gv=(E*V-F*U)/det,ju=N.map((n,k)=>-gu*n-2*kap*vs*T[k]),jv=N.map((n,k)=>-gv*n-2*kap*vq*T[k]),ds=new Float64Array(ns);let c=0;
     for(const [st,p,dp,ddp] of ps)for(let i=0;i<d;i++,c++){const a=ast[j][i];let z=0;for(let k=0;k<3;k++)z+=ju[k]*dp*a[k]+jv[k]*p*a[3+k]+N[k]*(vs*vs*ddp*a[k]+2*vs*vq*dp*a[3+k]+vq*vq*p*a[6+k]);ds[c]=Math.sign(kap)*z;}
     for(let i=0;i<ns;i++){let w=cw*wq*ds[i],bh=H[id[i]];b[id[i]]-=w*price;for(let k=0;k<=i;k++)bh[id[k]]+=w*ds[k];}
    }
   }
  }
  if(lin)for(let i=0;i<n;i++)for(let j=0;j<i;j++)H[j][i]=H[i][j];return {loss:loss/rows.length,gram:worst,rms:Math.sqrt(rms/rows.length),where,C:Cmax,cwhere,disp,minDet,H,b,count:rows.length};
 }
 const ir=rows.reduce((a,b)=>Math.abs(a.s-1.092)<Math.abs(b.s-1.092)?a:b),ua=ir.y[0][0],ub=ir.y[Q/2][0],ar=ua[0]+ub[0],az=ua[2]-ub[2],baseMark=Math.hypot(ar,az),anchor=Array(n).fill(0);
 for(const [off,f] of ir.rad)for(let i=0;i<d;i++)anchor[off+i]=f*((ast[0][i][0]-ast[Q/2][i][0])*ar+(ast[0][i][2]-ast[Q/2][i][2])*az)/baseMark;
 return {evaluate,model,rows,anchor,baseMark,prior,w};
}
function fit(x,y,read,o){const A=prep(x,y,read,o),n=A.model.n;let z=Array(n).fill(0),logs=[],damp=.013,ev=A.evaluate,anchor=A.anchor;const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);let init=ev(z);delete init.H;delete init.b;
 for(let it=0;it<o.iters;it++){const a=ev(z,true);let hit=false;
  for(let k=0;k<4&&!hit;k++){const mat=()=>a.H.map((r,i)=>Array.from(r,(v,j)=>v+(i===j?damp*(.8+v):0))),d=C.solve(mat(),Array.from(a.b)),dd=C.solve(mat(),anchor.slice()),c=dot(d,anchor)/dot(dd,anchor);
   for(let f of [1,.5,.25,.125,.0625]){const zz=z.map((w,i)=>w+f*(d[i]-c*dd[i]));const t=ev(zz);if(t.loss<a.loss*(1-1e-8)&&t.disp<.042&&t.C<Math.max(2.029,a.C+.002)){z=zz;delete t.H;delete t.b;logs.push(t);hit=true;damp=Math.max(.00012,damp*.62);break;}}if(!hit)damp*=5;
  }if(!hit)break;
 }return {z,initial:init,logs,anchorError:dot(anchor,z),baseMark:A.baseMark};
}
module.exports={controls,prep,fit};