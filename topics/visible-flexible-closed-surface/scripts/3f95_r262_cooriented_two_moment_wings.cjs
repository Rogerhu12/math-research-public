"use strict";
// Original R407 mean metric. Spatial shear and two separated transverse moments.
// The public create() method accepts physical lengths and phases in radians.
function observe(P,model,amplitude,nx=13,nt=9,ng=4,dx=1e-5,request) {
 const W=.0097,T=.0406,R=.673,S=64,Q=2**30,ays=model.materialGrid(S),gen=model.smoothWingFactory(P,ays,model.angularWing,{order:5});
 const cs=Array.from({length:33},(_,i)=>gen.templates((-203*32+391*i)/(200*32)).map(t=>t.map(v=>v.map(c=>Math.round(c*Q)/Q))));
 if(ng<3||nt<1||nx<0)throw Error("need at least three quadrature points and two phases");
 const ticks=new Map(),id=y=>Math.round(y*1e13),push=y=>ticks.set(id(y),y);push(-4);push(4);push(-3.6);push(3.6);
 const shapes=y=>{const j0=Math.min(3.999999999999,Math.abs(y)),j=Math.floor(j0),u=j0-j,[p]=P.packet(u,.048,.015);return {p,q:4*p*(1-p),j,sg:y<0?-1:1};};
 const knots=[0,.00714,.46886,.476,.524,.53114,.99286,1];
 const obs=[];
 for(let j=0;j<8;j++)for(let i=0;i<knots.length-1;i++)for(let f of [0,.5]){const y=j-4+knots[i]+f*(knots[i+1]-knots[i]);obs.push(y);push(y);}
 for(const y of [-4,4,.0001/W,.0096/W,.005/W,.5,0]){push(y);obs.push(y);}
 for(const [k,Y] of ays.y.entries()){const d=k?1:-1;for(let i=0;i<Y.length-1;i++){const h=Y[i+1]-Y[i];for(const a of [0,.004,.5,.996,1]){const y=.5+d*(Y[i]+h*a);push(y);if(a!==0&&a!==1)obs.push(y);}}}
 for(const y0 of [.009594,-.00278,-.03864783125])for(const df of [-3e-8,0,3e-8]){const y=(y0+df)/W;push(y);obs.push(y);}
 for(const y of request.ys){const v=y/W;push(v);obs.push(v);}
 const edges=[...ticks.values()].sort((a,b)=>a-b),sampleSet=new Set([.005/W,...request.ys.map(y=>y/W)].map(id));
 const absc=P.gauss(ng),gauss=absc[0].map(x=>(1+x)/2),ws=absc[1].map(x=>x/2);
 const pp=gauss.map((_,i)=>{let p=[1],d=1;for(let j=0;j<ng;j++)if(j!==i){const c=Array(p.length+1).fill(0);p.forEach((v,k)=>{c[k]-=gauss[j]*v;c[k+1]+=v;});p=c;d*=gauss[i]-gauss[j];}
  return p.map((v,k)=>v/(k+1)/d);});
 function ip(i,z){let v=0;for(let k=ng-1;k>=0;k--)v=z*(v+pp[i][k]);return v;}
 const [gA,gW]=P.gauss(5),GG=gA.map(v=>(v+1)/2),WW=gW.map(v=>v/2);
 const iw=gauss.map(x=>gauss.map((_,i)=>ip(i,x)));
 const items=[],intervals=[],obsKeys=[],obsY=[];
 function item(y,w=0){const k=y>.5?1:0,side=gen.XX[k],s=Math.abs(y-.5),v=side.at(s),z=shapes(y),u=Math.abs(y)-Math.min(3,Math.floor(Math.abs(y))),nu=2*u-1;
  const bump=z.j>=2&&u>.5?16*nu*nu*(1-nu)**2:0;
  const e={...z,y,w,k,i:v.i,H:v.H,py:P.packet(u,.048,.015)[1]*z.sg/W,bi:v.bias,bump,hd:side.dir*v.d/W,bd:side.dir*v.biasD/W,bp:z.j>=2&&u>.5?64*nu*(1-nu)*(1-2*nu)*z.sg/W:0};return items.push(e)-1;}
 let left=item(edges[0]);if(sampleSet.has(id(edges[0]))){obsKeys.push(left);obsY.push(edges[0]);}
 for(let i=1;i<edges.length;i++){const l=edges[i-1],r=edges[i],h=r-l,n=gauss.map((v,j)=>item(l+h*v,ws[j]*h)),end=item(r);
  intervals.push({l:left,n,r:end,h});left=end;if(sampleSet.has(id(r))){obsKeys.push(end);obsY.push(r);}}
 const NN=items.length,NG=obsKeys.length,mapIndex=new Int32Array(NN).fill(-1);obsKeys.forEach((p,i)=>mapIndex[p]=i);
 const timed=Array.from({length:nt},(_,j)=>{const t=request.phases[j],c=(-15+391*Math.cos(t))/400,node=32*(c+203/200)/(391/200),ci=Math.max(0,Math.min(31,Math.floor(node))),v=Math.max(0,Math.min(1,node-ci));
  const cv=[0,1].map(k=>[0,1].map(r=>cs[ci][k][r].map((a,i)=>ays.y[k][i]<=2/97+2e-14?c:a+v*(cs[ci+1][k][r][i]-a))));
  return {c,t,cv,gd:[0,1].map(r=>Float64Array.from(items,it=>{const b=cv[it.k][r];return (b[it.i+1]-b[it.i])*it.hd+.0025*it.bd;})),g:[0,1].map(r=>Float64Array.from(items,it=>{const a=cv[it.k][r];return a[it.i]+(a[it.i+1]-a[it.i])*it.H+.0025*it.bi;}))};});
 const nativeTimes=Array.from({length:48},(_,i)=>{const c=Math.cos(Math.PI*i/48),s=Math.sin(Math.PI*i/48);return [c,s,-R*s,-R*c];});
 const quad=[];const [gg,ww]=P.gauss(12);for(let j=0;j<7;j++){const l=knots[j],h=knots[j+1]-l;for(let i=0;i<gg.length;i++){const p=P.packet(l+(gg[i]+1)*h/2,.048,.015)[0];quad.push([p,4*p*(1-p),ww[i]*h/2]);}}
 const bqq=quad.reduce((s,z)=>s+z[1]*z[2],0),mm2=quad.reduce((s,z)=>s+z[0]*z[0]*z[2],0),
 b2=(1+R*R)*mm2/(8*bqq),lim=.000438/(5.387*T*T);
 const generators=timed.map(row=>{
  const mass=[0,0],ints=[[0,0],[0,0]];for(let i=0;i<NN;i++){const {w,k,bump}=items[i];mass[k]+=w*bump;for(let r=0;r<2;r++)ints[k][r]+=w*row.g[r][i];}
  const adj=ints.map((p,j)=>p.map(v=>((j?1:-1)*(3*row.c/194+0.2*Math.max(0,row.c)**3+0.024*Math.max(0,-row.c)**3)-v)/mass[j]));
  const low=Float64Array.from(items,(v,i)=>row.g[0][i]+adj[v.k][0]*v.bump),
     diff=Float64Array.from(items,(v,i)=>row.g[1][i]+adj[v.k][1]*v.bump-low[i]);
  const refEnergy=8*b2*bqq,BG=[[],[]].map(()=>[[0,0,0],[0,0,0]]);
  for(let i=0;i<NN;i++){const it=items[i],lo=low[i],dd=diff[i],u=it.y,w=it.w;for(const [n,v] of [lo*lo/2,lo*dd,dd*dd/2].entries()){BG[it.k][0][n]+=w*v;BG[it.k][1][n]+=w*u*v;}}
  const ev=(z,t)=>z[0]+t*(z[1]+t*z[2]),left=BG.map(s=>Math.max(0,Math.min(1,-s[0][1]/(2*s[0][2])))),loE=BG.map((s,j)=>ev(s[0],left[j])),hiE=BG.map(s=>ev(s[0],1)),fromE=(b,x)=>Math.max(0,Math.min(1,(-b[1]+Math.sqrt(Math.max(0,b[1]*b[1]-4*b[2]*(b[0]-x))))/(2*b[2])));
  const getM=x=>{const p=fromE(BG[0][0],x),q=fromE(BG[1][0],refEnergy-x);return [ev(BG[0][1],p)+ev(BG[1][1],q),p,q];};
  let l=Math.max(loE[0],refEnergy-hiE[1]),r=Math.min(hiE[0],refEnergy-loE[1]),lg=getM(l)[0],rg=getM(r)[0];if(!(l<r&&lg*rg<0))throw Error("reference two-moment bracket "+[row.t,row.c,l,r,lg,rg]);
  for(let it=0;it<48;it++){const m=(l+r)/2;if(getM(m)[0]*lg>=0)l=m;else r=m;}
  const km=getM((l+r)/2).slice(1);
  const k0=Float64Array.from(low,(v,i)=>v+km[items[i].k]*diff[i]),dY=Float64Array.from(items,(v,i)=>b2*v.q-k0[i]**2/2);
  const Zleft=[],Yleft=[],slope=new Float64Array(NN),primitive=new Float64Array(NN);let Y=0,Z=0,avg=0;
  function get(i,y,z){return 2*y+z*k0[i];}
  slope[0]=get(0,0,0);for(const {n,r,h} of intervals){Zleft.push(Z);Yleft.push(Y);
   const w=W*h;for(let j=0;j<ng;j++){let py=Y,pz=Z;for(let k=0;k<ng;k++){py+=w*iw[j][k]*dY[n[k]];pz+=w*iw[j][k]*k0[n[k]];}slope[n[j]]=get(n[j],py,pz);avg+=h*ws[j]*slope[n[j]]/8;}
   for(let j=0;j<ng;j++){Y+=w*ws[j]*dY[n[j]];Z+=w*ws[j]*k0[n[j]];}slope[r]=get(r,Y,Z);
  }
  for(let i=0;i<NN;i++){const y=(items[i].y+4)/8;const r=Math.min(1,20*y,20*(1-y)),b=r**3*(10+r*(-15+6*r))*20/19;slope[i]-=avg*b;}
  let u=0;for(const {n,r,h} of intervals){const w=W*h;for(let j=0;j<ng;j++){let v=u;for(let k=0;k<ng;k++)v+=w*iw[j][k]*slope[n[k]];primitive[n[j]]=v;}for(let j=0;j<ng;j++)u+=w*ws[j]*slope[n[j]];primitive[r]=u;}
  if(Math.abs(u)>1e-12||Math.abs(slope[0])>1e-12||Math.abs(slope.at(-1))>1e-9)throw Error("longitudinal clamped primitive");
  function curve(y){
   const side=y>.5?1:0,obj=gen.XX[side],p=obj.at(Math.abs(y-.5)),v=shapes(y),u=Math.abs(y)-Math.min(3,Math.floor(Math.abs(y))),b=2*u-1,bump=v.j>=2&&u>.5?16*b*b*(1-b)**2:0,db=v.j>=2&&u>.5?64*b*(1-b)*(1-2*b)*v.sg/W:0;
   let f=0,dy=0;for(let j=0;j<2;j++){const C=row.cv[side][j],i=p.i,w=j?km[side]:1-km[side];
    f+=w*(C[i]+(C[i+1]-C[i])*p.H+.0025*p.bias+adj[side][j]*bump);
    dy+=w*((C[i+1]-C[i])*obj.dir*p.d/W+.0025*obj.dir*p.biasD/W+adj[side][j]*db);}
   return {v:f,dy,q:v.q};
  }
  return {slope,primitive,avg,Zleft,Yleft,curve,referenceRoots:km};
 });
function spatialData(x){
 const [a,p,pp,ppp]=amplitude(x);
 const G=Array.from({length:4},()=>new Float64Array(NN)),E=new Float64Array(NN),F=new Float64Array(NN);
 for(const cf of nativeTimes){
  const N=[0,0,0,0],D=[0,0,0,0];for(const z of cf)for(const [pp0,q,w] of quad){
   const v=T*z*pp0,si=Math.sin(a*v),co=Math.cos(a*v),n=[2*Math.sin(a*v/2)**2,v*si,v*v*co,-(v**3)*si],d=[co,-v*si,-v*v*co,v**3*si];
   for(let h=0;h<4;h++){N[h]+=w*n[h];D[h]+=w*q*d[h];}}
  const b=N[0]/D[0],ba=(N[1]-b*D[1])/D[0],baa=(N[2]-b*D[2]-2*ba*D[1])/D[0],baaa=(N[3]-b*D[3]-3*ba*D[2]-3*baa*D[1])/D[0];
  const rows=items.map(it=>{const q=it.q,v=T*cf[it.j]*it.sg*it.p,si=Math.sin(a*v),co=Math.cos(a*v),L=1+b*q,Lp=ba*q,Lpp=baa*q,Lppp=baaa*q,
    gd=Lpp-v*v*L,hd=2*Lp*v,gt=Lppp-3*Lp*v*v,ht=3*Lpp*v-L*v**3;
   return [L*co,L*si,Lp*co-L*v*si,Lp*si+L*v*co,gd*co-hd*si,gd*si+hd*co,gt*co-ht*si,gt*si+ht*co];});
  const hy=new Float64Array(NN),hay=new Float64Array(NN),ga2=new Float64Array(NN);
  function point(i,pr){const it=items[i],u=rows[i],q=it.q,L=1+b*q;
   const y=pr[0]*u[0]+pr[1]*u[1],ya=pr[2]*u[0]+pr[3]*u[1]+pr[0]*u[2]+pr[1]*u[3],yaa=pr[4]*u[0]+pr[5]*u[1]+2*(pr[2]*u[2]+pr[3]*u[3])+pr[0]*u[4]+pr[1]*u[5];
   hy[i]=y;hay[i]=ya;ga2[i]=pr[0]**2+pr[1]**2;
   const hh=p*y,hx=pp*y+p*p*ya,hxx=ppp*y+3*p*pp*ya+p**3*yaa,lx=p*ba*q,lxx=(pp*ba+p*p*baa)*q;
   G[0][i]+=(b*q*(2+b*q)+hh*hh)/48;G[1][i]+=(2*L*lx+2*hh*hx)/48;G[2][i]+=2*(lx*lx+L*lxx+hx*hx+hh*hxx)/48;
   const py=it.py,qy=4*(1-2*it.p)*py,vy=T*cf[it.j]*it.sg*py,gy0=b*qy*u[0]/L-a*vy*u[1],gy1=b*qy*u[1]/L+a*vy*u[0];
   const uy=u[2]*u[0]+u[3]*u[1]+pr[0]*gy0+pr[1]*gy1;
   G[3][i]+=(2*L*b*qy+2*hh*p*uy)/48;
  }
  const pre=[0,0,0,0,0,0];point(0,pre);for(const e of intervals){
   for(let j=0;j<ng;j++){const v=pre.slice();for(let k=0;k<ng;k++)for(let z=0;z<6;z++)v[z]+=W*e.h*iw[j][k]*rows[e.n[k]][z+2];point(e.n[j],v);}
   for(let j=0;j<ng;j++)for(let z=0;z<6;z++)pre[z]+=W*e.h*ws[j]*rows[e.n[j]][z+2];point(e.r,pre);}
  let pot=0,pota=0;function ef(i,uu,ua){const shift=pp*uu+p*p*ua;E[i]+=(shift*(shift-2)+p*p*ga2[i])/48;F[i]+=p*hy[i]*shift/48;}
  ef(0,0,0);for(const cell of intervals){for(let j=0;j<ng;j++){let u=pot,ua=pota;for(let k=0;k<ng;k++){const w=W*cell.h*iw[j][k];u+=w*hy[cell.n[k]];ua+=w*hay[cell.n[k]];}ef(cell.n[j],u,ua);}for(let k=0;k<ng;k++){const w=W*cell.h*ws[k];pot+=w*hy[cell.n[k]];pota+=w*hay[cell.n[k]];}ef(cell.r,pot,pota);}
 }
 const rho=items.map((v,i)=>{const a=Math.sqrt(1+G[0][i]),b=G[1][i]/(2*a);return [a,b,(G[2][i]-2*b*b)/(2*a)];});
 return {a,p,pp,ppp,G,rho,E,F};
}
const J=(v,x=0,xx=0)=>[v,x,xx],add=(a,b)=>a.map((v,i)=>v+b[i]),sub=(a,b)=>a.map((v,i)=>v-b[i]),mul=(a,b)=>[a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]],sc=(a,v)=>a.map(z=>z*v);
function inv(a){const v=1/a[0],d=-a[1]*v*v;return [v,d,-(a[2]*v+2*a[1]*d)*v];}
const div=(a,b)=>mul(a,inv(b));
function sqrt(a){const r=Math.sqrt(a[0]),d=a[1]/(2*r);return [r,d,(a[2]-2*d*d)/(2*r)];}
function sinc(a){
 // Eight even powers suffice for binary64 evaluation on |a|<=.0406, including the two longitudinal derivatives.
 const u=mul(a,a),coeff=[1];for(let j=1;j<=8;j++)coeff.push(-coeff[j-1]/((2*j)*(2*j+1)));
 let v=J(coeff[8]);for(let j=7;j>=0;j--)v=add(J(coeff[j]),mul(u,v));return v;
}
function physicalJets(D,time){
 const {a,p,pp,ppp,G,rho}=D,k=J(T*a,T*p,T*pp),ell=sc(mul(J(a,p,pp),J(p,pp,ppp)),-T*T),row=timed[time],c=row.c,gen0=generators[time],sn=sinc(sc(k,c)),extra=request.tensor(D.x,row.t),shellSlopes=items.map((it,i)=>add(sc(ell,gen0.slope[i]),extra(it.y*W,true)[1])),graph=shellSlopes.map(v=>sqrt(add(J(1),mul(v,v))));
 const hD=graph.map((v,i)=>div(mul(shellSlopes[i],shellSlopes[i]),add(v,J(1)))),rhoD=rho.map((v,i)=>div(J(G[0][i],G[1][i],G[2][i]),add(J(1),v))),base=[],bnode=[];
 let sum=J(0);for(const e of intervals){base.push(sum);for(let i=0;i<ng;i++)sum=add(sum,sc(hD[e.n[i]],W*e.h*ws[i]));}
 const gl=Array.from({length:2},()=>[J(0),J(0)]),mass=[J(0),J(0)];
 for(let i=0;i<NN;i++){const it=items[i],w=sc(rho[i],it.w);mass[it.k]=add(mass[it.k],sc(w,it.bump));for(let j=0;j<2;j++)gl[it.k][j]=add(gl[it.k][j],sc(w,row.g[j][i]));}
 const adj=gl.map((s,j)=>s.map(v=>div(sub(J((j?1:-1)*(3*c/194+0.2*Math.max(0,c)**3+0.024*Math.max(0,-c)**3)),v),mass[j]))),mode=[0,1].map(z=>items.map((it,i)=>mul(sn,add(J(row.g[z][i]),sc(adj[it.k][z],it.bump)))));
 const h=mode[1].map((v,i)=>sub(v,mode[0][i]));
 const Et=[J(0),J(0)];for(let i=0;i<NN;i++){const it=items[i],v=sc(sub(rhoD[i],hD[i]),it.w);Et[0]=add(Et[0],v);Et[1]=add(Et[1],sc(v,it.y));}const ey=Et.map(v=>div(v,mul(k,k)));
 const tau=gen0.referenceRoots.slice(),JJ=[0,0,0,0];let gap=100,det=0;
 for(let n=0;n<25;n++){const g=[-ey[0][0],-ey[1][0]];JJ.fill(0);for(let i=0;i<NN;i++){const it=items[i],f=mode[0][i][0]+h[i][0]*tau[it.k],co=Math.sqrt(1-(k[0]*f)**2),w=it.w*rho[i][0],v=w*f*f/(1+co),dq=w*f*h[i][0]/co;
 g[0]+=v;g[1]+=it.y*v;JJ[it.k]+=dq;JJ[it.k+2]+=it.y*dq;}gap=Math.max(...g.map(Math.abs));det=JJ[0]*JJ[3]-JJ[1]*JJ[2];if(gap<2e-13)break;
 const dx=[(-g[0]*JJ[3]+JJ[1]*g[1])/det,(JJ[2]*g[0]-JJ[0]*g[1])/det];let alpha=1;while(alpha>1e-7&&tau.some((v,j)=>v+alpha*dx[j]<-.05||v+alpha*dx[j]>1.05))alpha/=2;for(let j=0;j<2;j++)tau[j]+=alpha*dx[j];}
 if(!(det>0&&gap<2e-10&&tau.every(v=>v>0&&v<1)))throw Error("actual two-moment root "+[D.x,row.c,...tau,det,gap]);
 function residual(t){const g=ey.map(v=>sc(v,-1));for(let i=0;i<NN;i++){const it=items[i],f=add(mode[0][i],mul(t[it.k],h[i])),ks=mul(k,f),co=sqrt(sub(J(1),mul(ks,ks))),v=sc(div(mul(rho[i],mul(f,f)),add(J(1),co)),it.w);g[0]=add(g[0],v);g[1]=add(g[1],sc(v,it.y));}return g;}
 const solve=(ww,j)=>[(-ww[0][j]*JJ[3]+JJ[1]*ww[1][j])/det,(JJ[2]*ww[0][j]-JJ[0]*ww[1][j])/det],
 tx=solve(residual(tau.map(v=>J(v))),1),txx=solve(residual(tau.map((v,j)=>J(v,tx[j]))),2),t=tau.map((v,j)=>J(v,tx[j],txx[j]));
 const vr=items.map((it,i)=>mul(k,add(mode[0][i],mul(t[it.k],h[i])))),zz=vr.map((v,i)=>mul(rho[i],v)),ch=vr.map((v,i)=>sub(rhoD[i],div(mul(rho[i],mul(v,v)),add(J(1),sqrt(sub(J(1),mul(v,v)))))));
 function atY(y,details){
  let l=0,r=edges.length-1;while(r-l>1){const m=(r+l)>>1;if(W*edges[m]>y)r=m;else l=m;}const e=intervals[l],s=Math.max(0,Math.min(1,(y/W-edges[l])/e.h));let B=base[l],P=gen0.primitive[e.l];
  for(let i=0;i<ng;i++){const q=W*e.h*ip(i,s);B=add(B,sc(hD[e.n[i]],q));P+=q*gen0.slope[e.n[i]];}
  if(!details)return B[0];
  const sd=(u)=>{const m=gen0.curve(u),rr0=(u+4)/8,v=Math.min(1,20*rr0,20*(1-rr0)),H=v**3*(10+v*(-15+6*v))*20/19;
   let Z=gen0.Zleft[l],Y=gen0.Yleft[l];const ll=edges[l],du=u-ll;for(let i=0;i<GG.length;i++){const p=gen0.curve(ll+du*GG[i]),dw=W*du*WW[i];Z+=dw*p.v;Y+=dw*(b2*p.q-p.v*p.v/2);}
   const M=2*Y+Z*m.v,MM=2*b2*m.q+Z*m.dy,r8=(M/lim)**8,f=1+r8,
   H1=v===1?0:(rr0<.5?1:-1)*(20/19)*30*v*v*(1-v)**2*20/(8*W);
   return [M-gen0.avg*H,MM-gen0.avg*H1];};
  return [B,P,...sd(y/W)];
 }
 let C=J(0),Z=J(0);const out=Array(NG);
 function keep(i){const jj=mapIndex[i];if(jj<0)return;const it=items[i],y=it.y*W,T0=y+C[0];let Y=T0;for(let n=0;n<3;n++)Y=T0-atY(Y,false);
  const [B,F,S,Su]=atY(Y,true),h=extra(Y),delta=ell[0]*S+h[1][0],MxY=ell[1]*S+h[1][1],MYY=ell[0]*Su+h[2][0],jac=Math.hypot(1,delta),BxY=delta*MxY/jac,BYY=delta*MYY/jac,
  X1=(C[1]-B[1])/jac,X2=(C[2]-B[2]-2*BxY*X1-BYY*X1**2)/jac,q=vr[i][0],ro=rho[i][0],co=Math.sqrt(1-q*q),
  r_y=G[3][i]/(2*ro),q_y=k[0]*sn[0]*((1-tau[it.k])*(row.gd[0][i]+adj[it.k][0][0]*it.bp)+tau[it.k]*(row.gd[1][i]+adj[it.k][1][0]*it.bp)),
  Yy=ro*co/jac,Yxy=(ch[i][1]-(BxY+BYY*X1)*Yy)/jac,Yyy=(r_y*co-ro*q*q_y/co-BYY*Yy**2)/jac;
  const pos=[ell[0]*F+h[0][0]+xDummy,C[0]-B[0]+y,Z[0]],V=[1+ell[1]*F+h[0][1]+delta*X1,X1,Z[1]],U=[delta*Yy,Yy,zz[i][0]],
  A=[ell[2]*F+h[0][2]+2*MxY*X1+MYY*X1*X1+delta*X2,X2,Z[2]],
  M=[MxY*Yy+MYY*Yy*X1+delta*Yxy,Yxy,zz[i][1]],N=[MYY*Yy**2+delta*Yyy,Yyy,r_y*q+ro*q_y];out[jj]=[pos,V,U,A,M,N];}
 const xDummy=D.x;keep(0);for(const e of intervals){for(let j=0;j<ng;j++){const i=e.n[j],w=W*e.h*ws[j];C=add(C,sc(ch[i],w));Z=add(Z,sc(zz[i],w));}keep(e.r);}
 return {out,tau,tx,txx,closure:[C[0]-sum[0],Z[0]]};
}
return (function materialRows({spatialData,physicalJets,request,obsY,obsKeys,timed,W,T}){
 const nearest=y=>{let i=0;for(let j=1;j<obsY.length;j++)if(Math.abs(W*obsY[j]-y)<Math.abs(W*obsY[i]-y))i=j;
  if(Math.abs(W*obsY[i]-y)>6e-15)throw Error("material y lookup");return i;};
 const picks=request.ys.map(nearest),heldY=nearest(.005),native=spatialData(.111);native.x=0;
 const center=timed.map((_,j)=>physicalJets(native,j).out);
 const register=timed.map((row,j)=>({angle:T*row.c,grip:center[j][heldY][0].slice()}));
 const plateau=(x,y)=>[[x,y,0],[1,0,0],[0,1,0],[0,0,0],[0,0,0],[0,0,0]];
 function ring(x){
  if(!Number.isFinite(x)||Math.abs(x)>.42000000000000004)throw Error("outside original patch x");
  const ax=Math.abs(x),sgn=x<0?-1:1,fixed=ax>=.42,central=ax<=.111;
  let d=central?native:null;if(!fixed&&!central){d=spatialData(ax);d.x=ax;}
  const target=picks.map(i=>fixed?[1,0,1]:[1+d.E[obsKeys[i]],sgn*d.F[obsKeys[i]],1+d.G[0][obsKeys[i]]]);
  const jets=timed.map((_,j)=>{const all=fixed?null:central?center[j]:physicalJets(d,j).out,
    reg=register[j],c=Math.cos(reg.angle),s=Math.sin(reg.angle);
   return picks.map((i,k)=>{const y=request.ys[k],flat=fixed||Math.abs(y)>=4*W;
    const raw=flat?plateau(ax,y):all[i];return raw.map((v,k)=>{
     const h=(k===1||k===4)?sgn:1,a=sgn*h*(central&&k===0?ax:v[0]),b=h*v[1],d=h*v[2];
     if(!request.held)return [a,b,d];const Y=b-(k?0:reg.grip[1]),Z=d-(k?0:reg.grip[2]);
     return [a,(k?0:.005)+c*Y+s*Z,-s*Y+c*Z];});});});
  return {x,jets,target};
 }
 return {register,ring};
})({spatialData,physicalJets,request,obsY,obsKeys,timed,W,T});
}
function start(nx,nt,ng,dx,request){
 const fs=require("fs"),path=require("path"),crypto=require("crypto"),read=(n,h)=>{const s=fs.readFileSync(path.join(__dirname,n),"utf8");if(crypto.createHash("sha256").update(s).digest("hex")!==h)throw Error("different physical source "+n);return s;};
 const strip=read("3f95_strong_packet_strip.cjs","823c8d2b4bf693cb6bdcd0fa099f9dcc8aef16d692abe6d3f379baf1f7051dd1"),co=read("3f95_strong_unequal_packet_cooriented_first_moment.cjs","4973f98798a7c269d8697cd0e30d32a3aa7915dfbf43205a737113eb65fcd2c2");
 const P=Function("module","require",strip+"\nreturn {gauss,packet};")({},{}),model=Function("module","require",co.replaceAll(".275+.285*c","(3*c/194+0.2*Math.max(0,c)**3+0.024*Math.max(0,-c)**3)")+"\nreturn {materialGrid,angularWing,smoothWingFactory};")({},{});
 const L=read("3f95_r262_spatial_wing_closed_knots.cjs","248765c15e91a4345dbe94cc59a92e22af6ee6b9dcd18a1c250e1b6a83ffbee7"),
 rat=read("3f95_r262_unequal_grip_preserved_strip.cjs","8308e824f65ebc3bf832f5955208636a70de37f2440aa239c47965c46524e8b5"),
 q=Function("module","require",rat+"\nreturn q;")({},undefined),
 amp=Function("module","require",L+"\nreturn makeAmplitude;")({exports:{}},{})(q);
 return observe(P,model,amp.number,nx,nt,ng,dx,request);
}
function create(request){
 const {ys,phases,ng=5,held=false}=request;
 if(!ys.length||!phases.length)throw Error("positive material/phase counts");
 return start(1,phases.length,ng,0,{ys,phases,held,tensor:request.tensor||(()=>()=>[[0,0,0],[0,0,0],[0,0,0]])});
}
module.exports={start,create};
if(require.main===module){
 const fs=require("fs"),r=JSON.parse(fs.readFileSync(process.argv[2],"utf8")),api=create(r);
 const out={register:api.register,rings:r.xs.map(x=>api.ring(x))};
 if(!process.argv[3])throw Error("usage: node source.cjs input.json temporary-output.json");
 fs.writeFileSync(process.argv[3],JSON.stringify(out)+"\n");
}
