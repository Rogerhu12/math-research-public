import {createFocusedPolarComputation} from './2026-12-06-e68bc6c3-amplitude-frozen-conformal-threefold-solver.mjs';
import {createFrozenMetric} from './2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric.mjs';
/**
 * Produce the six derivatives of one material scalar on the complete annulus.
 * The polar cutoff circles are included. R484 separately realizes their full
 * scalar graphs. The trial is approximate and has a nonzero Gauss residual.
 * z.Z contains the concatenated cosine and sine columns, z.eps the solved
 * amplitude and z.gamma the fixed metric parameter. Use the six R487 46-mode files, 848 nodes on 847 radial panels.
 * jets is indexed by integer (radial panel index times ns + subpanel index).
 * Each flattened ring is [v,v_tau,v_theta,v_tautau,v_tautheta,v_thetatheta]
 * repeated for theta=j*pi/(3*na), j=0,...,na. onRing can consume each ring.
 */
export function buildR487Bidirectional(data,c,z,options={}){
 const K=createFocusedPolarComputation({frozenMetric:createFrozenMetric(data,{eta:options.eta??0,lambda:options.lambda??0,logBump:options.logBump}),radialOrder:6,angularOrder:4,warp:.43}),
 na=options.na??170,ns=options.ns??3,ma=options.ma??319,O=options.O??2.1031944,
 l=options.lo??4.70,h=options.hi??5.18,rows=K.mesh(z.gamma,c).R,num=rows.length,kn={na,ns,ma,O,jets:true,init:6};
 const t=[0],ri=[rows[0].at(0)];for(let i=0;i<num;i++)for(let j=0;j<ns;j++){const at=x=>rows[i].at((j+x)/ns),r0=at(0),r1=at(1);
 t.push(t.at(-1)+(r0.dt+4*at(.5).dt+r1.dt)/(6*ns));ri.push(r1);}
 if(!(l<h&&t[0]<l&&h<t.at(-1)))throw Error('cutoff interval outside bridge');
 const jL=t.findIndex(x=>x>=l),jR=t.findIndex(x=>x>=h),S=K.radialScalar(c,z,{...kn,maxRow:Math.min(num-1,Math.floor(jR/ns)+1)}),
 N=K.radialScalar(c,z,{...kn,anchor:num,backward:true,minRow:Math.max(0,Math.floor(jL/ns)-1),z0:options.zNorth??4.20644613});
 const jets=new Map(),result={peak:0,minW:Infinity,maxRadius:0,maxShape:0,peakRing:null,maxShapeRing:null,minWRing:null,integratedMax:0,perRing:[],period:[S.initialClock,N.initialClock],na,ns};
 let prev=0;
 for(let k=0;k<t.length;k++){const r=ri[k],w2=r.w*r.w,d=h-l,x=Math.min(1,Math.max(0,(t[k]-l)/d)),b=x**3*(10+x*(-15+6*x)),db=30*x*x*(1-x)**2/d,ddb=60*x*(1-x)*(1-2*x)/(d*d);
 let L=S.jets.get(k),H=N.jets.get(k);if(!L)L=H;if(!H)H=L;if(!L)throw Error('incomplete annular overlap');
 const v=new Float64Array(L.length);let ringPeak=0;
 for(let j=0;j<=na;j++){const ix=6*j;for(let a=0;a<6;a++)v[ix+a]=(1-b)*L[ix+a]+b*H[ix+a];
 const e0=H[ix]-L[ix],e1=H[ix+1]-L[ix+1],e2=H[ix+2]-L[ix+2];v[ix+1]+=db*e0;v[ix+3]+=2*db*e1+ddb*e0;v[ix+4]+=db*e2;
 const [a,a1,a2,a11,a12,a22]=v.subarray(ix,ix+6),W=2*a-(a1*a1+a2*a2)/w2,A=(a11-r.u*a1)/w2-1,B=(a12-r.u*a2)/w2,C=(a22+r.u*a1)/w2-1,F=A*C-B*B-r.k*W/w2,shape=(Math.abs(A+C)+Math.hypot(A-C,2*B))/(2*Math.sqrt(W));
 ringPeak=Math.max(ringPeak,Math.abs(F));if(Math.abs(F)>result.peak){result.peak=Math.abs(F);result.peakRing=[k/ns,j,r.w,t[k],F];}
 if(W<result.minW){result.minW=W;result.minWRing=[k/ns,j,r.w,t[k]];}if(shape>result.maxShape){result.maxShape=shape;result.maxShapeRing=[k/ns,j,r.w,t[k]];}result.maxRadius=Math.max(result.maxRadius,Math.sqrt(2*a));}
 if(k)result.integratedMax+=(t[k]-t[k-1])*(ringPeak+prev)/2;prev=ringPeak;result.perRing.push([k/ns,t[k],r.w,ringPeak]);
 if(options.onRing)options.onRing(k,r,t[k],v);if(options.retain!==false)jets.set(k,v);}
 return {jets,...result};
}
