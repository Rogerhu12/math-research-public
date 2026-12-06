export function fixedProblem({state,z,hd,dat,times,makeScalarKWTimeJets,createFrozenMetric,makeScalarBVP,makeFixedTimeMetricMesh,makeDirectScalarTrial}){
 const kw=makeScalarKWTimeJets(hd,hd.normalization),mesh=makeFixedTimeMetricMesh(createFrozenMetric,dat,times),metric=mesh.mesh(state.eta).metric,bvp=makeScalarBVP(mesh,{},3,46,201,{warp:state.warp,kwWeight:(r,theta)=>kw.weight(r.tau,theta)}),trial=makeDirectScalarTrial(mesh,bvp,{...state,Z:z});
 return {kw,mesh,metric,trial,times,state,z};
}
export function angularPhysics(P,angles=161,M=32){
 const count=P.state.degree+1,hd=P.kw.coefficients(P.times[0]).v.length,a=P.state.warp,mode=3,AA=(1+a*a)/(1-a*a),BB=2*a/(1-a*a),angles0=Array.from({length:angles},(_,l)=>{const x=(l+.5)*Math.PI/angles,y=Math.atan2((1-a*a)*Math.sin(x),(1+a*a)*Math.cos(x)-2*a),J=3*(AA+BB*Math.cos(y)),JJ=-3*BB*Math.sin(y)*J;
 const cy=Float64Array.from({length:count},(_,j)=>Math.cos(j*y)),sy=Float64Array.from({length:count},(_,j)=>Math.sin(j*y)),cx=Float64Array.from({length:2*M+1},(_,j)=>Math.cos(j*x)/angles),sx=Float64Array.from({length:2*M+1},(_,j)=>Math.sin(j*x)/angles);const ch=Float64Array.from({length:hd},(_,j)=>Math.cos(j*x));return {cx,sx,cy,sy,J,JJ,theta:x/3,ch};});
 function sample(i,f){
 const tau=P.times[i]*(1-f)+P.times[i+1]*f,r=P.metric.at(tau),cf=P.trial.coefficients(i,f),chi=P.kw.cutoff(tau).chi,ff=Array.from({length:P.additionalWeakControl?11:P.weakPhase?9:P.materialWeakColumns?7:6},()=>new Float64Array(2*M+1)),w2=r.w*r.w,[g,dU,dk]=r.dEta;
 const physicalLoad=P.collectMaterialLoad?new Float64Array(M+1):null;
 const phase=P.weakPhase?.(tau-P.metric.southJoin),extra=P.additionalWeakControl?.(tau-P.metric.southJoin,r),hh=P.kw.coefficients(tau).v,facKW=-2*P.kw.A/P.kw.reference*chi;for(const {cx,sx,cy,sy,J,JJ,theta,ch} of angles0){let H=0;for(let j=0;j<hd;j++)H+=hh[j]*ch[j];const zeta=facKW*Math.tanh(H-P.kw.center);
  let v=0,p=0,q=0,vy=0,vyy=0,py=0;for(let j=0;j<count;j++){const [b,c,d]=cf[j];v+=b*cy[j];p+=c*cy[j];q+=d*cy[j];vy-=j*b*sy[j];vyy-=j*j*b*cy[j];py-=j*c*sy[j];}
  const va=J*vy,vaa=J*J*vyy+JJ*vy,pa=J*py,W=2*v-(p*p+va*va)/w2,bss=(q-r.u*p)/w2-1,btt=(vaa+r.u*p)/w2-1,bst=(pa-r.u*va)/w2,k=r.k,K=k/w2,F=bss*btt-bst*bst-K*W,fac=W**(-1.5),V=2*k*fac+3*w2*F*fac/W;
  if(!(W>0&&btt<0))throw Error('type');const dW=2*g*(2*v-W),ds=-2*g*(bss+1)-dU*p/w2,dt=-2*g*(btt+1)+dU*p/w2,db=-2*g*bst-dU*va/w2,dF=ds*btt+dt*bss-2*bst*db-(dk-2*g*k)*W/w2-K*dW,
  fst=-w2*Math.sqrt(W)*zeta/(4*v*v),
  eta=-w2*fac*(dF+F*(2*g-1.5*dW/W))+P.state.lambda*fst*(2*g+.5*dW/W),ar=[btt*fac,-bst*fac,(bss-chi*F/btt)*fac,V,eta,fst];
  if(P.materialWeakColumns){
   const g0=dU/Math.sqrt(W),pOver=p/r.w,qOver=va/r.w,det=K*W+F;
   const f0=w2*fac*(2*g*(det+bss+btt)+(K+1.5*F/W)*dW+dU*(pOver*btt-qOver*bst)/r.w)
            +P.state.lambda*fst*(2*g+.5*dW/W);
   ar[4]=-g0;ar[5]=-f0;ar[6]=-fst;
   function metricRows(profile,first){const [hg,hd]=profile,dWh=2*hg*(2*v-W),fH=w2*fac*(2*hg*(det+bss+btt)+(K+1.5*F/W)*dWh+hd*(pOver*btt-qOver*bst)/r.w)
    +P.state.lambda*fst*(2*hg+.5*dWh/W);ar[first]=-hd/Math.sqrt(W);ar[first+1]=-fH;}
   if(phase)metricRows(phase,7);
   if(extra)metricRows(extra,9);

  }
  if(physicalLoad)for(let j=0;j<=M;j++)physicalLoad[j]+=w2*fac*F*cx[j];
  for(let k=0;k<ff.length;k++){const h=ff[k],c=k===1?sx:cx,v=ar[k];for(let n=0;n<=2*M;n++)h[n]+=v*c[n];}
 }
 const rows=ff.map(row=>Array.from(row));
 if(physicalLoad)rows.materialLoad=physicalLoad;
 return rows;
 }
 return sample;
}
export function physicalCuts(P,{harmonicKnots=true}={}){
 const times=P.times,N=times.length-1,L=times[N],joined=P.metric.southJoin,knots=[joined,P.metric.northJoin,.25,.5,L-.25,L-.5].concat(P.metric.pieceBreaks.map(t=>joined+t),[.02632,.02732,.02832].map(t=>joined+t));
 if(P.trial.balance?.interval)knots.push(...P.trial.balance.interval);if(P.extraPhysicalCuts)knots.push(...P.extraPhysicalCuts);
 if(harmonicKnots)for(const t of (P.harmonicTimes??times))knots.push(t-.002,t+.002);
 const cuts=Array.from({length:N},()=>[0,1]);for(const t of knots){if(t<=0||t>=L)continue;let a=0,b=N;while(b-a>1){const k=(a+b)>>1;if(t>=times[k])a=k;else b=k;}const f=(t-times[a])/(times[a+1]-times[a]);if(f>0&&f<1)cuts[a].push(f);}
 return cuts.map(row=>Array.from(new Set(row)).sort((a,b)=>a-b));
}
