'use strict';
// Closed D2 sphere with one full flat polar disk and a clamped arclength ellipse.
// The physical diameter is 2 max|X| by the three coordinate reflections.
// Radius and meridian weights are a fixed quarter-angle trapezoid, selected
// during design and held on the specified rule for every independent audit.
const A=1.11260912664531,B=.59420442193033,pi=Math.PI,cos=Math.cos,sin=Math.sin;
function ellipse(Q,explicit=null) {
 const L=8192,arc=[0],speed=t=>Math.hypot(B*cos(t),A*sin(t)),h=pi/(2*L);
 for(let i=0;i<L;i++)arc.push(arc[i]+h*(speed(i*h)+4*speed((i+.5)*h)+speed((i+1)*h))/6);
 const radius=2*arc[L]/pi,rows=[];
 for(let iq=0;iq<=Q;iq++){
  const q=explicit?explicit[iq]:pi*iq/(2*Q),tar=radius*q;
  let lo=0,hi=L;while(hi-lo>1){const mid=(lo+hi)>>1;if(arc[mid]<=tar)lo=mid;else hi=mid;}
  let v=(lo+(tar-arc[lo])/(arc[hi]-arc[lo]))*h;
  for(let j=0;j<2;j++){const dz=v-lo*h;v-=(arc[lo]+dz*(speed(lo*h)+4*speed((lo*h+v)/2)+speed(v))/6-tar)/speed(v);}
  const ve=speed(v),z=radius/ve,zz=-(A*A-B*B)*sin(v)*cos(v)*z*z/(ve*ve);
  rows.push([[-B*sin(v),A*cos(v)],[-B*cos(v)*z,-A*sin(v)*z],[B*sin(v)*z*z-B*cos(v)*zz,-A*cos(v)*z*z-A*sin(v)*zz]]);
 }return {radius,rows};
}
function add(a,b){return a.map((x,j)=>x+b[j]);}
function scale(a,b){return a.map(x=>x*b);}
function prod(a,b){return [a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]];}
function step(x,a,b){let t=(x-a)/(b-a),h=b-a;if(t<=0)return [0,0,0];if(t>=1)return [1,0,0];const u=1-t;
 return [t*t*t*(10+t*(-15+6*t)),30*t*t*u*u/h,60*t*u*(1-2*t)/(h*h)];}
