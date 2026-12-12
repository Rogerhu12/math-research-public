// One scalar changes each real closed section; its material arclength supplies a second chart.
function priceGrooveCircumferences(base,n,times,widths,visit=null) {
  const gl=[-.9602898564975363,-.7966664774136267,-.525532409916329,-.1834346424956498,.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363];
  const gw=[.1012285362903763,.2223810344533745,.3137066458778873,.362683783378362,.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
  const plus=(x,y)=>x.map((v,i)=>v+y[i]),minus=(x,y)=>x.map((v,i)=>v-y[i]),
    scale=(x,k)=>x.map(v=>v*k),dot=(x,y)=>x.reduce((s,a,i)=>s+a*y[i],0);
  const norm=x=>Math.hypot(...x),cross=(x,y)=>[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]];
  const old=base.makeArc(0,13),L=base.period;
  let edge=[0];
  function segment(length,parts){
    const pre=edge.at(-1);
    for(let j=1;j<=parts;j++)edge.push(pre+length*j/parts);
  }
  for(let h=0;h<2;h++){
    segment(base.straight,3);
    segment(.30*base.bend,Math.max(3,Math.ceil(.3*n)));
    segment(.40*base.bend,Math.max(3,Math.ceil(.4*n)));
    segment(.30*base.bend,Math.max(3,Math.ceil(.3*n)));
  }
  edge[edge.length-1]=L;
  const q=[];
  for(let i=0;i+1<edge.length;i++){
    const h=(edge[i+1]-edge[i])/2;
    for(let j=0;j<8;j++)q.push({v:edge[i]+h*(1+gl[j]),weight:h*gw[j]});
  }
  const labels=[...q.map(z=>z.v),...edge],initial=labels.map(v=>old.ring(v));
  const report=widths.map(s=>({s,worstGram:0,worstFocal:0,minSpeed:Infinity,leastScale:Infinity,greatestScale:0,lengthError:0}));
  for(const t of times){
    const mov=base.makeArc(t,13),rad=labels.map((v,i)=>base.geometry(initial[i],mov.ring(v)));
    const axle=base.geometry(old.ring(base.straight/2),mov.ring(base.straight/2));
    widths.forEach((s,si)=>{
      const axis=axle.at(s),r=report[si];
      const nodes=rad.map((g,i)=>{
        const [X,Xs,Xv,Xss,Xsv,Xvv,Xssv]=g.at(s);
        const z0=[0,0,initial[i].z],zv=[0,0,initial[i].s],
          zvv=[0,0,initial[i].curvature[0]*initial[i].c],B=plus(axis[0],z0);
        return {B,zv,zvv,D:minus(X,B),Ds:minus(Xs,axis[1]),Dv:minus(Xv,zv),
          Dss:minus(Xss,axis[3]),Dsv:Xsv,Dvv:minus(Xvv,zvv),Dssv:Xssv};
      });
      function length(lambda){
        let ans=0;for(let j=0;j<q.length;j++)ans+=q[j].weight*norm(plus(nodes[j].zv,scale(nodes[j].Dv,lambda)));
        return ans;
      }
      let lo=0,hi=1;
      if(!(length(0)<L-.01))throw Error('collapsed baseline has excessive arclength');
      while(length(hi)<L)hi*=2;
      for(let it=0;it<46;it++){const mid=(lo+hi)/2;if(length(mid)<L)lo=mid;else hi=mid;}
      const lam=(lo+hi)/2;r.leastScale=Math.min(r.leastScale,lam);r.greatestScale=Math.max(r.greatestScale,lam);
      const HV=nodes.map(x=>plus(x.zv,scale(x.Dv,lam))),M=HV.map(norm),T=HV.map((v,j)=>scale(v,1/M[j]));
      const integ=f=>q.reduce((sum,p,i)=>sum+p.weight*f(i),0);
      const dl=integ(i=>dot(T[i],nodes[i].Dv));
      const ls=-lam*integ(i=>dot(T[i],nodes[i].Dsv))/dl;
      const HvS=nodes.map(x=>plus(scale(x.Dv,ls),scale(x.Dsv,lam)));
      const mS=T.map((a,i)=>dot(a,HvS[i]));
      const lss=-integ(i=>dot(T[i],plus(scale(nodes[i].Dssv,lam),scale(nodes[i].Dsv,2*ls)))+
        (dot(HvS[i],HvS[i])-mS[i]*mS[i])/M[i])/dl;
      let arc=0,arcS=0;
      for(let i=0;i<edge.length;i++){
        const j=q.length+i,x=nodes[j],u=T[j];
        const hs=plus(axis[1],plus(scale(x.Ds,lam),scale(x.D,ls)));
        const hss=plus(axis[3],plus(scale(x.Dss,lam),plus(scale(x.Ds,2*ls),scale(x.D,lss))));
        const hvv=plus(x.zvv,scale(x.Dvv,lam)),hsv=HvS[j];
        const xs=minus(hs,scale(u,arcS));
        const J=1-base.elbow*old.ring(Math.min(arc,L)).x;
        const ee=dot(xs,xs)/(J*J)-1,ff=dot(xs,u)/J;
        const gram=(Math.abs(ee)+Math.hypot(ee,2*ff))/2;
        const nraw=cross(hs,HV[j]),nj=norm(nraw);if(!(nj>1.e-10))throw Error('singular actual material tangent');
        const N=scale(nraw,1/nj),E=dot(hs,hs),F=dot(hs,HV[j]),G=M[j]**2;
        const b=dot(hss,N),c=dot(hsv,N),d=dot(hvv,N),
          tr=(G*b+E*d-2*F*c)/(nj*nj),kg=(b*d-c*c)/(nj*nj);
        const focal=.270259*(Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-4*kg)))/2;
        if(visit)visit({t,s,u:arc,v:edge[i],J,m:M[j],arcS,axis:axis[0],as:axis[1],ass:axis[3],
          p:plus(x.B,scale(x.D,lam)),hs,hv:HV[j],hss,hsv,hvv});
        r.worstGram=Math.max(r.worstGram,gram);r.worstFocal=Math.max(r.worstFocal,focal);r.minSpeed=Math.min(r.minSpeed,M[j]);
        if(i+1<edge.length)for(let k=8*i;k<8*i+8;k++){arc+=q[k].weight*M[k];arcS+=q[k].weight*mS[k];}
      }
      r.lengthError=Math.max(r.lengthError,Math.abs(arc-L),Math.abs(arcS));
    });
  }
  return report;
}
if (typeof module!=="undefined")module.exports=priceGrooveCircumferences;
if (typeof module!=="undefined"&&require.main===module) {
  const base=require('./r940_bend_a_complete_closed_section_of_the_Hu_groove_through_its_true_material_axial_sliding_and_price_every_spatial_jet.js');
  console.log(JSON.stringify(priceGrooveCircumferences(base,72,Array.from({length:17},(_,i)=>i/16),[.0025,.005,.01,.025,.05,.1,.2,.4]),null,2));
}