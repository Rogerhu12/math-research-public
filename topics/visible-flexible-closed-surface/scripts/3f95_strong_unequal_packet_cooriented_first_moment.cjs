"use strict";
// Cooriented split wings of the original R407 material strip. The constructor
// prices two signed vertical moments and the global horizontal length.
// Derivative signs and metric errors are numerical observations on true positions.
function materialGrid(S=64){
 const ids=[],axis=[];
 for(const dir of [-1,1]){
  const len=dir===1?3.5:4.5,list=Array.from({length:Math.round(len*S)+1},(_,i)=>i/S);
  list.push(.0002/.0097);for(let n=-5;n<=4;n++)for(let u of [0,.395,.476,.5,.524,.605,1]){const z=dir*(n+u-.5);if(z>0&&z<len)list.push(z);}
  const y=[...new Set(list.map(x=>+x.toFixed(14)))].sort((a,b)=>a-b);let last=-2,groups=0;
  const g=y.slice(0,-1).map((z,i)=>{const yy=.5+dir*(z+y[i+1])/2,u=Math.abs(yy),n=Math.min(3,Math.floor(u)),p=u-n;
   if(!(n<=1?p<=.476||p>=.524:p<=.476)){last=-2;return -1;}
   const key=(yy>0?1:-1)*(1+n*2+(p<.5?0:1));if(last!==key){last=key;groups++;}return groups-1;});
  axis.push(y);ids.push(g);
 }
 return {y:axis,ids,masks:[2,1]};
}

function angularWing(geo,k,h0,area,anchor=null,cap=2.10){
 const yy=geo.y[k],ids=geo.ids[k],mask=geo.masks[k],n=ids.length,half=.0002/.0097;
 const low=Array(n),hi=Array(n);for(let j=0;j<n;j++){
  const w=((yy[j]+yy[j+1])/2<half+1e-10?0:cap)*(yy[j+1]-yy[j]),sg=ids[j]<0?0:((mask>>ids[j])&1)?1:-1;
  low[j]=sg<=0?-w:0;hi[j]=sg>=0?w:0;
 }
 const cut=[[0,h0],...(anchor?[anchor]:[]),[n,0]];
 const a=Array(n+1),b=Array(n+1);
 for(let q=0;q+1<cut.length;q++){
  const [i0,v0]=cut[q],[i1,v1]=cut[q+1];a[i0]=b[i0]=v0;
  for(let j=i0;j<i1;j++){a[j+1]=a[j]+low[j];b[j+1]=b[j]+hi[j];}
  if(v1<a[i1]-1e-11||v1>b[i1]+1e-11)return null;let l=v1,h=v1;a[i1]=b[i1]=v1;
  for(let j=i1-1;j>=i0;j--){l-=hi[j];h-=low[j];a[j]=Math.max(a[j],l);b[j]=Math.min(b[j],h);if(a[j]>b[j]+1e-11)return null;}
 }
 function rec(v,full=false){let sum=0,Q=0,old=h0,z=full?[old]:null;for(let j=1;j<=n;j++){const h=Math.max(a[j],Math.min(b[j],v)),s=yy[j]-yy[j-1];sum+=s*(h+old)/2;Q+=s*(h*h+h*old+old*old)/3;old=h;if(full)z.push(h);}return {sum,Q,z};}
 let l=-4,h=4;if(rec(l).sum>area||rec(h).sum<area)return null;for(let j=0;j<35;j++){const v=(l+h)/2;if(rec(v).sum<area)l=v;else h=v;}
 return rec((l+h)/2,true);
}

