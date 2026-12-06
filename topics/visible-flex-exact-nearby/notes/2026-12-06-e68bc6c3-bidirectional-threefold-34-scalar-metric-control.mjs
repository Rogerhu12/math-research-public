import {readFile} from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
import {readScalarNodes} from './2026-12-06-e68bc6c3-bidirectional-threefold-34-scalar-nodes.mjs';
import {createFocusedPolarComputation} from './2026-12-06-e68bc6c3-amplitude-threefold-volterra-and-radial-scalar-kernel.mjs';
import {makeFrozenScalarTrial} from './2026-12-06-e68bc6c3-frozen-scalar-fourier-quintic-evaluator.mjs';
import {scalarOptics,fitScalarOpticalTable} from './2026-12-06-e68bc6c3-centered-scalar-two-turn-optical-observer.mjs';

function bumpProfile(t,a,d) {
 const x=(t-a)/d;if(Math.abs(x)>=1)return [0,0,0];const r=1-x*x,h=Math.exp(1-1/r),b=-2*x/(r*r*d),e=-(2+6*x*x)/(r*r*r*d*d);return [h,h*b,h*(b*b+e)];
}
function inspectDirections(opt){
 const {table,angle,h0}=opt,N=angle.length,L=2*Math.PI/3,h=L/N,HP=Float64Array.from(angle,(x,j)=>{const z=k=>h0[(j+k+N)%N]+Math.floor((j+k)/N)*L;return(8*(z(1)-z(-1))-(z(2)-z(-2)))/(12*h);});
 const ts=table[0].t,tt=table.at(-1).t,D=tt-ts;
 let pars=[[.46,.42],[.52,.46],[.55,.39],[.29,.24],[.72,.23],[.56,.24],[.4,.32],[.63,.30]].map(([m,d])=>({a:ts+D*m,d:D*d,rot:0,peak:0,peakAt:null,fMax0:0}));
 function per(v,x){let j=x/h,i=Math.floor(j);j-=i;const at=k=>v[(i+k+3*N)%N];return at(0)+.5*j*(at(1)-at(-1)+j*(2*at(-1)-5*at(0)+4*at(1)-at(2)+j*(3*(at(0)-at(1))+at(2)-at(-1))));}
 
 for(let si=0;si<2;si++){
  const sg=si?1:-1;let pos=angle.slice(),oldRates=null;
  for(let i=0;i<table.length;i++){
   const r=table[i],sqrt=Math.sqrt(-r.k),w2=r.w*r.w,cs=Float64Array.from(r.c,(v,j)=>v-sg*sqrt*r.iq[j]);
   const rows=pars.map(p=>bumpProfile(r.t,p.a,p.d)),rates=new Float64Array(pars.length);
   for(let u=0;u<pars.length;u++){
    const [a,b,dd]=rows[u];if(!a)continue;
    const dc=new Float64Array(N);
    for(let j=0;j<N;j++){
     const W=r.H[j]**2,C=w2*r.bt[j],p=r.pv[j],v=r.hh[j],vth=r.vaa0[j],M=-r.c[j]*C,T=w2*W,R=Math.sqrt(Math.max(0,-r.k*T)),dC=p*b-2*w2*a,dM=-b*vth,dT=4*w2*v*a,dW=2*a*(2*v-W);
     dc[j]=(-dM+sg*.5*R*(-dd/r.k+dT/T)-cs[j]*dC)/C;
     if(si===0){const bs=r.bs0[j],bt=r.bt[j],bm=M/w2,ds=-p*b/w2-2*a*(bs+1),dt=p*b/w2-2*a*(bt+1),dm=-b*vth/w2-2*a*bm;
      const dF=ds*bt+bs*dt-2*bm*dm+(dd*W-r.k*dW+2*a*r.k*W)/w2;
      if(Math.abs(dF)>pars[u].peak){pars[u].peak=Math.abs(dF);pars[u].peakAt=[r.t,j];}pars[u].fMax0=Math.max(pars[u].fMax0,Math.abs(r.baseF[j]));
     }
    }
    function lift(j){return pos[(j+N)%N]+Math.floor(j/N)*L;}
    for(let j=0;j<N;j++){const deriv=(8*(lift(j+1)-lift(j-1))-(lift(j+2)-lift(j-2)))/(12*h);
      rates[u]+=HP[j]**2*per(dc,pos[j])/(deriv*N*L);}
   }
   if(oldRates){const d=table[i].t-table[i-1].t;for(let u=0;u<pars.length;u++)pars[u].rot+=sg*d*(rates[u]+oldRates[u])/2;}
   oldRates=rates;
   if(i+1<table.length){const b=table[i+1],dt=b.t-r.t,rootb=Math.sqrt(-b.k),kb=Math.sqrt(Math.max(0,-(r.k+b.k)/2-dt*(r.dk-b.dk)/8)),cb=Float64Array.from(b.c,(v,j)=>v-sg*rootb*b.iq[j]),cm=Float64Array.from(r.c,(v,j)=>(v+b.c[j])/2+dt*(r.dc[j]-b.dc[j])/8-sg*kb*((r.iq[j]+b.iq[j])/2+dt*(r.di[j]-b.di[j])/8));
    pos=Float64Array.from(pos,x=>{const a=per(cs,x),b=per(cm,x+dt*a/2),c=per(cm,x+dt*b/2),e=per(cb,x+dt*c);return x+dt*(a+2*b+2*c+e)/6;});
   }
  }
 }
 return pars;
}

