'use strict';
const M = require('./c2_polarized_linear'), A=require('./c2_polarized_signed_axis'), S=require('./c2_polarized_full_kernel');
const word={P:[.11796778448374959,1.851053597850336,-.2680861117960915,2.2826780607222803,.920529675786617,.6702949506086261],br:[.125,.17],b:.1411991228864682};
const pi=Math.PI,dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]], add=(a,c,b)=>a.map((x,j)=>x+c*b[j]);
const memo=new Map();
function frozen(w,b,nr) {
 const count=w.freezeN||240;if(count%nr)throw Error('grid must divide frozen radial grid');const key=JSON.stringify([w.P,w.br,b,count]);if(!memo.has(key))memo.set(key,M.mesh(w.P,w.br,count,b));const z=memo.get(key),step=count/nr;return {...z,s:z.s.filter((_,i)=>i%step===0)};
}
function data(w,b,n,j,nr,nq,u,even=false,storeSamples=false,consume){
  const src=M.basis(n,j).filter(z=>!even||(z.k?z.m:z.m-1)%4===0),N=src.length,mesh=frozen(w,b,nr),rows=mesh.s,sMark=rows[nr+nr/2],at=M.harmonic(n,pi*sMark.s/mesh.L),vdir=[-4*b*sMark.B,sMark.dir*2*b*sMark.f],amp=Math.hypot(...vdir),axis=src.map(z=>at.Y[Math.abs(z.m)][z.l]*(1-Math.cos((z.k?z.m:z.m-1)*pi/2))*(z.k?vdir[1]:vdir[0])/amp);
  const samples=[],rate=pi/mesh.L;
  for(let h=1;h<rows.length-1;h++){const z=rows[h],{p,r,w:v,K,dir}=z,theta=rate*z.s,ds=(rows[h+1].s-rows[h-1].s)/2,has=M.harmonic(n,theta),
    Y=src.map(z=>has.Y[Math.abs(z.m)][z.l]),Yp=src.map(z=>has.Yp[Math.abs(z.m)][z.l]*rate),
    Ypp=src.map((z,i)=>-rate*Math.cos(theta)/Math.sin(theta)*Yp[i]-(z.l*(z.l+1)-z.m*z.m/Math.sin(theta)**2)*rate*rate*Y[i]);
    const B=b*z.B,T=b*z.T,f=b*z.f,Bs=v*T,fs=2*p*T,Bss=K*p*T+3*K*B/(r*v),fss=-2*K*v*T+6*p*K*B/(r*v*v);
    for(let t=0;t<nq;t++){let q=pi*t/nq,s=Math.sin(2*q),c=Math.cos(2*q);
      const x=[r,0,dir*z.z+(dir>0?0:mesh.w.H)],xi=[-2*B*c,B*s,dir*f*c],U0=[dir*p,0,v],U1=[-2*dir*Bs*c,dir*Bs*s,fs*c],V0=[0,1,0],V1=[3*B*s/r,0,-2*dir*f*s/r];
      const up=add(U0,1,U1),vp=add(V0,1,V1),E=dot(up,up),G=dot(vp,vp),F=dot(up,vp),D=E*G-F*F,ie=1/Math.sqrt(E),id=Math.sqrt(E/D),uu=add(U0,u,U1),vv=add(V0,u,V1);
      const ex=uu.map(x=>ie*x),ey=vv.map((x,i)=>id*(x-F/E*uu[i])),dx=Array.from({length:6},()=>new Float64Array(N));
      let extra;
      if(!storeSamples)extra={x:add(x,u,xi),U:uu,V:vv.map(t=>t*r),L:[-v*K-2*u*Bss*c,u*Bss*s,dir*(p*K+u*fss*c)],T:[dir*3*u*Bs*s,dir*p,-2*u*fs*s],Q:[6*u*B*c-r,3*u*B*s,-dir*4*u*f*c],basis:[]};
      for(let i=0;i<N;i++){const z=src[i],m=z.m,k=z.k,phi=(k?m:m-1)*q,co=Math.cos(phi),sn=Math.sin(phi),y=Y[i],yp=Yp[i],ypp=Ypp[i],
        a=k?[0,0,yp*co]:[yp*co,yp*sn,0],bb=k?[0,0,-m*y*sn]:[-m*y*sn,m*y*co,0];
        for(let j=0;j<3;j++){dx[j][i]=a[j]*ie;dx[j+3][i]=id*(bb[j]/r-F/E*a[j]);}
        if(extra)extra.basis.push([k?[0,0,y*co]:[y*co,y*sn,0],a,bb,k?[0,0,ypp*co]:[ypp*co,ypp*sn,0],k?[0,0,-m*yp*sn]:[-m*yp*sn,m*yp*co,0],k?[0,0,-m*m*y*co]:[-m*m*y*co,-m*m*y*sn,0]]);
      }
      const sample={ex,ey,dx,wt:r*Math.sqrt(D)*ds/nq,s:z.s,q};
      if(storeSamples)samples.push(sample);else consume(sample,extra);
    }
  }
  return {samples,src,N,axis,amp};
}
function evaluate(samples,x,der=false){
 const n=x.length,H=der?Array.from({length:n},()=>new Float64Array(n)):null,g=der?new Float64Array(n):null;
 let rms=0,area=0,max=0;let dr=der?Array.from({length:3},()=>new Float64Array(n)):null;
 for(let {ex,ey,dx,wt} of samples){
  const X=ex.map((v,i)=>v+dot(dx[i],x)),Y=ey.map((v,i)=>v+dot(dx[i+3],x)),rs=[dot(X,X)-1,dot(X,Y),dot(Y,Y)-1];
  let [a,c,b]=rs;rms+=wt*(a*a+2*c*c+b*b);area+=wt;max=Math.max(max,Math.abs((a+b)/2)+Math.hypot((a-b)/2,c));
  if(der){const [A,B,C]=dr;for(let i=0;i<n;i++){let ax=0,bb=0,cc=0;for(let z=0;z<3;z++){ax+=2*X[z]*dx[z][i];bb+=X[z]*dx[z+3][i]+Y[z]*dx[z][i];cc+=2*Y[z]*dx[z+3][i];}A[i]=ax;B[i]=bb;C[i]=cc;g[i]+=wt*(a*ax+2*c*bb+b*cc);}
   for(let i=0;i<n;i++){let a=wt*A[i],b=2*wt*B[i],c=wt*C[i],hi=H[i];for(let j=0;j<=i;j++)hi[j]+=a*A[j]+b*B[j]+c*C[j];}}
 }
 return {rms:Math.sqrt(rms/area),max,H,g};
}
function fit(w,L,J,nr,nq,u,steps,seed){
 const d=data(w,w.b,L,J,nr,nq,u,u===0,true),c=d.axis,n=c.length;
 let x=seed||Array(n).fill(0),history=[],damp=1e-3;
 for(let it=0;it<steps;it++){
  let a=evaluate(d.samples,x,true);history.push([a.rms,a.max]);
  let step=null;
  for(let attempt=0;attempt<3&&!step;attempt++){
   let H=a.H.map((v,i)=>{let u=v.slice();u[i]+=damp*(v[i]+1e-7);return u;}),solve=S.chol(H),dv=solve(a.g).map(t=>-t),dc=solve(c),mu=u===0?0:(dot(c,dv)+dot(c,x))/dot(c,dc);
   const y=dv.map((v,i)=>v-mu*dc[i]);
   for(let scale of [1,.5,.25,.125,.0625]){let trial=add(x,scale,y),m=evaluate(d.samples,trial);if(m.rms<a.rms*(1-2e-9)){step=trial;damp=Math.max(2e-7,damp*.6);break;}}
   if(!step)damp*=8;
  }
  if(!step)break;x=step;
 }
 return {x,src:d.src,history,markResidual:dot(c,x),final:evaluate(d.samples,x)};
}
function audit(w,L,J,nr,nq,u,x,D0,opts={}) {
 let mx=0,cs=0,sup=Infinity,ds=Infinity,at=[],area=0,rr=0,om=Infinity,iq=[];
 const o=opts.z??1.75,Q=opts.Q||[1.15+.8*u,1.15-.8*u,1],tau=D0/10;
 const d=data(w,w.b,L,J,nr,nq,u,u===0,false,({dx,ex,ey,wt,s,q},e)=>{
  const tx=ex.map((v,i)=>v+dot(dx[i],x)),ty=ey.map((v,i)=>v+dot(dx[i+3],x)),a=dot(tx,tx)-1,b=dot(tx,ty),c=dot(ty,ty)-1,g=Math.abs((a+c)/2)+Math.hypot((a-c)/2,b);
  if(g>mx){mx=g;at=[s,q];}rr+=wt*(a*a+2*b*b+c*c);area+=wt;
  let jets=[e.x,e.U,e.V,e.L,e.T,e.Q];for(let i=0;i<x.length;i++)if(x[i])for(let j=0;j<6;j++)for(let k=0;k<3;k++)jets[j][k]+=x[i]*e.basis[i][j][k];
  const [F,U,V,L,T,C]=jets,n0=cross(U,V),nm=Math.hypot(...n0);if(!(nm>0)||!Number.isFinite(nm))throw Error('degenerate world');let n=n0.map(x=>-x/nm),E=dot(U,U),ff=dot(U,V),G=dot(V,V),l=dot(L,n),m=dot(T,n),N=dot(C,n),H=(l*G-2*m*ff+N*E)/(2*nm*nm),K=(l*N-m*m)/(nm*nm),peak=Math.abs(H)+Math.sqrt(Math.max(0,H*H-K));if(peak>cs){cs=peak;iq=[s,q];}
  ds=Math.min(ds,(1+a)*(1+c)-b*b);const co=Math.cos(q),si=Math.sin(q),
    P=[F[0]*co-F[1]*si,F[0]*si+F[1]*co,F[2]-o],num=[n[0]*co-n[1]*si,n[0]*si+n[1]*co,n[2]];
  sup=Math.min(sup,dot(P,num));om=Math.min(om,P.reduce((s,v,i)=>s+Q[i]*num[i]*(v-tau*num[i]),0));
 });
 return {u,nr,nq,G:mx,rms:Math.sqrt(rr/area),C:cs,CD:cs*D0,minDet:ds,support:sup,offsetEllipsoid:om,markResidual:dot(d.axis,x),at,curvAt:iq};
}
module.exports={word,frozen,data,evaluate,fit,audit};
