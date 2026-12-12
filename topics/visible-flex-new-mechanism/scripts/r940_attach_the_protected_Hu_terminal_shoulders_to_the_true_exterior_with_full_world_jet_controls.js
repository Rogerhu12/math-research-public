'use strict';
function makeHuExplicitTerminalChart(base, initial, options={}) {
 const m=4,alpha=Math.sqrt(base.elbow*6435/(.28*(.12*Math.PI)**8))/(m+1);
 const halfLength=.4, maxHeight=.31*alpha, exponent=2.5, radius=.270259;
 const width=options.width??.12, steps=options.steps??192, sides=options.sides??40;
 const step=width/steps;
 const site=x=>initial(base.straight+x);
 const acceleration=f=>-.5*exponent*alpha**2/maxHeight*(Math.max(0,f)/maxHeight)**(exponent-1);
 function heightTrace(s) {
  let y=maxHeight,yp=0;const n=Math.max(1,Math.ceil(Math.abs(s)*900)),ds=s/n;
  for(let i=0;i<n;i++){
   const a=acceleration(y),b=acceleration(y+ds*yp/2),c=acceleration(y+ds*(yp+ds*a/2)/2);
   const d=acceleration(y+ds*(yp+ds*b/2));
   y+=ds*(yp+2*(yp+ds*a/2)+2*(yp+ds*b/2)+yp+ds*c)/6;
   yp+=ds*(a+2*b+2*c+d)/6;
  }
  if(y<=0)throw Error('terminal trace reaches zero');
  const ypp=acceleration(y);return [y,yp,ypp,(exponent-1)*ypp*yp/y];
 }
 function depth(r) {
  const a=.07, d=.025;
  const baseDepth=x=>{const e=Math.exp(-5*x);return [e*x**5,e*(5*x**4-5*x**5),e*(20*x**3-50*x**4+25*x**5)];};
  if(r<=a)return baseDepth(r);
  const [y,dy,ddy]=baseDepth(a),w=Math.min(1,(r-a)/d);
  const slope=dy+ddy*d*(w-w*w+w**3/3);
  const value=y+dy*d*w+ddy*d*d*(w*w/2-w**3/3+w**4/12);
  return [value+slope*Math.max(0,r-a-d),slope,ddy*(1-w)**2];
 }
 // Scalar two-jets in the longitudinal material coordinate.
 const twice=(f,d,dd,x)=>[f,d*x[1],dd*x[1]**2+d*x[2]];
 const times=(x,y)=>[x[0]*y[0],x[1]*y[0]+x[0]*y[1],x[2]*y[0]+2*x[1]*y[1]+x[0]*y[2]];
 const scaled=(x,k)=>x.map(v=>v*k),sum=(a,b)=>a.map((x,i)=>x+b[i]),one=[1,0,0];
 function root(x){const z=Math.sqrt(x[0]);return twice(z,.5/z,-.25/z**3,x);}
 function inverse(x){return twice(1/x[0],-1/x[0]**2,2/x[0]**3,x);}
 function interior(row,r,trace) {
  const [y,yp,ypp,yppp]=trace,[h,hp,hpp]=depth(r),f=[y,yp,ypp],df=[yp,ypp,yppp];
  const hr=scaled(f,hp),hs=scaled(df,h),hrr=scaled(f,hpp),C2=sum(one,scaled(times(hr,hr),-1));
  const nu2=sum(C2,scaled(times(hs,hs),-1/row.J**2));
  if(nu2[0]<=0)return null;
  const C=root(C2),nu=root(nu2),thetaR=scaled(times(times(hs,hrr),inverse(times(nu,C2))),1/row.J);
  const hss=h*ypp+row.J*row.jp*hr[0],hsr=hp*yp-row.jp*hs[0]/row.J;
  const defect=Math.abs(hss*hrr[0]-hsr**2+row.J*row.jpp*nu2[0])/(row.J*nu[0]**3);
  return {thetaR,C,nu2,h,hp,hpp,hr,defect};
 }

 const store=new Map();
 function rhs(state,coord,trace){
  const row=site(coord),I=interior(row,state[0],trace);
  if(!I)throw Error('positive height projection failed');
  const v=state.slice(1,4),c=twice(Math.cos(v[0]),-Math.sin(v[0]),-Math.cos(v[0]),v);
  const s=twice(Math.sin(v[0]),Math.cos(v[0]),-Math.sin(v[0]),v);
  return scaled([1,...I.thetaR,...times(I.C,c),...times(I.C,s)],row.H);
 }
 function stepTo(state,lo,hi,trace){
  if(hi===lo)return state;
  const dt=hi-lo,mid=(lo+hi)/2,a=rhs(state,lo,trace),b=rhs(sum(state,scaled(a,dt/2)),mid,trace);
  const c=rhs(sum(state,scaled(b,dt/2)),mid,trace),d=rhs(sum(state,scaled(c,dt)),hi,trace);
  return state.map((v,i)=>v+dt*(a[i]+2*b[i]+2*c[i]+d[i])/6);
 }
 return function chart(s,z){
  if(z<0||z>width+1.e-8)throw Error('transverse chart outside extent');
  if(!store.has(s))store.set(s,{trace:heightTrace(s).map(x=>x*(options.amplitude??1)),anchors:[[0,Math.PI/2,0,0,s,1,0,0,0,0]]});
  const {trace,anchors}=store.get(s),idx=Math.floor(z/step);
  while(anchors.length<=idx){const k=anchors.length;anchors.push(stepTo(anchors[k-1],(k-1)*step,k*step,trace));}
  const X=stepTo(anchors[idx],idx*step,z,trace),row=site(z),I=interior(row,X[0],trace);
  const [f,fp,fpp]=trace,{C,h,hp,hpp,hr}=I,ct=Math.cos(X[1]),st=Math.sin(X[1]),tv=I.thetaR[0],Cr=-hr[0]*f*hpp/C[0];
  const P=[X[4],X[7],f*h],T=[X[5],X[8],fp*h],V=[C[0]*ct,C[0]*st,f*hp];
  const ss=[X[6],X[9],fpp*h],sr=[C[1]*ct-C[0]*X[2]*st,C[1]*st+C[0]*X[2]*ct,fp*hp];
  const rr=[Cr*ct-C[0]*tv*st,Cr*st+C[0]*tv*ct,f*hpp];
  return [P,T,scaled(V,row.H),ss,scaled(sr,row.H),sum(scaled(rr,row.H**2),scaled(V,row.H1))];
 };
}
function buildHuTerminalChange(base,initial,reference,gauge,options){
 const inner=.069,outer=options.outer,chart=options.customChart??makeHuExplicitTerminalChart(base,initial,{width:outer+.015,steps:Math.ceil((outer+.015)*400)});
 const cache=new Map();
 return function(v){
  if(cache.has(v))return cache.get(v);
  const side=v<=base.straight+base.bend+base.straight/2?1:-1,dist=side===1?v-base.straight:base.period-v;
  if(dist<=0||dist>=base.bend){const skip=()=>null;cache.set(v,skip);return skip;}
  const parent=reference.at(v),points=new Map();
  function change(s){
   if(points.has(s))return points.get(s);
   const g=gauge(s,v),x=side===1?g.w-base.straight:base.period-g.w;
   if(x>=outer||x<0){points.set(s,null);return null;}
   const x1=side*g.ws,x2=side*g.wv,x11=side*g.wss,x12=side*g.wsv,x22=side*g.wvv;
   const [P,T,V,U,TV,VV]=chart(s,x),R=(v,translation=false)=>[v[0],-v[2],side*(v[1]+(translation?base.straight/2:0))];
   const z=[R(P,true),R(T.map((a,j)=>a+x1*V[j])),R(V.map(a=>a*x2)),
    R(U.map((a,j)=>a+2*x1*TV[j]+x1*x1*VV[j]+x11*V[j])),
    R(TV.map((a,j)=>x2*a+x1*x2*VV[j]+x12*V[j])),
    R(VV.map((a,j)=>x2*x2*a+x22*V[j]))];
   const old=parent.at(s),d=z.map((row,i)=>row.map((a,j)=>a-old[i][j]));
   if(options.rawDifference){points.set(s,d);return d;}
   const u=Math.max(0,(x-inner)/(outer-inner)),a=1-u**3*(10-15*u+6*u*u);
   const da=-30*(u*(1-u))**2/(outer-inner),dda=-60*u*(1-u)*(1-2*u)/(outer-inner)**2;
   const ds=da*x1,dv=da*x2,ss=dda*x1*x1+da*x11,sv=dda*x1*x2+da*x12,vv=dda*x2*x2+da*x22;
   const result=d.map(row=>row.map(y=>a*y));
   for(let j=0;j<3;j++){result[1][j]+=ds*d[0][j];result[2][j]+=dv*d[0][j];
    result[3][j]+=ss*d[0][j]+2*ds*d[1][j];
    result[4][j]+=sv*d[0][j]+ds*d[2][j]+dv*d[1][j];result[5][j]+=vv*d[0][j]+2*dv*d[2][j];}
   points.set(s,result);return result;
  }
  cache.set(v,change);return change;
 };
}
function prependHuTerminalChange(t,world,effective,from=.625){
 const u=Math.max(0,Math.min(1,(t-from)/(1-from))),q=u**3*(10-15*u+6*u*u);
 if(!q)return world;
 return {at(v){const F=world.at(v),delta=effective(v);return {...F,at(s){const p=F.at(s),d=delta(s);return d?p.map((a,i)=>a.map((y,j)=>y+q*d[i][j])):p;}};}};
}
function buildHuCompressedTerminalChange(base,initial,reference,gauge,outer,compression,customChart){
 const inner=.069, raw=buildHuTerminalChange(base,initial,reference,gauge,{outer:.35,rawDifference:true,customChart}),cache=new Map();
 return function(v){
  if(cache.has(v))return cache.get(v);
  const side=v<=base.straight+base.bend+base.straight/2?1:-1,dist=side===1?v-base.straight:base.period-v;
  if(dist<=0||dist>=base.bend)return ()=>null;
  const points=new Map();
  function compute(s){
   if(points.has(s))return points.get(s);
   const g=gauge(s,v),x=side===1?g.w-base.straight:base.period-g.w;
   if(x>=outer||x<0)return null;
   const [xs,xv,xss,xsv,xvv]=[g.ws,g.wv,g.wss,g.wsv,g.wvv].map(a=>side*a);
   const u=Math.max(0,(x-inner)/compression),th=Math.tanh(u),p=x<=inner?x:inner+compression*th;
   const dp=1-th*th,ddp=-2*th*dp/compression,y=v+side*(p-x);
   const ys=side*(dp-1)*xs,yv=1+side*(dp-1)*xv;
   const yss=side*(ddp*xs*xs+(dp-1)*xss),ysv=side*(ddp*xs*xv+(dp-1)*xsv),yvv=side*(ddp*xv*xv+(dp-1)*xvv);
   const input=raw(y)(s);if(!input)throw Error('compressed profile escaped the measured core');
   const [P,T,V,U,TV,VV]=input,z=[P,T.map((b,j)=>b+ys*V[j]),V.map(b=>b*yv),
    U.map((b,j)=>b+2*ys*TV[j]+ys*ys*VV[j]+yss*V[j]),
    TV.map((b,j)=>yv*b+ys*yv*VV[j]+ysv*V[j]),VV.map((b,j)=>yv*yv*b+yvv*V[j])];
   const w=Math.max(0,(x-inner)/(outer-inner)),q=1-w**3*(10-15*w+6*w*w);
   const h=-30*(w*(1-w))**2/(outer-inner),hh=-60*w*(1-w)*(1-2*w)/(outer-inner)**2;
   const qs=h*xs,qv=h*xv,qss=hh*xs*xs+h*xss,qsv=hh*xs*xv+h*xsv,qvv=hh*xv*xv+h*xvv;
   const r=z.map(row=>row.map(value=>q*value));
   for(let j=0;j<3;j++){r[1][j]+=qs*z[0][j];r[2][j]+=qv*z[0][j];r[3][j]+=qss*z[0][j]+2*qs*z[1][j];
    r[4][j]+=qsv*z[0][j]+qs*z[2][j]+qv*z[1][j];r[5][j]+=qvv*z[0][j]+2*qv*z[2][j];}
   points.set(s,r);return r;
  }
  cache.set(v,compute);return compute;
 };
}

