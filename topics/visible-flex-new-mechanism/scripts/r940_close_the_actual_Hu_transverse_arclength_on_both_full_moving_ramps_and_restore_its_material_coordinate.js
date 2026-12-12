'use strict';
const {bernsteinJets, evaluateHuCartesianFilm, buildClosedHuScrewTransition}=require('./r940_join_the_two_actual_Hu_elbow_faces_by_full_Cartesian_ramps_and_release_their_common_rigid_pose.js');

// On each ramp the second coordinate grows from the fixed near face to the far face.
// The third mixed derivative of the old position is used only to differentiate
// the length equation a second time along the longitudinal material coordinate.
function makeHuEqualLengthFibers(base,balanced,openScrew,build,seed,t,side,edge=.23,refine=2){
 const field=evaluateHuCartesianFilm(base,balanced,openScrew,build,seed,t);
 const p=seed.options,W=p.cut*base.bend,K=base.elbow*(1-t),yaw=t*p.yaw;
 const theta=yaw,co=Math.cos(theta),sn=Math.sin(theta);
 const far=openScrew(base,balanced,t*p.pitch,0),old=balanced.make(0,22);
 const nodes=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],wts=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],combine=(a,b,x)=>a.map((v,k)=>v+x*b[k]);
 const diff=(a,b)=>combine(a,b,-1);
 const chart=u=>side===1?base.straight+u:base.period-u;
 function taper(x){if(x<=0)return [0,0,0];if(x>=1)return [1,0,0];const g=x*(1-x);
  return [x*x*x*(10-15*x+6*x*x),30*g*g,60*g*(1-2*x)];}
 const cache=new Map(),scale=edge*W;
 function at(u){
  if(cache.has(u))return cache.get(u);
  const v=chart(u),f=field.at(v),h=u/W, near=old.ring(v);
  const d=(u<W/2?1:-1), w=taper((d===1?u:W-u)/scale);
  const cut=[w[0],d*w[1]/scale,w[2]/(scale*scale)];
  const blend=taper(h), fs=far.at(v), omega2=far.omega**2;
  const by=bernsteinJets(seed.md,h,W),nj=(seed.nd+1)*(seed.md-5);
  const slopes=Array.from({length:3},(_,k)=>Array.from({length:seed.nd+1},(_,i)=>{
   let a=0;for(let j=3;j<=seed.md-3;j++){const idx=k*nj+i*(seed.md-5)+j-3;
    a+=(t*seed.x[idx]+4*t*(1-t)*seed.mid[idx])*by[j][1];}return a*([side,1,side][k]);}));
  const part=s=>{
   const jet=f.at(s);jet[2]=jet[2].map(x=>side*x);jet[4]=jet[4].map(x=>side*x);
   const a=K*s,cc=Math.cos(a),ss=Math.sin(a),j=1-K*near.x;
   const nss=[-K*j*ss,K*j*cc,0],nssu=[K*K*near.c*ss*side,-K*K*near.c*cc*side,0];
   const farjet=fs.at(s),rot=x=>[co*x[0]+sn*x[2],x[1],-sn*x[0]+co*x[2]];
   const bss=rot(farjet[3]),bssu=rot([-omega2*farjet[2][0]*side,-omega2*farjet[2][1]*side,0]);
   const ex=bernsteinJets(seed.nd,(side*s+.4)/.8,.8);
   const third=nssu.map((x,k)=>x+blend[0]*(bssu[k]-x)+blend[1]/W*(bss[k]-nss[k])+ex.reduce((sum,row,i)=>sum+row[2]*slopes[k][i],0));
   return [...jet,third];
  };
  const descriptor={part,cut};cache.set(u,descriptor);return descriptor;
 }
 const splits=[0,1,edge,1-edge,...[.15,.3,.7,.85,1].map(y=>y/p.cut)].filter(y=>y>=0&&y<=1).sort((a,b)=>a-b);
 const intervals=[];for(let i=0;i+1<splits.length;i++)if(splits[i]<splits[i+1])for(let j=0;j<refine;j++)
  intervals.push([W*(splits[i]+(splits[i+1]-splits[i])*j/refine),W*(splits[i]+(splits[i+1]-splits[i])*(j+1)/refine)]);
 function quadrature(lo,hi){let out=[];for(let k=0;k<4;k++)for(let sg of [-1,1])out.push([(lo+hi+sg*nodes[k]*(hi-lo))/2,wts[k]*(hi-lo)/2]);return out;}
 return {W,chart,atS(s){
   const beg=at(0).part(s),end=at(W).part(s);
   const linear=[0,1,3].map(i=>diff(end[i],beg[i]).map(x=>x/W));
   const local=new Map();
   function jets(u){
    if(local.has(u))return local.get(u);
    const ob=at(u), originals=ob.part(s),chi=ob.cut,deltas=[0,1,3].map((j,i)=>diff(originals[j],combine(beg[j],linear[i],u)));
    const c=originals.map(z=>z.map(v=>chi[0]*v));
    for(let i=0;i<3;i++){
     const d=deltas[i],j=[0,1,3][i],k=[2,4,6][i];
     c[j]=d.map(v=>chi[0]*v);
     c[k]=d.map((v,l)=>chi[1]*v+chi[0]*(originals[k][l]-linear[i][l]));
    }
    c[5]=deltas[0].map((v,l)=>chi[2]*v+2*chi[1]*(originals[2][l]-linear[0][l])+chi[0]*originals[5][l]);
    const val=[originals,c];local.set(u,val);return val;
   }
   const gauss=intervals.flatMap(bounds=>quadrature(...bounds)).map(([u,w])=>[jets(u),w]);
   function ld(lambda,all=false){
    let L=0,dl=0,ds=0,dll=0,dls=0,dss=0,min=Infinity;
    for(const [[j,c],q] of gauss){const vel=combine(j[2],c[2],lambda),speed=Math.hypot(...vel);min=Math.min(min,speed);
     const unit=vel.map(x=>x/speed),a=dot(unit,c[2]);L+=q*speed;dl+=q*a;
     if(all){const vs=combine(j[4],c[4],lambda),b=dot(unit,vs);ds+=q*b;dll+=q*(dot(c[2],c[2])-a*a)/speed;
      dls+=q*(dot(unit,c[4])+(dot(c[2],vs)-a*b)/speed);
      dss+=q*(dot(unit,combine(j[6],c[6],lambda))+(dot(vs,vs)-b*b)/speed);}
    }return {L,dl,ds,dll,dls,dss,min};}
   const lower=ld(-1);let hi=0,upper=ld(0);
   if(lower.L>=W)return {failed:true,minus:lower.L/W,zero:upper.L/W};
   while(upper.L<W&&hi<8){hi=hi===0?.15:hi*2;upper=ld(hi);}
   if(upper.L<W)return {failed:true,minus:lower.L/W,zero:ld(0).L/W,upper:upper.L/W};
   let lo=-1,x=(lo+hi)/2;for(let k=0;k<36;k++){const a=ld(x);if(Math.abs(a.L-W)<2.e-14*W)break;
    if(a.L>W)hi=x;else lo=x;const nx=x-(a.L-W)/a.dl;x=a.dl>0&&nx>lo&&nx<hi?nx:(lo+hi)/2;}
   const a=ld(x,true),xs=-a.ds/a.dl,xss=-(a.dss+2*a.dls*xs+a.dll*xs*xs)/a.dl;
   function value(u){const [j,c]=jets(u),J=j.slice(0,6).map((z,k)=>combine(z,c[k],x));
    J[1]=combine(J[1],c[0],xs);J[3]=combine(combine(J[3],c[1],2*xs),c[0],xss);
    J[4]=combine(J[4],c[2],xs);return J;}
   function primitive(lo,hi){let th=0,ths=0;
    for(const [u,w] of quadrature(lo,hi)){const j=value(u),speed=Math.hypot(...j[2]);
     th+=w*speed;ths+=w*dot(j[2],j[4])/speed;}return [th,ths];}
   const cumul=[[0,0]];
   for(const [l,h] of intervals){const [z,d]=primitive(l,h);cumul.push([cumul.at(-1)[0]+z,cumul.at(-1)[1]+d]);}
   function evaluate(u){let i=intervals.findIndex(z=>z[1]>=u);if(i<0)i=intervals.length-1;
    const dp=primitive(intervals[i][0],u),theta=cumul[i][0]+dp[0],thetaS=cumul[i][1]+dp[1];
    const j=value(u),speed=Math.hypot(...j[2]),unit=j[2].map(v=>v/speed),T=combine(j[1],unit,-thetaS);
    const ref=1-base.elbow*old.ring(chart(Math.min(W,Math.max(0,theta)))).x;
    const e=dot(T,T)/ref**2-1,f=dot(T,unit)/ref;
    return {j,theta,thetaS,ref,gram:(Math.abs(e)+Math.hypot(e,2*f))/2};}
   return {lambda:x,slope:a.dl/W,lambdaS:xs,lambdaSS:xss,error:a.L/W-1,minus:lower.L/W,minimumSpeed:a.min,
     endSlope:cumul.at(-1)[1],evaluate,value,third:u=>jets(u)[0][6]};
 }};
}