function smoothWingFactory(P,geo,wing,settings={}){
 const {gauss,packet}=P,w=.0097,T=.0406,r=.673,kc=2.12,soft=1/250;
 const eps=settings.floor||.0025,mean=.1;
 const XX=[-1,1].map((dir,k)=>{
  const Y=geo.y[k],ids=geo.ids[k],mask=geo.masks[k],n=Y.length-1,S=Array(n),floor=Array(n+1).fill(0);
  const parts = z=>{const u=Math.min(3.999999999999,Math.abs(.5+dir*z)),j=Math.floor(u),s=u-j;return [j,s,packet(s,.048,.015)[0]];};
  let tot=0,sum=0;
  for(let i=0;i<n;i++){const m=(Y[i]+Y[i+1])/2,[j,s]=parts(m),v=ids[i];
   const delta=Math.abs(parts(Y[i+1])[2]-parts(Y[i])[2]);S[i]=v<0?0:((mask>>v)&1?1:-1);
   if(j>=2&&s>.5){S[i]=NaN;tot+=delta;}else sum+=S[i]*delta;}
  for(let i=0;i<n;i++){if(isNaN(S[i]))S[i]=-sum/tot;const delta=Math.abs(parts(Y[i+1])[2]-parts(Y[i])[2]);floor[i+1]=floor[i]+S[i]*delta;}
  if(Math.abs(floor[n])>1e-8)throw Error("bias rim");
  function locate(s){let lo=0,hi=n;s=Math.max(0,Math.min(s,Y[n]));while(hi-lo>1){let m=(lo+hi)>>1;if(Y[m]>s)hi=m;else lo=m;}return lo;}
  function at(s){const i=locate(s),z=(s-Y[i])/(Y[i+1]-Y[i]),[j,u,p]=parts(s),p0=parts(Y[i])[2];
   let H,d;if(z<soft){const v=z/soft;H=soft*v**3*(1-.5*v)/(1-soft);d=v*v*(3-2*v)/(1-soft);}
   else if(z>1-soft){const v=(1-z)/soft;H=1-soft*v**3*(1-.5*v)/(1-soft);d=v*v*(3-2*v)/(1-soft);}
   else{H=(z-soft/2)/(1-soft);d=1/(1-soft);}
   const bias=floor[i]+S[i]*Math.abs(p-p0),sp=packet(u,.048,.015)[1],biasD=S[i]*Math.abs(sp);
   const bump=(j===3&&u>.5?16*((u-.5)*2)**2*(1-(u-.5)*2)**2:0);
   return {i,H,d:d/(Y[i+1]-Y[i]),bias,biasD,bump,p,q:4*p*(1-p)};
  }
  const [x,g]=gauss(settings.order||5),nodes=[],force=[];for(let i=0;i<Y.length-1;i++){const a=Y[i],b=Y[i+1],points=[a,a+soft*(b-a),b-soft*(b-a),b];for(let k=-5;k<=4;k++)for(const u of [.00714,.46886,.53114,.99286]){const x=dir*(k+u-.5);if(x>a&&x<b)points.push(x);}points.sort((a,b)=>a-b);for(let j=0;j+1<points.length;j++)force.push([points[j],points[j+1]]);}
  for(const [l,h] of force)for(const [i,v] of x.entries()){const s=l+(h-l)*(v+1)/2;nodes.push({s,wt:(h-l)*g[i]/2,...at(s)});}
  const floorMean=nodes.reduce((q,v)=>q+v.bias*v.wt,0);
  return {Y,force,parts,at,nodes,floorMean,dir,target:k?mean:-mean};
 });
 const sce=(x)=>Math.abs(x)<.003?1-x*x*(1/6-x*x/120):Math.sin(x)/x;
 function templates(c){
 const mu=.275+.285*c;
 const all=XX.map((z,k)=>{const Y=z.Y,i=Y.findIndex(v=>v>=[4,1.75][k]-1e-14),q=z.dir*mu-eps*z.floorMean;
  const l=wing(geo,k,c,q,null,kc);if(!l)throw Error("unreachable low shape");
  let min=0,max=2.6;for(let j=0;j<32;j++){const m=(min+max)/2;if(wing(geo,k,c,q,[i,l.z[i]-m],kc))min=m;else max=m;}
  const h=wing(geo,k,c,q,[i,l.z[i]-.9995*min],kc);if(!h)throw Error("unreachable anchor");return [l.z,h.z];});return all;
 }
 function solve(base,a,c,temps){
  const k=a*T,sc=sce(k*c),low=[],up=[],adj=[],MM=[];let ey=0,E=0,hi=0;
  for(let j=0;j<2;j++){const z=XX[j],[l,h]=temps[j];let mz=0,ml=0,mh=0;
   const rows=z.nodes.map(v=>{const ones=base.tube(v.p),Lam=ones[0],lamEx=ones[1],f=(C)=>sc*(C[v.i]*(1-v.H)+C[v.i+1]*v.H+eps*v.bias);
    const L=f(l),U=f(h);ml+=v.wt*Lam*L;mh+=v.wt*Lam*U;mz+=v.wt*Lam*v.bump;return [v.wt,L,U,Lam,lamEx,v.bump,.5+z.dir*v.s];});
   const e=(z.dir*(.275+.285*c)*sc-ml)/mz,g=(z.dir*(.275+.285*c)*sc-mh)/mz;adj.push([e,g]);MM.push(rows);
   for(const [wt,L,H,A,h2,bb] of rows){
    const v=L+e*bb,w=H+g*bb,inv=x=>1/(1+Math.sqrt(1-k*k*x*x));
    ey+=wt*h2;E+=wt*A*v*v*inv(v);hi+=wt*A*w*w*inv(w);}
  }
  const ab=[0,1].map(()=>Array(6).fill(0));let tarM=0;
  const rr=MM.map((rows,j)=>rows.map(([wt,l,h,La,hx,b,yy])=>{const lo=l+adj[j][0]*b,v=h+adj[j][1]*b-lo,id=wt*La;tarM+=wt*yy*hx;
   const q=[lo*lo/2,lo*v,v*v/2];for(let i=0;i<3;i++){ab[j][i]+=id*q[i];ab[j][3+i]+=id*q[i]*yy;}return [id,lo,v,yy];}));
  const excess=ey-ab[0][0]-ab[1][0],inv=(q,e)=>{if(e<=1e-14)return 0;const root=Math.sqrt(q[1]*q[1]+4*q[2]*e);return 2*e/(q[1]+root);};
  function partial(q,p){return q[3]+p*(q[4]+p*q[5]);}
  const rootAt=x=>{const aa=inv(ab[0],x),bb=inv(ab[1],excess-x);return [aa,bb,partial(ab[0],aa)+partial(ab[1],bb)-tarM];};
  let l=Math.max(0,excess-ab[1][1]-ab[1][2]),h=Math.min(excess,ab[0][1]+ab[0][2]);const first=rootAt(l)[2],last=rootAt(h)[2];
  if(!(l<=h&&first>=0&&last<=0))throw Error("first-moment brackets "+[a,c,l,h,first,last]);
  for(let i=0;i<42;i++){let m=(l+h)/2;if(rootAt(m)[2]>0)l=m;else h=m;}let [t0,t1]=rootAt((l+h)/2);
  let defects;
  for(let i=0;i<9;i++){let ee=0,mm=0,LE=0,RE=0,LM=0,RM=0;
   for(let j=0;j<2;j++)for(const [wt,lo,v,y] of rr[j]){const f=lo+v*(j?t1:t0),q=Math.sqrt(1-k*k*f*f),e=wt*f*f/(1+q),d=wt*f*v/q;ee+=e;mm+=y*e;if(j){RE+=d;RM+=y*d;}else{LE+=d;LM+=y*d;}}
   const a=ee-ey,b=mm-tarM;defects=[a,b];if(Math.max(Math.abs(a),Math.abs(b))<1e-13)break;const det=LE*RM-RE*LM;
   t0+=(-a*RM+RE*b)/det;t1+=(-LE*b+LM*a)/det;
  }
  if(Math.max(...defects.map(Math.abs))>1e-11||Math.min(t0,t1)<0||Math.max(t0,t1)>1)throw Error("two horizontal moments "+[a,c,t0,t1,...defects]);
  const tau=[t0,t1],coeff=[0,1].map(j=>temps[j][0].map((l,i)=>(1-tau[j])*l+tau[j]*temps[j][1][i])),corr=adj.map(([el,eh],j)=>(1-tau[j])*el+tau[j]*eh);
  function velocity(y){
   const side=y> w/2?1:0,z=XX[side],v=z.at(Math.abs(y/w-.5)),C=coeff[side];
   const f=sc*(C[v.i]*(1-v.H)+C[v.i+1]*v.H+eps*v.bias)+corr[side]*v.bump,L=base.tube(v.p)[0];return [L*Math.sqrt(1-k*k*f*f),L*k*f];}
  return {vel:velocity,tau,corr,range:[first,last,...defects],sigma:sc,coeff,XX};
 }
 return {XX,templates,solve};
}