function huMovingSectionChart(base,initial,t){
 const k=base.elbow,turn=s=>k*(s-Math.log1p(t*Math.expm1(6*s))/6);
 const nodes=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363];
 const weights=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 const integrate=(a,b,f)=>{let ans=0;const m=(a+b)/2,h=(b-a)/2;for(let i=0;i<4;i++)ans+=weights[i]*(f(m+h*nodes[i])+f(m-h*nodes[i]));return h*ans;};
 const arcs=new Map(),heights=new Map([[0,0]]),inc=.003;
 function curve(s){if(!arcs.has(s)){
  let x=0,y=0;for(let i=0;i<4;i++){const a=s*i/4,b=s*(i+1)/4;x+=integrate(a,b,p=>Math.cos(turn(p)));y+=integrate(a,b,p=>Math.sin(turn(p)));}
  const a=turn(s),c=Math.cos(a),sn=Math.sin(a),h=k*(1-t)/(1+t*Math.expm1(6*s));arcs.set(s,{x,y,c,sn,h,dh:-6*h*(1-h/k)});
 }return arcs.get(s);}
 function zr(u){const p=initial(base.straight+u);return Math.sqrt(p.H*p.H-((1-t)*p.x1)**2);}
 function height(x){const n=Math.floor(x/inc);for(let i=heights.size;i<=n;i++)heights.set(i,heights.get(i-1)+integrate((i-1)*inc,i*inc,zr));return heights.get(n)+integrate(n*inc,x,zr);}
 function chart(s,d){
  const p=initial(base.straight+d),o=curve(s),q=(1-t)*p.x,qp=(1-t)*p.x1,qpp=(1-t)*p.x2;
  const zp=zr(d),zpp=(p.H*p.H1-qp*qpp)/zp,h=o.h,J=1-h*q;
  return [[o.x-q*o.sn,height(d),-(o.y+q*o.c)],[J*o.c,0,-J*o.sn],[-qp*o.sn,zp,-qp*o.c],
    [-o.dh*q*o.c-J*h*o.sn,0,o.dh*q*o.sn-J*h*o.c],[-h*qp*o.c,0,h*qp*o.sn],[-qpp*o.sn,zpp,-qpp*o.c]];
 }
 return {curve,chart};
}
function evaluateHuWholeProtectedOpening(base,initial,parentAt,actualGauge,clock,options){
 const stop=.8,t=Math.min(1,clock/stop),amplitude=Math.max(0,(clock-stop)/(1-stop)),parent=parentAt(t);
 if(t===0)return parent;
 const g=(s,v)=>actualGauge(s,v,t),sweep=huMovingSectionChart(base,initial,t);
 const custom=t===1?makeHuExplicitTerminalChart(base,initial,{amplitude,width:.36,steps:144}):sweep.chart;
 const change=buildHuCompressedTerminalChange(base,initial,parent,g,options.outer,options.compression,custom);
 return {at(v){
  // The closed material seam has both 0 and period as valid representatives.
  if(v===base.period)v=0;
  const incoming=parent.at(v);
  if(v>=0&&v<=base.straight){return {...incoming,at(s){const a=sweep.curve(s);return [[a.x,a.y,v-base.straight/2],[a.c,a.sn,0],[0,0,1],[-a.h*a.sn,a.h*a.c,0],[0,0,0],[0,0,0]];}};}
  const sample=change(v);return {...incoming,at(s){const p=incoming.at(s),d=sample(s);return d?p.map((row,i)=>row.map((x,j)=>x+d[i][j])):p;}};
 }};
}
function priceHuSectionAt(base,seed,field,gauge,t,radial=173,longitudinal=19){
 const vs=Array.from({length:radial},(_,i)=>base.period*(i+.30972)/radial);
 for(const q of [0,.15,.3,.46,.5,.7,.85,seed.options.cut,1])vs.push(base.straight+base.bend*q,base.period-base.bend*q);
 const foot=[],dot=(a,b)=>a.reduce((z,x,i)=>z+x*b[i],0);
 const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
 const rho=.270259;
 let metric=[0],regular=[0],ordinary=[0],pairs=0;
 for(const v of vs){const F=field.at(v);
  for(let i=0;i<longitudinal;i++){const s=-.4+.8*i/(longitudinal-1),[P,T,V,U,W,Z]=F.at(s),g=gauge(s,v,t);
   const E=dot(T,T),C=dot(T,V),G=dot(V,V),x=(E+2*g.vs*C+g.vs*g.vs*G)/(g.J*g.J)-1,y=(C+g.vs*G)*g.vz/g.J,z=G*g.vz*g.vz-1;
   const error=(Math.abs(x+z)+Math.hypot(x-z,2*y))/2;
   if(error>metric[0])metric=[error,t,s,v,g.w];
   const raw=cross(T,V),area=Math.hypot(...raw),n=raw.map(x=>x/area),a=dot(n,U),b=dot(n,W),d=dot(n,Z);
   const tr=(E*d+G*a-2*C*b)/(area*area),disc=Math.sqrt(Math.max(0,tr*tr-4*(a*d-b*b)/(area*area)));
   const focal=rho*(Math.abs(tr)+disc)/2;if(focal>regular[0])regular=[focal,t,s,v];
   foot.push([...P,...n,s,v]);
  }
 }
 for(let i=0;i<foot.length;i++)for(let j=0;j<i;j++){
  const a=foot[i],b=foot[j],x=a[0]-b[0],y=a[1]-b[1],z=a[2]-b[2],q=x*x+y*y+z*z;
  if(q<1.e-22)continue;
  const na=2*rho*Math.abs(x*a[3]+y*a[4]+z*a[5])/q,nb=2*rho*Math.abs(x*b[3]+y*b[4]+z*b[5])/q;
  if(na>ordinary[0])ordinary=[na,t,a[6],a[7],b[6],b[7]];if(nb>ordinary[0])ordinary=[nb,t,b[6],b[7],a[6],a[7]];
  pairs+=2;
 }
 return {t,metric,regular,ordinary,pairs};
}
function computeHuTransitionFieldBasis(base,gauge,s,v,bern,options){
 const inner=options.inner??.069,outer=options.extent,ns=options.ns,nv=options.nv;
 const side=v<=base.straight+base.bend+base.straight/2?1:-1,dist=side===1?v-base.straight:base.period-v;
 if(dist<=0||dist>=base.bend)return [];
 const g=gauge(s,v),d=side===1?g.w-base.straight:base.period-g.w;if(d<=inner||d>=outer)return [];
 const x1=side*g.ws,x2=side*g.wv,x11=side*g.wss,x12=side*g.wsv,x22=side*g.wvv;
 const A=bern(ns,(s+.4)/.8,.8),B=bern(nv,(d-inner)/(outer-inner),outer-inner);
 const sideSize=(ns+1)*(nv-5)*3,out=[];
 for(let i=0;i<=ns;i++)for(let j=3;j<=nv-3;j++){
  const id=(side===1?0:sideSize)+3*(i*(nv-5)+j-3),[a,as,ass]=A[i],[b,bp,bpp]=B[j];
  const row=[a*b,as*b+a*bp*x1,a*bp*x2,ass*b+2*as*bp*x1+a*(bpp*x1*x1+bp*x11),
   as*bp*x2+a*(bpp*x1*x2+bp*x12),a*(bpp*x2*x2+bp*x22)];
  out.push({id,row});
 }
 return out;
}
function fitHuTransitionWorld(base,world,gauge,bern,generic,sites,options){
 const rows=[],partials=[],K=6*(options.ns+1)*(options.nv-5);
 const radial=Array.from({length:options.radial},(_,i)=>base.period*(i+.30972)/options.radial);
 for(const u of [.02,.05,.069,.08,.1,.13,.17,.19,.22,.25,.29,.34,.4,.5,.59])radial.push(base.straight+u,base.period-u);
 for(const v of radial)for(let i=0;i<options.longitude;i++)rows.push([-.4+.8*i/(options.longitude-1),v]);
 for(const [s,v] of sites){rows.push([s,v]);for(const h of [-1,1])rows.push([Math.max(-.4,Math.min(.4,s+.019*h)),v+.008*h],[s,v+.005*h]);}
 const frames=new Map();
 for(const [s,v] of rows){
  if(!frames.has(v))frames.set(v,world.at(v));const z=frames.get(v).at(s),basis=computeHuTransitionFieldBasis(base,gauge,s,v,bern,options);
  const cols=[],id=[];for(const q of basis)for(let j=0;j<3;j++){
   const column=new Float64Array(18);for(let i=0;i<6;i++)column[3*i+j]=q.row[i];cols.push(column);id.push(q.id+j);
  }
  partials.push({z:Float64Array.from(z.flat()),cols,id,g:gauge(s,v)});
 }
 return generic(1,rows,partials,K,{steps:options.steps,ridge:.0008,cap:.09,parent:options.parent,mu:options.mu});
}
function applyHuTransitionWorld(base,old,gauge,bern,options,coeff){
 return {at(v){const previous=old.at(v);return {...previous,at(s){
  const z=previous.at(s).map(row=>row.slice()),b=computeHuTransitionFieldBasis(base,gauge,s,v,bern,options);
  for(const q of b)for(let i=0;i<6;i++)for(let j=0;j<3;j++)z[i][j]+=q.row[i]*coeff[q.id+j];
  return z;
 }};}};
}
function fitHuTransitionMinmax(t,where,partials,K,params={}){
 const ell=.270259,bankSize=55,zero=Array(K).fill(0);
 const n=where.length;function evaluateAt(i,coeff){const {z,cols,id,g}=partials[i],a=z.slice();for(let k=0;k<id.length;k++){const h=coeff[id[k]];if(!h)continue;const v=cols[k];for(let j=0;j<18;j++)a[j]+=h*v[j];}
  const x=a[4]*a[8]-a[5]*a[7],y=a[5]*a[6]-a[3]*a[8],z1=a[3]*a[7]-a[4]*a[6],D=x*x+y*y+z1*z1,r=1/Math.sqrt(D),nx=x*r,ny=y*r,nz=z1*r;
  const E=a[3]*a[3]+a[4]*a[4]+a[5]*a[5],F=a[3]*a[6]+a[4]*a[7]+a[5]*a[8],G=a[6]*a[6]+a[7]*a[7]+a[8]*a[8];
  const e=(E+2*g.vs*F+g.vs*g.vs*G)/(g.J*g.J)-1,b=(F+g.vs*G)*g.vz/g.J,h=G*g.vz*g.vz-1,dis=Math.hypot(e-h,2*b);
  const l=nx*a[9]+ny*a[10]+nz*a[11],m=nx*a[12]+ny*a[13]+nz*a[14],nn=nx*a[15]+ny*a[16]+nz*a[17],tr=(G*l+E*nn-2*F*m)/D,di=Math.sqrt(Math.max(0,tr*tr-4*(l*nn-m*m)/D));
  return [a[0],a[1],a[2],nx,ny,nz,.5*(e+h-dis),.5*(e+h+dis),.5*ell*(tr-di),.5*ell*(tr+di)];}
 const d=new Float64Array(10*n),floor=[0,1,1],mult=[.60,1,1];
 function price(c){
  const banks=[[],[],[]],max=[0,0,0];function hit(k,i,j,val){
    const a=banks[k],w=Math.abs(val);if(w>max[k])max[k]=w;
    if(a.length===bankSize&&w<=a[bankSize-1][2])return;
    let h=a.length;while(h&&a[h-1][2]<w)h--;a.splice(h,0,[i,j,w,Math.sign(val)||1]);if(a.length>bankSize)a.pop();}
  for(let i=0;i<n;i++){const p=evaluateAt(i,c);d.set(p,10*i);hit(0,i,0,p[6]);hit(0,i,1,p[7]);hit(1,i,0,p[8]);hit(1,i,1,p[9]);}
  for(let i=0;i<n;i++){const a=i*10,x=d[a],y=d[a+1],z=d[a+2],nx=d[a+3],ny=d[a+4],nz=d[a+5];
   for(let j=0;j<i;j++){const b=10*j,dx=d[b]-x,dy=d[b+1]-y,dz=d[b+2]-z,D=dx*dx+dy*dy+dz*dz;if(D<1.e-21)continue;
    const scale=2*ell/D,o=scale*(nx*dx+ny*dy+nz*dz),p=-scale*(d[b+3]*dx+d[b+4]*dy+d[b+5]*dz);
    if(banks[2].length<bankSize||Math.abs(o)>banks[2][bankSize-1][2])hit(2,i,j,o);
    if(banks[2].length<bankSize||Math.abs(p)>banks[2][bankSize-1][2])hit(2,j,i,p);}}
  const z=max.map((p,i)=>mult[i]*p-floor[i]);const value=Math.max(...z)+.12*z.reduce((s,x)=>s+Math.max(x,0),0);
  return {max,value,banks};
 }
 function signedRow(k,i,j,c){const a=evaluateAt(i,c);if(k<2)return a[6+2*k+j];const b=evaluateAt(j,c);const u=b[0]-a[0],v=b[1]-a[1],w=b[2]-a[2],D=u*u+v*v+w*w;return D<1.e-21?0:2*ell*(a[3]*u+a[4]*v+a[5]*w)/D;}

 let c=params.parent.slice(),v=price(c),init=v.max.slice(),log=[];
 const dot=(x,y)=>x.reduce((z,a,i)=>z+a*y[i],0);
 for(let iteration=0;iteration<params.steps;iteration++){
  const top=Math.max(...v.max.map((a,i)=>mult[i]*a-floor[i])),set=[];
  for(let k=0;k<3;k++)for(const [i,j,w,sign] of v.banks[k]){
   const b=mult[k]*w-floor[k]-top;
   if(b<-.30&&k!==0)continue;
   const d=new Float64Array(K),eps=1.e-5;
   for(let p=0;p<K;p++){
    if(!partials[i].id.includes(p)&&(k!==2||!partials[j].id.includes(p)))continue;
    const a=c.slice(),z=c.slice();a[p]+=eps;z[p]-=eps;d[p]=mult[k]*sign*(signedRow(k,i,j,a)-signedRow(k,i,j,z))/(2*eps);
   }
   // The fixed metric is also kept below the already attained acceptance threshold.
   set.push({d,b:k===0?Math.max(b,mult[k]*(w-init[0])-.035):b});
  }
  const peak=set.reduce((u,z)=>z.b>u.b?z:u),mu=params.mu??18;
  const mean=Float64Array.from(peak.d);let value=peak.b;
  for(let z=0;z<380;z++){
   let best=null,bestVal=-Infinity;
   for(const p of set){const t=p.b-dot(mean,p.d)/mu;if(t>bestVal){bestVal=t;best=p;}}
   let sq=0,dotd=0;
   for(let k=0;k<K;k++){const x=best.d[k]-mean[k];sq+=x*x;dotd+=mean[k]*x;}
   const gap=best.b-value-dotd/mu;if(gap<=1.e-9)break;
   const l=Math.min(1,mu*gap/(1.e-22+sq));for(let k=0;k<K;k++)mean[k]+=l*(best.d[k]-mean[k]);value+=l*(best.b-value);
  }
  const norm=Math.max(...mean.map(Math.abs)),scale=Math.min(1,mu*.09/(1.e-13+norm));
  let next=null;
  for(const a of [1,.5,.25,.125,.0625,.03125,.015625]){
   const p=c.map((x,k)=>x-a*scale*mean[k]/mu),w=price(p);
   const wt=Math.max(...w.max.map((q,i)=>mult[i]*q-floor[i]));
   if(wt<top-1.e-7&&w.max[0]<init[0]+.016&&(!next||wt<next.top))next={p,w,top:wt};
  }
  if(!next)break;c=next.p;v=next.w;log.push(v.max.slice());
 }
 return {t,c,init,last:v.max,log,sites:n};
}

