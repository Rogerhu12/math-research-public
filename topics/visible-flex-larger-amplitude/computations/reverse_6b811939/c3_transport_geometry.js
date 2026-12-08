'use strict';
// Each entry is an independently evaluated time slice. Full radial/azimuthal
// samples are streamed; no fit-point jets are reused in these geometry audits.
const T=require('./c3_coherent_transport_movie'),MC=require('./c3_marked_cartesian_collocation'),D=require('./c3_direct_geometric_phase'),A=require('./c3_active_cold'),Cap=require('./c3_cap_height_band');
const d=(u,v)=>u[0]*v[0]+u[1]*v[1]+u[2]*v[2],rp=2*Math.PI/3;
function seven(pairs,z){const p=[...pairs,[[0,0,z],[0,0,z]]],N=96;let best=0;for(let i=0;i<=N;i++)for(let j=0;j<=N-i;j++){const w=[i/N,j/N,1-(i+j)/N];let a=0,b=0;for(let k=0;k<3;k++){a+=w[k]*p[k][0][2];b+=w[k]*p[k][1][2];}let total=0,r=0,s=0,c=0;for(let k=0;k<3;k++){const [u,v]=p[k],l=u[2]-a,m=v[2]-b;total+=w[k]*(u[0]**2+u[1]**2+v[0]**2+v[1]**2+l*l+m*m);r+=w[k]*(u[0]*v[0]+u[1]*v[1]);s+=w[k]*(u[0]*v[1]-u[1]*v[0]);c+=w[k]*l*m;}best=Math.max(best,total-2*(Math.hypot(r,s)+Math.abs(c)));}return Math.sqrt(best);}
function audit(b,base,opts,x,schedule,emit=()=>{}){
 const {K,J,M,lambda}=opts,{a,b:B,na,nb}=T.parts(J,K,M),{Q=42,N=84,uts=16,diamRows=90,full=false,capSupport}=schedule;
 if(Q%2||!(uts>=1))throw Error('even angles and at least two time slices required');
 const stations=T.radialGrid(b,N,full),ds=Array.from({length:diamRows},(_,j)=>b.L*j/(diamRows-1)),take=new Set(ds);for(const s of ds)if(!stations.includes(s))stations.push(s);stations.sort((a,b)=>a-b);
 const v=(clock,p,h,ac,bc)=>{const t=clock.at(p+h).v,y=[t.X,t.U,t.V,t.ss,t.sp,t.pp].map(a=>a.slice());
 function update(cols,alpha,angle,offset){for(const [id,z] of cols){const f=alpha(id)*x[offset+id];if(f)for(let k=0;k<6;k++){const q=T.rot(z[k],angle);for(let j=0;j<3;j++)y[k][j]+=f*q[j];}}}
 update(ac,()=>1,lambda*h,0);if(h)for(let l=1;l<=M;l++)update(bc,id=>{const mode=B[id];return !!mode[3]===(mode[1]===2)?1-Math.cos(3*l*h):Math.sin(3*l*h);},h,na+(l-1)*nb);return y;};
 const states=[];let D0=0;for(let phase=0;phase<=uts;phase++){const u=phase/uts,h=Math.PI*u/3,pts=[...b.cap],pairs=[];let gm=0,where,cc=b.capC,cAt=null,minArea=Infinity,minDet=Infinity,support=Math.min(...(capSupport||[Infinity])),rms=0;
 for(const s of stations){const clock=D.clock(base,s);for(let j=0;j<Q;j++){const p=rp*j/Q,ac=MC.col(s,p,0,b.L,b.mark,K,a),bc=h?MC.col(s,p,0,b.L,b.mark,K,B):[],Y0=v(clock,p,0,ac,[]),Y=h?v(clock,p,h,ac,bc):Y0,ref=T.form(Y0),g=MC.obs(Y,ref);if(g.gram>gm){gm=g.gram;where=[s,p];}if(g.C>cc){cc=g.C;cAt=[s,p];}minArea=Math.min(minArea,g.area);minDet=Math.min(minDet,g.det);support=Math.min(support,d(g.N,[Y[0][0],Y[0][1],Y[0][2]-2.4]));rms+=g.j[0]**2+2*g.j[1]**2+g.j[2]**2;if(s===b.mark&&(j===0||j*2===Q))pairs.push([Y0[0],Y[0]]);if(take.has(s))for(let k=0;k<3;k++)pts.push(T.rot(Y[0],k*rp));}}
 const diameter=A.diameter(pts);if(!phase)D0=diameter.D;const lower=Math.max(seven(pairs,0),seven(pairs,Cap.input.H));const row={u,g:gm,gAt:where,C:cc,cAt,CD0:cc*D0,D:diameter.D,minArea,minDet,support,rms:Math.sqrt(rms/(stations.length*Q)),mark:lower/D0,absoluteSeven:lower};states.push(row);emit(row);}
 return {N:stations.length,Q,uts,diamRows,D0,maxG:Math.max(...states.map(v=>v.g)),maxCD0:Math.max(...states.map(v=>v.CD0)),minSupport:Math.min(...states.map(v=>v.support)),endMaterial:states.at(-1).mark,states};}
module.exports={audit,seven};