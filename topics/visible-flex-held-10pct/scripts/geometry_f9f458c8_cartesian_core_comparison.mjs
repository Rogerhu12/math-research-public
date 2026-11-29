#!/usr/bin/env node
import fs from 'node:fs';
import { buildFirstRampCartesian, sampleCartesian } from './geometry_f9f458c8_cartesian_ramp_seed.mjs';

function sampleCartesianDerivative(record,theta,step,N) {
  const period=2*Math.PI/3,u=(theta-period*Math.floor(theta/period))/step;
  const i=Math.min(N-1,Math.floor(u)),j=(i+1)%N,t=u-i;
  const [px,py,pz]=record.position,[tx,ty,tz]=record.tangent;
  const co=Math.cos(theta),si=Math.sin(theta),point=sampleCartesian(record,theta,step,N);
  const p=[co*point[0]+si*point[1],-si*point[0]+co*point[1]];
  const d=(x,li,ri)=>(6*t*(t-1)*x[i]+6*t*(1-t)*x[j])/step+(3*t*t-4*t+1)*li+(3*t*t-2*t)*ri;
  const z=k=>tz[k]-record.vertical_zero-(k%2?-1:1)*record.vertical_nyquist;
  const dx=d(px,tx[i]+py[i],tx[j]+py[j])-p[1],dy=d(py,ty[i]-px[i],ty[j]-px[j])+p[0];
  return [co*dx-si*dy,si*dx+co*dy,d(pz,z(i),z(j))];
}