function selectHuOpeningCoefficients(world, options){
 const {base,seed,initial,frame,gauge,J}=world;
 const {endControls,ns=3,nv=10,radial=97,longitude=13,extent=.62}=options;
 const sample=[0,.12,.32,.5,.65,.8,.9,1],amps=[0,.25,.5,.75,1,1.25];
 const stage=[];
 for(const clock of sample){
  const t=Math.min(1,clock/.8),fixed=(s,v)=>gauge(s,v,t);
  const original=evaluateHuWholeProtectedOpening(base,initial,frame,gauge,clock,{outer:.44,compression:.085});
  const candidates=[];
  for(const gain of (clock===0?[0]:(clock===1?[1]:amps))){
   const F=gain===0?original:applyHuTransitionWorld(base,original,fixed,J.bernsteinJets,{ns,nv,extent},endControls.map(c=>gain*c));
   const price=priceHuSectionAt(base,seed,F,gauge,t,radial,longitude);
   const score=Math.max(.75*price.metric[0],price.regular[0]-.9,price.ordinary[0]-.9);
   candidates.push({gain,score,price});
  }
  const selected=candidates.reduce((u,v)=>v.score<u.score?v:u);
  stage.push({clock,t,selected,candidates});
 }
 return stage;
}

function buildHuWholeClockCorrection(world, archive, clock) {
 const {base,seed,initial,frame,gauge,J}=world, t=Math.min(1,clock/.8);
 const root=evaluateHuWholeProtectedOpening(base,initial,frame,gauge,clock,{outer:.44,compression:.085});
 const axes=(s,v)=>gauge(s,v,t),b=J.bernsteinJets;
 const blend=u=>{u=Math.max(0,Math.min(1,u));return u*u*u*(10-15*u+6*u*u);};
 const rows=archive.moving,idx=rows.findIndex(x=>x.clock>=clock);
 if(idx<0||clock<0)throw Error('outside the opening time interval');
 const A=rows[Math.max(0,idx-1)],B=rows[idx],h=A===B?0:blend((clock-A.clock)/(B.clock-A.clock));
 const gain=(1-h)*A.selected.gain+h*B.selected.gain;
 const amplitudes=[gain,clock<=.5?blend((clock-.12)/.38):blend((.8-clock)/.3),blend((clock-.65)/.35)];
 const groups=[{options:{ns:3,nv:10,extent:.62},result:archive.minmax},archive.midPhysical,archive.wider];
 let F=root;
 for(let i=0;i<3;i++)if(amplitudes[i])F=applyHuTransitionWorld(base,F,axes,b,groups[i].options,groups[i].result.c.map(x=>x*amplitudes[i]));
 return {at:F.at,physicalTime:t,amplitudes};
}

