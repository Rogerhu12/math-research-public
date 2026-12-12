'use strict';
const {actual,correctedPlacement}=require('./r940_certify_two_exact_Hu_collars_on_the_clipped_initial_surface_and_roll_the_far_one_as_a_spatial_developable.js');
const {applyHuTransitionWorld}=require('./r940_attach_the_protected_Hu_terminal_shoulders_to_the_true_exterior_with_full_world_jet_controls.js');
function makeHuRoundedEndCaps(base,initial,annulus,settings={}){
 const caplength=settings.depth??.40, shoulderClock=settings.seamSpeed??caplength,epsilon=settings.reflectionWidth??.25,blend=settings.blend??1.4;
 const P=base.period,nn=settings.frameNodes??48,add=(a,b)=>a.map((x,k)=>x+b[k]),mul=(a,b)=>a.map(x=>x*b),sub=(a,b)=>a.map((x,k)=>x-b[k]),unit=a=>mul(a,1/Math.hypot(...a)),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],dot=(a,b)=>a.reduce((v,x,k)=>v+x*b[k],0),zeros=()=>[0,0,0],Z=()=>Array.from({length:6},zeros);
 const smul=(a,b)=>[a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]];
 function prod(j,scalar){const q=Z();for(let i=0;i<3;i++){const h=smul(scalar,j.map(v=>v[i]));for(let k=0;k<6;k++)q[k][i]=h[k];}return q;}
 const sum=(a,b)=>a.map((v,i)=>add(v,b[i])),minus=(a,b)=>a.map((v,i)=>sub(v,b[i])),vector=v=>[v,zeros(),zeros(),zeros(),zeros(),zeros()],qjet=(v,d=0,e=0)=>[v,d,0,e,0,0];
 return [-1,1].map(side=>{
  const s0=side*.4,energy={C:zeros(),U:zeros(),V:zeros(),T:zeros()};for(let k=0;k<nn;k++){
   const th=2*Math.PI*k/nn,j=annulus.at(k*P/nn).at(s0);
   for(const [key,w,v] of [['C',1,j[0]],['U',2*Math.cos(th),j[0]],['V',2*Math.sin(th),j[0]],['T',side,unit(j[1])]])energy[key]=add(energy[key],mul(v,w/nn));}
  const {C,U,V,T}=energy,cr=cross(U,V),axis=mul(unit(cr),dot(cr,T)>=0?1:-1);
  if(Math.hypot(...cr)<.01)throw Error('degenerate polar tangent disk');
  return {side,C,U,V,axis,at(v){const vv=((v%P)+P)%P,w=annulus.at(vv),jj=w.at(s0),p=initial(vv),J=p.J,J1=-base.elbow*p.x1,J2=-base.elbow*p.x2,h=shoulderClock/J,hp=-h*J1/J,hpp=h*(2*(J1/J)**2-J2/J);
  const th=2*Math.PI*vv/P,dt=2*Math.PI/P,ct=Math.cos(th),st=Math.sin(th),aa=add(mul(U,ct),mul(V,st)),hh=[aa,zeros(),mul(add(mul(U,-st),mul(V,ct)),dt),zeros(),zeros(),mul(aa,-dt*dt)],g=[sub(jj[0],C),zeros(),jj[2],zeros(),zeros(),jj[5]];
  return {at(q){
   const co=Math.cos(q),si=Math.sin(q),coj=qjet(co,-si,-co),snj=qjet(si,co,-si),y=Math.max(0,Math.min(1,q/blend)),chi=qjet(1-y**3*(10+y*(-15+6*y)),(q>0&&q<blend)?-30*y*y*(1-y)**2/blend:0,(q>0&&q<blend)?-60*y*(1-y)*(1-2*y)/blend**2:0);
   let out=sum(vector(C),sum(prod(hh,coj),prod(vector(mul(axis,caplength)),snj)));
   if(q>=blend)return out;
   const k=Math.tanh(q/epsilon),r=epsilon*k,r1=1-k*k,r2=-2*k*r1/epsilon,er=Z();
   for(const [n,wt] of [[1,6],[2,-8],[3,3]]){
    const f=-side*n,s=s0+f*h*r,sq=f*h*r1,sv=f*hp*r,sqq=f*h*r2,sqv=f*hp*r1,svv=f*hpp*r;
    if(Math.abs(s)>.400000000001)throw Error('continued from outside the real shoulder');
    const j=w.at(s),b=[j[0],mul(j[1],sq),add(j[2],mul(j[1],sv)),add(mul(j[3],sq*sq),mul(j[1],sqq)),add(mul(add(j[4],mul(j[3],sv)),sq),mul(j[1],sqv)),add(add(j[5],mul(j[4],2*sv)),add(mul(j[3],sv*sv),mul(j[1],svv)))];
    for(let i=0;i<6;i++)er[i]=add(er[i],mul(b[i],wt));}
   const extra=minus(minus(er,vector(C)),sum(prod(hh,coj),prod(vector(mul(axis,caplength)),qjet(r,r1,r2))));
   return sum(out,prod(extra,chi));
  }};}};
 });
}
function priceHuCompleteClosedSkin(base,old,newer,p0,p1,settings={}){
 const P=base.period,R=settings.radius??.270259,nv=settings.radial??64,ns=settings.longitudinal??11,nq=settings.capRings??13,nth=settings.capAngles??48;
 const groups=['annulus','left','right'],feet=[],stats=Object.fromEntries(groups.map(g=>[g,{metric:[0],regular:[0],areaElement:[Infinity]}])),chords={},dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
 function foot(tag,label,a,b){const G=z=>[dot(z[1],z[1]),dot(z[1],z[2]),dot(z[2],z[2])],u=G(a),w=G(b),A=u[0]*u[2]-u[1]**2,B=w[0]*w[2]-w[1]**2;
 if(!(A>0&&B>0))throw Error('singular inspected foot '+tag+JSON.stringify(label));
 const tr=(u[2]*w[0]+u[0]*w[2]-2*u[1]*w[1])/A,disc=Math.sqrt(Math.max(0,tr*tr-4*B/A)),e=(Math.abs(tr-2)+disc)/2,N=cross(b[1],b[2]).map(x=>x/Math.sqrt(B));
 const H=b.slice(3).map(x=>dot(N,x)),trS=(w[0]*H[2]+w[2]*H[0]-2*w[1]*H[1])/B,reg=R*(Math.abs(trS)+Math.sqrt(Math.max(0,trS*trS-4*(H[0]*H[2]-H[1]**2)/B)))/2;
 const t=stats[tag];if(e>t.metric[0])t.metric=[e,...label];if(reg>t.regular[0])t.regular=[reg,...label];if(B/A<t.areaElement[0])t.areaElement=[B/A,...label];feet.push({tag,id:feet.length,label,X:b[0],N,initial:a[0]});}
 const rows=Array.from({length:nv},(_,i)=>P*(i+.29)/nv);
 rows.push(0,base.straight,base.straight+.072,P-.072,base.straight+.97*base.bend,P-.97*base.bend);
 for(const v of rows){const a=old.at(v),b=newer.at(v);for(let i=0;i<ns;i++){const s=-.4+.8*i/(ns-1);foot('annulus',[s,v],a.at(s),b.at(s));}}
 for(let side=0;side<2;side++){const a=p0[side],b=p1[side],tag=groups[side+1];for(let j=0;j<nth;j++){const v=P*(j+.13)/nth,z=a.at(v),y=b.at(v);
  for(let k=0;k<nq;k++){const q=Math.PI*.5*(k+.17)/nq;foot(tag,[q,v],z.at(q),y.at(q));}}
  const pole=o=>{const h=settings.depth??.40,ax=o.axis.map(x=>x*h);return [o.C.map((x,k)=>x+ax[k]),o.U,o.V,ax.map(x=>-x),[0,0,0],ax.map(x=>-x)];};foot(tag,['pole'],pole(a),pole(b));}
 let pairs=0,diameter=[0];
 for(let i=0;i<feet.length;i++){const a=feet[i];for(let j=0;j<i;j++){const b=feet[j],d0=a.initial[0]-b.initial[0],d1=a.initial[1]-b.initial[1],d2=a.initial[2]-b.initial[2],ds=d0*d0+d1*d1+d2*d2;if(ds>diameter[0])diameter=[ds,i,j];
 const x=a.X[0]-b.X[0],y=a.X[1]-b.X[1],z=a.X[2]-b.X[2],d=x*x+y*y+z*z;if(d<1.e-22)continue;
 const u=2*R*Math.abs(x*a.N[0]+y*a.N[1]+z*a.N[2])/d,v=2*R*Math.abs(x*b.N[0]+y*b.N[1]+z*b.N[2])/d,k=[a.tag,b.tag].sort().join('/'),m=Math.max(u,v);
 if(m>(chords[k]?.[0]??0))chords[k]=u>v?[u,i,j]:[v,j,i];pairs+=2;}}
 const decode=i=>[feet[i].tag,...feet[i].label];
 return {stats,pairs,materialSites:feet.length,initialDiameterLowerSample:[Math.sqrt(diameter[0]),decode(diameter[1]),decode(diameter[2])],ordinary:Object.fromEntries(Object.entries(chords).map(([k,a])=>[k,[a[0],decode(a[1]),decode(a[2])]]))};
}
function fullSurface(t,settings={},data={}){
 const g=actual(t,data.parameters??correctedPlacement);let world=g.film;
 for(const a of data.physicalLayers||[]){
  const r=a.weights,i=r.findIndex(v=>v[0]>=t);if(i<0)throw Error('time outside the saved knots');
  const lo=r[Math.max(0,i-1)],hi=r[i],w=i===0?hi[1]:lo[1]+(hi[1]-lo[1])*(t-lo[0])/(hi[0]-lo[0]);
  if(w)world=applyHuTransitionWorld(g.base,world,g.gauge,g.J.bernsteinJets,a.options,a.controls.map(x=>x*w));
 }
 return {base:g.base,open:world,caps:makeHuRoundedEndCaps(g.base,g.clipped,world,settings)};
}
module.exports={makeHuRoundedEndCaps,priceHuCompleteClosedSkin,fullSurface};
if(require.main===module){
 const data=require('../computations/20261212-the-repositioned-Hu-shoulders-and-both-rounded-polar-disks.json'),settings=data.capSettings,t=Number(process.argv[2]??.8);
 const old=fullSurface(0,settings,data),now=fullSurface(t,settings,data);
 console.log(JSON.stringify(priceHuCompleteClosedSkin(old.base,old.open,now.open,old.caps,now.caps,{...settings,...data.sampleGrid})));
}
