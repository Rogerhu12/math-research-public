'use strict';
// The receiver has two material mirror symmetries. Apply the inward-ball inequality
// to every pair from its finite Cartesian grid. Source curvature comes from a separate
// differentiation of both first and second physical jets at every radial station.
const {A}=require('./r389_two_cap_tail_cold');
const {prepare}=require('./north_grafted_port');
function finiteDiameter(points){
 function build(pts){const lo=[Infinity,Infinity,Infinity],hi=[-Infinity,-Infinity,-Infinity];for(const a of pts)for(let k=0;k<3;k++){lo[k]=Math.min(lo[k],a[k]);hi[k]=Math.max(hi[k],a[k]);}
  let node={lo,hi,size:pts.length};if(pts.length<=14)node.pts=pts;else{let b=0;for(let i=1;i<3;i++)if(hi[i]-lo[i]>hi[b]-lo[b])b=i;pts.sort((a,c)=>a[b]-c[b]);let h=pts.length>>1;node.A=build(pts.slice(0,h));node.B=build(pts.slice(h));}return node;}
 let best=0,arg=[],pairs=0,boxes=0;
 function bound(a,b){return (a.hi[0]+b.hi[0])**2+(a.hi[1]+b.hi[1])**2+Math.max(a.hi[2]-b.lo[2],b.hi[2]-a.lo[2])**2;}
 function rec(a,b){boxes++;if(bound(a,b)<best-1e-11)return;
  if(a.pts&&b.pts){for(const p of a.pts)for(const q of b.pts){pairs++;let z=(p[0]+q[0])**2+(p[1]+q[1])**2+(p[2]-q[2])**2;if(z>best){best=z;arg=[p[3],q[3]];}}return;}
  let next;if(a===b)next=[[a.A,a.A],[a.A,a.B],[a.B,a.B]];else if(!a.pts&&(b.pts||a.size>=b.size))next=[[a.A,b],[a.B,b]];else next=[[a,b.A],[a,b.B]];next.sort((u,v)=>bound(...v)-bound(...u));for(const c of next)rec(...c);}
 const root=build(points);rec(root,root);return {diam:Math.sqrt(best),arg,pairs,boxes,count:points.length};}
function run(caseSpec,opt={}){
 let q=opt.Q||256,j=opt.j||35,nr=opt.nr||21,jc=opt.capJ||17,steps=opt.steps||320;if((q&(q-1))||q<64)throw Error('power-of-two angle grid required');
 const s=prepare(jc,nr),c=s.d.cap(),tr=s.integrate(caseSpec,{j,q:opt.gcq||256,steps:steps*2}),ft=new A.FFT(q),rows=[];let maxC=0,G=0;
 const angles=Array.from({length:q},(_,i)=>2*Math.PI*i/q),co=angles.map(t=>Array.from({length:Math.max(j,jc)+1},(_,k)=>Math.cos(2*k*t))),si=angles.map(t=>Array.from({length:Math.max(j,jc)+1},(_,k)=>Math.sin(2*k*t)));
 function fieldsCap(x){let a=c.coeff(x),L=c.metric(x);return angles.map((_,i)=>{let l=0,m=0;for(let k=0;k<a.length;k++){l+=co[i][k]*a[k][0];m+=si[i][k]*a[k][1];}return [L,l,m];});}
 function fieldsSh(r){const u=r.y,R=u[2*j+1];return angles.map((_,i)=>{let n=u[0],m=0;for(let k=1;k<=j;k++){n+=u[k]*co[i][k];m+=u[j+k]*si[i][k];}return [1,(r.K*R*R+m*m)/(R*n),m/R];});}
 let f=angles.map(t=>[0,0,0,Math.cos(t),Math.sin(t),0,-Math.sin(t),Math.cos(t),0,0,0,1]);
 function rate(v,d){let y=Array(12);for(let k=0;k<3;k++){y[k]=d[0]*v[3+k];y[3+k]=d[0]*d[1]*v[k+9];y[k+6]=d[0]*d[2]*v[k+9];y[k+9]=-d[0]*(d[1]*v[k+3]+d[2]*v[k+6]);}return y;}
 function advance(a,b,c,h){for(let i=0;i<q;i++){const y=f[i],u=rate(y,a[i]),v=rate(y.map((t,k)=>t+h*u[k]/2),b[i]),z=rate(y.map((t,k)=>t+h*v[k]/2),b[i]),w=rate(y.map((t,k)=>t+h*z[k]),c[i]);for(let k=0;k<12;k++)y[k]+=h*(u[k]+2*v[k]+2*z[k]+w[k])/6;}}
 function audit(r,ii,index){
  const V=[0,1,2].map(k=>ft.op(f.map(x=>x[k]),1).map(v=>v/r)),Vq=V.map(z=>ft.op(z,1).map(v=>v/r)),Uq=[3,4,5].map(k=>ft.op(f.map(x=>x[k]),1).map(v=>v/r));
  for(let i=0;i<=q/4;i++){const y=f[i],U=y.slice(3,6),v=V.map(z=>z[i]),N=[U[1]*v[2]-U[2]*v[1],U[2]*v[0]-U[0]*v[2],U[0]*v[1]-U[1]*v[0]],area=Math.hypot(...N);
   let E=0,F=0,H=0,ss=0,sq=0,qq=0;for(let k=0;k<3;k++){N[k]/=area;E+=U[k]*U[k];F+=U[k]*v[k];H+=v[k]*v[k];ss+=N[k]*y[9+k]*ii[i][1];sq+=N[k]*Uq[k][i];qq+=N[k]*Vq[k][i];}
   const det=E*H-F*F,mean=(E*qq-2*F*sq+H*ss)/(2*det);maxC=Math.max(maxC,Math.abs(mean)+Math.sqrt(Math.max(0,mean*mean-(ss*qq-sq*sq)/det)));G=Math.max(G,Math.abs((E+H)/2-1)+Math.hypot((E-H)/2,F));rows.push([y[0],y[1],y[2],...N,index,i]);}}
 let cp=c.coeff(0);maxC=Math.max(Math.abs(cp[0][0]+cp[1][0]),Math.abs(cp[0][0]-cp[1][0]));rows.push([0,0,0,0,0,1,0,0]);
 let a=fieldsCap(0);for(let t=0;t<steps;t++){let b=fieldsCap((t+.5)/steps),d=fieldsCap((t+1)/steps);advance(a,b,d,1/steps);audit((t+1)/steps*c.metric((t+1)/steps),d,t+1);a=d;}
 a=fieldsSh(tr.rows[0]);for(let t=0;t<steps;t++){let b=fieldsSh(tr.rows[2*t+1]),d=fieldsSh(tr.rows[2*t+2]);advance(a,b,d,caseSpec.E/steps);audit(tr.rows[2*t+2].y[2*j+1],d,t+steps+1);a=d;}
 const pts=rows.map((a,i)=>[Math.abs(maxC*a[0]+a[3]),Math.abs(maxC*a[1]+a[4]),maxC*a[2]+a[5],i]);const bound=finiteDiameter(pts),ends=bound.arg.map(i=>rows[i]);return {caseSpec,j,q,nr,jc,steps,C:maxC,G,centerCloud:bound,roll:bound.diam+2,ends};}
if(require.main===module)console.log(JSON.stringify(run(JSON.parse(process.argv[2]),JSON.parse(process.argv[3]||'{}'))));
module.exports={run,finiteDiameter};
