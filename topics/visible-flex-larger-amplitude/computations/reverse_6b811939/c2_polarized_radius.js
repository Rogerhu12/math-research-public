'use strict';
const V=require('./c2_polarized_continuation'),C=require('./c2_polarized_cubic_radial'),L=require('./c2_polarized_full_kernel');
const pi=Math.PI, dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]], O=[0,0,1.75];
function geom(model,b,q,sgn) {
 const {p,r,w:v,K,dir}=model,B=b*model.B,T=b*model.T,f=b*model.f,Bs=v*T,fs=2*p*T,Bss=K*p*T+3*K*B/(r*v),fss=-2*K*v*T+6*p*K*B/(r*v*v),s=Math.sin(2*q),c=Math.cos(2*q),u=sgn;
 const X=[r-2*u*B*c,u*B*s,dir*(model.z+u*f*c)+model.zbias-O[2]],U=[dir*(p-2*u*Bs*c),dir*u*Bs*s,v+2*u*p*T*c],W=[3*u*B*s,r,-2*dir*u*f*s],
 A=[-v*K-2*u*Bss*c,u*Bss*s,dir*(p*K+u*fss*c)],M=[dir*3*u*Bs*s,dir*p,-2*u*fs*s],N=[6*u*B*c-r,3*u*B*s,-dir*4*u*f*c];
 return {X,U,W,A,M,N,height:[dot(X,X)/2,dot(X,U),dot(X,W),dot(X,A)+dot(U,U),dot(X,M)+dot(U,W),dot(X,N)+dot(W,W)]};
}
function metric(g){
 const {X,U,W,A,M,N}=g,E=dot(U,U),F=dot(U,W),G=dot(W,W),D=E*G-F*F,root=Math.sqrt(D),a=Math.sqrt(E),t=F/E,b=Math.sqrt(E/D),
 normal=cross(U,W).map(v=>-v/root),sigma=dot(X,normal),II=[dot(A,normal),dot(M,normal),dot(N,normal)],K=(II[0]*II[2]-II[1]*II[1])/D;
 function pair(z){let x=dot(z,U),y=dot(z,W);return [(G*x-F*y)/D,(E*y-F*x)/D];}
 const gamma=[pair(A),pair(M),pair(N)],gauge=(x,y,z)=>[x/E,(y-t*x)/root,b*b*(z-2*t*y+t*t*x)];
 function jet(y){const [v,s,q,ss,sq,qq]=y,h=[ss,sq,qq].map((v,i)=>v-gamma[i][0]*s-gamma[i][1]*q);return [v,s/a,b*(q-t*s),...gauge(...h)];}
 const B=gauge(...II).map(x=>x*sigma),w0=jet(g.height),omega=(dot(A,W)-t*dot(A,U))/root;
 if(!(sigma>0&&D>0))throw Error('non-star or degenerate initial metric');
 return {K,B,jet,w0,sigma,root,a,omega};
}
function group(n,J,even){return C.modes(n,J,even).filter(v=>v.k===1);}
function at(w,n,J,nr,nq,u,visit) {
 const grid=V.frozen(w,w.b,nr),src=group(n,J,u===0),rows=grid.s,rate=pi/grid.L,mark=rows[nr+nr/2],ma=C.radial(n,rate*mark.s,src),axis=Array(src.length).fill(0);
 ma.ids.forEach((id,i)=>{axis[id]=ma.y[i]*(1-Math.cos(pi*src[id].m/2));});
 for(let i=1;i<rows.length-1;i++){
  const z=rows[i],loc=C.radial(n,rate*z.s,src),ds=(rows[i+1].s-rows[i-1].s)/2,model={...z,zbias:z.dir>0?0:grid.w.H};
  for(let j=0;j<nq;j++){
   const q=j*pi/nq,g=geom(model,w.b,q,1),gminus=geom(model,w.b,q,-1),m=metric(g),v0=m.jet(g.height.map((x,k)=>(u-1)*(x-gminus.height[k])/2)),cols=loc.ids.map((id,k)=>{
     const mv=src[id].m,c=Math.cos(mv*q),s=Math.sin(mv*q),v=loc.y[k],d=rate*loc.yp[k],e=rate*rate*loc.ypp[k];
     return m.jet([v*c,d*c,-mv*v*s,e*c,-mv*d*s,-mv*mv*v*c]);
   });
   visit({i,j,q,s:z.s,m,v0,cols,ids:loc.ids,wt:m.root*ds/nq,X:g.X});
  }
 }
 return {src,axis,grid};
}
function field(p,x) {
 const v=p.v0.slice(),{B,w0,K,sigma}=p.m;
 p.ids.forEach((id,i)=>{for(let j=0;j<6;j++)v[j]+=p.cols[i][j]*x[id];});
 const [v0,s,q,l,m,n]=v,grad=s*s+q*q,linear=B[2]*l+B[0]*n-2*B[1]*m-2*K*(v0-w0[1]*s-w0[2]*q),R=linear+l*n-m*m+K*grad;
 const h2=sigma*sigma+2*v0-2*w0[1]*s-2*w0[2]*q-grad,w=w0[0]+v0;
 return {R,h2,w,V:v,K,II:[B[0]+l,B[1]+m,B[2]+n],der:[-2*K,2*K*(w0[1]+s),2*K*(w0[2]+q),B[2]+n,-2*(B[1]+m),B[0]+l]};
}
function loss(ps,x,der=false,strength=0){
 const n=x.length,H=der?Array.from({length:n},()=>new Float64Array(n)):null,y=der?new Float64Array(n):null;let acc=0,area=0,R=0,C=0,hmin=Infinity,maxRound=0,at,worst;
 for(const p of ps){
  const f=field(p,x),{h2,w}=f,h=Math.sqrt(Math.max(1e-15,h2)),[l,m,k]=f.II,d=h2/(2*w);
  if(!(h2>.002&&w>0))return {value:Infinity,R:Infinity,C:Infinity,hmin:-1};
  const c=(Math.abs((l+k)/2)+Math.hypot((l-k)/2,m))/h, cap=10/2.7594112651722145,z=Math.max(c-cap*.99,0),wf=p.wt;
  hmin=Math.min(hmin,h);maxRound=Math.max(maxRound,Math.abs(f.R)/(d*d));if(c>C){C=c;worst=[p.s,p.q];}if(Math.abs(f.R)>R){R=Math.abs(f.R);at=[p.s,p.q];}
  acc+=wf*(f.R*f.R+strength*z*z);area+=wf;
  if(der){const dr=p.cols.map(a=>dot(f.der,a)),mid=(l+k)/2,anis=(l-k)/2,hyp=Math.hypot(anis,m)||1;
   const qder=[-c/h2,c*(p.m.w0[1]+f.V[1])/h2,c*(p.m.w0[2]+f.V[2])/h2,(Math.sign(mid)+anis/hyp)/(2*h),m/hyp/h,(Math.sign(mid)-anis/hyp)/(2*h)];
   const dc=strength&&z?p.cols.map(a=>dot(qder,a)):null;
   p.ids.forEach((id,i)=>{y[id]+=wf*(f.R*dr[i]+(dc?strength*z*dc[i]:0));for(let j=0;j<=i;j++)H[id][p.ids[j]]+=wf*(dr[i]*dr[j]+(dc?strength*dc[i]*dc[j]:0));});
  }
 }
 return {value:Math.sqrt(acc/area),R,C,hmin,maxRound,at,worst,H,y};
}
function fit(w,n,J,nr,nq,u,budget,strength=.01,seed=null){
 const ps=[],p=at(w,n,J,nr,nq,u,z=>ps.push(z)),c=p.axis,N=c.length;let x=seed||Array(N).fill(0),history=[],eta=.001;
 for(let i=0;i<budget;i++){let t=loss(ps,x,true,strength);history.push([t.value,t.R,t.C,t.hmin]);if(!Number.isFinite(t.value))break;
  let next;for(let rep=0;rep<3&&!next;rep++){
   const H=t.H.map((v,j)=>{let r=v.slice();r[j]+=eta*(v[j]+1e-7);return r;}),solve=L.chol(H),a=solve(t.y).map(x=>-x),b=solve(c),mu=u===0?0:(dot(c,x)+dot(c,a))/dot(c,b);
   for(let h of [1,.5,.25,.125,.0625,.03125]){const y=x.map((v,j)=>v+h*(a[j]-mu*b[j])),z=loss(ps,y,false,strength);if(z.value<t.value*(1-1e-9)){next=y;break;}}
   eta=next?Math.max(1e-8,.58*eta):eta*6;
  }if(!next)break;x=next;
 }
 const z=loss(ps,x,false,strength);delete z.H;delete z.y;return {x,src:p.src,history,result:z};
}
function audit(w,n,J,nr,nq,u,x){let ps=[];at(w,n,J,nr,nq,u,z=>ps.push(z));const f=loss(ps,x);delete f.H;delete f.y;return f;}
module.exports={geom,metric,group,at,field,fit,audit,loss};
