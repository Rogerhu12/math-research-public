"use strict";
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const ref=require('./3f95_strong_unequal_packet_cooriented_first_moment.cjs');
const atlas=require('./3f95_strong_unequal_packet_cooriented_gauss_atlas.cjs');
const {ajet4}=require('./3f95_strong_unequal_packet_cooriented_polynomial.cjs');
const {weights}=require('./3f95_strong_unequal_packet_full_shifted_tensor_jets.cjs');
const {radial}=require('./3f95_strong_unequal_packet_positive_radial_sections.cjs');
const ex=[1,0,0],ey=[0,1,0],zero=()=>[0,0,0],scale=(a,k)=>a.map(q=>q*k),add=(a,b)=>a.map((q,i)=>q+b[i]),sub=(a,b)=>a.map((q,i)=>q-b[i]),dot=(a,b)=>a.reduce((s,q,k)=>s+q*b[k],0);
const ga=.0046172,gb=.0050828,low=-.0388,high=.0388;
function constrainedSlopes(cfg){
const {ys,L,w,T,c0,Ztar,ex,Ytar,span,side,i,dir,j0,D,grid,kg}=cfg,N=(ys.length-1)/2+1,du=Array.from({length:N-1},(_,k)=>(ys[2*k+2]-ys[2*k])/span),ww=Array(N).fill(0),normT=T/span,cap=cfg.cap||8.95;
du.forEach((q,j)=>{ww[j]+=q/2;ww[j+1]+=q/2;});const len=w.reduce((s,q,j)=>s+q*L[j],0),Q=w.map((v,j)=>v*L[j]/len),B0=-normT,B1=Ztar/(len*span)-normT;
function adj(f){const z=Array(N).fill(0);let s=f.at(-1);for(let k=N-2;k>=0;k--){let m=f[2*k+1],d=du[k];z[k]+=d*(s/2+3*m/8);z[k+1]+=d*(s/2+m/8);s+=m+f[2*k];}return z;}
function forward(v){let a=normT,z=[a];for(let k=0;k<du.length;k++){const d=du[k];z.push(a+d*(3*v[k]+v[k+1])/8);a+=d*(v[k]+v[k+1])/2;z.push(a);}return z;}
const A1=adj(Q),ratio=A1.map((v,j)=>v/ww[j]),lo=Array(N).fill(-cap),hi=Array(N).fill(cap),root=(t)=>t<=0?0:t>=1?1:t**3*(10-15*t+6*t*t);
function band(y){const d=y>.00485?1:0,u=Math.abs(y/.0097-.5),q=grid.y[d];let a=0;while(a+1<q.length&&u>q[a+1])a++;const id=grid.ids[d][a];return id<0?0:((grid.masks[d]>>id)&1?1:-1)*(d?1:-1)*dir;}
for(let k=1;k<N-1;k++)for(let z=-1;z<=1;z++){const j=j0+dir*(2*k+z),sg=band(D.y[j]),K=kg[i][j],p=root(-K/(cfg.eps||.0003)),bias=.006*(1-p)*cfg.a;if(sg>0)lo[k]=Math.max(lo[k],-cap*p+bias);if(sg<0)hi[k]=Math.min(hi[k],cap*p-bias);}
for(let k=1;k<N-1;k++)if(lo[k]>hi[k])lo[k]=hi[k]=0;
lo[0]=hi[0]=dir*c0;lo[N-1]=hi[N-1]=0;
const clip=(q,k)=>Math.max(lo[k],Math.min(hi[k],q)),ws=(v,p)=>v.reduce((s,u,k)=>s+u*ww[k]*(p?ratio[k]:1),0);
function proj(v,lam=[0,0]){
 let [a,b]=lam;const eval0=(a,b)=>{const z=v.map((u,k)=>clip(u+a+b*ratio[k],k));return [z,ws(z)-B0,ws(z,1)-B1];};let [z,r,s]=eval0(a,b);
 for(let it=0;it<15&&Math.abs(r)+Math.abs(s)>1e-11;it++){let f0=0,f1=0,f2=0;
 for(let k=0;k<N;k++){const t=v[k]+a+b*ratio[k];if(lo[k]<t&&t<hi[k]){f0+=ww[k];f1+=A1[k];f2+=A1[k]*ratio[k];}}
 const det=f0*f2-f1*f1;if(det<1e-12)break;
 const da=(f1*s-f2*r)/det,db=(f1*r-f0*s)/det;let hit=false;for(let step=1;step>=.0078125;step/=2){const q=eval0(a+step*da,b+step*db);if(Math.abs(q[1])+Math.abs(q[2])<Math.abs(r)+Math.abs(s)){a+=step*da;b+=step*db;[z,r,s]=q;hit=true;break;}}if(!hit)break;}
 if(Math.abs(r)+Math.abs(s)>1e-9){
 const fixed=b=>{let l=Math.min(...v.map((u,k)=>lo[k]-u-b*ratio[k]))-1,h=Math.max(...v.map((u,k)=>hi[k]-u-b*ratio[k]))+1;
 for(let k=0;k<39;k++){let g=(l+h)/2;if(eval0(g,b)[1]<0)l=g;else h=g;}let a=(l+h)/2,q=eval0(a,b);return [a,...q];};
 let bl=-150,bh=150;for(let it=0;it<6&&fixed(bl)[3]>0;it++)bl*=3;for(let it=0;it<6&&fixed(bh)[3]<0;it++)bh*=3;
 for(let it=0;it<39;it++){const m=(bl+bh)/2;if(fixed(m)[3]<0)bl=m;else bh=m;}b=(bl+bh)/2;[a,z,r,s]=fixed(b);}
 return {v:z,lam:[a,b],cross:[r,s]};}
let v=proj(Array(N).fill(0)),prev=v.v.slice(),exp=v.v.slice(),nn=1;
for(let k=0;k<(cfg.it||45);k++){const f=forward(exp),g=adj(f.map((x,j)=>x*Q[j])),vv=proj(exp.map((u,j)=>u-2.2*g[j]/ww[j]),v.lam),n=(1+Math.sqrt(1+4*nn*nn))/2;
 exp=vv.v.map((b,j)=>b+(nn-1)/n*(b-prev[j]));prev=vv.v;v=vv;nn=n;}
const at=.57,mid=A1.map((u,j)=>Math.max(0,at-ys[2*j]/span)),hh=proj(mid.map(z=>-160*z)),zlo=forward(v.v).map(x=>x*span),zhi=forward(hh.v).map(x=>x*span);
const energy=u=>w.reduce((s,wt,k)=>{const f=zlo[k]+u*(zhi[k]-zlo[k]),q=ex[k]**2+f*f;return s+wt*L[k]*q/(1+Math.sqrt(1-q));},0),min=energy(0),max=energy(1),debt=len-Ytar;let lb=0,hb=1;
if(min>=debt)hb=0;else if(max<=debt)lb=1;else for(let k=0;k<37;k++){let q=(lb+hb)/2;if(energy(q)<debt)lb=q;else hb=q;}
let alpha=(lb+hb)/2,z=zlo.map((v,j)=>v+alpha*(zhi[j]-v)),vout=v.v.map((u,j)=>u+alpha*(hh.v[j]-u));if(cfg.warm){const start=proj(cfg.warm),z0=forward(start.v).map(q=>q*span),score=q=>w.reduce((p,wt,k)=>{const s=ex[k]**2+q[k]**2;return p+wt*L[k]*s/(1+Math.sqrt(1-s));},0),e=score(z0),last=e<debt?hh.v:v.v,zz=e<debt?zhi:zlo,right=e<debt?1:-1;
 let l=0,h=1;for(let k=0;k<36;k++){let a=(l+h)/2,mid=z0.map((q,j)=>q+a*(zz[j]-q));if((score(mid)-debt)*right<0)l=a;else h=a;}
 const a=(l+h)/2;z=z0.map((q,j)=>q+a*(zz[j]-q));vout=start.v.map((q,j)=>q+a*(last[j]-q));}
return {z,v:vout,min,max,debt,alpha,cross:v.cross,hiCross:hh.cross};}
const fit=constrainedSlopes;
function smoothCappedWings(D,v,aj,options={}){
const {x,y,m}=D,nx=x.length,ny=y.length,beta=v.cap.beta,co=Math.cos(beta),si=Math.sin(beta),O=v.cap.center,
  rot=q=>[q[0],co*q[1]+si*q[2],-si*q[1]+co*q[2]],add=(p,q)=>p.map((u,k)=>u+q[k]),sub=(p,q)=>p.map((u,k)=>u-q[k]),mul=(p,k)=>p.map(u=>u*k),dot=(p,q)=>p.reduce((s,u,k)=>s+u*q[k],0);
const pts=x.map(()=>Array(ny)),tan=x.map(()=>Array(ny)),records=[],sec=x.map(()=>Array(ny)),W=[],cap=options.cap||8.7,delta=options.delta||.00022,sign=options.sign||1;
const spr=u=>u**3*(1-u*.5),H=u=>16*u*u*(1-u)**2;
for(const i of (options.indices||x.keys()))for(let side=0;side<2;side++){
 const d=side?1:-1,y0=side?.0050828:.0046172,j0=y.findIndex(u=>Math.abs(u-y0)<1e-12),je=side?ny-1:0,span=Math.abs(y[je]-y0),B=v.position_jets[side][i],P=add(rot(sub(B[0],O)),[0,.005,0]),U=rot(B[2]),C=rot(B[5]),L0=Math.hypot(...U),T=mul(U,1/L0),c0=mul(sub(C,mul(T,dot(T,C))),1/L0),target=[x[i],y[je],0],ys=[],L=[],w=[],ex=[],z=[];
 for(let j=j0;d*(je-j)>=0;j+=d){ys.push(d*(y[j]-y0));L.push(m[j][i][3]);w.push(0);}
 const n=ys.length;for(let k=0;k<n-1;k+=2){const a=(ys[k+2]-ys[k])/6;w[k]+=a;w[k+1]+=4*a;w[k+2]+=a;}
 const sum=f=>w.reduce((s,t,k)=>s+t*f(k),0),Ztar=d*(target[2]-P[2]),Xtar=d*(target[0]-P[0]),Ytar=d*(target[1]-P[1]),length=sum(k=>L[k]),debt=length-Ytar,common=sum(k=>L[k]*H(ys[k]/span));
 for(let k=0;k<n;k++){const u=ys[k]/span,jet=ys[k]<.0006?ys[k]*(1-ys[k]/.0006)**3:0;ex[k]=T[0]*(1-u)**2*(1+2*u)+d*c0[0]*jet;}const dx=(Xtar-sum(k=>L[k]*ex[k]))/common;
 for(let k=0;k<n;k++)ex[k]+=dx*H(ys[k]/span);
 const sol=fit({ys,L,w,T:T[2],c0:c0[2],Ztar,ex,Ytar,span,side,i,dir:d,j0,D,grid:options.grid,kg:options.kg,warm:options.warm?.[2*i+side],a:aj(x[i])[0],cap:options.cap,eps:options.eps,it:options.it});for(let k=0;k<n;k++)z[k]=sol.z[k];
 const A=sol.alpha,emin=sol.min,b={start:Math.max(...sol.cross.map(Math.abs)),end:sol.max}; const diff=(sum(k=>L[k]*(1-Math.sqrt(1-ex[k]**2-z[k]**2)))-debt)/sum(k=>H(ys[k]/span));
 for(let k=0;k<n;k++){const j=j0+d*k;tan[i][j]=[L[k]*ex[k],L[k]*Math.sqrt(1-ex[k]**2-z[k]**2)+diff*H(ys[k]/span),L[k]*z[k]];const u=ys[k]/span,h=.0006,p=Math.min(1,ys[k]/h),B1=32*u*(1-u)*(1-2*u)/span,qx1=-6*T[0]*u*(1-u)/span+d*c0[0]*(1-p)**2*(1-4*p)+dx*B1,
 qz1=k%2?(sol.v[(k-1)/2]+sol.v[(k+1)/2])/2:sol.v[k/2],qy=Math.sqrt(1-ex[k]**2-z[k]**2);sec[i][j]=[m[j][i][4]*ex[k]+d*L[k]*qx1,m[j][i][4]*qy-d*L[k]*(ex[k]*qx1+z[k]*qz1)/qy+d*diff*B1,m[j][i][4]*z[k]+d*L[k]*qz1];}
 let pp=P;pts[i][j0]=pp.slice();for(let k=0;k<n-1;k+=2){const j=j0+d*k,s=d*(ys[k+2]-ys[k]),f=tan[i][j],m=tan[i][j+d],g=tan[i][j+2*d];pts[i][j+d]=add(pp,mul(add(add(mul(f,5),mul(m,8)),mul(g,-1)),s/24));pp=add(pp,mul(add(add(f,mul(m,4)),g),s/6));pts[i][j+2*d]=pp.slice();}
 records.push({control:sol.v,x:x[i],side,emin,debt,diff,A,start:b.start,end:b.end,join:Math.hypot(...sub(pp,target))});
 }return {points:pts,tangents:tan,seconds:sec,records};}
