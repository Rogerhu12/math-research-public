'use strict';
const {FFT}=require('./r389_receiver_core'),P=require('./c3_polar_pair_redesign'),C=require('./c3_local_shape_curvature');
const dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0);
const ranges=[[0,.25],[0,.44],[.12,.62],[.31,.80],[.50,.96],[.68,1],[.84,1]],J=6;
function shape(t){const a=t*(1-t);return [64*a**3,192*a**2*(1-2*t)];}
function prepare(x,localState,read,o){
 const Q=o.Q,fft=new FFT(Q),base=C.prep(x,read,{Q:64,rad:36,steps:75,dirs:localState.dirs}),local=base.local(localState.z),rows=[];
 const key='if(o.capture)o.capture(r.s,L,world);',read2=name=>{let s=read(name);if(name!=='c3_finite_pair_rich')return s;if(!s.includes(key))throw Error('capture signature');return s.replace(key,'if(o.local)o.local(r.s,L,angles,world);'+key);};
 const w=P.setup({q:Q,rad:o.sourceRad,steps:o.steps,N:120,wave:true,local,collect:a=>rows.push(...a)},read2)(x).w;
 for(const row of rows){const ar=row.y,der=k=>[0,1,2].map(i=>fft.op(ar.map(v=>v[k][i]),1)),dq=der(0),sq=der(1);
  row.mt=ar.map((v,j)=>{const [pos,u,a]=v,y=dq.map(v=>v[j]),b=sq.map(v=>v[j]);return [dot(u,u),dot(u,y),dot(y,y),2*dot(u,a),dot(a,y)+dot(u,b),2*dot(y,b)];});delete row.y;
 }
 const L=rows.at(-1).s,n=J*ranges.length,ang=Array.from({length:Q},(_,j)=>Array.from({length:J},(_,m)=>[Math.cos(6*Math.PI*(m+1)*j/Q),-3*(m+1)*Math.sin(6*Math.PI*(m+1)*j/Q)]));
 const station=(s)=>{const v=[];for(let i=0;i<ranges.length;i++){let [a,b]=ranges[i],span=L*(b-a),t=(s-L*a)/span;if(t<=0||t>=1)continue;let [p,dp]=shape(t);for(let k=0;k<J;k++)v.push([J*i+k,k,span*p/8,dp/8]);}return v;};
 const ss=Array.from({length:o.rad+1},(_,i)=>L*i/o.rad).concat([0,.004*L,.012*L,.985*L,.994*L,L]).sort((a,b)=>a-b).filter((s,i,ar)=>!i||s>ar[i-1]+1e-10),sta=ss.map(s=>[s,station(s)]);
 function metric(t,j){
  let l=0,h=rows.length-1;while(h-l>1){let m=(h+l)>>1;if(rows[m].s<=t)l=m;else h=m;}const a=rows[l],b=rows[h],w=b.s-a.s,z=(t-a.s)/w,u=a.mt[j],v=b.mt[j],out=[];
  for(let k=0;k<3;k++){let z0=u[k],d0=w*u[k+3],d1=w*v[k+3],b2=3*(v[k]-z0)-2*d0-d1,b3=d0+d1+2*(z0-v[k]);
   out[k]=z0+z*(d0+z*(b2+z*b3));out[3+k]=(d0+z*(2*b2+3*z*b3))/w;out[6+k]=(2*b2+6*z*b3)/(w*w);
  }return out;
 }
 function ev(z,lin=false){
  let worst=0,at=null,minTs=2,loss=0,sum=0,sigma=0,H=lin?Array.from({length:n},()=>new Float64Array(n)):null,b=lin?new Float64Array(n):null;
  for(const [s,st] of sta){
   const cs=st.length,cols=lin?Array.from({length:cs},()=>new Float64Array(4*Q)):[],A=[],V=[],W=[],F=[];
   for(let j=0;j<Q;j++){
    let t=s,u=1,tq=0,uq=0;for(const [i,k,f,df] of st){const [c,dc]=ang[j][k];t+=f*c*z[i];u+=df*c*z[i];tq+=f*dc*z[i];uq+=df*dc*z[i];}
    minTs=Math.min(minTs,u);if(u<.45||t< -1e-10||t>L+1e-10)return {loss:Infinity,minTs};
    const [e,f,g,ep,fp,gp,epp,fpp,gpp]=metric(t,j),p=e*tq+f,B=ep*tq*tq+2*fp*tq+gp,v=Math.sqrt(e*tq*tq+2*f*tq+g),ws=(B*u+2*p*uq)/(2*v),c=u*p/v;
    V[j]=v;W[j]=ws;F[j]=c;A[j]=e*u*u-c*c;
    if(lin)for(let k=0;k<cs;k++){const [idx,m,a,as]=st[k],[co,si]=ang[j][m],dt=a*co,du=as*co,da=a*si,db=as*si,dv=(B*dt+2*p*da)/(2*v),dp=(ep*tq+fp)*dt+e*da,dB=(epp*tq*tq+2*fpp*tq+gpp)*dt+2*(ep*tq+fp)*da,dws=(dB*u+B*du+2*dp*uq+2*p*db)/(2*v)-ws*dv/v,dc=(du*p+u*dp-c*dv)/v;
     const col=cols[k];col[j]=dv;col[Q+j]=dws;col[2*Q+j]=dc;col[3*Q+j]=ep*u*u*dt+2*e*u*du-2*c*dc;
    }
   }
   const mean=v=>v.reduce((a,b)=>a+b,0)/Q,R=mean(V),Rs=mean(W),aa=mean(A.map((a,i)=>a*V[i]))/R,rt=Math.sqrt(aa),U=fft.op(W.map((w,j)=>w-V[j]*Rs/R),-1),m=F.map((f,j)=>(f-U[j]+U[0])/rt),e=A.map((a,j)=>a/aa-1+m[j]**2);
   for(const c of cols){const dv=c.subarray(0,Q),dw=c.subarray(Q,2*Q),dc=c.subarray(2*Q,3*Q),da=c.subarray(3*Q),dR=mean(dv),dRs=mean(dw),dA=mean(A.map((a,j)=>(a-aa)*dv[j]+V[j]*da[j]))/R,dU=fft.op(W.map((w,j)=>dw[j]-dv[j]*Rs/R-V[j]*(dRs-Rs*dR/R)/R),-1);
    for(let j=0;j<Q;j++){c[Q+j]=(dc[j]-dU[j]+dU[0])/rt-m[j]*dA/(2*aa);c[j]=da[j]/aa-A[j]*dA/(aa*aa)+2*m[j]*c[Q+j];}
   }
   for(let j=0;j<Q;j++){const hyp=Math.hypot(e[j]/2,m[j]),g=Math.abs(e[j])/2+hyp,nr=e[j]**2+2*m[j]**2,ex=Math.max(0,g-(o.goal||.053)),w=(o.rmsWeight===undefined?.08:o.rmsWeight),ge=Math.sign(e[j])*.5+(hyp>1e-16?e[j]/(4*hyp):0),gm=hyp>1e-16?m[j]/hyp:0;
    if(g>worst){worst=g;at=[s,j,Q];}sum+=nr;loss+=w*nr+4*ex*ex;
    if(lin)for(let h=0;h<cs;h++){const i=st[h][0],de=cols[h][j],dm=cols[h][j+Q],dg=de*ge+dm*gm;
     b[i]-=w*(de*e[j]+2*dm*m[j])+4*ex*dg;for(let k=0;k<cs;k++){const v=cols[k];H[i][st[k][0]]+=w*(de*v[j]+2*dm*v[j+Q])+(ex?4*dg*(ge*v[j]+gm*v[j+Q]):0);}
    }
   }
  }
  const cnt=sta.length*Q;return {loss:loss/cnt,gram:worst,rms:Math.sqrt(sum/cnt),at,minTs,H,b,cnt};
 }
 const anchor=Array.from({length:2},()=>Array(n).fill(0));for(const [i,m,f] of station(localState.markS||1.092)){anchor[(m+1)%2][i]=f;}
 return {ev,anchor,n,world:w};
}
function fit(x,y,read,o){
 let A=prepare(x,y,read,o),z=Array(A.n).fill(0),logs=[],damp=.065;
 for(let it=0;it<o.iters;it++){const cur=A.ev(z,true),G=cur.H,b=Array.from(cur.b);let hit=false;
 for(let k=0;k<5&&!hit;k++){const H=()=>G.map((r,i)=>Array.from(r,(v,j)=>v+(i===j?damp*(.2+v):0))),d=C.solve(H(),b.slice()),[v,w]=A.anchor.map(a=>C.solve(H(),a.slice())),[aa,bb]=A.anchor,xx=dot(v,aa),xy=dot(v,bb),yy=dot(w,bb),det=xx*yy-xy*xy,ba=dot(aa,d),bc=dot(bb,d),la=(yy*ba-xy*bc)/det,lb=(xx*bc-xy*ba)/det;
 for(const step of [1,.5,.25,.125]){const zz=z.map((p,i)=>p+step*(d[i]-la*v[i]-lb*w[i])),a=A.ev(zz);if(a.loss<cur.loss*(1-1e-8)){z=zz;delete a.H;delete a.b;logs.push(a);hit=true;damp=Math.max(.0002,damp*.65);break;}}if(!hit)damp*=4;
 }if(!hit)break;
 }return {z,logs,anchors:A.anchor.map(a=>dot(z,a))};}
module.exports={prepare,fit};