'use strict';

// Every stored ring contains position and its two t-derivatives. A continuous
// finite cap uses exact quintic interpolation of these literal ring jets.
// The observer below measures actual angular derivatives of the position.
const {dsolve}=require('./3f95_strong_smyth_darboux_cap.cjs');
const {ellgeom}=require('./3f95_strong_oblate_mouth.cjs');

const D3H=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]];
function poly(c,t,d){let a=0;for(let i=d;i<c.length;i++){let v=c[i];for(let j=0;j<d;j++)v*=i-j;a+=v*t**(i-d);}return a;}

function smoothCheb(t,J){let f=t**3*(1-t)**3*64,f1=192*t*t*(1-t)**2*(1-2*t),f2=384*t*(1-t)*(1-5*t+5*t*t),a=1,ad=0,add=0,pre=0,pred=0,predd=0,g=[];
 for(let j=0;j<J;j++){g.push([f*a,f1*a+f*ad,f2*a+2*f1*ad+f*add]);let x=2*t-1,b=j?2*x*a-pre:x,d=j?4*a+2*x*ad-pred:2,dd=j?8*ad+2*x*add-predd:0;pre=a;pred=ad;predd=add;a=b;ad=d;add=dd;}return g;}

function diskSpectrum(rings,geometry,modes){
 const nr=rings.length-1,nu=rings[0].length-1,out=[];
 for(let j=0;j<=nr;j++){const t=geometry.recordNodes?geometry.recordNodes[j]:j/nr,g=ellgeom(t,geometry),a=g.ae,
 cs=Array.from({length:modes+1},()=>Array.from({length:3},()=>[0,0,0]));
 for(let i=0;i<=nu;i++){const y=rings[j][i],u=i*Math.PI/(3*nu);
   for(let m=0;m<=modes;m++){const k=3*m,w=(m===0||m===nu?1:2)*(i===0||i===nu?.5:1)/nu,co=Math.cos(k*u)*w,si=(i===0||i===nu?0:Math.sin(k*u)*w);
    for(let c=0;c<3;c++){const z=c===1?si:co;
     cs[m][c][0]+=z*y[c];cs[m][c][1]+=z*a*y[c+3];
     cs[m][c][2]+=z*(a*a*y[12]*y[c+9]+a*g.l*y[c+3]);}}}
  if(j===0){for(const mode of cs)for(const row of mode)row.fill(0);const z=rings[0][0];cs[0][2][0]=z[2];cs[0][0][1]=a;cs[0][2][2]=a*a*z[12];}
  out.push(cs);
 }return out;
}

function localized(t,nb,cut){if(t<=cut)return Array.from({length:nb},()=>[0,0,0]);const w=1-cut;return smoothCheb((t-cut)/w,nb).map(r=>[r[0],r[1]/w,r[2]/w**2]);}
function overlayCapData(sp,state){const {nb,nm,x,cut=0}=state,nc=3*nm+2;
 return sp.map((row,i)=>{const t=i/(sp.length-1),b=localized(t,nb,cut);return row.map((mode,m)=>mode.map((v,c)=>v.map((u,d)=>{if(m>nm||!m&&c===1)return u;
 const col=m?3*m-1+c:c===0?0:1;for(let j=0;j<nb;j++)u+=b[j][d]*x[j*nc+col];return u;})));});}