module.exports={huMovingSectionChart,buildHuWholeClockCorrection,selectHuOpeningCoefficients,priceHuSectionAt,evaluateHuWholeProtectedOpening,makeHuExplicitTerminalChart,buildHuTerminalChange,buildHuCompressedTerminalChange,prependHuTerminalChange,computeHuTransitionFieldBasis,fitHuTransitionWorld,applyHuTransitionWorld,fitHuTransitionMinmax};
if(require.main===module){
 const fs=require('fs');
 const nominal=require('./r940_fit_both_transition_profiles_around_the_complete_exact_ruled_Hu_face.js').loadHuTransitionWorld();
 const {base,bal,open,build,seed,initial,J,G,frame,gauge,reg}=nominal;
 const generic=require('./r940_price_both_feet_on_the_full_selection_mesh_before_accepting_each_true_Hu_shoulder_correction.js').fitHuSampledWorldCoefficients;
 const fixed=(s,v)=>gauge(s,v,1),ref=frame(1);
 const adjust=buildHuCompressedTerminalChange(base,initial,ref,fixed,.44,.085),end=prependHuTerminalChange(1,ref,adjust);
 const sites=[[0,2.486329903120339],[-.06666666666666665,.3351891226370916],[0,2.513559533253038],[-.06666666666665,.1718113418408956],[.34285714285714286,1.5966787236869082]];
 const options={ns:3,nv:10,extent:.62,steps:20,radial:97,longitude:13};
 const saved=process.argv[3]&&process.argv[3]!=='--clock'?JSON.parse(fs.readFileSync(process.argv[3],'utf8')):null;
 const first=saved?saved.leastSquares:fitHuTransitionWorld(base,end,fixed,J.bernsteinJets,generic,sites,options);
 const second=saved&&saved.minmax?saved.minmax:fitHuTransitionWorld(base,end,fixed,J.bernsteinJets,fitHuTransitionMinmax,sites,{...options,steps:19,parent:first.c,mu:18});
 if(first.c.length!==120||second.c.length!==120)throw Error('wrong transition control dimension');
 const changed=applyHuTransitionWorld(base,end,fixed,J.bernsteinJets,options,second.c);
 const independent={parent:priceHuSectionAt(base,seed,end,gauge,1),changed:priceHuSectionAt(base,seed,changed,gauge,1)};
 const spots=[...sites,independent.changed.metric.slice(2,4),independent.changed.regular.slice(2,4),independent.changed.ordinary.slice(2,4),independent.changed.ordinary.slice(4,6)];
 const outerOptions={ns:3,nv:11,extent:.91,radial:109,longitude:15,steps:16,mu:10};
 const wide=saved&&saved.wider?saved.wider.result:fitHuTransitionWorld(base,changed,fixed,J.bernsteinJets,fitHuTransitionMinmax,spots,{...outerOptions,parent:Array(144).fill(0)});
 const wider={options:outerOptions,sites:spots,result:wide};
 const widened=applyHuTransitionWorld(base,changed,fixed,J.bernsteinJets,outerOptions,wide.c);
 const widerIndependent=priceHuSectionAt(base,seed,widened,gauge,1);
 const result={leastSquares:first,minmax:second,independent,wider,widerIndependent};
 if(process.argv.includes('--clock')){
  result.moving=saved?.moving??selectHuOpeningCoefficients(nominal,{endControls:second.c,radial:71,longitude:9});
  if(saved?.midPhysical){result.midPhysical=saved.midPhysical;const physical=buildHuWholeClockCorrection(nominal,result,.5);
   result.midIndependent=priceHuSectionAt(base,seed,physical,gauge,physical.physicalTime,173,19);}
 }
 if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(result));
 console.log(JSON.stringify({leastSquares:first.last,minmax:second.last}));
}
