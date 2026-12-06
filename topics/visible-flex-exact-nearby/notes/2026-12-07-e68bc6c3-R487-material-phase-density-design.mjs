import {readFileSync} from 'node:fs';
import {join} from 'node:path';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {logBumpJet} from './2026-12-06-e68bc6c3-R487-physical-log-bump-time-jets.mjs';
const PI=Math.PI,PER=2*PI,NAMES=['constant','eta','bareLambda','lambda3','nu3','lambda7','nu7'];
function cell(t,T){let l=0,r=T.length-1;while(l+1<r){const k=(l+r)>>1;if(T[k]<=t)l=k;else r=k;}return l;}
function interpolate(a,x){
 const n=a.length,v=x*n/PER,k=Math.floor(v),xl=v-k;let z=0;
 for(let s=-2;s<=3;s++){let b=1;for(let t=-2;t<=3;t++)if(t!==s)b*= (xl-t)/(s-t);z+=b*a[((k+s)%n+n)%n];}
 return z;
}
export function designDensity(packet,dir,label,{angles=192,pieces=1}={}){
 const r=packet.makeRuntime(),state=r.state,times=r.times,trial=r.makeTrial(),metric=r.K.mesh(state.gamma,state.cfg).metric,
  grid=JSON.parse(readFileSync(join(dir,'directional-head.json'),'utf8')).grid,warp=state.warp,
  tS=4.671418214845623,tN=6.230920331077978,span=tN-tS,ab=(1+warp*warp)/(1-warp*warp),bb=2*warp/(1-warp*warp),
  ts=[...new Set([tS,tN,...times.filter(t=>t>tS&&t<tN),...grid.filter(t=>t>tS&&t<tN)])].sort((a,b)=>a-b),
  ss=ts.map(t=>Math.acos(Math.max(-1,Math.min(1,1-2*(t-tS)/span)))), responses=[null,null,null],bounds=[0];
 for(const m of [3,7])for(const name of ['lambda','nu']){
  const raw=readFileSync(join(dir,'phase-response-m'+m+'-'+name+'.bin')),z=Float64Array.from({length:raw.length/8},(_,i)=>raw.readDoubleLE(i*8));
  responses.push({m,z,eta:z.at(-2)/16,lambda:name==='lambda'?1:0});
 }
 for(let i=1;i<ss.length;i++)for(let j=1;j<=pieces;j++)bounds.push(ss[i-1]+(ss[i]-ss[i-1])*j/pieces);
 const cx=Array.from({length:angles},(_,i)=>{
  const x=i*PER/angles,sin=Math.sin(x),cos=Math.cos(x),d=1+warp*warp-2*warp*cos,
   y=Math.atan2((1-warp*warp)*sin,(1+warp*warp)*cos-2*warp);
  return {x,co:Float64Array.from({length:97},(_,j)=>Math.cos(j*y)),si:Float64Array.from({length:97},(_,j)=>Math.sin(j*y)),
   mx:Float64Array.from({length:8},(_,j)=>Math.cos(j*x)),sx:Float64Array.from({length:8},(_,j)=>Math.sin(j*x)),
   J:3*(ab+bb*Math.cos(y)),Jy:-3*bb*Math.sin(y),hn:1+label.reduce((a,z,j)=>a+3*(j+1)*z*Math.cos((j+1)*x),0)};
 });
 let rho=new Float64Array(angles);const f=new Float64Array(angles),h=f.slice(),qn=f.slice(),next=f.slice(),K=NAMES.map(()=>f.slice());
 let hminimum=1e9,hmaximum=-1e9;const pos=NAMES.map(()=>0),neg=NAMES.map(()=>0),direct=NAMES.map(()=>0),loss=NAMES.map(()=>0);

 function stage(s){
  const t=tS+span*Math.sin(s/2)**2,dt=span*Math.sin(s)/2,ii=cell(t,times),jj=cell(t,grid),
   cf=trial.coefficients(ii,(t-times[ii])/(times[ii+1]-times[ii])),gh=grid[jj+1]-grid[jj],fr=(t-grid[jj])/gh,
   met=metric.at(t),w=met.w,w2=w*w,u=met.u,kk=Math.max(0,-met.k),mr=-Math.sqrt(kk),dr=logBumpJet(t-metric.southJoin),
   scalar=responses.map(v=>{if(!v)return null;const z=[],p=[];for(let j=0;j<=v.m;j++){const n=v.m+1,l=v.z[jj*n+j],r=v.z[(jj+1)*n+j];z.push(l+fr*(r-l));p.push((r-l)/gh);}return {z,p};});
  for(let i=0;i<angles;i++){
   const {x,co,si,mx,sx,J,Jy}=cx[i];let v=0,p=0,q=0,vy=0,py=0,vyy=0;
   for(let j=0;j<cf.length;j++){const [z,zp,zq]=cf[j];v+=z*co[j];p+=zp*co[j];q+=zq*co[j];vy-=j*z*si[j];py-=j*zp*si[j];vyy-=j*j*z*co[j];}
   const a=J*vy,pa=J*py,vaa=J*J*vyy+J*Jy*vy,Z=2*v-(a*a+p*p)/w2,
    C=(vaa+u*p)/w2-1,X=(q-u*p)/w2-1,M=(pa-u*a)/w2,root=Math.sqrt(Z),
    speed=(-M-mr*root/w)/C,F=X*C-M*M-met.k*Z/w2;
   h[i]=dt*(u*X/C+F*p/(C*Z));f[i]=3*dt*speed;qn[i]=-w*C/root;
   const pref=-2*C/Z, mJ=mr===0?0:dt/mr;
   for(let k=0;k<NAMES.length;k++){
    const y=scalar[k];let z=k===0?1:0,zp=0,za=0;
    if(y)for(let j=0;j<y.z.length;j++){z+=y.z[j]*mx[j];zp+=y.p[j]*mx[j];za-=3*j*y.z[j]*sx[j];}
    const eta=responses[k]?.eta??(k===1?1:0),lm=responses[k]?.lambda??(k===2?1:0),
     g=eta*met.dEta[0]+lm*dr[0],du=eta*met.dEta[1]+lm*dr[1],dk=eta*met.dEta[2]-lm*dr[2],
     V=dt*((w*mr*z/root)+(u*speed-mr*p/(w*root))*zp+(u*X/C-mr*speed*p/(w*root))*za
       +du*(speed*p-a)+2*g*(w*mr*v/root-speed*w2))-w*root*dk*mJ/2;
    K[k][i]=pref*V;
   }
  }
 }
 stage(PI);for(let i=0;i<angles;i++)rho[i]=cx[i].hn/qn[i];
 for(let k=bounds.length-1;k>0;k--){
  const step=bounds[k]-bounds[k-1],s=(bounds[k]+bounds[k-1])/2;stage(s);
  for(let i=0;i<angles;i++){
   const x=cx[i].x,midFoot=x+.5*step*f[i],fs=interpolate(f,midFoot),hs=interpolate(h,midFoot);
   next[i]=Math.exp(step*hs)*interpolate(rho,x+step*fs);
   const rmid=Math.exp(.5*step*h[i])*interpolate(rho,x+.5*step*f[i]),ww=rmid*rmid;
   hminimum=Math.min(hminimum,rmid);hmaximum=Math.max(hmaximum,rmid);
   for(let d=0;d<NAMES.length;d++){const value=K[d][i]*step/angles;pos[d]+=Math.max(value,0);neg[d]+=Math.min(value,0);direct[d]+=value*ww;loss[d]+=Math.abs(value)*ww;}
  }
  rho.set(next);
 }
 const rlo=.88092939/.919531*Math.exp(-.385036),rhi=1.10505216/.919523*Math.exp(.015657);
 return {state:packet.stateSha256,angles,pieces,cells:bounds.length-1,nominalRatio:[hminimum,hmaximum],positive:pos,negative:neg,names:NAMES,nominalRow:direct,absoluteContribution:loss,crudeRanges:NAMES.map((_,i)=>[rlo*rlo*pos[i]+rhi*rhi*neg[i],rhi*rhi*pos[i]+rlo*rlo*neg[i]])};
}
if(process.argv[1]?.endsWith('R487-material-phase-density-design.mjs')){
 const [p,s,d,l]=process.argv.slice(2),packet=readVerifiedPhysicalCache(p,s),H=JSON.parse(readFileSync(l,'utf8')).phase.physicalOutputLabel;
 for(const [angles,pieces] of [[96,1],[192,1]])console.log('DENSITY_MATERIAL_DESIGN '+JSON.stringify(designDensity(packet,d,H,{angles,pieces})));
}