const one=[1,0,0],zero=[0,0,0];
function baseData(Q,N,opt) {
 const E=opt.referenceWaist?opt.referenceWaist(Q,opt.pointsQ):ellipse(Q,opt.pointsQ),width=opt.width??.66,amp=opt.amp??.95,height=opt.height??1.0,core=opt.core??.012,end=opt.end??.15,cap=opt.cap??.965;
 const S=Array.from({length:N+1},(_,i)=>i/N).concat([...(opt.extraKnots||[]),core,end,.91,cap,.939,.975,.988,.995,.9992]);S.sort((a,b)=>a-b);const s=opt.pointsS||S.filter((v,i)=>v<1&&(i===0||v>S[i-1]+1e-10));
 const f0=pi/2;
 const rows=s.map(t=>{
  const ramp=t=>{
   const n=step(t,core,end),z=Math.max(0,Math.min(1,(t-core)/(end-core)));
   const integ=(end-core)*(2.5*z**4-3*z**5+z**6)+Math.max(0,t-end);
   const k=(pi/2)/(1-(core+end)/2);
   return [k*integ,k*n[0],k*n[1]];
  };
  const sd=(t,polar=true)=>{
   const [v,vp,vpp]=ramp(t),si=sin(v),co=cos(v);
   const cc=[co,-si*vp,-co*vp*vp-si*vpp];
   const taper=add(one,scale(step(t,opt.polarStart??.70,cap),-1));
   return scale(prod(cc,polar?taper:one),height*f0);
  };
  const [v,vp,vpp]=ramp(t),sn=[sin(v),cos(v)*vp,-sin(v)*vp*vp+cos(v)*vpp],cs=[cos(v),-sin(v)*vp,-cos(v)*vp*vp-sin(v)*vpp];
  const z=prod(sn,sn),a=scale(z,-4),ea=Math.exp(a[0]),ep=[ea,ea*a[1],ea*(a[1]*a[1]+a[2])];
  const R=scale(prod(cs,add(one,scale(prod(z,ep),amp))),E.radius);
  const sph=prod(prod(cs,cs),cs),sh=prod(sph,add(one,scale(step(t,Math.min(.70,width),cap),-1)));
  const cuts=[0,...[core,end,opt.polarStart??.70,cap].filter(v=>v>0&&v<t).sort((a,b)=>a-b),t];
  const ga=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],gw=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
  let hh=0;for(let i=1;i<cuts.length;i++){const mid=(cuts[i-1]+cuts[i])*.5,half=(cuts[i]-cuts[i-1])*.5;for(let j=0;j<4;j++)hh+=half*gw[j]*(sd(mid-half*ga[j])[0]+sd(mid+half*ga[j])[0]);}
  const deriv=sd(t),dep=[hh,deriv[0],deriv[1]];
  return E.rows.map((g,iq)=>{
   const q=opt.pointsQ?opt.pointsQ[iq]:pi*iq/(2*Q),e=[[-sin(q),cos(q)],[-cos(q),-sin(q)],[sin(q),-cos(q)]];
   const D=[[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]];
   return D.map(([i,j])=>[j===0?dep[i]:0,...e[j].map((v,axis)=>R[i]*v+sh[i]*(g[j][axis]-E.radius*v))]);
  });
 });return {s,rows};
}
function splineBr(N,t,a,b){
 if(t<=a||t>=b)return [];
 const pieces=N+5, knots=[a,a,a,a,a,a];
 for(let i=1;i<pieces;i++)knots.push(a+(b-a)*i/pieces);
 for(let i=0;i<6;i++)knots.push(b);
 let base=knots.slice(0,-1).map((v,i)=>[v<=t&&t<knots[i+1]?1:0,0,0]);
 for(let degree=1;degree<=5;degree++)base=base.slice(0,-1).map((_,i)=>{
   const d=knots[i+degree]-knots[i],e=knots[i+degree+1]-knots[i+1],p=base[i],q=base[i+1];
   return [0,1,2].map(k=>(d?((t-knots[i])*p[k]+(k?k*p[k-1]:0))/d:0)+(e?((knots[i+degree+1]-t)*q[k]-(k?k*q[k-1]:0))/e:0));});
 const rows=[];for(let i=3;i<base.length-3;i++)if(base[i].some(v=>v!==0))rows.push([i-3,base[i]]);return rows;
}
function plan(opt) {
 const N=opt.N??75,Q=opt.Q??28,J=opt.J??4,K=opt.rad??9,F=J+1;
 const b=opt.provider?opt.provider(Q,N,opt):baseData(Q,N,opt),ang=Array.from({length:Q+1},(_,i)=>Array.from({length:3},(_,ax)=>Array.from({length:F},(_,j)=>{
  let k=2*j+(ax?1:0),p=pi*i*k/(2*Q)-(ax===1?pi/2:0);return [cos(p),-k*sin(p),-k*k*cos(p)];
 })));
 const dirs=b.s.map(t=>{
  const rows=splineBr(K,t,opt.core??.012,opt.cap??.965),ids=[];
  for(const [i,d] of rows)for(let ax=0;ax<3;ax++)for(let j=0;j<F;j++)ids.push({id:(i*3+ax)*F+j,ax,j,d});
  return ids;
 });return {N:b.s.length,Q,J,K,n:(K+4)*3*F,rows:b.rows,s:b.s,dirs,ang,opt};
}
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
function audit(p,x,build=false,other=null) {
 const {N,Q,dirs,rows,ang,s,opt}=p;let H=build?new Float64Array(p.n*p.n):null,rhs=build?new Float64Array(p.n):null;
 const cg=opt.curv??.14,dg=opt.diameter??.6;
 let Gmax=0,Cmax=0,D=0,minSupport=Infinity,cost=0,sum=0,weight=0,Ga=[],where=[],rangeK=[1e9,-1e9],ming=1,tar=[];
 for(let i=0;i<N;i++){
  const d=dirs[i],wq=k=>(k===0||k===Q?.5:1)/Q,rr=[],de=new Float64Array(d.length),du=de.slice();
  let em=0,gm=0,rp=0,rpp=0;
  for(let k=0;k<=Q;k++){
   const y=rows[i][k].map(v=>v.slice());
   for(const e of d){const h=ang[k][e.ax][e.j],c=x[e.id],z=e.d;let f=e.ax;
    y[0][f]+=c*z[0]*h[0];y[1][f]+=c*z[1]*h[0];y[2][f]+=c*z[0]*h[1];
    y[3][f]+=c*z[2]*h[0];y[4][f]+=c*z[1]*h[1];y[5][f]+=c*z[0]*h[2];}
   const [X,V,U,W,M,B]=y,E=dot(V,V),F=dot(V,U),G=dot(U,U),area=cross(U,V),det=dot(area,area),n=scale(area,1/Math.sqrt(det));
   const l=dot(W,n),m=dot(M,n),nn=dot(B,n),h=(l*G+nn*E-2*m*F)/(2*det),magnitude=Math.sqrt(Math.max(1e-19,h*h-(l*nn-m*m)/det));
   const kp=h+magnitude,km=h-magnitude,len=Math.sqrt(dot(X,X)),C=Math.max(Math.abs(kp),Math.abs(km));
   minSupport=Math.min(minSupport,dot(X,n));if(C>Cmax){Cmax=C;where[1]=[s[i],k];}if(2*len>D){D=2*len;where[2]=[s[i],k,X.slice()];}
   const tq=scale(add(B,scale(U,-dot(B,U)/G)),1/Math.sqrt(G));
   rr.push({X,V,U,W,M,B,E,F,G,l,m,n,nn,det,h,kp,km,len});em+=wq(k)*E;gm+=wq(k)*G;
   if(build)for(let t=0;t<d.length;t++){const e=d[t],a=ang[k][e.ax][e.j];de[t]+=wq(k)*2*V[e.ax]*e.d[1]*a[0];du[t]+=wq(k)*2*U[e.ax]*e.d[0]*a[1];}
  }
  if(opt.exactMetric){const v=opt.exactMetric(s[i]);if(v){[em,gm]=v;de.fill(0);du.fill(0);}}tar.push([em,gm]);if(other)[em,gm]=other[i];const norm=Math.sqrt(em*gm),rs=norm*((s[Math.min(i+1,N-1)]-s[Math.max(i-1,0)])/2);
  const L=d.length,jj=new Float64Array(7*L),ld=build?new Float64Array(L*L):null;
  for(let k=0;k<=Q;k++){
   const b=rr[k],{X,V,U,W,M,B,E,F,G,l,m,n,nn,det,h,kp,km,len}=b,er=E/em-1,fr=F/norm,gr=G/gm-1;
   const Gd=Math.abs((er+gr)/2)+Math.hypot((er-gr)/2,fr);if(Gd>Gmax){Gmax=Gd;where[0]=[s[i],k];}
   const k1=cg*Math.max(0,kp-(opt.cmax??3.82)),k2=cg*Math.min(0,km+(opt.cmax??3.82)),cv=dg*Math.max(0,len-(opt.maxr??1.286));
   const penalty=(opt.support??0)*Math.min(0,dot(X,n)-(opt.smin??.29));const ev=(er+gr)/2,asym=(er-gr)/2,dis=Math.hypot(asym,fr),useEV=opt.spectral??false;
   const res=[useEV?ev+dis:er,useEV?ev-dis:2*fr,useEV?0:gr,k1,k2,cv,penalty],w=rs*wq(k),power=opt.power??2,unit=opt.unit??.07;const multi=res.map(v=>(1+(v/unit)**2)**((power-2)/2));cost+=w*res.reduce((a,v)=>a+2*unit**2/power*((1+(v/unit)**2)**(power/2)-1),0);
   sum+=w*Gd**2;weight+=w;ming=Math.min(ming,Math.sqrt(det)/norm);
   if(!build)continue;
   const wv=dot(W,V),wu=dot(W,U),mv=dot(M,V),mu=dot(M,U),bv=dot(B,V),bu=dot(B,U);
   for(let t=0;t<L;t++){
    const e=d[t],a=ang[k][e.ax][e.j],z=e.d,axis=e.ax,v=z[1]*a[0],u=z[0]*a[1],ee=2*V[axis]*v,gg=2*U[axis]*u,ff=V[axis]*u+U[axis]*v,nv=(G*v-F*u)/det,nu=(E*u-F*v)/det;
    const dl=n[axis]*(z[2]*a[0]-wv*nv-wu*nu),dm=n[axis]*(z[1]*a[1]-mv*nv-mu*nu),dn=n[axis]*(z[0]*a[2]-bv*nv-bu*nu);
    function dk(kv){const den=2*(kv-h)*det;if(!den)return 0;return -((nn-kv*G)*(dl-kv*ee)+(l-kv*E)*(dn-kv*gg)-2*(m-kv*F)*(dm-kv*ff))/den;}
    jj[t]=(ee-(1+er)*de[t])/em;jj[L+t]=2*ff/norm-fr*(de[t]/em+du[t]/gm);jj[2*L+t]=(gg-(1+gr)*du[t])/gm;
    if(useEV){const e0=jj[t],e1=jj[L+t]/2,e2=jj[2*L+t],mid=(e0+e2)/2,del=dis>1e-16?(asym*(e0-e2)/2+fr*e1)/dis:0;jj[t]=mid+del;jj[L+t]=mid-del;jj[2*L+t]=0;}
    jj[3*L+t]=k1?cg*dk(kp):0;jj[4*L+t]=k2?cg*dk(km):0;jj[5*L+t]=cv?dg*X[axis]*z[0]*a[0]/len:0;jj[6*L+t]=penalty?(opt.support??0)*n[axis]*(z[0]*a[0]-dot(X,V)*nv-dot(X,U)*nu):0;
   }
   for(let a=0;a<7;a++){if(!res[a]&&a>=3)continue;const off=a*L;
    for(let t=0;t<L;t++){const v=jj[off+t]*w*multi[a];rhs[d[t].id]-=v*res[a];for(let j=0;j<=t;j++)ld[t*L+j]+=v*jj[off+j];}}
  }
  if(build)for(let t=0;t<L;t++)for(let j=0;j<=t;j++)H[d[t].id*p.n+d[j].id]+=ld[t*L+j];
 }
 return {cost,Gmax,Cmax,D,minSupport,CD:Cmax*D,ratio:(opt.mark??(A-B))/D,GRMS:Math.sqrt(sum/weight),minAreaRatio:ming,where,target:tar,H,rhs};
}
function linear(H,r,n,d){
 const L=new Float64Array(H),b=r.slice();
 for(let i=0;i<n;i++){for(let j=0;j<=i;j++){
  let u=L[i*n+j]+(i===j?d*(H[i*n+i]+.0003)+1e-8:0);
  for(let k=0;k<j;k++)u-=L[i*n+k]*L[j*n+k];if(i===j){if(!(u>0))throw Error('nonpositive pivot');L[i*n+j]=Math.sqrt(u);}
  else L[i*n+j]=u/L[j*n+j];}
  for(let j=0;j<i;j++)b[i]-=L[i*n+j]*b[j];b[i]/=L[i*n+i];}
 for(let i=n-1;i>=0;i--){for(let j=i+1;j<n;j++)b[i]-=L[j*n+i]*b[j];b[i]/=L[i*n+i];}return b;
}
function clean(o){const {H,rhs,target,...s}=o;return s;}
function run(opt={},prev=null,progress=()=>{}){
 const p=plan(opt);let x=prev?Array.from(prev):Array(p.n).fill(0),damp=opt.damp??.035,hist=[];
 for(let it=0;it<=(opt.steps??15);it++){
  const r=audit(p,x,true);hist.push(clean(r));progress({it,...hist.at(-1)});
  if(it===(opt.steps??15))break;let ok=false;
  for(let t=0;t<7&&!ok;t++){const dx=linear(r.H,r.rhs,p.n,damp);
   for(let b of [1,.5,.25,.125,.0625]){const y=x.map((v,j)=>v+b*dx[j]),rr=audit(p,y);if(rr.cost<r.cost){x=y;ok=true;damp=Math.max(1e-8,damp*.7);break;}}
   if(!ok)damp*=5;}if(!ok)break;
 }
 return {opt,x,hist};
}
function verify(w,N,Q){const p=plan({...w.opt,N,Q}),pp=plan({...w.opt,N});const g=audit(pp,w.x).target;return clean(audit(p,w.x,false,g));}
if(typeof module!=='undefined')module.exports={plan,audit,run,verify,baseData,ellipse,clean,step,splineBr};
if(typeof require!=='undefined'&&require.main===module){const fs=require('fs'),o=JSON.parse(process.argv[2]||'{}');const w=run(o,null,r=>console.log(JSON.stringify(r)));console.log(JSON.stringify(verify(w,o.auditN??310,o.auditQ??96)));if(process.argv[3])fs.writeFileSync(process.argv[3],JSON.stringify(w));}
