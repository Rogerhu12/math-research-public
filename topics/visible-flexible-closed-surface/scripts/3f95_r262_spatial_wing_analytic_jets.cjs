"use strict";
// Numerical quadrature of the 48 source phases with analytic derivatives through all implicit roots.
// Positive nx evaluates P, Px, Py, Pxx, Pxy, Pyy. nx=0 checks those formulas against differences.
function observe(P,model,amplitude,nx=13,nt=9,ng=4,dx=1e-5) {
 const W=.0097,T=.0406,R=.673,S=64,Q=2**30,ays=model.materialGrid(S),gen=model.smoothWingFactory(P,ays,model.angularWing,{order:5});
 const cs=Array.from({length:33},(_,i)=>gen.templates(-1+i/16).map(t=>t.map(v=>v.map(c=>Math.round(c*Q)/Q))));
 if(ng<3||nt<2||nx<0)throw Error("need at least three quadrature points and two phases");
 const ticks=new Map(),id=y=>Math.round(y*1e13),push=y=>ticks.set(id(y),y);push(-4);push(4);push(-3.6);push(3.6);
 const shapes=y=>{const j0=Math.min(3.999999999999,Math.abs(y)),j=Math.floor(j0),u=j0-j,[p]=P.packet(u,.048,.015);return {p,q:4*p*(1-p),j,sg:y<0?-1:1};};
 const knots=[0,.00714,.46886,.476,.524,.53114,.99286,1];
 const obs=[];
 for(let j=0;j<8;j++)for(let i=0;i<knots.length-1;i++)for(let f of [0,.5]){const y=j-4+knots[i]+f*(knots[i+1]-knots[i]);obs.push(y);push(y);}
 for(const y of [-4,4,.0001/W,.0096/W,.005/W,.5,0]){push(y);obs.push(y);}
 for(const [k,Y] of ays.y.entries()){const d=k?1:-1;for(let i=0;i<Y.length-1;i++){const h=Y[i+1]-Y[i];for(const a of [0,.004,.5,.996,1]){const y=.5+d*(Y[i]+h*a);push(y);if(a!==0&&a!==1)obs.push(y);}}}
 for(const y0 of [.009594,-.00278,-.03864783125])for(const df of [-3e-8,0,3e-8]){const y=(y0+df)/W;push(y);obs.push(y);}
 const edges=[...ticks.values()].sort((a,b)=>a-b),sampleSet=new Set(obs.map(id));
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
 const timed=Array.from({length:nt},(_,j)=>{const t=Math.PI*j/(nt-1),c=Math.cos(t),ci=Math.min(31,Math.floor((c+1)*16)),v=(c+1)*16-ci;
  const cv=[0,1].map(k=>[0,1].map(r=>cs[ci][k][r].map((a,i)=>a+v*(cs[ci+1][k][r][i]-a))));
  return {c,t,cv,gd:[0,1].map(r=>Float64Array.from(items,it=>{const b=cv[it.k][r];return (b[it.i+1]-b[it.i])*it.hd+.0025*it.bd;})),g:[0,1].map(r=>Float64Array.from(items,it=>{const a=cv[it.k][r];return a[it.i]+(a[it.i+1]-a[it.i])*it.H+.0025*it.bi;}))};});
 const nativeTimes=Array.from({length:48},(_,i)=>{const c=Math.cos(Math.PI*i/48),s=Math.sin(Math.PI*i/48);return [c,s,-R*s,-R*c];});
 const quad=[];const [gg,ww]=P.gauss(12);for(let j=0;j<7;j++){const l=knots[j],h=knots[j+1]-l;for(let i=0;i<gg.length;i++){const p=P.packet(l+(gg[i]+1)*h/2,.048,.015)[0];quad.push([p,4*p*(1-p),ww[i]*h/2]);}}
 const bqq=quad.reduce((s,z)=>s+z[1]*z[2],0),mm2=quad.reduce((s,z)=>s+z[0]*z[0]*z[2],0),
 b2=(1+R*R)*mm2/(8*bqq),lim=.000438/(5.387*T*T);
 const generators=timed.map(row=>{
  const mass=[0,0],ints=[[0,0],[0,0]];for(let i=0;i<NN;i++){const {w,k,bump}=items[i];mass[k]+=w*bump;for(let r=0;r<2;r++)ints[k][r]+=w*row.g[r][i];}
  const adj=ints.map((p,j)=>p.map(v=>((j?1:-1)*3*row.c/194-v)/mass[j]));
  const low=Float64Array.from(items,(v,i)=>row.g[0][i]+adj[v.k][0]*v.bump),
     diff=Float64Array.from(items,(v,i)=>row.g[1][i]+adj[v.k][1]*v.bump-low[i]);
  let lo=0,hi=1;for(let z=0;z<48;z++){const mid=(hi+lo)/2;let v=0;for(let i=0;i<NN;i++)v+=items[i].w*(low[i]+mid*diff[i])**2/2;if(v<8*b2*bqq)lo=mid;else hi=mid;}
  const tau=(lo+hi)/2,k0=Float64Array.from(low,(v,i)=>v+tau*diff[i]),dY=Float64Array.from(items,(v,i)=>b2*v.q-k0[i]**2/2);
  const Zleft=[],Yleft=[],slope=new Float64Array(NN),primitive=new Float64Array(NN);let Y=0,Z=0,avg=0;
  function get(i,y,z){const d=2*y+z*k0[i];return d/(1+(d/lim)**8)**.125;}
  slope[0]=get(0,0,0);for(const {n,r,h} of intervals){Zleft.push(Z);Yleft.push(Y);
   const w=W*h;for(let j=0;j<ng;j++){let py=Y,pz=Z;for(let k=0;k<ng;k++){py+=w*iw[j][k]*dY[n[k]];pz+=w*iw[j][k]*k0[n[k]];}slope[n[j]]=get(n[j],py,pz);avg+=h*ws[j]*slope[n[j]]/8;}
   for(let j=0;j<ng;j++){Y+=w*ws[j]*dY[n[j]];Z+=w*ws[j]*k0[n[j]];}slope[r]=get(r,Y,Z);
  }
  for(let i=0;i<NN;i++){const y=(items[i].y+4)/8;const r=Math.min(1,20*y,20*(1-y)),b=r**3*(10+r*(-15+6*r))*20/19;slope[i]-=avg*b;}
  let u=0;for(const {n,r,h} of intervals){const w=W*h;for(let j=0;j<ng;j++){let v=u;for(let k=0;k<ng;k++)v+=w*iw[j][k]*slope[n[k]];primitive[n[j]]=v;}for(let j=0;j<ng;j++)u+=w*ws[j]*slope[n[j]];primitive[r]=u;}
  if(Math.abs(u)>1e-12||Math.abs(slope[0])>1e-12||Math.abs(slope.at(-1))>1e-9)throw Error("longitudinal clamped primitive");
  function curve(y){
   const side=y>.5?1:0,obj=gen.XX[side],p=obj.at(Math.abs(y-.5)),v=shapes(y),u=Math.abs(y)-Math.min(3,Math.floor(Math.abs(y))),b=2*u-1,bump=v.j>=2&&u>.5?16*b*b*(1-b)**2:0,db=v.j>=2&&u>.5?64*b*(1-b)*(1-2*b)*v.sg/W:0;
   let f=0,dy=0;for(let j=0;j<2;j++){const C=row.cv[side][j],i=p.i,w=j?tau:1-tau;
    f+=w*(C[i]+(C[i+1]-C[i])*p.H+.0025*p.bias+adj[side][j]*bump);
    dy+=w*((C[i+1]-C[i])*obj.dir*p.d/W+.0025*obj.dir*p.biasD/W+adj[side][j]*db);}
   return {v:f,dy,q:v.q};
  }
  return {slope,primitive,avg,Zleft,Yleft,curve};
 });
function spatialData(x){
 const [a,p,pp]=amplitude(x),s=(x-.111)/.309;
 const K=[0,.04,.46,.54,.96,1],j=s<.04?0:s<.46?1:s<.54?2:s<.96?3:4,u=s-K[j];
 const raw3=[3750*u-93750*u*u,0,-1875*u+23437.5*u*u,0,3750*u-93750*u*u][j];
 let C=[0,0,0,0,.027022,.047825,.118370,.177575,.258455,.157497,.140732,0,0,0,0],tt=[...Array(8).fill(0),...Array.from({length:7},(_,i)=>(i+1)/8),...Array(8).fill(1)],deg=7;
 for(let i=0;i<3;i++){C=C.slice(1).map((v,j)=>(v-C[j])*deg/(tt[j+deg+1]-tt[j+1]));tt=tt.slice(1,-1);deg--;}
 const j0=tt.findIndex(y=>y>s)-1,cp=C.slice(j0-deg,j0+1);for(let r=1;r<=deg;r++)for(let i=deg;i>=r;i--){const k=j0-deg+i,w=(s-tt[k])/(tt[k+deg+1-r]-tt[k]);cp[i]=(1-w)*cp[i-1]+w*cp[i];}
 const ppp=(-raw3/(2877/12500)+cp[deg])/.309**3;
 const G=Array.from({length:4},()=>new Float64Array(NN));
 for(const cf of nativeTimes){
  const N=[0,0,0,0],D=[0,0,0,0];for(const z of cf)for(const [pp0,q,w] of quad){
   const v=T*z*pp0,si=Math.sin(a*v),co=Math.cos(a*v),n=[2*Math.sin(a*v/2)**2,v*si,v*v*co,-(v**3)*si],d=[co,-v*si,-v*v*co,v**3*si];
   for(let h=0;h<4;h++){N[h]+=w*n[h];D[h]+=w*q*d[h];}}
  const b=N[0]/D[0],ba=(N[1]-b*D[1])/D[0],baa=(N[2]-b*D[2]-2*ba*D[1])/D[0],baaa=(N[3]-b*D[3]-3*ba*D[2]-3*baa*D[1])/D[0];
  const rows=items.map(it=>{const q=it.q,v=T*cf[it.j]*it.sg*it.p,si=Math.sin(a*v),co=Math.cos(a*v),L=1+b*q,Lp=ba*q,Lpp=baa*q,Lppp=baaa*q,
    gd=Lpp-v*v*L,hd=2*Lp*v,gt=Lppp-3*Lp*v*v,ht=3*Lpp*v-L*v**3;
   return [L*co,L*si,Lp*co-L*v*si,Lp*si+L*v*co,gd*co-hd*si,gd*si+hd*co,gt*co-ht*si,gt*si+ht*co];});
  function point(i,pr){const it=items[i],u=rows[i],q=it.q,L=1+b*q;
   const y=pr[0]*u[0]+pr[1]*u[1],ya=pr[2]*u[0]+pr[3]*u[1]+pr[0]*u[2]+pr[1]*u[3],yaa=pr[4]*u[0]+pr[5]*u[1]+2*(pr[2]*u[2]+pr[3]*u[3])+pr[0]*u[4]+pr[1]*u[5];
   const hh=p*y,hx=pp*y+p*p*ya,hxx=ppp*y+3*p*pp*ya+p**3*yaa,lx=p*ba*q,lxx=(pp*ba+p*p*baa)*q;
   G[0][i]+=(b*q*(2+b*q)+hh*hh)/48;G[1][i]+=(2*L*lx+2*hh*hx)/48;G[2][i]+=2*(lx*lx+L*lxx+hx*hx+hh*hxx)/48;
   const py=it.py,qy=4*(1-2*it.p)*py,vy=T*cf[it.j]*it.sg*py,gy0=b*qy*u[0]/L-a*vy*u[1],gy1=b*qy*u[1]/L+a*vy*u[0];
   const uy=u[2]*u[0]+u[3]*u[1]+pr[0]*gy0+pr[1]*gy1;
   G[3][i]+=(2*L*b*qy+2*hh*p*uy)/48;
  }
  const pre=[0,0,0,0,0,0];point(0,pre);for(const e of intervals){
   for(let j=0;j<ng;j++){const v=pre.slice();for(let k=0;k<ng;k++)for(let z=0;z<6;z++)v[z]+=W*e.h*iw[j][k]*rows[e.n[k]][z+2];point(e.n[j],v);}
   for(let j=0;j<ng;j++)for(let z=0;z<6;z++)pre[z]+=W*e.h*ws[j]*rows[e.n[j]][z+2];point(e.r,pre);}
 }
 const rho=items.map((v,i)=>{const a=Math.sqrt(1+G[0][i]),b=G[1][i]/(2*a);return [a,b,(G[2][i]-2*b*b)/(2*a)];});
 return {a,p,pp,ppp,G,rho};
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
 const {a,p,pp,ppp,G,rho}=D,k=J(T*a,T*p,T*pp),ell=sc(mul(J(a,p,pp),J(p,pp,ppp)),-T*T),row=timed[time],c=row.c,gen0=generators[time],sn=sinc(sc(k,c)),graph=items.map((_,i)=>sqrt(add(J(1),mul(sc(ell,gen0.slope[i]),sc(ell,gen0.slope[i])))));
 const hD=graph.map((v,i)=>div(mul(sc(ell,gen0.slope[i]),sc(ell,gen0.slope[i])),add(v,J(1)))),rhoD=rho.map((v,i)=>div(J(G[0][i],G[1][i],G[2][i]),add(J(1),v))),base=[],bnode=[];
 let sum=J(0);for(const e of intervals){base.push(sum);for(let i=0;i<ng;i++)sum=add(sum,sc(hD[e.n[i]],W*e.h*ws[i]));}
 const gl=Array.from({length:2},()=>[J(0),J(0)]),mass=[J(0),J(0)];
 for(let i=0;i<NN;i++){const it=items[i],w=sc(rho[i],it.w);mass[it.k]=add(mass[it.k],sc(w,it.bump));for(let j=0;j<2;j++)gl[it.k][j]=add(gl[it.k][j],sc(w,row.g[j][i]));}
 const adj=gl.map((s,j)=>s.map(v=>div(sub(J((j?1:-1)*3*c/194),v),mass[j]))),mode=[0,1].map(z=>items.map((it,i)=>mul(sn,add(J(row.g[z][i]),sc(adj[it.k][z],it.bump)))));
 const h=mode[1].map((v,i)=>sub(v,mode[0][i]));
 const E=items.reduce((s,it,i)=>add(s,sc(rhoD[i],it.w)),sc(sum,-1/W)),ey=div(E,mul(k,k));let lo=0,hi=1,tau=.5,gap=0,slope=0;
 for(let j=0;j<50;j++){let m=0;slope=0;for(let i=0;i<NN;i++){const it=items[i],v=mode[0][i][0]+h[i][0]*tau,r=Math.sqrt(1-(k[0]*v)**2);m+=it.w*rho[i][0]*v*v/(1+r);slope+=it.w*rho[i][0]*v*h[i][0]/r;}
  gap=m-ey[0];if(Math.abs(gap)<2e-14)break;if(gap<0)lo=tau;else hi=tau;let next=tau-gap/slope;tau=next>lo&&next<hi?next:(lo+hi)/2;}
 if(Math.abs(gap)>2e-11||slope<=0)throw Error("physical implicit value");
 function residual(t){let sum=sc(ey,-1);for(let i=0;i<NN;i++){const v=add(mode[0][i],mul(t,h[i])),s=mul(k,v),co=sqrt(sub(J(1),mul(s,s)));sum=add(sum,sc(div(mul(rho[i],mul(v,v)),add(J(1),co)),items[i].w));}return sum;}
 const tx=-residual(J(tau))[1]/slope,txx=-residual(J(tau,tx))[2]/slope,t=J(tau,tx,txx);
 const vr=items.map((it,i)=>mul(k,add(mode[0][i],mul(t,h[i])))),zz=vr.map((v,i)=>mul(rho[i],v)),ch=vr.map((v,i)=>sub(rhoD[i],div(mul(rho[i],mul(v,v)),add(J(1),sqrt(sub(J(1),mul(v,v)))))));
 function atY(y,details){
  let l=0,r=edges.length-1;while(r-l>1){const m=(r+l)>>1;if(W*edges[m]>y)r=m;else l=m;}const e=intervals[l],s=Math.max(0,Math.min(1,(y/W-edges[l])/e.h));let B=base[l],P=gen0.primitive[e.l];
  for(let i=0;i<ng;i++){const q=W*e.h*ip(i,s);B=add(B,sc(hD[e.n[i]],q));P+=q*gen0.slope[e.n[i]];}
  if(!details)return B[0];
  const sd=(u)=>{const m=gen0.curve(u),rr0=(u+4)/8,v=Math.min(1,20*rr0,20*(1-rr0)),H=v**3*(10+v*(-15+6*v))*20/19;
   let Z=gen0.Zleft[l],Y=gen0.Yleft[l];const ll=edges[l],du=u-ll;for(let i=0;i<GG.length;i++){const p=gen0.curve(ll+du*GG[i]),dw=W*du*WW[i];Z+=dw*p.v;Y+=dw*(b2*p.q-p.v*p.v/2);}
   const M=2*Y+Z*m.v,MM=2*b2*m.q+Z*m.dy,r8=(M/lim)**8,f=1+r8,
   H1=v===1?0:(rr0<.5?1:-1)*(20/19)*30*v*v*(1-v)**2*20/(8*W);
   return [M/f**.125-gen0.avg*H,MM/f**1.125-gen0.avg*H1];};
  return [B,P,...sd(y/W)];
 }
 let C=J(0),Z=J(0);const out=Array(NG);
 function keep(i){const jj=mapIndex[i];if(jj<0)return;const it=items[i],y=it.y*W,T0=y+C[0];let Y=T0;for(let n=0;n<3;n++)Y=T0-atY(Y,false);
  const [B,F,S,Su]=atY(Y,true),delta=ell[0]*S,jac=Math.hypot(1,delta),BxY=ell[0]*ell[1]*S*S/jac,BYY=ell[0]**2*S*Su/jac,
  X1=(C[1]-B[1])/jac,X2=(C[2]-B[2]-2*BxY*X1-BYY*X1**2)/jac,q=vr[i][0],ro=rho[i][0],co=Math.sqrt(1-q*q),
  r_y=G[3][i]/(2*ro),q_y=k[0]*sn[0]*((1-tau)*(row.gd[0][i]+adj[it.k][0][0]*it.bp)+tau*(row.gd[1][i]+adj[it.k][1][0]*it.bp)),
  Yy=ro*co/jac,Yxy=(ch[i][1]-(BxY+BYY*X1)*Yy)/jac,Yyy=(r_y*co-ro*q*q_y/co-BYY*Yy**2)/jac;
  const pos=[ell[0]*F+xDummy,C[0]-B[0]+y,Z[0]],V=[1+ell[1]*F+delta*X1,X1,Z[1]],U=[delta*Yy,Yy,zz[i][0]],
  A=[ell[2]*F+2*ell[1]*S*X1+ell[0]*Su*X1*X1+delta*X2,X2,Z[2]],
  M=[ell[1]*S*Yy+ell[0]*Su*Yy*X1+delta*Yxy,Yxy,zz[i][1]],N=[ell[0]*Su*Yy**2+delta*Yyy,Yyy,r_y*q+ro*q_y];out[jj]=[pos,V,U,A,M,N];}
 const xDummy=D.x;keep(0);for(const e of intervals){for(let j=0;j<ng;j++){const i=e.n[j],w=W*e.h*ws[j];C=add(C,sc(ch[i],w));Z=add(Z,sc(zz[i],w));}keep(e.r);}
 return {out,tau,tx,txx,closure:[C[0]-sum[0],Z[0]]};
}
let top=0,site=[],maxSlope=[0,0],maxClose=0,jetCheck=null,extreme=[0,0,0],minUp=100,minSupport=100,supportSite=null;
 const dot=(v,w)=>v.reduce((s,x,i)=>s+x*w[i],0),cross=(v,w)=>[v[1]*w[2]-v[2]*w[1],v[2]*w[0]-v[0]*w[2],v[0]*w[1]-v[1]*w[0]];
 function fixture(){
  const dx=1e-5,dy=3e-8,out=[],near=y=>{let b=0;for(let i=1;i<NG;i++)if(Math.abs(obsY[i]*W-y)<Math.abs(obsY[b]*W-y))b=i;return b;};
  for(const x of [.1682,.252]){const d=[-dx,0,dx].map(z=>{const v=spatialData(x+z);v.x=x+z;return v;});
   for(const j of [...new Set([0,Math.floor(nt/2)])]){const V=d.map(v=>physicalJets(v,j).out);
    for(const y of [.009594,-.00278]){const [l,i,r]=[-dy,0,dy].map(z=>near(y+z)),m=V[1][i],diff=(h,k,dir,step)=>Math.max(...[0,1,2].map(n=>Math.abs((dir===0?(V[2][i][h][n]-V[0][i][h][n]):(V[1][r][h][n]-V[1][l][h][n]))/(2*step)-m[k][n])));
     const bounds=[diff(0,1,0,dx),diff(0,2,1,dy),diff(1,3,0,dx),diff(2,4,0,dx),diff(1,4,1,dy),diff(2,5,1,dy)];out.push([x,y,timed[j].t,bounds]);
    }
   }
  }return out;
 }
 if(nx===0){const comparisons=fixture();for(const v of comparisons)if(v[3].some(z=>!Number.isFinite(z)||z>2e-7))throw Error("physical two-jet finite-difference check");return comparisons;}
 for(let ix=0;ix<nx;ix++){const x=.111+.309*(ix+.37)/nx,d=spatialData(x);d.x=x;
  for(let j=0;j<nt;j++){const r=physicalJets(d,j);maxClose=Math.max(maxClose,...r.closure.map(Math.abs));
   for(let i=0;i<NG;i++){const [P,V,U,A,B,C]=r.out[i],N=cross(V,U),ar=Math.hypot(...N),e=dot(V,V),f=dot(V,U),g=dot(U,U),D=g-f*f/e,l=dot(A,N)/ar,m=dot(B,N)/ar,n=dot(C,N)/ar,
    aa=l/e,ab=(m-f*l/e)/Math.sqrt(e*D),bb=(n-2*f*m/e+f*f*l/e/e)/D,K=(Math.abs(aa+bb)+Math.hypot(aa-bb,2*ab))/2;
    extreme=[aa,ab,bb].map((z,k)=>Math.max(Math.abs(z),extreme[k]));maxSlope=[0,1].map(k=>Math.max(maxSlope[k],Math.abs(N[k]/N[2])));minUp=Math.min(minUp,N[2]/ar);const support=(P[0]*N[0]+P[1]*N[1]+(P[2]+.1139403461071)*N[2])/ar;if(support<minSupport){minSupport=support;supportSite=[x,W*obsY[i],timed[j].t];}
    if(K>top){top=K;site=[x,obsY[i]*W,timed[j].t,aa,ab,bb,r.tau,r.tx,r.txx];}
    if(ix===0&&j===0&&Math.abs(obsY[i]*W-.0096)<1e-14)jetCheck=[P,V,U,A,B,C];}
  }}return {nx,nt,ng,material:NG,K:top,site,maxSlope,minUp,extreme,minSupport,supportSite,maxClose,jetCheck};
 }