function center(nx,nfit){
 const file='3f95_strong_unequal_packet_three_moment_tensor.cjs',s=fs.readFileSync(path.join(__dirname,file),'utf8');
 if(crypto.createHash('sha256').update(s).digest('hex')!=='4f8b0d5e9a6339c4f5bdd714fc05693d34def537eabde15d3a100a4cc2295a95')throw Error('center source');
 const token=' let sec=source(sectionFile,';
 if(s.split(token).length!==2)throw Error('center assembly');
 return Function('module','require','__dirname',s.replace(token,' return centerModule.make(fit,nx);\n'+token)+'\nreturn module.exports;')({},require,__dirname).make(nx,0,nfit);
}
function transverse(n=24){
 const w=.0097,K=[...new Set([...Array.from({length:8*n+1},(_,i)=>(i/n-4)*w),...Array.from({length:8},(_,i)=>[0,.00714,.46886,.476,.524,.53114,.99286,1].map(v=>w*(i-4+v))).flat(),.005].map(v=>+v.toFixed(14)))].sort((a,b)=>a-b);
 return K.flatMap((v,i)=>i?[(K[i-1]+v)/2,v]:[v]);
}
function target(X,Y){
 const S=ref.source(),f=atlas.intrinsic(S,atlas.nativePhase,X,Y,4,5),m=Y.map((y,j)=>X.map((x,i)=>{const k=4*(i*Y.length+j);return [f[k],f[k+1],f[k+2],Math.sqrt(f[k+2]),0];}));
 const kg=X.map((x,i)=>Y.map((y,j)=>f[4*(i*Y.length+j)+3]));
 for(let h=0;h<48;h++){const p=atlas.nativePhase(S,h*Math.PI/48,Y,4,5);for(let i=0;i<X.length;i++){const z=p.sample(X[i]);for(let j=0;j<Y.length;j++)m[j][i][4]+=dot(z[j][2],z[j][5])/(48*m[j][i][3]);}}
 return {x:X,y:Y,m,kg};
}
function make(nx=64,ny=24,nfit=200){
 const C=center(nx,nfit),X=[.111,...C.x],Y=transverse(ny),D=target(X,Y),kg=D.kg.slice(),grid=ref.materialGrid(),central=Y.filter(y=>y>=ga-1e-14&&y<=gb+1e-14),first=Y.indexOf(central[0]);
 const A=X.map(x=>ajet4(x)[0]);kg[0]=kg[1];
 function phase(t,opt={}){
  const c=Math.cos(t),dy=.025e-6*Math.max(c,0)**2-.35e-6*Math.min(c,0)**2,s=C.section(t,central),H=add(s.grip_center_in_static_shell,[0,dy,0]),d=s.grip_basis[1];
  const plate=central.map((y,j)=>[[add(add([.111,0,0],H),scale(d,y-.005)),ex,d,zero(),zero(),zero()],...s.jets[j].map((r,k)=>[add(r[0],[0,A[k+1]**2*dy,0]),...r.slice(1)])]);
  const v={cap:{beta:0,center:[0,.005,0]},position_jets:[plate[0],plate.at(-1)]};
  let warm=null,w;
  const widths=[.055,.075,.110];
  for(let z=0;z<=widths.length;z++){
   w=smoothCappedWings(D,v,ajet4,{kg,grid,cap:8.9,eps:.00006,it:45,warm});
   if(z===widths.length)break;
   const ctrl=w.records.map(q=>q.control);
   warm=ctrl.map((r,n)=>{const i=n>>1,side=n%2,ws=A.map(a=>a<.0003?0:Math.exp(-.5*((a-A[i])/widths[z])**2)),sum=ws.reduce((v,q)=>v+q,0);
    return r.map((u,l)=>A[i]*ws.reduce((v,q,j)=>q?v+q*ctrl[2*j+side][l]/A[j]:v,0)/sum);});
  }
  const rows=X.map((x,i)=>Y.map((y,j)=>{
   if(j===0||j===Y.length-1)return [zero(),zero(),zero()];
   let P=w.points[i][j],U=w.tangents[i][j],B=w.seconds[i][j];
   if(j>=first&&j<first+central.length){const core=plate[j-first][i];P=core[0];U=core[2];B=core[5];}
   return [sub(P,[x,y,0]),sub(U,ey),B];
  }));
  function angle(i,y,j,q){
   if(i===0&&y>=ga&&y<=gb)return [sub(add(H,scale(d,y-.005)),[0,y,0]),sub(d,ey),zero()];
   const e=[...rows[i][j],...rows[i][j+1]];return q.map(b=>e.reduce((v,a,k)=>add(v,scale(a,b[k])),zero()));
  }
  function sample(x,ys){const sign=x<0?-1:1,ax=Math.abs(x),R=radial(Math.max(.111,Math.min(.42,ax)),nx);
   return ys.map(y=>{if(ax>=.42||y<=low||y>=high)return [[x,y,0],ex,ey,zero(),zero(),zero()];
    let l=0,r=Y.length-1;while(r-l>1){const m=(l+r)>>1;if(y<Y[m])r=m;else l=m;}
    const q=weights(y,Y[l],Y[l+1]),memo=new Map();
    const node=i=>{if(!memo.has(i))memo.set(i,angle(i,y,l,q));return memo.get(i);};
    const control=(i,b)=>i<=1?node(0)[b]:i>=nx-1?zero():scale(add(node(i)[b],node(i+1)[b]),.5);
    return [[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]].map(([a,b],k)=>{
     const z=ax<=.111?(a?zero():node(0)[b]):R.ids.reduce((v,id,j)=>add(v,scale(control(id,b),R.w[a][j])),zero());
     return add(z.map((q,i)=>q*(i===0?sign:1)*(a===1?sign:1)),k===0?[x,y,0]:k===1?ex:k===2?ey:zero());
    });
   });
  }
  return {sample,t,grip_center_in_static_shell:H,grip_basis:s.grip_basis,section_stats:w.records.map(({control,...stats})=>stats)};
 }
 return {phase,xKnots:Array.from({length:nx+1},(_,i)=>.111+.309*i/nx),yKnots:Y};
}
module.exports={make,target,transverse};