function fullDiskSamples(ch,sp,d,width,radial,U,nb,nm,prepare=true,cut=0){
 const nr=sp.length-1,g1=ellgeom(1,d),a=g1.ae,md=Math.max(sp[0].length-1,(ch.length-2)/3),nc=3*nm+2,n=nb*nc;
 const delta=Array.from({length:md+1},(_,m)=>Array.from({length:3},(_,c)=>(sp[nr][m]?.[c]||[0,0,0]).map(x=>-x)));
 for(const {f:k,comp:c,c:v} of ch){const b=delta[k/3][c];b[0]+=v[0];b[1]-=a*v[1];b[2]+=a*a*v[2]-g1.l*a*v[1];}
 const widths=Array.isArray(width)?width:[width,width,width],rows=[];
 for(const j of radial){const t=j/nr,g=ellgeom(t,d),b=localized(t,nb,cut),h=Array.from({length:3},(_,r)=>[0,1,2].map(k=>{const w=widths[k],v=(t-1+w)/w;return v>0?poly(D3H[k+3],Math.min(1,v),r)*w**(k-r):0;}));
 const coeff=Array.from({length:md+1},(_,m)=>Array.from({length:3},(_,c)=>[0,1,2].map(r=>(sp[j][m]?.[c]?.[r]||0)+h[r].reduce((z,v,k)=>z+v*delta[m][c][k],0))));
 for(const u of U){const q=new Float64Array(18),A=prepare?new Float64Array(18*n):null,fac=[];
  for(let m=0;m<=md;m++){const k=3*m,co=Math.cos(k*u),si=Math.sin(k*u);
   for(let c=0;c<3;c++){if(!m&&c===1)continue;const b0=c===1?si:co,b1=c===1?k*co:-k*si,b2=-k*k*b0,rv=coeff[m][c],
     z=(m?3*m-1+c:c===0?0:1),angular=[[c,b0,b1,b2]];
    if(c===0){angular[0][3]-=b0;angular.push([1,0,b0,2*b1]);}
    if(c===1){angular[0][3]-=b0;angular.push([0,0,-b0,-2*b1]);}
    for(const [cc,p,u1,u2] of angular){for(const [j0,j1] of [[0,0],[1,1],[3,2]])q[3*j0+cc]+=rv[j1]*p;q[6+cc]+=rv[0]*u1;q[12+cc]+=rv[1]*u1;q[15+cc]+=rv[0]*u2;
    if(A&&m<=nm)for(let l=0;l<nb;l++){const col=l*nc+z,R=b[l];
       A[cc*n+col]+=R[0]*p;A[(3+cc)*n+col]+=R[1]*p;A[(6+cc)*n+col]+=R[0]*u1;
       A[(9+cc)*n+col]+=R[2]*p;A[(12+cc)*n+col]+=R[1]*u1;A[(15+cc)*n+col]+=R[0]*u2;}}}}
   rows.push({q,A,t,u,ae:g.ae,B:g.B});
 }}return {rows,n,nb,nm,nc};
}
function capFieldMeasure(model,x,normal=false,settings={}){
 const {rows,n}=model,H=normal?new Float64Array(n*n):null,b=normal?new Float64Array(n):null,all=[],{
 peakWeight=10,power=5,bend=.00023,soft=7.8}=settings;let worst=0,kmax=0,mins=10,far=0,mix=0,location=null,locK=null,rms=0;
 const dot=(q,i,j)=>q[i]*q[j]+q[i+1]*q[j+1]+q[i+2]*q[j+2];
 for(const row of rows){const {A,t,u,ae,B}=row,q=Float64Array.from(row.q);
   if(A&&x.length)for(let k=0;k<18;k++)for(let i=0;i<n;i++)q[k]+=A[k*n+i]*x[i];
   const E=dot(q,3,3),F=dot(q,3,6),G=dot(q,6,6),det=E*G-F*F,ar=Math.sqrt(det),
    N=[(q[4]*q[8]-q[5]*q[7])/ar,(q[5]*q[6]-q[3]*q[8])/ar,(q[3]*q[7]-q[4]*q[6])/ar],
    nx=i=>N[0]*q[i]+N[1]*q[i+1]+N[2]*q[i+2],l=nx(9),m=nx(12),v=nx(15),u1=1/Math.sqrt(E),v2=Math.sqrt(E)/ar,u2=-F/E*v2,
    L=l*u1*u1,M=u1*(l*u2+m*v2),S=l*u2*u2+2*m*u2*v2+v*v2*v2,ang=.5*Math.atan2(2*M,L-S),disc=Math.hypot((L-S)*.5,M),ev=[(L+S)*.5+disc,(L+S)*.5-disc],
    e=E/ae**2-1,g=G/B**2-1,f=F/(ae*B),r=Math.abs(e+g)/2+Math.hypot(.5*(e-g),f),km=Math.max(...ev.map(Math.abs)),
    z=q[2]-.78,la=z<0?0:z<.02?z*z/.04:z-.01,sp=q[0]*N[0]+q[1]*N[1]+la*N[2];
   if(r>worst){worst=r;location=[t,u];}if(km>kmax){kmax=km;locK=[t,u];}
   mins=Math.min(mins,sp);far=Math.max(far,Math.hypot(q[0],q[1],q[2]));mix=Math.max(mix,Math.hypot(Math.hypot(q[0],q[1])+2.197,q[2]+.233));rms+=r*r;
   if(!normal)continue;const J=Array.from({length:5},()=>new Float64Array(n)),val=[e,Math.SQRT2*f,g,0,0],weights=[1,1,1,bend*bend,bend*bend];
   for(let i=0;i<n;i++){for(let c=0;c<3;c++){const av=A[(3+c)*n+i],au=A[(6+c)*n+i];J[0][i]+=2*q[3+c]*av/ae**2;
    J[1][i]+=Math.SQRT2*(q[3+c]*au+q[6+c]*av)/(ae*B);J[2][i]+=2*q[6+c]*au/B**2;}}
   for(let a=0;a<2;a++){const co=a?-Math.sin(ang):Math.cos(ang),si=a?Math.cos(ang):Math.sin(ang),wv=u1*co+u2*si,wu=v2*si,
    hv=[0,1,2].map(c=>wv*wv*q[9+c]+2*wv*wu*q[12+c]+wu*wu*q[15+c]),h1=hv.reduce((s,v,c)=>s+v*q[3+c],0),h2=hv.reduce((s,v,c)=>s+v*q[6+c],0),
    y1=(G*h1-F*h2)/det,y2=(E*h2-F*h1)/det,lambda=ev[a];
    if(Math.abs(lambda)>soft){val[3+a]=lambda-Math.sign(lambda)*soft;weights[3+a]=(.006)**2;}
    for(let i=0;i<n;i++)for(let c=0;c<3;c++){const av=A[(3+c)*n+i],au=A[(6+c)*n+i],dns=wv*wv*A[(9+c)*n+i]+2*wv*wu*A[(12+c)*n+i]+wu*wu*A[(15+c)*n+i];
     J[a+3][i]+=N[c]*(dns-y1*av-y2*au)-2*lambda*(wv*q[3+c]+wu*q[6+c])*(wv*av+wu*au);}}
   all.push({r,J,val,weights});
 }
 if(normal){for(let j=0;j<all.length;j++){const a=all[j],co=a.r/Math.max(worst,1e-15),sw=.15+peakWeight*co**power;
    for(let d=0;d<5;d++){const w=(d<3?sw:1)*a.weights[d];if(d<3&&co<.17&&j%4)continue;
      for(let i=0;i<n;i++){const c=a.J[d][i]*w;b[i]-=c*a.val[d];for(let k=0;k<=i;k++)H[i*n+k]+=c*a.J[d][k];}}}}
 return {peak:worst,rms:Math.sqrt(rms/rows.length),K:kmax,W:mins,norm:far,mixed:mix,location,locK,H,b};
}
function capCloseOptimize(ch,sp,d,width,nb,nm,previous=null,steps=18,bend=.00025,cut=0){
 const R=sp.length-1,nr=Math.max(2*nb+8,19),nu=Math.max(3*nm+10,25),
 tt=Array.from(new Set(Array.from({length:nr},(_,i)=>Math.max(1,Math.round(R*(cut+(1-cut)*(i+.47)/nr)))).concat(cut?[R,R-1,R-2,Math.round(.33*R),Math.round(.58*R)]:[R,R-1,R-2]))),
 vv=Array.from(new Set(Array.from({length:nr+9},(_,i)=>Math.max(1,Math.round(R*(cut+(1-cut)*(i+.11)/(nr+9))))).concat(cut?[R,R-1,R-3,Math.round(.36*R),Math.round(.62*R)]:[R,R-1,R-3]))),
 uu=Array.from({length:nu},(_,i)=>Math.PI*(i+.5)/(3*nu)),ww=[0,...Array.from({length:nu+13},(_,i)=>Math.PI*(i+.21)/(3*(nu+13))),Math.PI/3],
 train=fullDiskSamples(ch,sp,d,width,tt,uu,nb,nm,true,cut),test=fullDiskSamples(ch,sp,d,width,vv,ww,nb,nm,true,cut),n=train.n,x0=Array(n).fill(0);
 if(previous)for(let j=0;j<Math.min(previous.nb,nb);j++)for(let i=0;i<Math.min(previous.nm*3+2,train.nc);i++)x0[j*train.nc+i]=previous.x[j*(3*previous.nm+2)+i];
 let x=x0,his=[],zero=capFieldMeasure(test,x);
 for(let step=0;step<steps;step++){const pw=[2,5,12,22,35,55,85][step%7],tr=capFieldMeasure(train,x,true,{power:pw,bend,peakWeight:22}),v=capFieldMeasure(test,x),old=Math.max(v.peak,tr.peak),dx=dsolve(tr.H,tr.b,.000008);
   let best=null;for(let a of [1,.5,.25,.125,.05,.02]){const q=x.map((w,i)=>w+a*dx[i]),v=capFieldMeasure(test,q),p=capFieldMeasure(train,q),val=Math.max(v.peak,p.peak);
     if(val<old*.999995&&Math.max(v.K,p.K)<8.72&&Math.min(v.W,p.W)>.15&&(!best||val<best.val))best={q,val,K:Math.max(v.K,p.K)};}
   if(best){x=best.q;his.push([best.val,best.K]);}
 }
 let end=capFieldMeasure(test,x);delete end.H;delete end.b;delete zero.H;delete zero.b;
 return {x,nb,nm,his,zero,end,cut};
}
function common(ch,sp,d,width){
 const R=sp.length-1,t=Array.from({length:R},(_,i)=>i+1),
 u=Array.from({length:131},(_,i)=>Math.PI*i/(3*130));
 const rows=fullDiskSamples(ch,sp,d,width,t,u,0,0,false);
 const v=capFieldMeasure(rows,[]);delete v.H;delete v.b;
 return {...v,radialKnots:R,angles:u.length,polarPoint:'separately anchored regular two-jet'};
}
module.exports={D3H,poly,diskSpectrum,overlayCapData,capCloseOptimize,common,fullDiskSamples,capFieldMeasure};