function measured(P,F,makeBase,amplitude,x,t,ys,step=2.5e-4){
 const w=.0097,par=amplitude(x),[a,ap,app]=par,c=Math.cos(t),tpl=F.templates(c);
 const sh=[a-step,a,a+step].map(val=>F.solve(makeBase(val),val,c,tpl));
 const jet=y=>{const [l,m,r]=sh.map(s=>s.vel(y));return [m[0],m[1],(r[0]-l[0])/(2*step),(r[1]-l[1])/(2*step),(r[0]+l[0]-2*m[0])/(step*step),(r[1]+l[1]-2*m[1])/(step*step)];};
 const key=v=>Math.round(v*1e14);
 const all=[...new Set([...ys,...F.XX.flatMap(z=>z.force.flat().map(v=>w*(.5+z.dir*v)))].map(key))].sort((a,b)=>a-b);
 const end=new Map(),keep=new Set(ys.map(key));let val=Array(8).fill(0),p=jet(all[0]/1e14);
 for(let i=0;i<all.length;i++){
  if(keep.has(all[i]))end.set(all[i],[val.slice(),p]);
  if(i===all.length-1)break;
  const y=all[i]/1e14,h=(all[i+1]-all[i])/1e14,m=jet(y+h/2),q=jet(y+h),mid=val.map((b,k)=>b+h*(5*p[k]+8*m[k]-q[k])/24),n=val.map((b,k)=>b+h*(p[k]+4*m[k]+q[k])/6);
  const d=(z,v)=>[z[2]*v[0]+z[3]*v[1],z[4]*v[0]+z[5]*v[1]+z[2]*v[2]+z[3]*v[3]];
  const d0=d(val,p),d1=d(mid,m),d2=d(n,q);for(let k=0;k<2;k++)n[6+k]=val[6+k]+h*(d0[k]+4*d1[k]+d2[k])/6;
  val=n;p=q;
 }
 const uc=val[6],ua=val[7],width=8*w;
 const rows=ys.map(yy=>{const [g,v]=end.get(key(yy)),s=(yy+4*w)/width,sc=s**3*(10+s*(-15+6*s)),s1=30*s*s*(1-s)**2/width,s2=60*s*(1-s)*(1-2*s)/width**2;
 const dx=1-app*(g[6]-sc*uc)-ap**2*(g[7]-sc*ua),dy=-ap*(g[2]*v[0]+g[3]*v[1]-s1*uc),vy=ap*g[2],vz=ap*g[3];
 const eps=2e-10,yl=Math.max(-4*w,yy-eps),yr=Math.min(4*w,yy+eps),dlo=sh[1].vel(yl),dhi=sh[1].vel(yr),y2=(dhi[0]-dlo[0])/(yr-yl),z2=(dhi[1]-dlo[1])/(yr-yl);
 const de=-ap*(v[2]*v[0]+v[3]*v[1]+g[2]*y2+g[3]*z2-s2*uc);
 const n=[vy*v[1]-vz*v[0],vz*dy-dx*v[1],dx*v[0]-vy*dy],G=dy*dy+v[0]*v[0]+v[1]*v[1],ky=(n[0]*de+n[1]*y2+n[2]*z2)/Math.hypot(...n)/G;
 const uy_a=g[4]*v[0]+g[5]*v[1]+g[2]*v[2]+g[3]*v[3]-s1*ua;
 const mix=[-app*(g[2]*v[0]+g[3]*v[1]-s1*uc)-ap*ap*uy_a,ap*v[2],ap*v[3]];
 return [dx*dx+vy*vy+vz*vz,dx*dy+vy*v[0]+vz*v[1],G,ky,
  [x-ap*(g[6]-sc*uc),-4*w+g[0],g[1]],[dx,vy,vz],[dy,v[0],v[1]],mix,[de,y2,z2]];});
 return {rows,closure:[val[0]-8*w,val[1],uc],tau:sh[1].tau};
}

