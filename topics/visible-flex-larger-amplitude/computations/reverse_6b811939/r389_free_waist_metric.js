'use strict';
function freeProfile(s,top,tail,edge,control){
 const u=s/top,t=(1-Math.cos(Math.PI*u))/2,d=control.length-1;
 let b=0,comb=1;for(let j=0;j<=d;j++){if(j)comb*=((d-j+1)/j);b+=Math.exp(control[j])*comb*t**j*(1-t)**(d-j);}
 const x=Math.max(0,Math.min(1,(s-top+tail)/tail)),v=x**3*(10+x*(-15+6*x));
 return -b*(1-v)+v*edge;
}
function capToWaist(API,x,amp,cfg,seed=null){
 const {n=128,j=6,nr=12,steps:requestedSteps=150,tail=.012,kedge=.25,kctrl=[],capctrl=null}=cfg,width=x[0],L=.02,top=width+L;const nodes=[0],cuts=[0,L,Math.max(L,top-tail),top];for(let t=1;t<cuts.length;t++){let span=cuts[t]-cuts[t-1],k=Math.ceil(requestedSteps*span/top);for(let i=1;i<=k;i++)nodes.push(cuts[t-1]+span*i/k);}const steps=nodes.length-1;
 if(n<16||(n&(n-1)))throw Error("angular FFT needs a power of two");if(!(width>.055&&width<.92))throw Error('width outside');const f=Array.from({length:j},(_,k)=>k?x[k]:amp),tt=new Float64Array(steps*2+1),rr=tt.slice(),uu=tt.slice();
 function K(s){return freeProfile(s,top,tail,kedge,kctrl);}
 rr[0]=.8590125446526646;for(let i=0;i<2*steps;i++){const g=Math.floor(i/2),h=(nodes[g+1]-nodes[g])/2,t=nodes[g]+(i%2)*h,a=K(t),b=K(t+h/2),c=K(t+h),r=rr[i],u=uu[i],k1=[u,-a*r],k2=[u+h*k1[1]/2,-b*(r+h*k1[0]/2)],k3=[u+h*k2[1]/2,-b*(r+h*k2[0]/2)],k4=[u+h*k3[1],-c*(r+h*k3[0])];rr[i+1]=r+h*(k1[0]+2*k2[0]+2*k3[0]+k4[0])/6;uu[i+1]=u+h*(k1[1]+2*k2[1]+2*k3[1]+k4[1])/6;tt[i]=a;}tt[2*steps]=kedge;
 const rE=rr.at(-1),pE=-uu.at(-1);if(!(rE>0&&Math.abs(pE)<.999))throw Error('radial pole');const met=API.capMetric(rE,pE,kedge,capctrl||[0,0,0]),disk=API.makeSpin(met,j,nr,1);
 let cap;if(seed)try{cap=disk.fit(f,seed)}catch(e){}if(!cap){let level=0,ss=.18,y=null;while(level<1){let a=Math.min(1,level+ss);try{cap=disk.fit(f.map(v=>a*v),y);y=cap.y;level=a;ss=Math.min(.32,1.4*ss);}catch(e){ss*=.5;if(ss<.002)throw e;}}}
 const ft=new API.FFT(n),q=Float64Array.from({length:n},(_,i)=>2*Math.PI*i/n),bd=cap.boundary(),at=(v,q,sin=false)=>v.reduce((z,b,i)=>z+b*(sin?Math.sin(2*(i+1)*q):Math.cos(2*i*q)),0);
 let world=null,gw=null;let R=q.map(u=>1/at(bd.n,u)),V=q.map((u,i)=>-at(bd.mout,u,true)*R[i]),maxC=0,minR=Infinity,peakK=0;
 const axis=[[0,0,0],[0,0,0]],axrows=[axis.map(a=>a.slice())];let Ccap=0;
 function lAxis(x,k){return cap.coeff(x).reduce((t,v,j)=>t+(k&&j%2?-v[0]:v[0]),0);}
 function advance(k,thetaRate,ds){const aa=axis[k],newth=aa[0]+(thetaRate[0]+4*thetaRate[1]+thetaRate[2])*ds/6,mid=(aa[0]+newth)/2+ds*(thetaRate[0]-thetaRate[2])/8;aa[1]+=ds*(Math.cos(aa[0])+4*Math.cos(mid)+Math.cos(newth))/6;aa[2]+=ds*(Math.sin(aa[0])+4*Math.sin(mid)+Math.sin(newth))/6;aa[0]=newth;}
 for(let u=0;u<80;u++){const a=u/80,b=(u+.5)/80,c=(u+1)/80,la=cap.metric(a),lb=cap.metric(b),lc=cap.metric(c),ds=(la+4*lb+lc)/480;for(let k=0;k<2;k++)advance(k,[lAxis(a,k)*la,lAxis(b,k)*lb,lAxis(c,k)*lc].map(z=>z/(80*ds)),ds);axrows.push(axis.map(a=>a.slice()));}
 for(let u=0;u<=24;u++){let c=cap.coeff(u/24);for(let i=0;i<=48;i++){let l=0,n0=0,m=0;for(let j=0;j<c.length;j++){l+=c[j][0]*Math.cos(j*Math.PI*i/48);n0+=c[j][2]*Math.cos(j*Math.PI*i/48);m+=c[j][1]*Math.sin(j*Math.PI*i/48);}Ccap=Math.max(Ccap,Math.abs((l+n0)/2)+Math.hypot((l-n0)/2,m));}}
 const rings=[];if(cfg.world){gw=API.rayWorld(cap,n,cfg.capSteps||80);world=gw.rim.map(a=>a.slice());}
 function deriv(z,r,u,K){const [R,V]=z,qr=ft.op(R,1),qv=ft.op(V,1),a=R.map((x,i)=>(V[i]*qr[i]-x*qv[i]+u*x*(1-V[i]**2-K*x*x))/r),b=R.map((x,i)=>(V[i]*qv[i]+K*x*qr[i]-u*V[i]*(1+V[i]**2+K*x*x))/r);return [ft.op(a,0,true),ft.op(b,0,true)];}
 function wrate(Z,B,K){return Z.map((v,i)=>{const R=B[0][i],V=B[1][i],m=-V/R,l=K*R+V**2/R,k=new Float64Array(12);for(let g=0;g<3;g++){k[g]=v[g+3];k[g+3]=l*v[g+9];k[g+6]=m*v[g+9];k[g+9]=-l*v[g+3]-m*v[g+6];}return k;});}
 const add=(a,b,h)=>a.map((v,i)=>v.map((k,u)=>k+h*b[i][u]));let Y=[R,V];if(cfg.world)rings.push({s:top,r:rE,R:R.slice(),V:V.slice(),K:kedge,Z:world.map(a=>a.slice())});
 for(let i=steps;i>0;i--){const dt=nodes[i]-nodes[i-1],d=-dt,kk=2*i,a=deriv(Y,rr[kk],uu[kk],tt[kk]),b=deriv(add(Y,a,d/2),rr[kk-1],uu[kk-1],tt[kk-1]),c=deriv(add(Y,b,d/2),rr[kk-1],uu[kk-1],tt[kk-1]),e=deriv(add(Y,c,d),rr[kk-2],uu[kk-2],tt[kk-2]);if(cfg.world){const B2=add(Y,a,d/2),B3=add(Y,b,d/2),B4=add(Y,c,d),wa=wrate(world,Y,tt[kk]),wb=wrate(add(world,wa,dt/2),B2,tt[kk-1]),wc=wrate(add(world,wb,dt/2),B3,tt[kk-1]),wd=wrate(add(world,wc,dt),B4,tt[kk-2]);for(let u=0;u<n;u++)for(let g=0;g<12;g++)world[u][g]+=dt*(wa[u][g]+2*wb[u][g]+2*wc[u][g]+wd[u][g])/6;}
 const oldL=[0,n/4].map(k=>tt[kk]*Y[0][k]+Y[1][k]**2/Y[0][k]);for(let k=0;k<2;k++)for(let u=0;u<n;u++)Y[k][u]+=d*(a[k][u]+2*b[k][u]+2*c[k][u]+e[k][u])/6;
   for(let k=0;k<2;k++){let qi=k?n/4:0,l2=tt[kk-2]*Y[0][qi]+Y[1][qi]**2/Y[0][qi];advance(k,[oldL[k],(oldL[k]+l2)/2,l2],dt);}axrows.push(axis.map(a=>a.slice()));
   if(i%5===0||i===1){for(let k=0;k<n;k++){const n0=1/Y[0][k],m=Y[1][k]*n0,l=(tt[kk-2]+m*m)/n0;maxC=Math.max(maxC,Math.abs((l+n0)/2)+Math.hypot((l-n0)/2,m));minR=Math.min(minR,Y[0][k]);}if(!(minR>.025&&maxC<35))throw Error('lost positive hoop or curvature');}if(cfg.world&&(i%Math.max(1,Math.floor(steps/120))===0||i===1))rings.push({s:nodes[i-1],r:rr[kk-2],R:Y[0].slice(),V:Y[1].slice(),K:tt[kk-2],Z:world.map(a=>a.slice())});}
 R=Y[0];V=Y[1];const NN=R.map(z=>1/z),mm=V.map((z,i)=>z/R[i]),res=API.spectra(mm,q,j,true).slice(1),turn=rr[0]*NN.reduce((a,b)=>a+b)/n,theta=ft.op(NN.map(z=>rr[0]*z-turn),-1).map((v,i)=>v+q[i]),P=ft.op(theta.map(v=>-rr[0]*Math.sin(v)),-1),Q=ft.op(theta.map(v=>rr[0]*Math.cos(v)),-1);
 const plane=(axis[0][2]+axis[1][2])/2,diam=2*Math.max(...axrows.flat().map(a=>Math.hypot(a[1],a[2]-plane))),mark=Math.max(...axrows.map(row=>Math.hypot(row[0][1]-row[1][1],Math.abs(row[0][2]-plane)-Math.abs(row[1][2]-plane))));const audit=cfg.world?worldAudit(API,cap,gw,rings,cfg):null;return {audit,axis:{diam,mark,ratio:mark/diam,Ccap,CD:diam*Math.max(maxC,Ccap),plane,def:[axis[0][0]-Math.PI/2,axis[1][0]-Math.PI/2,axis[0][2]-axis[1][2]]},x:x.slice(),res,fullM:Math.max(...mm.map(Math.abs)),turn,projectedGap:Math.abs(P[0]-Q[n/4]),maxC,minR,rE,pE,K:kedge,seed:Array.from(cap.y),capDef:cap.defect};
}
function fitWaist(API,state,amp,cfg){
 let x=state.x.slice(),v=capToWaist(API,x,amp,cfg,state.seed),damp=.00005;const hist=[Math.hypot(...v.res)];for(let it=0;it<(cfg.its||15)&&hist.at(-1)>1e-8;it++){
 const J=[],k=x.length,eps=2e-5;
 for(let a=0;a<k;a++){let xp=x.slice();xp[a]+=eps;let yy=capToWaist(API,xp,amp,cfg,v.seed);J.push(yy.res.map((c,i)=>(c-v.res[i])/eps));}
 const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);let ok=false;
 for(let ls=0;ls<7&&!ok;ls++){let g=J.map((a,i)=>J.map((b,j)=>dot(a,b)+(i===j?damp**2:0))),step=API.solveLinear(g,J.map(a=>-dot(a,v.res))),r=Math.max(1,...step.map((z,i)=>Math.abs(z)/(i?.24:.09)));
 for(let h of [1,.5,.25,.125,.0625]){let xx=x.map((z,i)=>z+h*step[i]/r);try{let vv=capToWaist(API,xx,amp,cfg,v.seed),merit=Math.hypot(...vv.res);if(merit<hist.at(-1)){x=xx;v=vv;hist.push(merit);ok=true;damp=Math.max(1e-6,damp*.5);break;}}catch(e){}}if(!ok)damp=Math.max(.0003,damp*5);}if(!ok)break;}
 return {...v,hist};}

