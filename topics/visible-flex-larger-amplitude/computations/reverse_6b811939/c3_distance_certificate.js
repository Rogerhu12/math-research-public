'use strict';
const {FFT}=require('./r389_receiver_core'),trial=require('./c3_distance_trial');
const e=2**-46,down=x=>x-e*(1+Math.abs(x)),up=x=>x+e*(1+Math.abs(x)),
 add=(a,b)=>[down(a[0]+b[0]),up(a[1]+b[1])],sub=(a,b)=>[down(a[0]-b[1]),up(a[1]-b[0])],
 mult=(a,b)=>{const v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [down(Math.min(...v)),up(Math.max(...v))];},
 inv=a=>{if(a[0]<=0)throw Error('positive divisor');return [down(1/a[1]),up(1/a[0])];},pt=x=>[x,x],mag=x=>Math.max(Math.abs(x[0]),Math.abs(x[1]));
const choose=[[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1],[1,5,10,10,5,1]];
function rootup(x){let r=Math.sqrt(Math.max(0,x))+1e-13*(1+x);if(r*r*(1-5e-16)-Number.MIN_VALUE<x)throw Error('sqrt enclosure');return r;}
const normupper=a=>rootup(a.reduce((s,v)=>up(s+up(v*v)),0));
function transform(h){const small=mult(h,inv(pt(5))),big=mult(small,pt(2)),sq=mult(mult(h,h),inv(pt(20))),minus=a=>[-a[1],-a[0]],z=pt(0);
 return [[pt(1),z,z],[pt(1),small,z],[pt(1),big,sq],[pt(1),minus(big),sq],[pt(1),minus(small),z],[pt(1),z,z]];}
function jetRows(rows,Q){const f=new FFT(Q);return rows.map(row=>{const a=new Float64Array(Q*27);for(let k=0;k<3;k++)for(let d=0;d<3;d++){let c=row.w.map(q=>q[k][d]);for(let j=0;j<3;j++){for(let q=0;q<Q;q++)a[q*27+9*k+3*j+d]=c[q];if(j<2)c=f.op(c,1);}}return a;});}
function patch(nodes,s,j,i,Q,h,k,ws,wq){const pts=Array.from({length:6},()=>Array(6)),z=pt(0);
 for(let a=0;a<6;a++)for(let b=0;b<6;b++){const node=nodes[i+(a>=3)],shift=27*((j+(b>=3))%Q),v=[z,z,z];
 for(let u=0;u<3;u++)for(let t=0;t<3;t++){if(ws[a][u][0]===0&&ws[a][u][1]===0||wq[b][t][0]===0&&wq[b][t][1]===0)continue;const c=mult(ws[a][u],wq[b][t]);
 for(let d=0;d<3;d++)v[d]=add(v[d],mult(c,pt(node[shift+u*9+t*3+d])));}pts[a][b]=v;}
 const diff=(P,axis,ds)=>{const as=P.length-(axis===0),bs=P[0].length-(axis===1),f=mult(pt(axis===0?as:bs),inv(ds));
 return Array.from({length:as},(_,a)=>Array.from({length:bs},(_,b)=>P[a][b].map((_,d)=>mult(f,sub(P[a+(axis===0)][b+(axis===1)][d],P[a][b][d])))));};
 const u=diff(pts,0,h),v=diff(pts,1,k),norm=P=>{const m=[0,0,0];for(const line of P)for(const x of line)for(let d=0;d<3;d++)m[d]=Math.max(m[d],mag(x[d]));return normupper(m);};
 let length=0;if(j===s)for(let a=0;a<5;a++)length=up(length+normupper(pts[a][0].map((x,d)=>mag(sub(x,pts[a+1][0][d])))));
 return {u,v,edgeP:pts[5],edgeV:v[5],ss:norm(diff(u,0,h)),sq:norm(diff(u,1,k)),qq:norm(diff(v,1,k)),length};}
function weights(n,t){return choose[n].map((c,i)=>c*t**i*(1-t)**(n-i));}
function center(P,wi,wj){const c=[0,0,0],r=[0,0,0];let sum=0;for(let i=0;i<wi.length;i++)for(let j=0;j<wj.length;j++){
 const wt=wi[i]*wj[j];for(let d=0;d<3;d++){const x=P[i][j][d],y=(x[0]+x[1])/2;c[d]+=wt*y;r[d]+=wt*(x[1]-x[0])/2;sum+=wt*mag(x);}}
 const padding=2e-12*(1+sum);return [c,normupper(r.map(a=>a+padding))];}
const dot=(a,b)=>a.reduce((s,x,j)=>s+x*b[j],0);
// Test guard^2 I - dPhi tensor dPhi is positive definite. All normal/error norms are upper estimates.
function check(u,v,du,dv,a,b,guard){
 const E=dot(u,u),F=dot(u,v),G=dot(v,v),nu=rootup(up(E+1e-12*(1+E))),nv=rootup(up(G+1e-12*(1+G)));
 const eu=down(E-2*nu*du-1e-10*(1+E+du**2)),gv=down(G-2*nv*dv-1e-10*(1+G+dv**2)),
 ferr=up(nu*dv+nv*du+du*dv+1e-10*(1+E+G+du*dv));
 const ia=inv(pt(guard)),ac=mult(ia,a),bc=mult(ia,b),ab=mult(ac,bc),ee=down(eu-up(mag(ac)**2)),gg=down(gv-up(mag(bc)**2)),ff=up(ferr+mag(sub(pt(F),ab)));
 return Math.min(ee,gg,down(down(ee*gg)-up(ff**2)));}
