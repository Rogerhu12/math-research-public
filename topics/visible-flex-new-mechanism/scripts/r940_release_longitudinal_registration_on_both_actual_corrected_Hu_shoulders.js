'use strict';
function huLongitudeBasis(base,s,v,bernstein,ns=6,nv=18) {
 const side=v<=base.straight+base.bend+base.straight/2?1:-1,u=side===1?v-base.straight:base.period-v,width=.985*base.bend;
 if(u<=0||u>=width)return null;
 const A=bernstein(ns,(s+.4)/.8,.8),B=bernstein(nv,u/width,width),n=(ns-1)*(nv-5),z=new Float64Array(6*n);
 for(let i=1;i<ns;i++)for(let j=3;j<=nv-3;j++){
  const k=6*((i-1)*(nv-5)+j-3),[a,da,dda]=A[i],[b,db,ddb]=B[j];z.set([a*b,da*b,side*a*db,dda*b,side*da*db,a*ddb],k);}
 return {side:side===1?0:1,z,n};
}
function huLongitudeMinimum(q,ns=6,nv=18){
 let bound=1;for(let side=0;side<2;side++)for(let j=3;j<=nv-3;j++){let old=0;
  for(let i=1;i<=ns;i++){const next=i===ns?0:q[side][(i-1)*(nv-5)+j-3];bound=Math.min(bound,1+ns*(next-old)/.8);old=next;}}
 return bound;
}
function huLongitudeJets(coeff,b){const f=[0,0,0,0,0,0];if(b)for(let k=0;k<b.n;k++){const d=coeff[b.side][k];for(let j=0;j<6;j++)f[j]+=d*b.z[6*k+j];}return f;}
function huLongitudeFilm(base,clock,t,world,bernstein){
 const hi=clock.findIndex(x=>x.t>=t),A=clock[Math.max(0,hi-1)],B=clock[hi],ph=B.t>A.t?(t-A.t)/(B.t-A.t):0,co=A.co.map((r,k)=>r.map((x,j)=>x*(1-ph)+ph*B.co[k][j]));
 return {at(v){const f=world.at(v);return {...f,at(s){const h=huLongitudeJets(co,huLongitudeBasis(base,s,v,bernstein)),[w,ws,wv,wss,wsv,wvv]=h,[P,U,V,B,C,D]=f.at(s+w),a=1+ws;
   return [P,U.map(x=>a*x),V.map((x,j)=>x+wv*U[j]),B.map((x,j)=>x*a*a+wss*U[j]),C.map((x,j)=>x*a+B[j]*a*wv+wsv*U[j]),D.map((x,j)=>x+2*wv*C[j]+wv*wv*B[j]+wvv*U[j])];}};}};
}
function huFitLongitudeFrame(base,t,world,bernstein,gauge,extra,passes=4){
 const ns=6,nv=18,n=(ns-1)*(nv-5),dot=(u,v)=>u.reduce((s,x,i)=>s+x*v[i],0),zero=[Array(n).fill(0),Array(n).fill(0)];
 const vlist=Array.from({length:173},(_,j)=>base.period*(j+.30972)/173);for(const q of [0,.15,.3,.46,.5,.7,.85,.985,1])vlist.push(base.straight+base.bend*q,base.period-base.bend*q);
 const F=new Map(),pts=[];const add=(s,v)=>{if(!F.has(v))F.set(v,world.at(v));const b=huLongitudeBasis(base,s,v,bernstein),g=gauge(s,v,t);
     pts.push({s,v,b,g,at:F.get(v).at,initial:F.get(v).at(s)});};
 for(const v of vlist)for(let k=0;k<19;k++)add(-.4+.8*k/18,v);
 for(const [s,v] of extra)add(s,v);
 function rates(co,active){let peak=[0],sums=0;const all=[];
  for(const p of pts){const {s,v,b,g}=p,[w,ws,wv]=huLongitudeJets(co,b),z=w===0?p.initial:p.at(s+w),U=z[1],V=z[2];
   const a=(1+ws+wv*g.vs)/g.J,b0=g.vs/g.J,c=wv*g.vz,d=g.vz,E=dot(U,U),F=dot(U,V),G=dot(V,V),e=a*a*E+2*a*b0*F+b0*b0*G-1,h=c*c*E+2*c*d*F+d*d*G-1,f=a*c*E+(a*d+b0*c)*F+b0*d*G,ang=.5*Math.atan2(2*f,e-h),cs=Math.cos(ang),sn=Math.sin(ang),di=Math.hypot(e-h,2*f);
   for(const [val,x,y] of [[(e+h+di)/2,cs,sn],[(e+h-di)/2,-sn,cs]]){const av=Math.abs(val);if(av>peak[0])peak=[av,s,v,val];
    if(active&&b&&av>.68*active){all.push({p,z,w,ws,wv,val,x,y});}
    sums+=Math.max(0,av-.19)**4;
   }}
  all.sort((x,y)=>Math.abs(y.val)-Math.abs(x.val));return {peak,rms:(sums/pts.length)**.25,rows:all.slice(0,260)};
 }
 function solve(A,b){for(let i=0;i<n;i++){let p=i;for(let j=i+1;j<n;j++)if(Math.abs(A[j][i])>Math.abs(A[p][i]))p=j;
  [A[i],A[p]]=[A[p],A[i]];[b[i],b[p]]=[b[p],b[i]];const h=A[i][i];if(Math.abs(h)<=1.e-15)throw Error('degenerate longitude control');
  for(let j=i;j<n;j++)A[i][j]/=h;b[i]/=h;for(let j=0;j<n;j++)if(j!==i){const u=A[j][i];for(let l=i;l<n;l++)A[j][l]-=u*A[i][l];b[j]-=u*b[i];}}return b;}
 let co=zero,obs=rates(co,0),initial=obs.peak.slice(),log=[];if(t>0)for(let pass=0;pass<passes;pass++){
  const cur=rates(co,obs.peak[0]),ata=[0,1].map(()=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?.19:0))),rhs=[Array(n).fill(0),Array(n).fill(0)];
  for(const row of cur.rows){const {p,z,ws,wv,val,x,y}=row,{g,b}=p,sg=Math.sign(val),aa=x/g.J,bb=x*g.vs/g.J+y*g.vz,A=aa*(1+ws)+bb*wv,Z=z[1].map((u,j)=>A*u+bb*z[2][j]),dZ=z[3].map((u,j)=>A*u+bb*z[4][j]),gr=new Float64Array(n),mag=Math.abs(val),loss=mag-.75*obs.peak[0];if(loss<=0)continue;
   const j0=2*sg*dot(Z,dZ),j1=2*sg*dot(Z,z[1]);for(let k=0;k<n;k++)gr[k]=j0*b.z[6*k]+j1*(aa*b.z[6*k+1]+bb*b.z[6*k+2]);
   const side=b.side,weight=mag>.975*obs.peak[0]?3:1;for(let k=0;k<n;k++){rhs[side][k]-=weight*loss*gr[k];for(let j=0;j<n;j++)ata[side][k][j]+=weight*gr[k]*gr[j];}}
  const dir=[0,1].map(j=>solve(ata[j],rhs[j])),alpha=Math.min(1,.055/(1.e-15+Math.max(...dir.flat().map(Math.abs))));let accepted=false;
  for(const step of [1,.5,.25,.125,.0625]){const candidate=co.map((r,j)=>r.map((y,k)=>y+step*alpha*dir[j][k]));if(huLongitudeMinimum(candidate)<.45)continue;const o=rates(candidate,0);
   if(o.peak[0]<obs.peak[0]-1.e-8&&o.peak[0]+.1*o.rms<obs.peak[0]+.1*obs.rms){co=candidate;obs=o;log.push(o.peak);accepted=true;break;}}if(!accepted)break;
 }
 return {t,co,initial,peak:obs.peak,minimum:huLongitudeMinimum(co),log};
}