function worldAudit(API,cap,gw,rings,cfg){
 const end=rings[0],wa=rings.at(-1),Q=wa.Z.length,ft=new API.FFT(Q),plane=wa.Z.reduce((t,v)=>t+v[2],0)/Q,hw=cfg.weld??.07,hc=cfg.capWeld??.02,ps=[[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]],ang=Float64Array.from({length:Q},(_,i)=>2*Math.PI*i/Q);
 function field(r){return r.R.map((v,i)=>r.K*v+r.V[i]**2/v);}
 const lw=field(wa),le=field(end),lc=cap.coeff(1),delta=ang.map((u,i)=>lc.reduce((a,b,j)=>a+b[0]*Math.cos(2*j*u),0)-le[i]),weld=[0,0,0],G=[0,0],C=[0,0],support=[Infinity,Infinity];let D=2*Math.abs(plane),mark=0,mAt=null,minArea=Infinity;
 function poly(c,t,k){let y=0;for(let i=k;i<c.length;i++){let v=c[i];for(let j=0;j<k;j++)v*=i-j;y+=v*t**(i-k);}return y;}
 function audit(r,Z,l,part,loc,cw=null,ce=null){
  let P=Array.from({length:3},(_,g)=>Float64Array.from(Z,v=>v[g]-(g===2?plane:0))),U=Array.from({length:3},(_,g)=>Float64Array.from(Z,v=>v[3+g])),SS=Array.from({length:3},(_,g)=>Float64Array.from(Z,(v,i)=>l[i]*v[9+g]));
  if(cw!==null){for(let i=0;i<Q;i++){const d=[[0,0,plane-wa.Z[i][2]],[-wa.Z[i][3],-wa.Z[i][4],0],[0,0,-lw[i]*wa.Z[i][11]]];for(let k=0;k<3;k++){weld[k]=Math.max(weld[k],Math.hypot(...d[k]));for(let j=0;j<3;j++)for(let g=0;g<3;g++)[P,U,SS][j][g][i]+=hw**(k-j)*poly(ps[k],cw,j)*d[k][g];}}}
  if(ce!==null){for(let j=0;j<3;j++)for(let g=0;g<3;g++)for(let i=0;i<Q;i++)[P,U,SS][j][g][i]+=hc**(2-j)*poly([0,0,.5,-1.5,1.5,-.5],ce,j)*delta[i]*end.Z[i][9+g];}
  const T=P.map(v=>ft.op(v,1).map(w=>w/r)),TT=P.map(v=>ft.op(ft.op(v,1),1).map(w=>w/r**2)),UT=U.map(v=>ft.op(v,1).map(w=>w/r));
  for(let i=0;i<Q;i++){const nn=[U[1][i]*T[2][i]-U[2][i]*T[1][i],U[2][i]*T[0][i]-U[0][i]*T[2][i],U[0][i]*T[1][i]-U[1][i]*T[0][i]],z=Math.hypot(...nn);let a=0,b=0,d=0,ll=0,mm=0,n=0,sp=0;for(let k=0;k<3;k++){a+=U[k][i]**2;b+=U[k][i]*T[k][i];d+=T[k][i]**2;ll+=nn[k]*SS[k][i]/z;mm+=nn[k]*UT[k][i]/z;n+=nn[k]*TT[k][i]/z;sp-=nn[k]*P[k][i]/z;}const ar=a*d-b*b,tr=(d*ll+a*n-2*b*mm)/ar,det=(ll*n-mm*mm)/ar;minArea=Math.min(minArea,ar);support[part]=Math.min(support[part],sp);C[part]=Math.max(C[part],Math.abs(tr/2)+Math.sqrt(Math.max(0,tr*tr/4-det)));G[part]=Math.max(G[part],Math.abs((a+d-2)/2)+Math.hypot((a-d)/2,b));D=Math.max(D,2*Math.hypot(P[0][i],P[1][i],P[2][i]));let j=(i+Q/4)%Q,err=Math.sqrt(Math.max(0,P[0][i]**2+P[1][i]**2+P[0][j]**2+P[1][j]**2-2*Math.abs(P[0][i]*P[1][j]-P[1][i]*P[0][j]))+(Math.abs(P[2][i])-Math.abs(P[2][j]))**2);if(err>mark){mark=err;mAt=[part,loc,i];}}}
 const nc=cfg.capSteps||80,xr=[];for(let i=1;i<=nc;i++)if(i%Math.max(1,Math.floor(nc/18))===0||i===nc)xr.push(i/nc);
 gw.rings.forEach((Z,k)=>{const x=xr[k],cs=cap.coeff(x),l=ang.map(q=>cs.reduce((s,v,u)=>s+v[0]*Math.cos(2*u*q),0));audit(cap.metric(x)*x,Z,l,0,x);});
 for(const rg of rings){let cw=hw>0&&rg.s<hw?1-rg.s/hw:null,ce=hc>0&&end.s-rg.s<hc?(end.s-rg.s)/hc:null;audit(rg.r,rg.Z,field(rg),1,rg.s,cw,ce);}
 return {D,mark,mAt,ratio:mark/D,G,C,CD:D*Math.max(...C),support,minArea,waistJetCorrection:weld,capJetCorrection:Math.max(...delta.map(Math.abs)),plane};
}

module.exports={capToWaist,fitWaist,worldAudit};