function runCo(setup,F,measured,ref,atlas,ix,count,nt=9,step=2.5e-4){
 const {P,B,M}=setup; let min=1e3,good=0,opp=0,wrong=[],mr=0,top=[0,0,0,0],site,closing=[0,0,0],peak=0,badByZone={};const by=new Map(),sample=[];
 for(let j=ix;j<Math.min(ix+count,ref.xg.length);j++){
 const x=ref.xg[j],a=M(x),ref0=ref.xyz[x],base=new Map(),cache=v=>{if(!base.has(v))base.set(v,B.baseline(v));return base.get(v);};
 for(let it=0;it<nt;it++){const t=Math.PI*it/(nt-1),p=measured(P,F,cache,M,x,t,ref.edges,step);p.closure.forEach((v,i)=>closing[i]=Math.max(closing[i],Math.abs(v)));
 for(let k=0;k<ref.edges.length;k++){
 const y=ref.edges[k],[e,f,g]=ref0[k],[E,Z,G,K]=p.rows[k],r=f/e,S=g-f*r,ee=(E-e)/e,ff=(Z-f-r*(E-e))/Math.sqrt(e*S),gg=(G-g-2*r*(Z-f)+r*r*(E-e))/S,err=(Math.abs(ee+gg)+Math.hypot(ee-gg,2*ff))/2;
 [err,Math.abs(ee),Math.abs(ff),Math.abs(gg)].forEach((v,i)=>{if(v>top[i]){top[i]=v;if(!i)site=[x,y,t];}});mr=Math.max(mr,Math.abs(K));const kg=atlas[j*ref.edges.length+k][2];if(kg<=.001)continue;
 const side=y>w()/2?1:0,zz=F.XX[side],kk=zz.at(Math.abs(y/w()-.5)).i,u=(zz.Y[kk]+zz.Y[kk+1])/2;
 const zone=F.mask.ids[side][kk],sg=zone<0?0:(((F.mask.masks[side]>>zone)&1)?1:-1)*zz.dir;
 const tag=side+"/"+zone,v=K*sg;if(x===.252&&Math.abs(y-.0096)<1e-10)sample.push([t,kg,K,v]);
 if(v<=0){opp++;badByZone[tag]=(badByZone[tag]||0)+1;if(wrong.length<10)wrong.push([x,y,t,kg,K,sg]);}else good++;
 if(!by.has(tag))by.set(tag,[1e3,-1e3]);let st=by.get(tag);st[0]=Math.min(st[0],v);st[1]=Math.max(st[1],v);min=Math.min(min,v);peak=Math.max(peak,kg);}
 }}
 return {ix,count,nt,top,site,closing,min,good,opp,mr,badByZone,wrong,by:[...by],sample};
 function w(){return .0097;}
}