function scanArcFilm(tools,nt,ns,ny,edge=.23,refine=2){
 const {base,bal,open,build,arc,seed}=tools;
 const peak={gram:[0],focal:[0],ordinary:[0],minus:[0],derivativeError:[0],lambda:[0],seam:[0]},minimum={speed:Infinity,slope:Infinity,area:Infinity},bad=[];
 const update=(k,p,where)=>{if(p>peak[k][0])peak[k]=[p,...where];};const dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0);
 const chartJets=(j,t,s,v,ratio,points)=>{const [x,a,b,c,d,e]=j,n=[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
 const area=Math.hypot(...n),E=dot(a,a),F=dot(a,b),G=dot(b,b),h=n.map(x=>x/area),b11=dot(h,c),b12=dot(h,d),b22=dot(h,e);
 const tr=(G*b11+E*b22-2*F*b12)/(area*area),k=(b11*b22-b12*b12)/(area*area);
 minimum.area=Math.min(minimum.area,area/ratio);update('focal',.270259*(Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-4*k)))/2,[t,s,v]);points.push([...x,...h,s,v]);
 };
 let tests=0,pairs=0,fibers=0;
 for(let k=0;k<nt;k++){const t=k/(nt-1),points=[];
 const f=evaluateHuCartesianFilm(base,bal,open,build,seed,t),W=seed.options.cut*base.bend,
  cuts=[arc(base,bal,open,build,seed,t,1,edge,refine),arc(base,bal,open,build,seed,t,-1,edge,refine)];
 for(let a=0;a<ns;a++){const s=-.4+.8*a/(ns-1);
  for(let j=0;j<2;j++){const pan=cuts[j],fiber=pan.atS(s);fibers++;update('minus',fiber.minus,[t,s,j]);if(fiber.failed){bad.push([t,s,j,fiber]);continue;}
   minimum.speed=Math.min(minimum.speed,fiber.minimumSpeed);minimum.slope=Math.min(minimum.slope,fiber.slope);
   update('seam',Math.max(Math.abs(fiber.error),Math.abs(fiber.endSlope)),[t,s,j]);update('lambda',Math.abs(fiber.lambda),[t,s,j,fiber.lambda]);
   for(let l=0;l<=ny;l++){const u=W*l/ny,v=pan.chart(u),q=fiber.evaluate(u);tests++;
    update('gram',q.gram,[t,s,v]);chartJets(q.j,t,s,v,q.ref,points);}
   if(a===Math.floor(ns/2)&&k===Math.floor(nt/2)){
    const u=.437*W,ds=1e-5,check=[];
    const lo=pan.atS(s-ds),hi=pan.atS(s+ds),center=fiber.value(u),l=lo.value(u),h=hi.value(u);
    for(const [from,to] of [[0,1],[1,3],[2,4]])for(let i=0;i<3;i++)check.push(Math.abs((h[from][i]-l[from][i])/(2*ds)-center[to][i])/(1+Math.abs(center[to][i])));
    update('derivativeError',Math.max(...check),[t,s,j]);
   }
  }
  for(const [v0,v1] of [[0,base.straight],[base.straight+W,base.period-W]])for(let i=0;i<=12;i++){
   const v=v0+(v1-v0)*i/12,obj=f.at(v),j=obj.at(s),a=j[1],b=j[2],e=dot(a,a)/(obj.J*obj.J)-1,h=dot(a,b)/obj.J,g=dot(b,b)-1;
   update('gram',(Math.abs(e+g)+Math.hypot(e-g,2*h))/2,[t,s,v]);chartJets(j,t,s,v,obj.J,points);}
 }
 for(let i=0;i<points.length;i++)for(let j=0;j<i;j++){const a=points[i],b=points[j],x=a[0]-b[0],y=a[1]-b[1],z=a[2]-b[2],d2=x*x+y*y+z*z;if(d2<1e-18)continue;
   const Q=.540518/d2;update('ordinary',Q*Math.abs(x*a[3]+y*a[4]+z*a[5]),[t,...a.slice(6),...b.slice(6)]);
   update('ordinary',Q*Math.abs(x*b[3]+y*b[4]+z*b[5]),[t,...b.slice(6),...a.slice(6)]);pairs+=2;}
 }
 return {peak,minimum,failed:bad,fibers,pairs,tests,nt,ns,ny,edge,refine};}
module.exports={makeHuEqualLengthFibers,scanArcFilm};

if(require.main===module){
 const base=require('./r940_bend_a_complete_closed_section_of_the_Hu_groove_through_its_true_material_axial_sliding_and_price_every_spatial_jet.js');
 const bal=require('./r940_balance_each_Hu_groove_curvature_birth_inside_its_own_ramp_and_keep_two_complete_width_sectors_exact.js')(base);
 const open=require('./r940_continue_the_positive_side_of_the_Hu_elbow_through_two_moving_parabolic_stations_as_an_exact_open_screw_patch.js');
 const seed=require('../computations/20261212-hu-zero-yaw-physical-time-ramp-fields.json');
 const result=scanArcFilm({base,bal,open,build:buildClosedHuScrewTransition,arc:makeHuEqualLengthFibers,seed},7,9,35);
 console.log(JSON.stringify(result));
}
