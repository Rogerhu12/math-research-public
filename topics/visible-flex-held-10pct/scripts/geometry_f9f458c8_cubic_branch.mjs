function turn(t,eta=.05){
  const z=Math.min(t,1-t);const p=z<=eta?(z**4/(4*eta**2)-z**5/(10*eta**3))/(1-eta):
      (z*z/2-eta*z/2+.15*eta*eta)/(1-eta);
  const f=z<=eta?(z**3/eta**2-z**4/(2*eta**3))/(1-eta):(z-eta/2)/(1-eta);
  return t<=.5?[f,p]:[1-f,t-.5+p];
}
function meridianStages(cfg,delta) {
  const ratio=s=>{const [n,d=1]=s.split('/').map(Number);return n/d;};
  let stages;if(cfg.ramp_law==='flat'){
    const ep=cfg.ramp,tu=delta/(cfg.vu*(1-ep)),td=delta/(cfg.vd*(1-ep));
    stages=[[0,cfg.vu,ep*tu],[cfg.vu,cfg.vu,(1-2*ep)*tu],[cfg.vu,0,ep*tu],
      [0,-cfg.vd,ep*td],[-cfg.vd,-cfg.vd,(1-2*ep)*td],[-cfg.vd,0,ep*td]];
  }else stages=[...cfg.multistage_flat.up,...cfg.multistage_flat.down].map(z=>[ratio(z[0]),ratio(z[1]),ratio(z[2])*delta/.06]);
  let s=0,a=1;const out=stages.map(([u,v,L])=>{const row={s,a,u,v,L};s+=L;a+=L*(u+v)/2;return row;});
  return {rows:out,end:s,finalRadius:a};
}
function profile(stage,t){const [W,P]=turn(Math.min(1,Math.max(0,t)));return [stage.a+stage.L*(stage.u*t+(stage.v-stage.u)*P),stage.u+(stage.v-stage.u)*W];}

function realBridge(cut,profiles=64){
  const w=cut.backgroundSlope,ps=cut.backgroundSecond/(1+w*w)**1.5,pt=Math.atan2(1,w),peak=pt+.2*(Math.PI/2-pt),eps=peak-pt,L1=1.5*peak/4,L3=2*eps/(-ps);
  const N=profiles,x=new Float64Array(N),weights=new Float64Array(N);
  for(let i=0;i<N/2;i++){let z=Math.cos(Math.PI*(i+.75)/(N+.5)),deriv=0;
    for(let k=0;k<10;k++){let p=1,p0=0;for(let n=1;n<=N;n++){const next=((2*n-1)*z*p-(n-1)*p0)/n;p0=p;p=next;}
      deriv=N*(z*p-p0)/(z*z-1);const dz=p/deriv;z-=dz;if(Math.abs(dz)<1e-16)break;}
    x[i]=(1-z)/2;x[N-1-i]=(1+z)/2;weights[i]=weights[N-1-i]=1/((1-z*z)*deriv*deriv);}
  function ang(t,j){return j===0?peak*(3*t*t-2*t**3):peak-eps*t*t;}
  function integral(t,j){let r=0;for(let i=0;i<N;i++)r+=weights[i]*Math.sin(ang(t*x[i],j));return t*r;}
  const d1=L1*integral(1,0),d3=L3*integral(1,2),L2=(1-cut.radius-d1-d3)/Math.sin(peak);
  const A=1-d1-L2*Math.sin(peak),L=L1+L2+L3;
  function at(s){if(s<=L1){const t=Math.max(0,s/L1);return [1-L1*integral(t,0),-Math.sin(ang(t,0))];}
    if(s<=L1+L2)return [1-d1-(s-L1)*Math.sin(peak),-Math.sin(peak)];
    const t=Math.max(0,Math.min(1,(s-L1-L2)/L3));return [A-L3*integral(t,2),-Math.sin(ang(t,2))];}
  return {at,L,L1,L2,L3,peak};
}