function source(){
 const fs=require("fs"),path=require("path"),crypto=require("crypto");
 function read(n){return fs.readFileSync(path.join(__dirname,n),"utf8");}
 const strip=read("3f95_strong_packet_strip.cjs"),fourth=read("3f95_strong_unequal_packet_fourth.cjs"),hash=s=>crypto.createHash("sha256").update(s).digest("hex");
 if(hash(strip)!=="823c8d2b4bf693cb6bdcd0fa099f9dcc8aef16d692abe6d3f379baf1f7051dd1"||hash(fourth)!=="c7e5ca068694f2c90af76240aafad37631b3d94cb85baeceb3681f0dc4489b21")throw Error("registered native position helper");
 const P=Function("module","require",strip+"\nreturn {gauss,packet};")({},undefined);
 const n='return Function("module","require",body+"\\nreturn fourth;")({},undefined)(core);';
 if(fourth.split(n).length!==2)throw Error("native helper construction");
 const core=Function("require","module","__dirname",fourth.replace(n,"return core;")+"\nreturn build;")(require,{},__dirname)();
 const M=Function("module","require",core+"\nreturn value=>ajet(q(BigInt(Math.round(value*1e12)),1000000000000n)).map(a=>bigN(a[0]));")({},undefined);
 const base=read("3f95_strong_unequal_packet_split_moment.cjs");if(hash(base)!=="99547a8f30b823af061e833d9841346516bc559fbb8c60bcac23fc2edeb0a42e")throw Error("changed native baseline");const B=Function("module","require",base+"\nreturn construct;")({},require)(P);return {P,B,M};
}

