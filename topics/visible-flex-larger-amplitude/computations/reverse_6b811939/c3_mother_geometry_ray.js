'use strict';
const K=require('./c3_canonical_marked_mother'),Mode=require('./c3_physical_marked_moments'),F=require('./c3_marked_cartesian_collocation'),Metric=require('./c3_coherent_transport_movie'),Diam=require('./c3_active_cold'),Mat=require('./c3_transport_geometry'),Cap=require('./c3_cap_height_band');
const P=2*Math.PI/3,ids=[6,9,12,17,20,23],dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),rot=(v,p)=>[v[0]*Math.cos(p)-v[1]*Math.sin(p),v[0]*Math.sin(p)+v[1]*Math.cos(p),v[2]];
function audit(a,x,alphas,o={Q:48,per:2,diamRows:120,arc:96}){
 const b=a.b,st=a.body.st,ds=new Set(Array.from({length:o.diamRows},(_,i)=>i*b.L/(o.diamRows-1))),ss=new Set([...ds,b.mark,...st]),modes=Mode.modes(b),g=K.canonical(a,o.arc),out=alphas.map(t=>({alpha:t,C:b.capC,cAt:null,support:Math.min(...a.capSupport),cloud:[...b.cap],axes:[],minDet:Infinity}));
 for(let i=0;i<st.length-1;i++)for(let j=1;j<=o.per;j++)ss.add(st[i]+(st[i+1]-st[i])*j/(o.per+1));
 for(const s of [...ss].sort((x,y)=>x-y))for(let j=0;j<o.Q;j++){
  const p=P*j/o.Q,v=g(s,p),base=ids.map(k=>v.slice(k,k+3)),d=base.map(()=>[0,0,0]);
  for(let i=0;i<x.length;i++)if(x[i]){const c=Mode.variation(base,s,p,modes[i]);if(c)for(let k=0;k<6;k++)for(let l=0;l<3;l++)d[k][l]+=x[i]*c[k][l];}
  for(const h of out){const Y=base.map((v,k)=>v.map((z,i)=>z+h.alpha*d[k][i])),f=F.obs(Y,Metric.form(Y));if(f.C>h.C){h.C=f.C;h.cAt=[s,p];}
   h.support=Math.min(h.support,dot(f.N,[Y[0][0],Y[0][1],Y[0][2]-2.4]));h.minDet=Math.min(h.minDet,f.det);
   if(ds.has(s))for(let k=0;k<3;k++)h.cloud.push(rot(Y[0],p+P*k));if(s===b.mark&&(j===0||2*j===o.Q))h.axes.push(rot(Y[0],p));}
 }
 for(const z of out){const D=Diam.diameter(z.cloud),[aa,bb]=z.axes,pair=[[aa,bb],[bb,rot(aa,P)]];z.D0=D.D;z.DWitness=D.witness;z.CD=z.C*z.D0;z.cloudSize=z.cloud.length;z.seven=Math.max(Mat.seven(pair,0),Mat.seven(pair,Cap.input.H))/z.D0;delete z.cloud;delete z.axes;}
 return {o,stations:ss.size,out};
}
module.exports={audit};