function projectEquatorialStation(coeff,rec,s,a,v,h,N,step,chart,amplitude=.096,materialN=3072,modes=24,checkN=3072,eDerivative=0) {
  // Frozen material coordinates, original cylindrical Fourier cutoff and entire exact reference lift.
  // The geometry is measured after evaluating every retained first and second Fourier jet analytically.
  const P=2*Math.PI,three=P/3,background=amplitude;
  function support(phi){
    let radius=1,radPrime=0,u=phi,H=1,Hp=0;
    for(let j=1;j<=coeff.length;j++){
      const m=3*j,c=Math.cos(m*phi),z=Math.sin(m*phi),aj=coeff[j-1],d=(1-m*m)*aj;
      u+=d*z/m;radius+=d*c;radPrime-=m*d*z;H+=aj*c;Hp-=m*aj*z;
    }
    return {radius,radPrime,u,H,Hp};
  }
  function phiAt(u){const base=three*Math.floor(u/three),target=u-base;let lo=0,hi=three,x=target,r;
    for(let i=0;i<72;i++){r=support(x);const err=r.u-target;if(Math.abs(err)<3e-15)break;
      if(err>0)hi=x;else lo=x;const trial=x-err/r.radius;
      x=i<12&&trial>lo&&trial<hi?trial:(lo+hi)/2;
    }r=support(x);if(Math.abs(r.u-target)>5e-13)throw Error("Unresolved finite angle inverse");return [base+x,r];
  }
  function angles(psi,e){if(chart==='normal'){const z=support(psi);return [z.u,z.radius,z.radPrime];}
    return [psi-e*Math.sin(3*psi)/3,1-e*Math.cos(3*psi),3*e*Math.sin(3*psi)];
  }
  function circle(th,th1,th2){
    const c=Math.cos(th),q=Math.sin(th);return [[c,q,0],[-q*th1,c*th1,0],[-c*th1*th1-q*th2,-q*th1*th1+c*th2,0]];
  }
  function environment(psi){
    const [u0,d0,dd0]=angles(psi,background),[u,d,dd]=angles(psi,h);
    const [phi,Z]=chart==='normal'?[psi,support(psi)]:phiAt(u0),r=Z.radius,co=Math.cos(phi),sn=Math.sin(phi);
    const C0=[[Z.H*co-Z.Hp*sn,Z.H*sn+Z.Hp*co,0],[-sn*d0,co*d0,0],
      [-co*d0*d0/r-sn*dd0,-sn*d0*d0/r+co*dd0,0]];
    const c0=circle(u0,d0,dd0),c=circle(u,d,dd);
    const base=C0.map((p,j)=>p.map((q,k)=>a*(q+c[j][k]-c0[j][k])));
    // Any omitted projected part of the original lift is a represented mode and cancels again in the projection.
    const duRadial=chart==='normal'?0:-eDerivative*Math.sin(3*psi)/3;
    const baseS=base[0].map((z,k)=>v/a*z+a*duRadial*[-Math.sin(u),Math.cos(u),0][k]);
    return {u,d,base,baseS,duRadial};
  }
  const cr=new Float64Array(modes+1),ct=new Float64Array(modes+1),cz=new Float64Array(modes+1);
  if(!rec.radial)throw Error("The complete reconstructed Cartesian radial jet is required");
  const sr=new Float64Array(modes+1),st=new Float64Array(modes+1),sz=new Float64Array(modes+1);
  let zmean=0,zsmean=0;
  for(let j=0;j<materialN;j++){
    const psi=P*j/materialN,cs=Math.cos(psi),sn=Math.sin(psi),env=environment(psi);
    const target=sampleCartesian(rec,env.u,step,N),diff=target.map((z,k)=>z-env.base[0][k]);
    const targetS=sampleCartesian(rec.radial,env.u,step,N);
    const tangent=env.duRadial===0?[0,0,0]:sampleCartesianDerivative(rec,env.u,step,N);
    const deltaS=targetS.map((w,k)=>w+env.duRadial*tangent[k]-env.baseS[k]);
    const R=cs*deltaS[0]+sn*deltaS[1],T=-sn*deltaS[0]+cs*deltaS[1];
    sr[0]+=R/materialN;zsmean+=deltaS[2]/materialN;
    const r=cs*diff[0]+sn*diff[1],t=-sn*diff[0]+cs*diff[1];cr[0]+=r/materialN;zmean+=diff[2]/materialN;
    for(let l=1;l<=modes;l++){const q=3*l*psi,c=2*Math.cos(q)/materialN,z=2*Math.sin(q)/materialN;cr[l]+=r*c;ct[l]+=t*z;cz[l]+=diff[2]*c;sr[l]+=R*c;st[l]+=T*z;sz[l]+=deltaS[2]*c;}
  }
  let fullGram=0,frenetVelocity=0,mixedError=0,radialError=0,interpolatedRadialDifference=0;
  let margin=1,metric=0,minKappa=Infinity,maximumPositionError=0,worstMargin=0,maxVerticalSlopeContribution=0;
  for(let j=0;j<checkN;j++){
    const psi=P*(j+.31)/checkN,cs=Math.cos(psi),sn=Math.sin(psi),env=environment(psi);
    const f=env.base.map(x=>x.slice());let sR=sr[0],sT=0,sZ=zsmean;
    let r=cr[0],t=0,z=zmean,dr=0,dt=0,dz=0,ddr=0,ddt=0,ddz=0;
    for(let l=1;l<=modes;l++){
      const m=3*l,c=Math.cos(m*psi),q=Math.sin(m*psi);
      r+=cr[l]*c;t+=ct[l]*q;z+=cz[l]*c;sR+=sr[l]*c;sT+=st[l]*q;sZ+=sz[l]*c;
      dr-=m*cr[l]*q;dt+=m*ct[l]*c;dz-=m*cz[l]*q;
      ddr-=m*m*cr[l]*c;ddt-=m*m*ct[l]*q;ddz-=m*m*cz[l]*c;
    }
    const add=(i,x,y,z)=>{f[i][0]+=cs*x-sn*y;f[i][1]+=sn*x+cs*y;f[i][2]+=z;};
    add(0,r,t,z);add(1,dr-t,r+dt,dz);add(2,ddr-r-2*dt,ddt-t+2*dr,ddz);
    const target=sampleCartesian(rec,env.u,step,N);
    maximumPositionError=Math.max(maximumPositionError,Math.hypot(...target.map((z,k)=>z-f[0][k])));
    const d=f[1],dd=f[2],speed=Math.hypot(...d),dn=d.reduce((z,x,k)=>z+x*dd[k],0)/(speed*speed);
    const q=Math.hypot(...dd.map((z,k)=>z-dn*d[k]))/(speed*speed),m=1-(v/(a*q))**2;
    const velocity=env.baseS.map((q,k)=>q+[cs*sR-sn*sT,sn*sR+cs*sT,sZ][k]-env.duRadial*d[k]/env.d);
    const es=velocity.reduce((p,x)=>p+x*x,0)-1,fs=velocity.reduce((p,x,k)=>p+x*d[k],0)/(a*env.d),gs=speed*speed/(a*a*env.d**2)-1;
    fullGram=Math.max(fullGram,(Math.abs(es+gs)+Math.hypot(es-gs,2*fs))/2);
    mixedError=Math.max(mixedError,Math.abs(fs));radialError=Math.max(radialError,Math.abs(es));
    const trueS=sampleCartesian(rec.radial,env.u,step,N);
    interpolatedRadialDifference=Math.max(interpolatedRadialDifference,Math.hypot(...trueS.map((x,k)=>x-velocity[k])));
    if(m>0){
      const T=d.map(z=>z/speed),normal=dd.map((z,k)=>(z-dn*d[k])/(q*speed**2));
      const B=[T[1]*normal[2]-T[2]*normal[1],T[2]*normal[0]-T[0]*normal[2],T[0]*normal[1]-T[1]*normal[0]];
      const alpha=-v/(a*q);frenetVelocity=Math.max(frenetVelocity,Math.hypot(...velocity.map((z,k)=>z-alpha*normal[k]-Math.sqrt(m)*B[k])));
    }else throw Error('Frozen projected curve left Frenet domain');
    if(m<margin){margin=m;worstMargin=psi;}minKappa=Math.min(q,minKappa);
    metric=Math.max(metric,Math.abs(speed*speed/(a*a*env.d**2)-1));
    maxVerticalSlopeContribution=Math.max(maxVerticalSlopeContribution,d[2]**2/(a*env.d)**2);
  }
  return {chart,modes,first_harmonic:h,radial_derivative_first_harmonic:eDerivative,s,materialN,checkN,shift_fraction:.31,minimum_frenet_margin:margin,minimum_curve_curvature:minKappa,
    maximum_relative_angular_metric:metric,maximum_full_relative_gram:fullGram,maximum_relative_radial_metric:radialError,maximum_relative_mixed_metric:mixedError,maximum_physical_frenet_velocity_error:frenetVelocity,maximum_projected_radial_position_derivative_difference:interpolatedRadialDifference,maximum_mean_aligned_position_error:maximumPositionError,minimum_margin_psi:worstMargin,
    maximum_vertical_slope_contribution:maxVerticalSlopeContribution};
}
function clampedOriginalChart(chart,end) {
  if(!(end>0))throw Error('Actual prefix end plus bridge length is required');
  const x=chart.knots,y=chart.values,n=x.length;
  if(n!==65||y.length!==n||x[0]!==0||x.at(-1)!==1||!Number.isFinite(chart.final_derivative))
    throw Error('Expected the original 65-node normalized cubic chart');
  const lo=new Float64Array(n),diag=new Float64Array(n),hi=new Float64Array(n),rhs=new Float64Array(n);
  const slope=i=>(y[i+1]-y[i])/(x[i+1]-x[i]);
  hi[0]=x[1]-x[0];diag[0]=2*hi[0];rhs[0]=6*slope(0);
  for(let i=1;i<n-1;i++){lo[i]=x[i]-x[i-1];hi[i]=x[i+1]-x[i];diag[i]=2*(lo[i]+hi[i]);rhs[i]=6*(slope(i)-slope(i-1));}
  lo[n-1]=x[n-1]-x[n-2];diag[n-1]=2*lo[n-1];rhs[n-1]=6*(chart.final_derivative-slope(n-2));
  for(let i=1;i<n;i++){const k=lo[i]/diag[i-1];diag[i]-=k*hi[i-1];rhs[i]-=k*rhs[i-1];}
  rhs[n-1]/=diag[n-1];for(let i=n-2;i>=0;i--)rhs[i]=(rhs[i]-hi[i]*rhs[i+1])/diag[i];
  return s=>{
    const t=s/end;if(t<0||t>1)throw Error('Original normalized chart coordinate outside domain');
    let j=0;while(j+2<n&&x[j+1]<t)j++;
    const h=x[j+1]-x[j],a=(x[j+1]-t)/h,b=(t-x[j])/h,u=Math.min(1,Math.max(0,(t-.75)/.25));
    const value=a*y[j]+b*y[j+1]+((a*a*a-a)*rhs[j]+(b*b*b-b)*rhs[j+1])*h*h/6;
    const slope=(y[j+1]-y[j])/h+h*((1-3*a*a)*rhs[j]+(3*b*b-1)*rhs[j+1])/6;
    const cut=1-u**3*(10-15*u+6*u*u),cutSlope=-120*u*u*(1-u)**2;
    return [.096*value*cut,.096*(slope*cut+value*cutSlope)/end];
  };
}
function compareFirstRampCores(R116,R119,chart=null,end=null) {
  const physical=row=>row.integer_normal_support_numerators.map(x=>Number(x)/Number(row.common_denominator));
  const inputs=[["R116_original_22",physical(R116)],["R119_B_M24",physical(R119.exact_inputs.find(row=>row.name==='near_G_M24'))]];
  const original=chart?clampedOriginalChart(chart,end):null;
  const stations=[0,.005,.01,.02,.03,.04],delta=.0645,span=25/114*delta/.06,rows=[];
  for(const [name,c] of inputs){
    const levels=[],projected=[];
    for(const N of [1024,2048,4096]){
      const output=buildFirstRampCartesian(c,delta,.8,N,stations,(s,a,step,record)=>{
        if(N!==4096||(s!==.02&&s!==.04))return;
        const t=s/span,eta=.05,v=.36*(t<eta?t**3/eta**2-t**4/(2*eta**3):t-eta/2)/(1-eta);
        for(const M of [24,48,96]){
          const charts=[['frozen_original_inlet',.096,0,'first'],['frozen_physical_normal',.096,0,'normal']];
          if(original)charts.push(['actual_original_65_node_chart',...original(s),'first']);
          for(const [kind,h,ep,chartKind] of charts){
            const test=projectEquatorialStation(c,record,s,a,v,h,N,step,chartKind,.096,3072,M,3072,ep);
            projected.push({...test,chart:kind});
          }
        }
      });
      levels.push(output);
    }
    rows.push({name,levels,projected});
  }
  return {scope:"Same physical profile and material intervals. B24 and the older 22-mode mother are separate finite extrinsic inputs. Scalar finite samples, no native BVP or global certificate.",original_chart_supplied:!!original,actual_flow_end:end,rows};
}
const [r116,r119,chart,end]=process.argv.slice(2);
if(!r116||!r119||!!chart!==!!end)throw Error("Usage: node geometry_f9f458c8_cartesian_core_comparison.mjs R116.json R119.json [actual-original-chart.json actual-flow-end]");
const json=p=>JSON.parse(fs.readFileSync(p,'utf-8'));
console.log(JSON.stringify(compareFirstRampCores(json(r116),json(r119),chart?json(chart):null,end?Number(end):null),null,2));
