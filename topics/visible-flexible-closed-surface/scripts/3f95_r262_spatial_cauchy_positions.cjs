'use strict';
// Complete reference and sleeve positions. The angle a labels the native initial spine.
// All numerical integrations below are diagnostics; rigorous cuff bounds are separate.
function dot(a,b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
function cross(a,b){return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];}
function combo(x,a,y,b,z,c){return [x*a[0]+y*b[0]+z*c[0],x*a[1]+y*b[1]+z*c[1],x*a[2]+y*b[2]+z*c[2]];}
const gq=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363];
const gw=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
function integrate(f,a,b){
  let out=null;
  for(let i=0;i<4;i++)for(const q of [-gq[i],gq[i]]){
    const v=f((a+b+(b-a)*q)/2);
    if(!out)out=new Float64Array(v.length);
    for(let j=0;j<v.length;j++)out[j]+=(b-a)*gw[i]*v[j]/2;
  }
  return out;
}
const PI=Math.PI, TAU=2*PI, lo=PI/2, d=.15, e=.02, zrim=.30;
function smooth(v){return v<=0?0:v>=1?1:v**3*(10-15*v+6*v*v);}
function angle(s){
 if(s>.5)return PI-angle(1-s);
 const q=s/e;
 return PI*(s<e?e*(2.5*q**4-3*q**5+q**6):s-e/2)/(1-e);
}
function meridian(s){
 const k=PI/(1-e)*smooth(Math.min(s,1-s)/e);
 const x=angle(s),cv=Math.cos(x),sv=Math.sin(x);
 let r=width,z=zrim;
 const div=[s,...[e,.5,1-e].filter(v=>s<v&&v<1),1];
 for(let j=1;j<div.length;j++){
  const p=integrate(t=>[Math.sin(angle(t)),Math.cos(angle(t))],div[j-1],div[j]);
  r-=p[0];z-=p[1];
 }
 return {r,z,rs:sv,zs:cv,rss:k*cv,zss:-k*sv};
}
const width=integrate(t=>[Math.sin(angle(t))],0,e)[0]+integrate(t=>[Math.sin(angle(t))],e,.5)[0];
function frame(x,alpha){
 const ex=[Math.cos(x),Math.sin(x),0],et=[-ex[1],ex[0],0],ez=[0,0,1];
 const b=alpha*Math.sin(2*x),bd=2*alpha*Math.cos(2*x),bdd=-4*b,bddd=-4*bd;
 const c=Math.cos(b),s=Math.sin(b),T=combo(c,et,s,ez,0,ex);
 const t=combo(-c,ex,-s*bd,et,c*bd,ez);
 const tt=combo(2*s*bd,ex,-c*(1+bd*bd)-s*bdd,et,-s*bd*bd+c*bdd,ez);
 const ttt=combo(c*(1+3*bd*bd)+3*s*bdd,ex,s*bd*(3+bd*bd)-3*c*bd*bdd-s*bddd,et,-c*bd**3-3*s*bd*bdd+c*bddd,ez);
 const K=Math.sqrt(dot(t,t)),N=t.map(v=>v/K),B=cross(T,N),h=dot(B,tt)/(K*K);
 const hp=dot(B,ttt)/(K*K)-3*h*dot(t,tt)/(K*K);return {T,N,B,K,h,hp};
}
const pa=.245,pb=.805,pc=1.295,pe=.025;
const km=integrate(x=>[15/16*(1-x*x)**2*Math.cos(pe*x)],-1,1)[0];
const pr=(Math.cos(pa)-Math.cos(pb))/Math.cos(pc);
const pp=1/(km*(Math.sin(pb)-Math.sin(pa))-pr*(1-km*Math.sin(pc))),pn=pp*pr;
function pulse(x){
 const c=Math.cos(x),v=Math.asin(Math.min(1,Math.abs(c)));
 const F=z=>{const y=(v-z)/pe;return y<=-1?0:y>=1?1:.5+15/16*(y-2*y**3/3+y**5/5);};
 return Math.sign(c)*(pp*(F(pa)-F(pb))-pn*F(pc));
}
function qcut(x){const c=Math.cos(x);return Math.sign(c)*Math.max(0,Math.abs(c)-1/32)**4;}
class ActualSpine {
 constructor(n,alpha){
  this.alpha=alpha;
  const cuts=[0,TAU];
  for(let i=1;i<n;i++)cuts.push(TAU*i/n);
  for(let j=-1;j<=3;j++)for(const sign of [-1,1]){
   for(const y of [pa-pe,pa+pe,pb-pe,pb+pe,pc-pe,pc+pe,Math.asin(1/32)])
    {const z=j*PI+sign*y;if(z>0&&z<TAU)cuts.push(z);}
  }
  this.cuts=[...new Set(cuts)].sort((a,b)=>a-b);
  let up=0,down=0;
  for(let i=1;i<this.cuts.length;i++){
   const z=integrate(v=>{const x=v+lo,la=alpha*Math.sin(2*x),c=Math.cos(x);return [pulse(x)*c*(-2*Math.sin(la/2)**2),qcut(x)*c*Math.cos(la)];},this.cuts[i-1],this.cuts[i]);up+=z[0];down+=z[1];
  }
  this.xi=up/down;
  this.table=[new Float64Array(9)];
  for(let i=1;i<this.cuts.length;i++){
   const z=integrate(v=>this.integrand(v),this.cuts[i-1],this.cuts[i]),last=this.table.at(-1);
   this.table.push(z.map((a,j)=>a+last[j]));
  }
  this.kbar=this.table.at(-1)[0]/TAU;
 }
 integrand(v){
  const x=v+lo,f=frame(x,this.alpha),p=pulse(x)-this.xi*qcut(x);
  return [f.K,f.h*f.K,p,...f.T,...f.T.map(a=>a*p)];
 }
 primitive(v){
  let l=0,r=this.cuts.length-1;while(r-l>1){const m=(l+r)>>1;if(this.cuts[m]<=v)l=m;else r=m;}
  const a=this.table[l],z=integrate(y=>this.integrand(y),this.cuts[l],v);return z.map((b,j)=>b+a[j]);
 }
 initData(a,t){
  const af=frame(a+lo,this.alpha),ap=this.primitive(a);
  const target=a+(zrim-width*ap[1])*af.h-width*ap[0];let v=a;
  if(a>0&&a<TAU) for(let i=0;i<14;i++){
   const q=this.primitive(v),f=frame(v+lo,this.alpha),p=pulse(v+lo)-this.xi*qcut(v+lo);
   const m=1+d*t*p+(zrim-width*q[1])*f.hp-width*f.K*(1+f.h*f.h);
   const change=(v+d*t*q[2]+(zrim-width*q[1])*f.h-width*q[0]-target)/m;
   v=Math.max(0,Math.min(TAU,v-change));if(Math.abs(change)<5e-15)break;
  }
  const f=frame(v+lo,this.alpha),q=this.primitive(v),Z=zrim-width*q[1];
  const p=combo(width,f.N,Z,f.B,Z*f.h,f.T).map((x,i)=>x+q[i+3]+d*t*q[i+6]+(i===1?1:0));
  const V=combo(-1,f.B,-af.h,f.T,0,f.N);
  return {p,V,a,v,af,ap};
 }
}
function actualPosition(curve,a,s,t){
 const {r,z}=meridian(s),af=frame(a+lo,curve.alpha),ap=curve.primitive(a);
 const target=a+(z-r*ap[1])*af.h-r*ap[0];
 let v=a;for(let i=0;i<15;i++){
  const q=curve.primitive(v),f=frame(v+lo,curve.alpha),p=pulse(v+lo)-curve.xi*qcut(v+lo);
  const m=1+d*t*p+(z-r*q[1])*f.hp-r*f.K*(1+f.h*f.h);
  const change=(v+d*t*q[2]+(z-r*q[1])*f.h-r*q[0]-target)/m;
  v=Math.max(0,Math.min(TAU,v-change));if(Math.abs(change)<5e-15)break;
 }
 const f=frame(v+lo,curve.alpha),q=curve.primitive(v),Z=z-r*q[1];
 return combo(r,f.N,Z,f.B,Z*f.h,f.T).map((x,i)=>x+q[i+3]+d*t*q[i+6]+(i===1?1:0));
}
function checkPositions(hist,ngrid,dt,ds,s,init,stat){
 const n=ngrid,ref=meridian(s),{r,z,rs,zs}=ref,central=hist[2];
 const V=new Float64Array(3*n),A=new Float64Array(3*n);
 for(let j=0;j<n;j++)for(let k=0;k<3;k++){
  const a=6*j+k,v=3*j+k;
  V[v]=(hist[0][a]-8*hist[1][a]+8*hist[3][a]-hist[4][a])/(12*ds);
  A[v]=(-hist[0][a]+16*hist[1][a]-30*central[a]+16*hist[3][a]-hist[4][a])/(12*ds*ds);
 }
 for(let j=0;j<n;j++){
  const {af:f,ap:q}=init[j],c=zs-rs*q[1],Z=z-r*q[1],m=1+Z*f.hp-r*f.K*(1+f.h*f.h);
  const E=rs*rs+c*c*(1+f.h*f.h),F=m*f.h*c,G=m*m,det=E*G-F*F;
  const U=[],D=[],B=[],v=V.subarray(3*j,3*j+3),a=A.subarray(3*j,3*j+3);
  for(let k=0;k<3;k++){const p=i=>central[6*((j+i+n)%n)+k],v0=i=>V[3*((j+i+n)%n)+k];
   U[k]=(-p(-3)+9*p(-2)-45*p(-1)+45*p(1)-9*p(2)+p(3))/(60*dt);
   B[k]=(-v0(-3)+9*v0(-2)-45*v0(-1)+45*v0(1)-9*v0(2)+v0(3))/(60*dt);
   D[k]=(2*(p(3)+p(-3))-27*(p(2)+p(-2))+270*(p(1)+p(-1))-490*p(0))/(180*dt*dt);
  }
  const eg=dot(v,v),fg=dot(v,U),gg=dot(U,U),dg=eg*gg-fg*fg;
  const a0=eg-E,b0=fg-F,c0=gg-G,tr=(G*a0+E*c0-2*F*b0)/det,dd=(a0*c0-b0*b0)/det;
  const gm=(Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-4*dd)))/2;
  const no=cross(U,v).map(x=>x/Math.sqrt(dg)), l=dot(no,a), mm=dot(no,B),nn=dot(no,D);
  const kg=(l*nn-mm*mm)/dg, kt=(gg*l-2*fg*mm+eg*nn)/dg;
  const kp=(Math.abs(kt)+Math.sqrt(Math.max(0,kt*kt-4*kg)))/2;
  if(kp>stat.principal){stat.principal=kp;stat.principal_at=[s,j*dt];}
  if(gm>stat.gram){stat.gram=gm;stat.gram_at=[s,j*dt];}
  stat.gaussian=Math.max(stat.gaussian,Math.abs(kg));
  if(s>.86&&s<.98&&j*dt>3*PI/2-.095&&j*dt<3*PI/2-.065)stat.local=Math.max(stat.local,gm);
 }
 stat.rows++;
}
function simulate(n,steps,t,depth,alpha=2**-19){
 const curve=new ActualSpine(n,alpha),step=TAU/n,h=-depth/steps;
 const initial=Array.from({length:n},(_,j)=>curve.initData(j*step,t));
 let field=new Float64Array(6*n);for(let j=0;j<n;j++){field.set(initial[j].p,6*j);field.set(initial[j].V,6*j+3);}
 const history=[field],independent={rows:0,gram:0,principal:0,gaussian:0,local:0};const stats={maxGram:0,maxK:0,minN:Infinity,inlet:0,localGram:0,localK:0,localMinN:Infinity};
 function eq(y,s,record){
  const met=meridian(s),out=new Float64Array(6*n),{rs,rss,zs,zss,r,z}=met;
  let max=0,local=0;
  for(let j=0;j<n;j++){
   const {af:f,ap:q}=initial[j],c=zs-rs*q[1],cs=zss-rss*q[1],Z=z-r*q[1];
   const m=1+Z*f.hp-r*f.K*(1+f.h*f.h),k2=rs*rs+c*c;
   const gs=(rs*rss+c*cs)/k2,gu=f.h*(cs-gs*c)/m;
   const kgdet=-m*f.K*c*(rs*zss-zs*rss)/k2;
   const v=[y[6*j+3],y[6*j+4],y[6*j+5]],u=[],uu=[],vu=[];
   for(let a=0;a<3;a++){
    const p=k=>y[6*((j+k+n)%n)+a],vv=k=>y[6*((j+k+n)%n)+a+3];
    u[a]=(-p(-3)+9*p(-2)-45*p(-1)+45*p(1)-9*p(2)+p(3))/(60*step);
    vu[a]=(-vv(-3)+9*vv(-2)-45*vv(-1)+45*vv(1)-9*vv(2)+vv(3))/(60*step);
    uu[a]=(2*(p(3)+p(-3))-27*(p(2)+p(-2))+270*(p(1)+p(-1))-490*p(0))/(180*step*step);
   }
   const a=cross(u,v),an=Math.sqrt(dot(a,a)),normal=a.map(x=>x/an);
   const N=dot(normal,uu),M=dot(normal,vu);
   const L=(M*M+kgdet)/N;
   if(!Number.isFinite(L)||Math.abs(L)>5e3||N<.001)throw Error('True Cauchy chart lost near '+[s,j,N,L].join(','));
   const acc=combo(gs,v,gu,u,L,normal);out.set(v,6*j);out.set(acc,6*j+3);
   if(record){
    const E=rs*rs+c*c*(1+f.h*f.h),F=m*f.h*c,G=m*m;
    const a0=dot(v,v)-E,b0=dot(v,u)-F,c0=dot(u,u)-G,det=E*G-F*F;
    const tr=(G*a0+E*c0-2*F*b0)/det,dd=(a0*c0-b0*b0)/det;
    const score=(Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-4*dd)))/2;
    max=Math.max(max,score);stats.minN=Math.min(stats.minN,N);
    const curv=(L*N-M*M)/(an*an);stats.maxK=Math.max(stats.maxK,Math.abs(curv));
    const aa=j*step-3*PI/2;
    if(aa>=-.095&&aa<=-.065){
      local=Math.max(local,score);stats.localMinN=Math.min(stats.localMinN,N);
      stats.localK=Math.max(stats.localK,Math.abs(curv));
    }
   }
  }
  return {out,max,local};
 }
 function shifted(y,z,f){return y.map((x,i)=>x+f*z[i]);}
 for(let k=0;k<steps;k++){
   const s=1+k*h,v=eq(field,s,true);if(k===0)stats.inlet=v.max;
   stats.maxGram=Math.max(stats.maxGram,v.max);stats.localGram=Math.max(stats.localGram,v.local);
   const b=eq(shifted(field,v.out,h/2),s+h/2,false).out,c=eq(shifted(field,b,h/2),s+h/2,false).out;
   const dd=eq(shifted(field,c,h),s+h,false).out;
   field=field.map((x,i)=>x+h*(v.out[i]+2*b[i]+2*c[i]+dd[i])/6);
   history.push(field);if(history.length>=5){checkPositions(history,n,step,h,s-h,initial,independent);history.shift();}
 }
 const v=eq(field,1-depth,true);stats.maxGram=Math.max(stats.maxGram,v.max);stats.localGram=Math.max(stats.localGram,v.local);
 const index=Math.round(n*(3*PI/2-.08)/TAU),oldPoint=actualPosition(curve,index*step,1-depth,t),displacement=Math.hypot(...oldPoint.map((x,i)=>x-field[6*index+i]));
 return {n,steps,t,depth,alpha,displacement,independent,xi:curve.xi,width,...stats,finalGram:v.max,finalLocal:v.local,
         observedPosition:Array.from(field.slice(6*Math.round(n*(3*PI/2-.08)/TAU),6*Math.round(n*(3*PI/2-.08)/TAU)+3))};
}
if(typeof module!=='undefined'&&typeof require!=='undefined'&&require.main===module){
 const [n='512',steps='160',t='1',depth='.14']=process.argv.slice(2);
 console.log(JSON.stringify(simulate(+n,+steps,+t,+depth)));
}
