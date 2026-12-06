import {readFileSync} from 'node:fs';
import {join} from 'node:path';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {logBumpJet} from './2026-12-06-e68bc6c3-R487-physical-log-bump-time-jets.mjs';

function locate(nodes,t){
 let l=0,r=nodes.length-1;
 while(l+1<r){const k=(l+r)>>1;if(nodes[k]<=t)l=k;else r=k;}
 return l;
}
const identity=[0,0,0], names=['pure constant','pure eta','pure lambda','m3 lambda solved','m3 nu solved','m7 lambda solved','m7 nu solved'];

export function observeMaterialPhase(packet,directory,label,{angles=64,subdivisions=1}={}){
 const run=packet.makeRuntime(),trial=run.makeTrial(),{state,times}=run,metric=run.K.mesh(state.gamma,state.cfg).metric,
       {grid}=JSON.parse(readFileSync(join(directory,'directional-head.json'),'utf8'));
 const directions=[null,null,null];
 for(const m of [3,7])for(const control of ['lambda','nu']){
  const buf=readFileSync(join(directory,'phase-response-m'+m+'-'+control+'.bin'));
  const values=Float64Array.from({length:buf.length/8},(_,j)=>buf.readDoubleLE(8*j));
  if(values.length!==grid.length*(m+1)+2)throw Error('response dimension');
  directions.push({m,values,eta:values.at(-2)/16,lambda:control==='lambda'?1:0});
 }
 const tS=4.671418214845623,tN=6.230920331077978,span=tN-tS,wp=state.warp,
  kp=[tS,tN].map(t=>(metric.at(t+1e-6).k-metric.at(t-1e-6).k)/2e-6),
  eta=directions.map((v,n)=>v?v.eta:(n===1?1:0)),
  lambda=directions.map((v,n)=>v?v.lambda:(n===2?1:0)),stride=2+names.length;
 const cuts=[...new Set([tS,tN,...grid.filter(t=>t>tS&&t<tN),...times.filter(t=>t>tS&&t<tN)])].sort((a,b)=>a-b);
 const bounds=cuts.map(t=>Math.acos(Math.max(-1,Math.min(1,1-2*(t-tS)/span))));
 function buildStage(s,side=null){
  const A=span*Math.sin(s)/2,t=side===0?tS:side===1?tN:tS+span*Math.sin(s/2)**2,
        k=locate(times,t),g=locate(grid,t),f=(t-times[k])/(times[k+1]-times[k]),gh=grid[g+1]-grid[g],fr=(t-grid[g])/gh,
        co=trial.coefficients(k,f),r=metric.at(t),w2=r.w*r.w,ljet=logBumpJet(t-metric.southJoin),
        vel=co.map(v=>v[0]),acc=co.map(v=>v[1]),
        ds=directions.map(v=>{
         if(!v)return null;
         const n=v.m+1,base=g*n,z=new Float64Array(n),zd=new Float64Array(n);
         for(let j=0;j<n;j++){const a=v.values[base+j],b=v.values[base+n+j];z[j]=a+fr*(b-a);zd[j]=(b-a)/gh;}
         return {z,zd};
        }),controls=eta.map((e,j)=>[e*r.dEta[0]+lambda[j]*ljet[0],e*r.dEta[1]+lambda[j]*ljet[1],e*r.dEta[2]-lambda[j]*ljet[2]]);
  const m=Math.sqrt(Math.max(0,-r.k)),rootRatio=(m>1e-7&&side===null)?A/m:Math.sqrt(span/Math.abs(kp[t<(tS+tN)/2?0:1]));
  return {A,t,r,w2,vel,acc,ds,controls,m,rootRatio};
 }
 const T=2*Math.PI/3,AA=(1+wp*wp)/(1-wp*wp),BB=2*wp/(1-wp*wp),cos=new Float64Array(8),sin=new Float64Array(8);
 function step(a,Y,off,out,special=null){
  const theta=Y[off],xx=3*theta,cx=Math.cos(xx),sx=Math.sin(xx),
        denominator=1+wp*wp-2*wp*cx,cy=((1+wp*wp)*cx-2*wp)/denominator,sy=(1-wp*wp)*sx/denominator,
        J=3*(AA+BB*cy),Jy=-3*BB*sy,Jyy=-3*BB*cy;
  let cn=1,ss=0,v=a.vel[0],p=a.acc[0],vy=0,py=0,vyy=0,pyy=0,vyyy=0;
  for(let j=1;j<a.vel.length;j++){
   const n=cn*cy-ss*sy;ss=ss*cy+cn*sy;cn=n;
   const z=a.vel[j],q=a.acc[j],cc=j*j*cn,st=j*ss;
   v+=z*cn;p+=q*cn;vy-=z*st;py-=q*st;vyy-=z*cc;pyy-=q*cc;vyyy+=z*st*j*j;
  }
  const va=J*vy,pa=J*py,vaa=J*J*vyy+J*Jy*vy,paa=J*J*pyy+J*Jy*py,
     vaaa=J**3*vyyy+3*J*J*Jy*vyy+(J*Jy*Jy+J*J*Jyy)*vy,w2=a.w2,u=a.r.u,
     C=vaa+u*p-w2,M=pa-u*va,D=2*w2*v-p*p-va*va,dt=2*(w2*va-p*pa-va*vaa),
     W=Math.sqrt(D),speed=(-M+a.m*W)/C,st=(-paa+u*vaa+a.m*dt/(2*W)-speed*(vaaa+u*pa))/C;
  if(!(C<0&&D>0))throw Error('invalid nominal coordinate');
  if(special!==null){
   for(let i=0;i<names.length;i++){
    const tp=-a.controls[i][2]/kp[special];
    if(special===0)Y[off+2+i]=-speed*tp;
    else Y[off+2+i]+=speed*tp;
   }
   return;
  }
  out[off]=a.A*speed;
  out[off+1]=a.A*st*Y[off+1];
  cos[0]=1;sin[0]=0;
  for(let j=1;j<8;j++){cos[j]=cos[j-1]*cx-sin[j-1]*sx;sin[j]=sin[j-1]*cx+cos[j-1]*sx;}
  for(let i=0;i<names.length;i++){
   const d=a.ds[i],[g,du,dk]=a.controls[i];let z=i===0?1:0,zp=0,za=0,zaa=0,zpa=0;
   if(d)for(let j=0;j<d.z.length;j++){const n=3*j;z+=d.z[j]*cos[j];zp+=d.zd[j]*cos[j];za-=n*d.z[j]*sin[j];zaa-=n*n*d.z[j]*cos[j];zpa-=n*d.zd[j]*sin[j];}
   const dc=zaa+u*zp+du*p-2*g*w2,dm=zpa-u*za-du*va,dD=2*w2*(z+2*g*v)-2*p*zp-2*va*za;
   out[off+2+i]=a.A*st*Y[off+2+i]+(a.A*(-dm+a.m*dD/(2*W)-speed*dc)-a.rootRatio*W*dk/2)/C;
  }
 }
 const Y=new Float64Array(stride*angles),temp=Y.slice(),dY=Y.slice(),start=buildStage(0,0),end=buildStage(Math.PI,1);
 for(let i=0;i<angles;i++){const k=i*stride;Y[k]=i*T/angles;Y[k+1]=1;step(start,Y,k,null,0);}
 for(let p=1;p<bounds.length;p++)for(let k=0;k<subdivisions;k++){
  const h=(bounds[p]-bounds[p-1])/subdivisions,s=bounds[p-1]+k*h,
       q=buildStage(s+h/4),mid=buildStage(s+h/2);
  for(let i=0;i<Y.length;i+=stride)step(q,Y,i,dY);
  for(let i=0;i<Y.length;i++)temp[i]=Y[i]+h*dY[i]/2;
  for(let i=0;i<Y.length;i+=stride)step(mid,temp,i,dY);
  for(let i=0;i<Y.length;i++)Y[i]+=h*dY[i];
 }
 const hN=[],jac=[],displacement=[],sources=names.map(()=>0);
 for(let i=0;i<angles;i++){const k=i*stride;step(end,Y,k,null,1);const x=3*Y[k];
  hN.push(1+label.reduce((s,a,j)=>s+3*(j+1)*a*Math.cos((j+1)*x),0));jac.push(Y[k+1]);displacement.push(Y[k]-i*T/angles);
 }
 let hSmean=0;
 for(let i=0;i<angles;i++){
  const j=(angles-i)%angles,hS=(hN[i]*jac[i]+hN[j]*jac[j])/2;
  hSmean+=hS/angles;
  for(let d=0;d<names.length;d++)sources[d]+=2*hS*hN[i]*Y[i*stride+2+d]/angles;
 }
 if(Math.abs(hSmean-1)>.002 || !(Math.abs(sources[0])>.564&&Math.abs(sources[0])<1.475))throw Error('physical Jacobian/constant check failed '+JSON.stringify({hSmean,sources}));
 return {state:packet.stateSha256,clock:packet.timesSha256,angles,subdivisions,rays:'positive physical root-to-root; parity gives the negative leg',c:0,source:'finite response design and nominal H0 label; no interval',fullRadialGrid:cuts.length,normalizedSouthernMean:hSmean,jacRange:[Math.min(...jac),Math.max(...jac)],meanOneFoot:displacement.reduce((s,x)=>s+x,0)/angles,phaseDerivativeRadian:Object.fromEntries(names.map((v,i)=>[v,sources[i]]))};
}
if(process.argv[1]?.endsWith('R487-material-phase-control-optics.mjs')){
 const [p,sha,dir,receipt]=process.argv.slice(2),packet=readVerifiedPhysicalCache(p,sha),label=JSON.parse(readFileSync(receipt,'utf8')).phase.physicalOutputLabel;
 for(const [angles,subdivisions] of [[64,1],[128,2]])console.log('MATERIAL_PHASE_BORDER '+JSON.stringify(observeMaterialPhase(packet,dir,label,{angles,subdivisions})));
}