function baseAtlas(nx,ng){
 const fs=require("fs"),path=require("path"),crypto=require("crypto");
 const base=fs.readFileSync(path.join(__dirname,"3f95_strong_unequal_packet_split_elliptic.cjs"),"utf8");
 if(crypto.createHash("sha256").update(base).digest("hex")!=="c0d1777608c0012cddcc4828a59c781a2a3129f32669115464baa6b97700ef3d")throw Error("changed direct-sum atlas");
 const needle="grid.push(one);";if(base.split(needle).length!==2)throw Error("native area reference hook");
 const scan=Function("module","require","__dirname",base.replace(needle,"one.push(e,f,g);grid.push(one);")+"\nreturn scan;")({},require,__dirname);
 const {grid,nx:count,ny}=scan(nx,ng);
 const xg=Array.from({length:count},(_,j)=>grid[j*ny][0]),edges=grid.slice(0,ny).map(q=>q[1]);
 const xyz=Object.fromEntries(xg.map((x,i)=>[x,grid.slice(i*ny,(i+1)*ny).map(row=>row.slice(5,8))]));
 return {ref:{xg,edges,xyz},grid};
}
function start(nx=36,nt=13,ng=7,step=.00025){
 const ss=source(),g=materialGrid(),f=smoothWingFactory(ss.P,g,angularWing);f.mask=g;
 const {ref,grid}=baseAtlas(nx,ng);
 return runCo(ss,f,measured,ref,grid,0,ref.xg.length,nt,step);
}

function evaluator(order=5){
 const ss=source(),g=materialGrid(),f=smoothWingFactory(ss.P,g,angularWing,{order}),b=new Map();f.mask=g;
 const base=a=>{if(!b.has(a))b.set(a,ss.B.baseline(a));return b.get(a);};
 const M=x=>Math.abs(x)<=.111?[1,0,0]:Math.abs(x)>=.42?[0,0,0]:(()=>{const v=ss.M(Math.abs(x));return [v[0],x<0?-v[1]:v[1],v[2]];})();
 function sample(x,y,t,da=.00025,dr=.000012){const main=measured(ss.P,f,base,M,x,t,y,da);
  const left=measured(ss.P,f,base,M,x-dr,t,y,da),right=measured(ss.P,f,base,M,x+dr,t,y,da);
  return main.rows.map((r,j)=>[r[4],r[5],r[6],r[5].map((u,k)=>(right.rows[j][5][k]-left.rows[j][5][k])/(2*dr)),r[7],r[8]]);}
 return {sample,M,base,smooth:f};
}
if(require.main===module){const a=process.argv.slice(2);if(a[0]==="--batch"){
 const fs=require("fs"),d=JSON.parse(fs.readFileSync(a[1],"utf8")),e=evaluator(d.order||5);
 const out={order:["P","Px","Py","Pxx","Pxy","Pyy"],amplitude_difference:d.da||.00025,longitudinal_difference:d.dx||.000012,transverse_difference:2e-10,
  rows:d.t.map(t=>d.x.map(x=>e.sample(x,d.y,t,d.da||.00025,d.dx||.000012)))};
 fs.writeFileSync(a[2],JSON.stringify(out));
 }else console.log(JSON.stringify(start(...a.map(Number))));}
module.exports={source,baseAtlas,materialGrid,angularWing,smoothWingFactory,measured,runCo,start,evaluator};