function certificate(rows,Q,p,M=8,guard=1.04,shortJ=12){if((M&(M-1))||M>32||Q%1)throw Error('dyadic subdivision 1..32 required');
 const nodes=jetRows(rows,Q),k0=2*Math.PI/Q,k=pt(k0),wq=transform(k),wk={4:[],5:[]};for(let l=0;l<M;l++)for(let n of [4,5])wk[n].push(weights(n,(l+.5)/M));
 const angle=Array.from({length:Q*M},(_,j)=>j*k0/M),zero=Float64Array.from(angle,()=>0);
 let prev=zero,length=0,worst=Infinity,where=[],failed=0,triangles=0,rimMax=-Infinity,minR2=Infinity,minAz=Infinity,rimLip=0,winding=0;
 for(let i=0;i+1<rows.length;i++){const lo=rows[i].s,hi=rows[i+1].s,h=sub(pt(hi),pt(lo)),ws=transform(h);
 const levels=[prev];for(let a=1;a<=M;a++){const s=a===M?hi:lo+(hi-lo)*a/M;levels.push(Float64Array.from(angle,q=>trial.pot(p,s,q)[0]));}prev=levels[M];
 const is=mult(pt(M),inv(h)),it=mult(pt(M),inv(k)),hs=up(h[1]/(2*M)),ks=up(k[1]/(2*M));
 for(let j=0;j<Q;j++){const P=patch(nodes,shortJ,j,i,Q,h,k,ws,wq);length=up(length+P.length);
 if(i+1===rows.length-1){
 const hull=(A,d)=>[Math.min(...A.map(z=>z[d][0])),Math.max(...A.map(z=>z[d][1]))],x=hull(P.edgeP,0),y=hull(P.edgeP,1),vx=hull(P.edgeV,0),vy=hull(P.edgeV,1),lowerAbs=a=>Math.max(a[0],-a[1],0);
 const r2=down(down(lowerAbs(x)**2)+down(lowerAbs(y)**2)),az=mult(sub(mult(x,vy),mult(y,vx)),inv([r2,up(up(mag(x)**2)+up(mag(y)**2))]));
 if(!(r2>0&&az[0]>0))throw Error('north azimuth');minR2=Math.min(minR2,r2);minAz=Math.min(minAz,az[0]);
 const raySide=a=>sub(mult(pt(3),a[1]),a[0]),ka=raySide(P.edgeP[0]),kb=raySide(P.edgeP[5]);
 if(ka[0]*ka[1]<=0||kb[0]*kb[1]<=0)throw Error('winding ray hits vertex');
 if((ka[0]>0)!==(kb[0]>0)){if(x[0]*x[1]<=0)throw Error('ambiguous ray crossing');if(x[0]>0)winding+=kb[0]>0?1:-1;}
 for(let b=0;b<M;b++){const z=j*M+b,zp=(z+1)%(Q*M),der=mult(it,sub(pt(prev[zp]),pt(prev[z])));rimLip=Math.max(rimLip,up(mag(der)*inv(mult(pt(guard),az))[1]));}
 }
 for(let a=0;a<M;a++)for(let b=0;b<M;b++){const [u,ur]=center(P.u,wk[4][a],wk[5][b]),[v,vr]=center(P.v,wk[5][a],wk[4][b]);
 const du=up(ur+up(P.ss*hs)+up(P.sq*ks)+1e-12),dv=up(vr+up(P.sq*hs)+up(P.qq*ks)+1e-12);
 const z=j*M+b,zp=(z+1)%(Q*M),a0=levels[a][z],a1=levels[a+1][z],b0=levels[a][zp],b1=levels[a+1][zp];
 for(const [A,B] of [[mult(is,sub(pt(a1),pt(a0))),mult(it,sub(pt(b1),pt(a1)))],[mult(is,sub(pt(b1),pt(b0))),mult(it,sub(pt(b0),pt(a0)))]]){const v0=check(u,v,du,dv,A,B,guard);triangles++;if(!(v0>0))failed++;if(v0<worst){worst=v0;where=[i,j,a,b];}}}}}
 for(const v of prev)rimMax=Math.max(rimMax,v);
 const upper=length,lower=down(rimMax/guard),R=down((lower/upper)**2-1e-12);
 const rho=Math.sqrt(minR2)-1e-11;if(up(rho*rho)>minR2||rho<0)throw Error('radius lower enclosure');
 return {Q,M,guard,trace:{rho,azimuthSlopeLower:minAz,lipschitzInAzimuth:rimLip,winding,chordLipschitz:rimLip<down(7*rho/11)&&winding===1},radialPatches:rows.length-1,triangles,failed,minimumPositiveTest:worst,where,southSetToNorthPointLower:lower,explicitPathUpper:upper,impliedRelativeFloor:failed?null:down((R-1)/(R+1)),scope:'continuous literal tensor-Hermite band and piecewise affine potential'};}
module.exports={certificate};