function start(nx,nt,ng,dx){
 const fs=require("fs"),path=require("path"),crypto=require("crypto"),read=(n,h)=>{const s=fs.readFileSync(path.join(__dirname,n),"utf8");if(crypto.createHash("sha256").update(s).digest("hex")!==h)throw Error("different physical source "+n);return s;};
 const strip=read("3f95_strong_packet_strip.cjs","823c8d2b4bf693cb6bdcd0fa099f9dcc8aef16d692abe6d3f379baf1f7051dd1"),co=read("3f95_strong_unequal_packet_cooriented_first_moment.cjs","4973f98798a7c269d8697cd0e30d32a3aa7915dfbf43205a737113eb65fcd2c2");
 const P=Function("module","require",strip+"\nreturn {gauss,packet};")({},{}),model=Function("module","require",co.replaceAll(".275+.285*c","3*c/194")+"\nreturn {materialGrid,angularWing,smoothWingFactory};")({},{});
 const four=read("3f95_strong_unequal_packet_fourth.cjs","c7e5ca068694f2c90af76240aafad37631b3d94cb85baeceb3681f0dc4489b21"),line='return Function("module","require",body+"\\nreturn fourth;")({},undefined)(core);';
 if(four.split(line).length!==2)throw Error("native taper hook");
 const core=Function("require","module","__dirname",four.replace(line,"return core;")+"\nreturn build;")(require,{},__dirname)();
 const M=Function("module","require",core+"\nreturn x=>ajet(q(BigInt(Math.round(x*1e12)),10n**12n)).map(v=>bigN(v[0]));")({},{});
 return observe(P,model,M,nx,nt,ng,dx);
}
if(typeof module!=="undefined")module.exports={start,observe};
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(start(...process.argv.slice(2).map(Number))));
