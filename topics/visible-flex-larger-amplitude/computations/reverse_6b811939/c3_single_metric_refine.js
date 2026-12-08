'use strict';
const F=require('./c3_frozen_arc_design'),A=require('./c3_cap_height_band'),polar=require('./threefold_receiver_north');
function target(x,y,state,read,o={}){
 const K=o.K||21,J=o.J||7,Q=o.Q||256,step=4+3*J,jets=F.prep(x,y,read,{Q,rad:o.rad||160,steps:o.steps||260,K,J});
 const old=state.z.filter((_,i)=>i%step<step-2),g=[],a=jets.model.angular,angular=Array.from({length:Q},(_,j)=>a(2*Math.PI*j/Q));
 for(const row of jets.rows){let A0=0,B0=0,la=0,lb=0;
  for(const [st,v] of row.rad){const k=st/(step-2)*step;la+=v*state.z[k+step-2];lb+=v*state.z[k+step-1];}
  for(let j=0;j<Q;j++){const t=row.e[j],U=t.base[0].slice(),V=t.base[1].slice();
   for(const [st,f,fs] of row.rad)for(let i=0;i<step-2;i++){const c=old[st+i],p=angular[j][i];for(let k=0;k<3;k++){U[k]+=c*fs*p[k];V[k]+=c*f*p[k+3];}}
   for(let k=0;k<3;k++){A0+=t.w*(U[k]-t.ds*V[k])**2;B0+=t.w*(t.dq*V[k])**2;}
  }if(!(A0>0&&B0>0))throw Error('target reference lost rank');g.push([row.s,Math.log(A0)+la,Math.log(B0)+lb]);}
 const {N,S,lambda}=A.input,L=g.at(-1)[0],ends=[S,N].map(([C,b0,S],k)=>{const e=polar.scalar({C,b0,S,radial:2048}).rows.at(-1),scale=k?1:lambda,R=scale*e.r,p=k?-e.p:e.p;return [2*Math.log(R),2*p/R,-2*(e.K/scale**2+p*p/(R*R))];});
 // Local quadratic derivatives are frozen at the nodes. Quintic Hermite uses both endpoint two-jets.
 const knots=g.map((a,i)=>{const k=Math.min(g.length-2,Math.max(i,1)),p=g[k-1],q=g[k],r=g[k+1],h=q[0]-p[0],l=r[0]-q[0],v=[a[0]];
  for(let j=1;j<3;j++){const d1=(q[j]-p[j])/h,d2=(r[j]-q[j])/l,dd=2*(d2-d1)/(h+l),der=(l*d1+h*d2)/(l+h)+(a[0]-q[0])*dd;v.push(a[j],der,dd);}return v;});
 return {L,knots,ends,width:L*.0125,Q,rad:o.rad||160,steps:o.steps||260};
}
function profile(g){
 const rows=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]];
 const H=(a,u,h,k)=>rows.reduce((s,row,i)=>s+a[i]*h**(i%3-k)*row.reduce((f,c,j)=>j<k?f:f+c*(k===2?j*(j-1):k===1?j:1)*u**(j-k),0),0);
 return (s,jet=false)=>{const z=g.knots;let a=0,b=z.length-1;while(b>a+1){const c=(a+b)>>1;if(s<z[c][0])b=c;else a=c;}const h=z[b][0]-z[a][0],u=(s-z[a][0])/h,t=[0,1].map(j=>{const q=z[a].slice(1+3*j,4+3*j).concat(z[b].slice(1+3*j,4+3*j));return [0,1,2].map(k=>H(q,u,h,k));});
 const i=s<g.L/2?0:1,d=i?s-g.L:s,v=Math.min(1,Math.abs(d)/g.width),w=v**3*(10-15*v+6*v*v),wp=v<1?(i?-1:1)*30*v*v*(1-v)**2/g.width:0,wpp=v<1?60*v*(1-v)*(1-2*v)/g.width**2:0,c=g.ends[i];
 const values=t.map((a,j)=>{const l=j?[c[0]+d*c[1]+.5*d*d*c[2],c[1]+d*c[2],c[2]]:[0,0,0];return [l[0]+w*(a[0]-l[0]),l[1]+wp*(a[0]-l[0])+w*(a[1]-l[1]),l[2]+wpp*(a[0]-l[0])+2*wp*(a[1]-l[1])+w*(a[2]-l[2])];});
 const [e,f]=values,A=Math.exp(e[0]),B=Math.exp(f[0]),K=-(.5*f[2]+.25*f[1]*(f[1]-e[1]))/A;return jet?{A,B,K}: [A,B];};

}
function solve(read,g,K){
 const ss=read('c3_peak_refine'),marker=" const mr=read('c3_metric_shape_spline')";if(!ss.includes(marker))throw Error('radial adapter signature');
 const m={exports:{}};new Function('module','require','process',ss.slice(0,ss.indexOf(marker))+"return p.exports;}module.exports={prepare};")(m,require,{argv:[]});
 const p=m.exports.prepare(read,K),Mr={exports:{}};
 const src=n=>{let s=read(n);if(n==='c3_frozen_arc_design'){const key='loss+=cw*price*price*wq;if(!lin)continue;';s=s.replace(key,'loss+=cw*(price*price+900*price**4)*wq;if(!lin)continue;').replace('let w=cw*wq*ds[i]','let w=cw*(1+1800*price*price)*wq*ds[i]');}return s;};
 const metricSrc=read('c3_metric_shape_spline'),needle="new Function('module','require','process',s)(model,require,{argv:[]});";
 if(!metricSrc.includes(needle))throw Error('metric parametrization signature');
 const payload=`const lo=s.indexOf('let la=0,lb=0;for(const [st,f] of ps)'),hi=s.indexOf('const denom=Math.sqrt(A*B);',lo);if(lo<0||hi<0)throw Error('fixed target polynomial point');s=s.slice(0,lo)+'[A,B]=locked(row.s);if(lin){dA.fill(0);dB.fill(0);}'+s.slice(hi);s=s.replace('d=4+3*J;','d=2+3*J;').replace('a.push(Array(9).fill(0),Array(9).fill(0));','');new Function('module','require','process','locked',s)(model,require,{argv:[]},locked);`;
 const req=n=>n.endsWith('c3_polar_pair_redesign')?p:require(n);
 new Function('module','require','process','locked',metricSrc.replace(needle,payload))(Mr,req,{argv:[]},profile(g));return Mr.exports.compile(src);
}
function embed(z,K,j0,j1){const w0=4+3*j0,w1=2+3*j1,r=Array(K*w1).fill(0);for(let i=0;i<K;i++)for(let j=0;j<w0-2;j++)r[i*w1+j]=z[i*w0+j];return r;}
module.exports={target,profile,solve,embed};