function linearPhysicalPieces(delta,slow,cut){
  const curve=meridianStages(slow,delta),bridge=realBridge(cut),F=[];
  for(const row of curve.rows){
    function stageAt(s){const t=Math.max(0,Math.min(1,(s-row.s)/row.L)),[a,v]=profile(row,t),z=Math.min(t,1-t),t0=.05,xx=z/t0;
      const d=z<=t0?(3*xx*xx-2*xx**3)/(1-t0):1/(1-t0);
      return [a,v,(row.v-row.u)*d/row.L];}
    const breaks=[0,.05,.95,1].map(x=>row.s+row.L*x);
    for(let i=0;i<3;i++)F.push({lo:breaks[i],hi:breaks[i+1],at:stageAt});
  }
  function bridgeAt(s){const t=Math.min(bridge.L,Math.max(0,s-curve.end)),[a,v]=bridge.at(t);
    const p=bridge.peak,pt=Math.atan2(1,cut.backgroundSlope),eps=p-pt;let dp=0;
    if(t<=bridge.L1){const u=t/bridge.L1;dp=6*p*u*(1-u)/bridge.L1;}
    else if(t>bridge.L1+bridge.L2){const u=(t-bridge.L1-bridge.L2)/bridge.L3;dp=-2*eps*u/bridge.L3;}
    const b=Math.sqrt(1-v*v);return [a,v,-b*dp];}
  const old=curve.end;for(const [x,y] of [[0,bridge.L1],[bridge.L1,bridge.L1+bridge.L2],[bridge.L1+bridge.L2,bridge.L]])F.push({lo:old+x,hi:old+y,at:bridgeAt});
  return F;
}
function cubicBranch(slow,cut,D,delta,N=1600,G=.012){
  const pieces=linearPhysicalPieces(delta,slow,cut),Q=3,K=8/3,n=6,steps=pieces.map(p=>Math.max(3,Math.ceil((p.hi-p.lo)*N)));
  const nodes=[];let fw=[-cut.backgroundSlope*(cut.radius*D[0]-9)/8,1];
  const fp=(p,s,w)=>{const [a,v]=p.at(s),b=Math.sqrt(1-v*v),df=(-8*v*w[0]-9*b*w[1])/a;return [df,-v*df/b];};
  const plus=(w,u,t)=>w.map((x,i)=>x+t*u[i]);
  function rk(p,s,h,w,fun){const a=fun(p,s,w),b=fun(p,s+h/2,plus(w,a,h/2)),c=fun(p,s+h/2,plus(w,b,h/2)),d=fun(p,s+h,plus(w,c,h));return w.map((v,k)=>v+h*(a[k]+2*b[k]+2*c[k]+d[k])/6);}
  for(let j=pieces.length-1;j>=0;j--){const row=pieces[j],h=(row.hi-row.lo)/steps[j],states=Array(steps[j]+1);states[steps[j]]=fw;
    for(let i=steps[j]-1;i>=0;i--){fw=rk(row,row.lo+(i+1)*h,-h,fw,fp);states[i]=fw;}nodes[j]=states;}
  const scaling=fw[0];
  function atFG(j,s){
    const p=pieces[j],stepsJ=steps[j],h=(p.hi-p.lo)/stepsJ,xi=Math.max(0,Math.min(stepsJ,(s-p.lo)/h)),i=Math.min(stepsJ-1,Math.floor(xi)),t=xi-i;
    const A=nodes[j][i],B=nodes[j][i+1],a=fp(p,p.lo+h*i,A),b=fp(p,p.lo+h*(i+1),B);
    return A.map((v,k)=>(v*(1+2*t)*(1-t)**2+B[k]*t*t*(3-2*t)+h*t*(1-t)*((1-t)*a[k]-t*b[k]))/scaling);
  }
  function forcing(j,s){
    const q=pieces[j],[a,v]=q.at(s),b=Math.sqrt(1-v*v),[f,g]=atFG(j,s),[df,dg]=fp(q,s,[f,g]);
    const A=K*f,B=3*g,P=(A*A+B*B)/(4*a),dP=(A*K*df+B*3*dg)/(2*a)-v*P/a;
    const SS=(df*df*(1-1/9)+dg*dg)/2,S0=(df*df*(1+1/9)+dg*dg)/2;
    return {a,v,b,f,g,df,dg,P,dP,SS,S:dP-(v*P+3*(A*df+B*dg))/a,dH:(v*dP-S0/2)/b};
  }
  let w=[K*K/4,0,1,0,0],storage=[];
  function quad(j,s,w){const b=forcing(j,s),{a,v}=b;const dr=(-35*v*w[0]-36*b.b*w[1])/a+b.S,hr=(-35*v*w[2]-36*b.b*w[3])/a;
    return [dr,(-v*dr-b.SS/2)/b.b,hr,-v*hr/b.b,b.dH];}
  for(let j=0;j<pieces.length;j++){const p=pieces[j],h=(p.hi-p.lo)/steps[j],arr=[w];
    for(let i=0;i<steps[j];i++){w=rk(j,p.lo+i*h,h,w,quad);arr.push(w);}storage.push(arr);}
  const jf=pieces.length-1,end=pieces[jf].hi,dw=quad(jf,end,w),rconst=-D[1]/Math.sqrt(cut.E);
  const alpha=-(dw[1]-rconst*w[1])/(dw[3]-rconst*w[3]);
  function second(j,s){
    const p=pieces[j],size=steps[j],h=(p.hi-p.lo)/size,x=Math.max(0,Math.min(size,(s-p.lo)/h)),i=Math.min(size-1,Math.floor(x)),t=x-i;
    const left=storage[j][i],right=storage[j][i+1],dl=quad(j,p.lo+i*h,left),dr=quad(j,p.lo+(i+1)*h,right);
    const k0=(1+2*t)*(1-t)**2,k1=t*t*(3-2*t),ld=h*t*(1-t)*(1-t),rd=-h*t*t*(1-t);
    const hold=left.map((v,k)=>k0*v+k1*right[k]+ld*dl[k]+rd*dr[k]);
    const d=quad(j,s,hold);
    return [hold[0]+alpha*hold[2],hold[1]+alpha*hold[3],d[0]+alpha*d[2],d[1]+alpha*d[3],d[4]];
  }
  function force3(j,s){
    const b=forcing(j,s),[R,J,r,z,h]=second(j,s),T=(b.P-R)/6,t=(b.dP-r)/6;
    const A=K*b.f,B=3*b.g,Ad=K*b.df,Bd=3*b.dg,Z=6*R+T;
    const X=A*Z+B*6*J,dX=Ad*Z+A*(6*r+t)+Bd*6*J+B*6*z;
    const P=-X/(2*b.a),pd=-dX/(2*b.a)-P*b.v/b.a;
    const C=-b.df*Z-b.dg*6*J,E=-b.df*(R+6*T)/3-A*r-B*z,F=b.df*b.P/3+A*b.dP-B*h;
    const V=b.df*r+b.dg*z,WT=b.df*t/3;
    return {b,p:[P,-P],pd:[pd,-pd],su:[(C-E)/2+F,(C+E)/2],ss:[2*(-b.df*b.dP+b.dg*h)+V-WT,V+WT]};
  }
  function rhs3(j,s,u){
    const {b,p,pd,su,ss}=force3(j,s),d=[];
    for(let l=0;l<2;l++){
      const k=l===0?3:9,v=b.v,a=b.a,h=b.b,R=u[4*l],Z=u[4*l+1],H=u[4*l+2],J=u[4*l+3];
      const dr=(-(k*k-1)*v*R-k*k*h*Z)/a+pd[l]-v*p[l]/a+k*su[l]/a,dh=(-(k*k-1)*v*H-k*k*h*J)/a;
      d.push(dr,(-v*dr-ss[l]/2)/h,dh,-v*dh/h);
    }
    return d;
  }
  const Ccore=8*K*K/8+(6-1/6)*K*alpha/2;
  let u=[-Ccore,0,1,0,Ccore,0,1,0];
  for(let j=0;j<pieces.length;j++){const p=pieces[j],h=(p.hi-p.lo)/steps[j];
    for(let i=0;i<steps[j];i++)u=rk(j,p.lo+i*h,h,u,rhs3);
  }
  const d=rhs3(jf,end,u),L3=-D[0]/Math.sqrt(cut.E),L9=-D[2]/Math.sqrt(cut.E);
  const f3=d[1]-L3*u[1],h3=d[3]-L3*u[3],f9=d[5]-L9*u[5],h9=d[7]-L9*u[7],beta=-f9/h9;
  function lin(dt,field=false){
    const pieces2=linearPhysicalPieces(dt,slow,cut);let v=[1,0];
    for(const p of pieces2){const size=Math.max(3,Math.ceil((p.hi-p.lo)*N)),h=(p.hi-p.lo)/size;
      for(let i=0;i<size;i++)v=rk(p,p.lo+i*h,h,v,fp);
    }
    return field?v:fp(pieces2.at(-1),pieces2.at(-1).hi,v)[1]-L3*v[1];
  }
  const hd=1e-6,der=(lin(delta+hd)-lin(delta-hd))/(2*hd),base=lin(delta);
  const delta2=-(f3-beta*h3)/der;
  const via=lin(delta+hd,true),vib=lin(delta-hd,true),f1=atFG(jf,end),sf2=forcing(jf,end),sf3=force3(jf,end),[R6,J6]=second(jf,end);
  const r3=u[0]-beta*u[2]+delta2*(via[0]-vib[0])/(2*hd),g3=u[1]-beta*u[3]+delta2*(via[1]-vib[1])/(2*hd);
  // Propagate the whole affine set of ninth-mode data with J9(0)=0.
  // Its signed distance avoids subtracting two O(1e8) forward terminal values.
  function ninthLine(j,s,y){
    const ff=force3(j,s),a=ff.b.a,v=ff.b.v,b=ff.b.b,k=9,
      a11=-80*v/a,a12=-81*b/a,a21=-v*a11/b,a22=-v*a12/b,
      fR=ff.pd[1]-v*ff.p[1]/a+k*ff.su[1]/a,fZ=(-v*fR-ff.ss[1]/2)/b;
    const norm=Math.hypot(y[0],y[1]),e=y[0]/norm,f=y[1]/norm,
      g=a11*e+a12*f,h=a21*e+a22*f,W=e*g+f*h;
    return [g-W*e,h-W*f,(a11+a22-W)*y[2]+e*fZ-f*fR];
  }
  let line=[1,0,0];
  for(let j=0;j<pieces.length;j++){const p=pieces[j],h=(p.hi-p.lo)/steps[j];
    for(let i=0;i<steps[j];i++){line=rk(j,p.lo+i*h,h,line,ninthLine);const norm=Math.hypot(line[0],line[1]);line[0]/=norm;line[1]/=norm;}}
  const aa=sf2.a,vv=sf2.v,bb=sf2.b,lR=80*vv*vv/(aa*bb),lJ=81*vv/aa-L9,
    fR=sf3.pd[1]-vv*sf3.p[1]/aa+9*sf3.su[1]/aa,lF=(-vv*fR-sf3.ss[1]/2)/bb,
    det=-line[1]*lJ-line[0]*lR,r9=(line[2]*lJ+line[0]*lF)/det,g9=(line[1]*lF-line[2]*lR)/det,t3=(sf3.p[0]-r3)/3,t9=(sf3.p[1]-r9)/9,t6=(sf2.P-R6)/6;
  const origin=pieces[jf].at(end),terminal=[];
  for(const gap of [.006,.012,.024]){
    const levels=[];
    for(const ord of [1,2,3]){
      const p2=ord>=2?gap*gap:0,p3=ord>=3?gap**3:0,rs=[gap*f1[0]+p3*r3,p2*R6,p3*r9],
        ts=[-gap*f1[0]/3+p3*t3,p2*t6,p3*t9],zs=[gap*f1[1]+p3*g3,p2*J6,p3*g9];
      const rows=new Float64Array(24),angleN=768;
      for(let j=0;j<angleN;j++){
        const t=2*Math.PI*j/angleN;let r=origin[0]-p2*sf2.P,tt=0,z=0,dr=0,dt=0,dz=0,ddr=0,ddt=0,ddz=0;
        for(let l=0;l<3;l++){const k=3*(l+1),C=Math.cos(k*t),S=Math.sin(k*t);
          r+=rs[l]*C;tt+=ts[l]*S;z+=zs[l]*C;dr-=k*rs[l]*S;dt+=k*ts[l]*C;dz-=k*zs[l]*S;ddr-=k*k*rs[l]*C;ddt-=k*k*ts[l]*S;ddz-=k*k*zs[l]*C;}
        const d=[dr-tt,r+dt,dz],dd=[ddr-2*dt-r,ddt+2*dr-tt,ddz],len=Math.hypot(...d),tang=d.map(x=>x/len),
          dot=tang.reduce((p,x,k)=>p+x*dd[k],0),perp=dd.map((x,k)=>x-dot*tang[k]),mag=Math.hypot(...perp),n=perp.map(x=>x/mag),
          a=-origin[1]*len*len/(origin[0]*mag),vz=a*n[2]+Math.sqrt(1-a*a)*(tang[0]*n[1]-tang[1]*n[0]);
        for(let l=0;l<24;l++)rows[l]+=2*vz*Math.cos(3*(l+1)*t)/angleN;
      }
      for(let l=0;l<3;l++)rows[l]+=D[l]*zs[l]/Math.sqrt(cut.E);
      const peak=Math.max(...rows.map(Math.abs));levels.push({order:ord,peak,peak_mode:3*(1+rows.findIndex(x=>Math.abs(x)===peak)),first_four:Array.from(rows.slice(0,4))});
    }
    terminal.push({G:gap,levels});
  }
  return {terminal,r3,g3,r9,g9,N,delta,first_ray_inlet_mismatch:fw[1]/fw[0],alpha,beta,linear_endpoint:base,
    cubic_forced_terminal_3:f3,cubic_homogeneous_terminal_3:h3,cubic_forced_terminal_9:f9,cubic_homogeneous_terminal_9:h9,
    dlinear_dphysical_delta:der,delta2:-(f3-beta*h3)/der,third_a3_G012:beta*.012**3,
    delta_G012:delta-(f3-beta*h3)/der*.012**2,delta_G024:delta-(f3-beta*h3)/der*.024**2};
}
function branchTrials(slow,cut,slopes){
  return {scope:'Finite order-three physical predictor in odd-sum gauge. No original Newton acceptance asserted.',
    true_port_sha256:'55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2',actual_D:slopes.slice(0,3),linear_root:.0749125953185946,
    levels:[800,1600,3200,6400].map(n=>cubicBranch(slow,cut,slopes,.0749125953185946,n))};
}
import fs from 'node:fs';
import {createHash} from 'node:crypto';
const [profilePath,portPath]=process.argv.slice(2);
if(!portPath)throw Error('Usage: node geometry_f9f458c8_cubic_branch.mjs R120-profile.json original-port.json');
const raw=fs.readFileSync(portPath);
if(createHash('sha256').update(raw).digest('hex')!=='55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2')throw Error('Different input port');
const cfgBytes=fs.readFileSync(profilePath);
if(createHash('sha1').update('blob '+cfgBytes.length+'\0').update(cfgBytes).digest('hex')!=='4a09fe12cb6dbfd080d65b6bc8ff21d48067d717')throw Error('Expected exact R120 slow36 profile');
const cfg=JSON.parse(cfgBytes),port=JSON.parse(raw);
console.log(JSON.stringify(branchTrials(cfg,port.cut,port.linearSlope),null,2));