function modifyBand(opt,lambda,a,d){
 const {table}=opt;
 const newRows=table.map(r=>{const [h,hp,hpp]=bumpProfile(r.t,a,d);if(h===0)return r;
   const w=r.w*Math.exp(lambda*h),u=r.u+lambda*hp,k=r.k-lambda*hpp,w2=w*w,ow2=r.w*r.w;
   if(k>=0)throw Error('extra turning point at '+r.t+' for '+lambda);
   const c=r.c.slice(),iq=r.iq.slice(),H=r.H.slice(),G=r.G.slice(),hs=r.hs.slice(),ha=r.ha.slice(),bt=r.bt.slice();
   let minW=Infinity,maxF=0,maxB=-Infinity;
   for(let j=0;j<c.length;j++){const v=r.hh[j],va=r.vaa0[j],p=r.pv[j],pt=r.pt[j],oldc=r.bt[j]*ow2,vaa=oldc-r.u*p+ow2,vta=-r.c[j]*oldc+r.u*va,
     C=vaa+u*p-w2,M=vta-u*va,SS=pt-u*p-w2,Btt=C/w2,Bst=M/w2,Bss=SS/w2,W=2*v-(p*p+va*va)/w2,sh=Math.sqrt(W),F=Btt*Bss-Bst*Bst-k*W/w2,
     V=2*k/(w2*W*sh)+3*F/(W*W*sh);if(!(W>0&&Btt<0))throw Error('scalar chart sign');
     c[j]=-M/C;iq[j]=w*sh/Math.abs(C);H[j]=sh;G[j]=w2*w2*sh*Btt*V;bt[j]=Btt;
     hs[j]=(p-(p*pt+va*vta)/w2+u*(p*p+va*va)/w2)/W;ha[j]=(va-(p*vta+va*vaa)/w2)/W;
     minW=Math.min(minW,W);maxB=Math.max(maxB,Btt);maxF=Math.max(maxF,Math.abs(F));
   }
   return {...r,w,u,k,H,G,hs,ha,bt,c,iq,minW,maxF,maxB};
 });
 return newRows;
}

export async function observeMetricControl(screen=false){
 const seed=JSON.parse(await readFile(new URL('./2026-12-06-e68bc6c3-amplitude-focused-threefold-34-cos-seed.json',import.meta.url),'utf8'));
 const K=createFocusedPolarComputation({radialOrder:4,angularOrder:2,warp:.43}),nodes=await readScalarNodes();
 const lengths=K.mesh(seed.gamma,seed.c).R.map(row=>row.at(.5).dt);
 const trial=makeFrozenScalarTrial(K,{c:seed.c,gamma:seed.gamma,mode:3,constant:0,angularDegree:128,lengths,nodes:nodes.map(row=>[0,1,2].map(k=>row.map(v=>v[k])))});
 const angles=screen?128:256,parts=screen?8:12;
 const o=scalarOptics(K,trial,{angles,parts,harmonics:angles/4,keepScalarJets:true,timeWindow:[4.665,6.24]});
 if(screen)return inspectDirections(o);
 const a=5.482363676240343,d=.717374442700289;
 return [-.000103,-.0000875,-.00007,-.000045,-.000036,-.000012,-.000010,0,.0000085].map(lambda=>{
  const m=fitScalarOpticalTable(modifyBand(o,lambda,a,d),angles,angles/4,true);
  return {lambda,omega:m.omega,defect:m.defect,maxF:m.maxF,minW:m.minW,maxB:m.maxB};
 });
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href)console.log(JSON.stringify(await observeMetricControl(process.argv.includes('--directions')),null,2));

export {modifyBand as metricPerturbedOpticalRows};