function huLongitudeThreeFifths(clock) {
 const view = new DataView(new ArrayBuffer(8));
 const unit = 1n << 1074n;
 function dyadic(x) {
  if (!Number.isFinite(x)) throw Error('nonfinite longitude coefficient');
  view.setFloat64(0, x);
  const raw = view.getBigUint64(0);
  const exponent = Number((raw >> 52n) & 2047n);
  const mantissa = raw & ((1n << 52n) - 1n);
  const value = exponent ? ((1n << 52n) + mantissa) << BigInt(exponent - 1) : mantissa;
  return raw >> 63n ? -value : value;
 }
 for (const {co} of clock) for (const side of co) {
  if (side.length !== 65) throw Error('different longitude degree');
  for (let j=0; j<13; j++) {
   let previous=0n;
   for (let i=1; i<=6; i++) {
    const next = i===6 ? 0n : dyadic(side[(i-1)*13+j]);
    if (4n*unit+75n*(next-previous)<=0n) return false;
    previous=next;
   }
  }
 }
 return true;
}

module.exports={huLongitudeBasis,huLongitudeMinimum,huLongitudeJets,huLongitudeFilm,huFitLongitudeFrame,huLongitudeThreeFifths};

if(require.main===module){
 const fs=require('fs');
 const {loadHuTransitionWorld}=require('./r940_fit_both_transition_profiles_around_the_complete_exact_ruled_Hu_face.js');
 const {base,bal,open,build,seed,reg,initial,J,G,frame,gauge}=loadHuTransitionWorld();
 const sites=[[.3555555555555556,1.607814094351899],[-.2857142857142857,.807131840191011],[-.34285714285714286,.7889161565849985]];
 const times=[0,.25,.5,.625,.75,.875,.9375,1];
 const clock=process.argv[3] ? JSON.parse(fs.readFileSync(process.argv[3],'utf8')).clock :
  times.map(t=>huFitLongitudeFrame(base,t,frame(t),J.bernsteinJets,gauge,sites,3));
 if(clock.length!==times.length||clock.some((x,i)=>x.t!==times[i])||clock[0].co.flat().some(x=>x!==0))throw Error('different time registration');
 if(!huLongitudeThreeFifths(clock))throw Error('high-degree longitude Bernstein lower bound failed');
 function price(construction){
  const world=(a,b,c,d,e,t)=>construction(t);
  return G.independentlyPriceChangedHuMetric(base,bal,open,build,seed,reg,initial,J.bernsteinJets,world,37,197,23);
 }
 const result={clock,positiveMinimum:Math.min(...clock.map(x=>huLongitudeMinimum(x.co))),
   reference:price(frame),changed:price(t=>huLongitudeFilm(base,clock,t,frame(t),J.bernsteinJets))};
 if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(result));
 console.log(JSON.stringify({positiveMinimum:result.positiveMinimum,reference:result.reference,changed:result.changed}));
}
