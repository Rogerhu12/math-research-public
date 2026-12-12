// The four full-width transitions are independent spatial patches on the same actual section.
function correctHuRampNormals(base, balanced, oldFit, weights={}) {
  const focalPenalty=weights.focalPenalty??.35, nonlinearPenalty=weights.nonlinearPenalty??.08, focalMerit=weights.focalMerit??.55;
  const rho=.270259, extent=.4, width=balanced.transitions?.width??(.30*base.bend);
  const starts=balanced.transitions?.starts??[base.straight,base.straight+base.bend-width,2*base.straight+base.bend,2*base.straight+2*base.bend-width];
  const old=balanced.make(0,18);
  const dot=(x,y)=>x[0]*y[0]+x[1]*y[1]+x[2]*y[2];
  const cross=(x,y)=>[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]];
  function mesh(mov,side,ns,nv,nx,ny,shift) {
    const pts=[];
    for (let j=0;j<ny;j++) {
      const local=(j+shift)*width/ny, v=starts[side]+local;
      const geom=base.geometry(old.ring(v),mov.ring(v)),J=geom.J;
      for(let i=0;i<=nx;i++) {
        const s=extent*(i===nx?1:(i+shift)/nx), spatial=geom.at(s), factors=[0,1/J,1,1/(J*J),1/J,1];
        const tex=oldFit.rowAt(ns,nv,s,local);
        pts.push({orig:spatial.slice(1,6).map((row,k)=>row.map(x=>x*factors[k+1])), basis:tex.map(({i,b})=>[i,...b.slice(1,6).map((x,k)=>x*factors[k+1])])});
      }
    }
    return pts;
  }
  function quantities(pt,co,n,needRows=true) {
    const jet=pt.orig.map(x=>x.slice());
    for(const b of pt.basis)for(let j=0;j<3;j++) {
      const z=co[j*n+b[0]];
      for(let k=0;k<5;k++)jet[k][j]+=z*b[k+1];
    }
    const [u,v,xx,xy,yy]=jet,E=dot(u,u),F=dot(u,v),G=dot(v,v);
    const nn=cross(u,v), area=Math.hypot(...nn),normal=nn.map(x=>x/area);
    const det=area*area,sqE=Math.sqrt(E);
    const p=[1/sqE,0], q=[-F/(sqE*area),sqE/area];
    const b2=[dot(normal,xx),dot(normal,xy),dot(normal,yy)];
    const bil=(w,z)=>w[0]*z[0]*b2[0]+(w[0]*z[1]+w[1]*z[0])*b2[1]+w[1]*z[1]*b2[2];
    const theta=.5*Math.atan2(2*bil(p,q),bil(p,p)-bil(q,q)),cc=Math.cos(theta),ss=Math.sin(theta);
    const wplus=[cc*p[0]+ss*q[0],cc*p[1]+ss*q[1]], wminus=[-ss*p[0]+cc*q[0],-ss*p[1]+cc*q[1]];
    const gram=(Math.abs(E+G-2)+Math.hypot(E-G,2*F))/2;
    const rates=[wplus,wminus].map(w=>rho*bil(w,w));
    const focus=Math.max(...rates.map(Math.abs)),rows=[];
    if(!needRows)return {gram,focus,area,rates,E,F,G};
    function addRow(value,weight,spec){
      const m=pt.basis.length, ids=new Int32Array(3*m), grad=new Float64Array(3*m);
      for(let c=0;c<3;c++) for(let j=0;j<m;j++){
        const b=pt.basis[j],idx=c*m+j;ids[idx]=c*n+b[0];
        for(let k=0;k<5;k++)grad[idx]+=weight*spec[k][c]*b[k+1];
      }
      rows.push({r:weight*value,weight,ids,grad});
    }
    const zero=[0,0,0], amp=1+.12*Math.min(gram,12);
    addRow(E-1,amp,[u.map(x=>2*x),zero,zero,zero,zero]);
    addRow(F,Math.SQRT2*amp,[v,u,zero,zero,zero]);
    addRow(G-1,amp,[zero,v.map(x=>2*x),zero,zero,zero]);
    [wplus,wminus].forEach((w,i)=>{
      const k=rates[i],h=Math.max(0,Math.abs(k)-.99);if(h===0)return;
      const [a,b]=w,qq=xx.map((z,c)=>a*a*z+2*a*b*xy[c]+b*b*yy[c]);
      const tg=[dot(u,qq),dot(v,qq)], h1=(G*tg[0]-F*tg[1])/det,h2=(E*tg[1]-F*tg[0])/det;
      const WW=u.map((x,c)=>a*x+b*v[c]);
      const spec=[normal.map((z,c)=>-rho*h1*z-2*k*a*WW[c]),normal.map((z,c)=>-rho*h2*z-2*k*b*WW[c]),normal.map(z=>rho*a*a*z),normal.map(z=>2*rho*a*b*z),normal.map(z=>rho*b*b*z)];
      addRow(k-Math.sign(k)*.99,focalPenalty*(1+nonlinearPenalty*Math.min(h,18)),spec);
    });
    return {gram,focus,area,rows,rates,E,F,G};
  }
  function score(mesh,co,n,rows=false){
    const rs=[];let gram=0,focus=0,area=Infinity,l2=0;
    for(const p of mesh){const q=quantities(p,co,n,rows);gram=Math.max(gram,q.gram);focus=Math.max(focus,q.focus);area=Math.min(area,q.area);
      l2+=q.gram*q.gram+.18*Math.max(0,q.focus-.99)**2;if(rows)rs.push(...q.rows);}
    return {gram,focus,area,merit:gram+focalMerit*Math.max(0,focus-1)+.2*Math.sqrt(l2/mesh.length),rs};
  }
  function direction(rows,m,steps,reg) {
    const diag=new Float64Array(m),b=new Float64Array(m);
    for(const row of rows)for(let j=0;j<row.grad.length;j++){
      const i=row.ids[j],x=row.grad[j];diag[i]+=x*x;b[i]-=x*row.r;
    }
    const sq=Array.from(diag,x=>1/Math.sqrt(x+(weights.diagonalFloor??.000001)));
    for(const row of rows)for(let j=0;j<row.grad.length;j++)row.grad[j]*=sq[row.ids[j]];
    for(let i=0;i<m;i++)b[i]*=sq[i];
    const sum=(u,v)=>u.reduce((a,x,i)=>a+x*v[i],0);
    const x=new Float64Array(m),r=Float64Array.from(b),d=Float64Array.from(r);
    let den=sum(r,r);
    for(let it=0;it<steps&&den>1e-18;it++){
      const y=Float64Array.from(d,z=>reg*z);
      for(const row of rows){let q=0;for(let j=0;j<row.grad.length;j++)q+=row.grad[j]*d[row.ids[j]];
        for(let j=0;j<row.grad.length;j++)y[row.ids[j]]+=q*row.grad[j];}
      const a=den/sum(d,y);if(!Number.isFinite(a))break;
      for(let i=0;i<m;i++){x[i]+=a*d[i];r[i]-=a*y[i];}
      const next=sum(r,r);for(let i=0;i<m;i++)d[i]=r[i]+(next/den)*d[i];den=next;
    }
    return x.map((v,i)=>v*sq[i]);
  }
  function patch(coeff, tIndex, side, cfg) {
    const {ns,nv,nodes}=coeff,n=ns*(nv-3),mv=balanced.make(nodes[tIndex],18);
    const train=mesh(mv,side,ns,nv,cfg.nx,cfg.ny,.38),test=mesh(mv,side,ns,nv,cfg.nx+2,cfg.ny+3,.653);
    let x=Float64Array.from(coeff.bank[tIndex][side].flatMap(row=>Array.from(row)));
    let hist=[];const report=z=>[z.gram,z.focus,z.area,z.merit];
    for(let step=0;step<cfg.steps;step++){
      const old=score(train,x,n,true),off=score(test,x,n),delta=direction(old.rs,x.length,cfg.cg,cfg.reg);
      let ok=false;
      for(const gain of [1,.5,.25,.125,.0625,.03125,.015625]) {
        const next=x.map((z,i)=>z+gain*delta[i]),qa=score(train,next,n),qb=score(test,next,n);
        if(Math.min(qa.area,qb.area)>.45&&Math.max(qa.merit,qb.merit)<Math.max(old.merit,off.merit)*(1-1e-7)){
          hist.push([step,gain,report(old),report(off),report(qa),report(qb)]);x=next;ok=true;break;
        }
      }
      if(!ok)break;
    }
    return {coef:Array.from({length:3},(_,k)=>Array.from(x.slice(k*n,(k+1)*n))),hist};
  }
  return {patch,mesh,quantities,score,direction};
}
if(typeof module!=='undefined')module.exports=correctHuRampNormals;
if(typeof module!=='undefined'&&require.main===module){
  const base=require('./r940_bend_a_complete_closed_section_of_the_Hu_groove_through_its_true_material_axial_sliding_and_price_every_spatial_jet.js');
  const balanced=require('./r940_balance_each_Hu_groove_curvature_birth_inside_its_own_ramp_and_keep_two_complete_width_sectors_exact.js')(base);
  const surface=require('./r940_close_the_asymmetric_Hu_elbow_section_while_releasing_the_opposite_face_and_the_whole_near_platform.js')(base,balanced);
  const fitter=require('./r940_fit_four_independent_cartesian_ramps_between_the_exact_full_width_material_sectors_of_the_Hu_elbow.js')(base,surface);
  const corrector=correctHuRampNormals(base,surface,fitter);
  const coeff=fitter.train(Array.from({length:9},(_,i)=>i/8),7,18,16,43,.013,32);
  const trials=Array.from({length:17},(_,i)=>i/16),distances=Array.from({length:17},(_,i)=>i*.025);
  const before=fitter.check(coeff,trials,distances,[0,1],419);
  const hist=[];
  for(let i=1;i<coeff.nodes.length;i++)for(let k=0;k<2;k++){
    const correction=corrector.patch(coeff,i,k,{nx:17,ny:40,steps:14,cg:70,reg:.003});
    coeff.bank[i][k]=correction.coef;hist.push([i,k,correction.hist]);
  }
  const after=fitter.check(coeff,trials,distances,[1],419);
  console.log(JSON.stringify({before,after,hist}));
}
