'use strict';

// Fixed material (s,q) chart. A scalar jet is [v,v_s,v_q,v_ss,v_sq,v_qq].
const TAU=2*Math.PI;
const V=(a,b,c)=>[a,b,c];
const add=(x,y)=>x.map((v,i)=>v+y[i]);
const mul=(x,y)=>V(x[0]*y[0],x[1]*y[0]+x[0]*y[1],x[2]*y[0]+2*x[1]*y[1]+x[0]*y[2]);
const times=(x,c)=>x.map(v=>v*c);
const product=(s,q)=>[s[0]*q[0],s[1]*q[0],s[0]*q[1],s[2]*q[0],s[1]*q[1],s[0]*q[2]];
function poly(a,x) {
  let p=V(0,0,0);
  for(let j=a.length-1;j>=0;--j)p=add(mul(p,x),V(a[j],0,0));
  return p;
}
function radial(s,L,n) {
  const x=V(s/L,1/L,0),y=V(1-s/L,-1/L,0),z=add(times(x,2),V(-1,0,0));
  const h=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5]];
  const ends=[...h.map((a,k)=>times(poly(a,x),L**k)),...h.map((a,k)=>times(poly(a,y),(-L)**k))];
  const window=times(mul(mul(mul(x,x),x),mul(mul(y,y),y)),64);
  const leg=[V(1,0,0),z];
  for(let k=2;k<n;++k)leg.push(times(add(times(mul(z,leg[k-1]),2*k-1),times(leg[k-2],1-k)),1/k));
  return {ends,free:leg.slice(0,n).map(v=>mul(window,v))};
}
function harmonic(k,q,odd) {
  const v=odd?Math.sin(k*q):Math.cos(k*q),d=k*(odd?Math.cos(k*q):-Math.sin(k*q));
  return V(v,d,-k*k*v);
}
function dft(a) {
  const modes=[],n=a.length;
  for(let k=0;k<n/2;k+=3) {
    let c=0,s=0;
    for(let j=0;j<n;j++){const t=TAU*k*j/n; c+=a[j]*Math.cos(t);s+=a[j]*Math.sin(t);}
    modes.push([k,c*(k?2:1)/n,s*2/n]);
  }
  return modes;
}
function fourierJet(modes,q,d) {
  const r=V(0,0,0);
  for(const [k,c,s] of modes)for(let l=0;l<3;++l){
    const phase=k*q+(l+d)*Math.PI/2;
    r[l]+=k**(l+d)*(c*Math.cos(phase)+s*Math.sin(phase));
  }
  return r;
}
function makePorts(rims) {
  const out=[[],[]];
  // Lower spectral differentiation order by using physical w_q,w_sq,w_qq.
  for(const rim of rims) {
    const modes=k=>dft(rim.map(k));
    const q=modes(v=>v.dw[1]),sq=modes(v=>v.ddw[1]),ss=modes(v=>v.ddw[0]),qq=modes(v=>v.ddw[2]);
    out[0].push([q,0,1],[sq,0,1],[ss,1,1]);
    out[1].push([qq,0,.5],[sq,1,.5],[ss,2,.5]);
  }
  return out;
}
function portJets(defs,q){return defs.map(([cs,d,scale])=>times(fourierJet(cs,q,d),scale));}
function form(a) {
  const [E,F,G]=a.g,D=a.det,[u,v]=a.dw,[x,y,z]=a.B0;
  const h=[z/D,-2*y/D,x/D], grad=[(G*u-F*v)/D,(E*v-F*u)/D];
  return {
    l:[-2*a.K,2*a.K*grad[0]-h.reduce((b,v,i)=>b+v*a.Gamma[i][0],0),
      2*a.K*grad[1]-h.reduce((b,v,i)=>b+v*a.Gamma[i][1],0),...h],
    non(v) {
      const b=a.Gamma.map(([x,y],i)=>v[3+i]-x*v[1]-y*v[2]);
      return (b[0]*b[2]-b[1]**2+a.K*(G*v[1]**2-2*F*v[1]*v[2]+E*v[2]**2))/D;
    }
  };
}
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
function baseJet(R,ports) {
  const a=Array(6).fill(0);
  for(let j=0;j<6;j++){const u=product(R.ends[j],ports[j]);for(let i=0;i<6;i++)a[i]+=u[i];}return a;
}
function freeRows(R,ang){const rows=[];for(const r of R.free)for(const q of ang)rows.push(product(r,q));return rows;}
function reconstruct(a,V,c){const out=a.slice();for(let j=0;j<c.length;j++)for(let k=0;k<6;k++)out[k]+=V[j][k]*c[j];return out;}
function equations(n){return {G:Array.from({length:n},()=>new Float64Array(n)),b:new Float64Array(n)};}
function accumulate(M,a,b,wt) {
  for(let i=0;i<a.length;i++){
    const w=wt*a[i];M.b[i]+=w*b;
    for(let j=0;j<=i;j++)M.G[i][j]+=w*a[j];
  }
}
function solve(M,rel) {
  const n=M.b.length,scale=M.G.map((r,i)=>Math.sqrt(r[i])||1);
  const A=M.G.map((r,i)=>Array.from(r,(u,j)=>(j<=i?u:M.G[j][i])/(scale[i]*scale[j])));
  const U=A.map((r,i)=>r.map((_,j)=>+(i===j)));
  let maxOff=0;
  for(let pass=0;pass<80;++pass) {
    maxOff=0;
    for(let i=0;i<n;++i)for(let j=i+1;j<n;++j){
      const a=A[i][j];maxOff=Math.max(maxOff,Math.abs(a));if(Math.abs(a)<2e-14)continue;
      const t=(A[j][j]-A[i][i])/(2*a),z=(t<0?-1:1)/(Math.abs(t)+Math.hypot(1,t));
      const c=1/Math.hypot(1,z),s=c*z;
      A[i][i]-=z*a;A[j][j]+=z*a;A[i][j]=A[j][i]=0;
      for(let k=0;k<n;k++){
        if(k!==i&&k!==j){const x=A[k][i],y=A[k][j];A[i][k]=A[k][i]=c*x-s*y;A[j][k]=A[k][j]=s*x+c*y;}
        const x=U[k][i],y=U[k][j];U[k][i]=c*x-s*y;U[k][j]=s*x+c*y;
      }
    }
    if(maxOff<3e-14)break;
  }
  const eig=A.map((r,i)=>r[i]),max=Math.max(...eig),c=Array(n).fill(0);
  let rank=0,min=Infinity;
  for(let j=0;j<n;j++)if(eig[j]>max*rel) {
    rank++;min=Math.min(min,eig[j]);let y=0;
    for(let i=0;i<n;i++)y+=U[i][j]*M.b[i]/scale[i];
    for(let i=0;i<n;i++)c[i]+=U[i][j]*y/(scale[i]*eig[j]);
  }
  return {c,rank,n,normalizedSigRatio:Math.sqrt(min/max),maxOff,rel};
}
function testRows(data,ports,parameters) {
  const {nr,na,ns,nq,cut}=parameters,L=data.L,Q=data.angle.length;
  const ang=[[],[]], port=[[],[]];
  for(let j=0;j<Q;j++)for(let o=0;o<2;o++){
    ang[o][j]=Array.from({length:na+o},(_,k)=>harmonic(3*(k+1-o),data.angle[j],!o));
    port[o][j]=portJets(ports[o],data.angle[j]);
  }
  const radii=data.stations.map(s=>radial(s,L,nr)),meshes=[];
  for(let exam=0;exam<2;exam++){
    // Audit at different nodes from the training interior when available.
    const ix=Array.from(new Set(Array.from({length:ns+1},(_,i)=>Math.min(data.stations.length-1,
      Math.max(0,Math.round((i+exam*.49)*(data.stations.length-1)/ns))))));
    const js=Array.from(new Set(Array.from({length:nq},(_,i)=>Math.floor((i+exam*.49)*Q/nq)%Q)));
    const mesh=[];
    for(let a=0;a<ix.length;a++) {
      const i=ix[a],ds=(data.stations[ix[Math.min(a+1,ix.length-1)]]-data.stations[ix[Math.max(0,a-1)]])/2;
      for(const j of js){
        const v=data.at(i,j),f=form(v),d=v.sigma**2/(2*v.w),wt=ds*TAU/js.length*Math.sqrt(v.det);
        if(!(d>0 && wt>=0))throw Error('invalid chart weight');
        mesh.push({i,j,f,d,wt,sigma:v.sigma,x:data.stations[i],q:data.angle[j]});
      }
    }
    meshes.push(mesh);
  }
  const spectra=[],blocks=[];
  for(let o=0;o<2;o++){
    const M=equations(nr*(na+o));
    function evalRow(t,coeff){
      const R=radii[t.i],base=baseJet(R,port[o][t.j]);
      const rows=freeRows(R,ang[o][t.j]),cols=rows.map(v=>dot(t.f.l,v));
      let rhs=dot(t.f.l,base),forced=0;
      if(o) {
        const v=reconstruct(baseJet(R,port[0][t.j]),freeRows(R,ang[0][t.j]),spectra[0].c);
        forced=t.f.non(v);rhs+=forced;
      }
      return {rhs,cols,res:rhs+(coeff?dot(cols,coeff):0),forced};
    }
    for(const t of meshes[0]) {
      const {rhs,cols}=evalRow(t,null);accumulate(M,cols,-rhs,t.wt/t.d**4);
    }
    const fit=solve(M,cut);spectra.push(fit);
    const audits=meshes.map(mesh=>{
      let W=0,sum=0,max=0,before=0,normalMax=0,forced=0,at;
      for(const t of mesh){
        const e=evalRow(t,fit.c);W+=t.wt;sum+=t.wt*(e.res/t.d**2)**2;forced=Math.max(forced,Math.abs(e.forced));
        before=Math.max(before,Math.abs(e.rhs));normalMax=Math.max(normalMax,Math.abs(e.res/t.d**2));
        if(Math.abs(e.res)>=max){max=Math.abs(e.res);at=[t.x,t.q];}
      }
      return {count:mesh.length,before,max,at,weightedCurvatureRMS:Math.sqrt(sum/W),maxCurvatureDefect:normalMax,forcingMax:forced};
    });
    const {c,...summary}=fit;blocks.push({...summary,largestCoefficient:Math.max(...c.map(Math.abs)),audits});
  }
  const v=meshes.flat().map(t=>t.sigma);
  const min=v.reduce((x,y)=>Math.min(x,y),Infinity),max=v.reduce((x,y)=>Math.max(x,y),-Infinity);
  return {L,Q,supportSignedRange:[min,max],singleSupportSign:min>0||max<0,parameters,blocks};
}
function run(get,read,P={}) {
  const J=require('./c3_fixed_initial_jets'),D=require('./c3_dynamic_shoulder_case');
  const pars={nr:5,na:5,ns:45,nq:43,cut:1e-11,...P};
  const options={...D.fine,Q:P.Q||D.fine.Q,steps:P.steps||D.fine.steps};
  const center=[0,0,2.4],base=J.initial(get,read,options);
  const rims=['south','north'].map(side=>J.capRim(side,0,options.Q,options.steps).map(j=>J.scalar(j,center)));
  const data={...base,at:(i,j)=>J.scalar(base.at(i,j),center)};
  const out=testRows(data,makePorts(rims),pars);
  let match=[0,0];
  for(let d=0;d<2;d++)for(let j=0;j<base.Q;j++){
    const a=data.at(d?base.stations.length-1:0,j),b=rims[d][j];
    for(const key of ['w','dw','ddw']) {
      const u=[].concat(a[key]),v=[].concat(b[key]);
      for(let k=0;k<u.length;k++)match[d]=Math.max(match[d],Math.abs(u[k]-v[k]));
    }
  }
  return {...out,center,rawBoundaryScalarJetDifference:match,capSteps:options.steps};
}
// A genuine threefold Enneper annulus with radial first form and exact q-phase.
// X_xy=r exp(iq)-r^5 exp(-5iq)/5, X_z=2r^3 cos(3q)/3.
// Its occupied angular coefficients of w have meridian degree at most six.
// One window polynomial beyond the quintic therefore reaches each exact jet.
function check() {
  const Q=81,L=.4,o=2.4,angle=Array.from({length:Q},(_,j)=>TAU*j/Q);
  const stations=Array.from({length:103},(_,i)=>L*i/102);
  function at(i,j) {
    const r=.25+stations[i],q=angle[j],e=1+r**4,V=4*r**3/e;
    const E=e*e,G=E*r*r,g=[E,0,G],Gamma=[[V,0],[0,1/r+V],[-r*(1+r*V),0]];
    const a=Array(6).fill(0);
    for(const [n,k,c] of [[0,0,o*o/2],[2,0,.5],[10,0,1/50],[6,0,1/9],[6,6,-1/5+1/9],[3,3,-2*o/3]]){
      const u=[r**n,n*r**(n-1),n*(n-1)*r**(n-2)];
      const b=product(times(u,c),harmonic(k,q,false));for(let k=0;k<6;k++)a[k]+=b[k];
    }
    const [w,...v]=a,dw=v.slice(0,2),ddw=v.slice(2),det=E*G;
    const K=-16*r*r/e**4,sigma=Math.sqrt(2*w-dw[0]**2/E-dw[1]**2/G);
    const B0=ddw.map((x,k)=>x-g[k]-dot(Gamma[k],dw));
    return {g,det,w,dw,ddw,Gamma,B0,K,sigma};
  }
  const P=makePorts([0,stations.length-1].map(i=>angle.map((_,j)=>at(i,j))));
  const out=testRows({Q,L,angle,at,stations},P,{nr:1,na:2,ns:32,nq:31,cut:1e-12});
  if(out.blocks.some(b=>b.audits[1].max>8e-8)||out.blocks[1].audits[1].forcingMax<.05)
    throw Error('the known full two-order bending failed');
  return out;
}
module.exports={makePorts,radial,form,testRows,run,check};
if(require.main===module && process.argv[2]==='--check') console.log(JSON.stringify(check()));
else if(require.main===module) {
  const fs=require('fs'),path=require('path'),dir=process.argv[2];
  const get=n=>JSON.parse(fs.readFileSync(path.join(dir,n+'.json'),'utf8'));
  const read=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8');
  const p=process.argv[3]?JSON.parse(process.argv[3]):{};
  console.log(JSON.stringify(run(get,read,p)));
}
