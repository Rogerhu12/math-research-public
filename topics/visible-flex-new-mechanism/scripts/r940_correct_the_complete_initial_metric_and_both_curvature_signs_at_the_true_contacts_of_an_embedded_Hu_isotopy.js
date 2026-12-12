'use strict';
const {makeWorld,certifyInitialDisk}=require('./r940_close_the_Hu_witness_disks_by_explicit_plane_diffeomorphisms_and_enclose_the_entire_initial_radius.js');
function heightRepair(world,params,sites,radius=.270259){
  const R=radius,cap=.9,base={...params},dot=(a,b)=>a.reduce((s,v,j)=>s+v*b[j],0),
    cross=(u,v)=>[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]];
  const cache=new Map();
  function build(t){
    const rows=sites.map(([x,y],i)=>{
      const q=world(t,x,y,base),r=world(t,x,y,{...base,heightProbe:true}),col=k=>q.map(v=>v[k]),T=col(1),U=col(2),N=cross(T,U),J=Math.hypot(...N),n=N.map(z=>z/J),gamma=dot(n,r.map(v=>v[1]));
      const G=[dot(T,T),dot(T,U),dot(U,U)],B=[dot(n,col(3)),dot(n,col(4)),dot(n,col(5))];
      const det=J*J,tr=(B[0]*G[2]-2*B[1]*G[1]+B[2]*G[0])/det,gauss=(B[0]*B[2]-B[1]**2)/det;
      const norm=Math.sqrt(Math.max(0,tr*tr-2*gauss)),change=1/Math.hypot(1,R*norm/cap)-1,H=B.map(v=>v*change/gamma);
      const rad=Math.hypot(x,y),sep=Math.min(1,...sites.map(([u,v],j)=>i===j?1:Math.hypot(x-u,y-v)));
      const far=rad+.5*(1.025-rad),taper=Math.max(0,Math.min(1,(1.025-far)/(1.025-(base.flat||.79)))),safe=Math.min(.0007,.18*taper**3*(10+taper*(-15+6*taper)));
      const rr=Math.min(.07,.41*sep,.88*(rad-.79),.5*(1.025-rad),Math.sqrt(safe/(.041*(1+Math.hypot(H[0],Math.SQRT2*H[1],H[2])))));
      if(!(rr>0)||!Number.isFinite(gamma)||Math.abs(gamma)<1e-12)throw Error('height transversality or support');
      return {x,y,H,rr,gamma,norm,fixed:cap*norm/Math.hypot(cap,R*norm)};
    });
    return rows;
  }
  function lift(x,y,rows){
    for(const c of rows){const a=x-c.x,b=y-c.y,r2=c.rr*c.rr,s=1-(a*a+b*b)/r2;if(s<=0)continue;
      const H=c.H,value=.5*(H[0]*a*a+2*H[1]*a*b+H[2]*b*b),u=H[0]*a+H[1]*b,v=H[1]*a+H[2]*b,
        sx=-2*a/r2,sy=-2*b/r2,w=s**4,wx=4*s**3*sx,wy=4*s**3*sy,
        wxx=12*s*s*sx*sx-8*s**3/r2,wxy=12*s*s*sx*sy,wyy=12*s*s*sy*sy-8*s**3/r2;
      return [value*w,u*w+value*wx,v*w+value*wy,H[0]*w+2*u*wx+value*wxx,
        H[1]*w+u*wy+v*wx+value*wxy,H[2]*w+2*v*wy+value*wyy];}
    return [0,0,0,0,0,0];
  }
  const repaired=(t,x,y)=>{if(!cache.has(t))cache.set(t,build(t));return world(t,x,y,{...base,lift:(x,y)=>lift(x,y,cache.get(t))});};
  return {repaired,build,base,sites};
}

function registerLocalMetrics(world,sites,params={}){
  const myCache=new Map(),dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
  function upper(z){const a=z.map(v=>v[1]),b=z.map(v=>v[2]),xx=Math.sqrt(dot(a,a)),xy=dot(a,b)/xx;
    return [xx,xy,Math.sqrt(dot(b,b)-xy*xy)];}
  function coefficients(t){
    return sites.map(([cx,cy],i)=>{
      const a=upper(world(0,cx,cy)),b=upper(world(t,cx,cy)),l=a[0]/b[0],r=a[2]/b[2],n=(a[1]-b[1]*r)/b[0];
      const x=Math.log(l),z=Math.log(r),m=x===z?n/r:(n/r)*(x-z)/Math.expm1(x-z);
      const w=2+2*Math.hypot(1,x,z,m),distance=Math.min(...sites.map(([u,v],j)=>j===i?2:Math.hypot(cx-u,cy-v)));
      const rad=Math.hypot(cx,cy),h=Math.min(.045,.41*distance,.65*(rad-.79),.65*(1.025-rad));return {cx,cy,x,z,m,w,h,l,r,n};});
  }
  function jets(p,dx,dy){
    const {x,z,m,w,h}=p,rs=dx*dx+dy*dy;
    let f=1,gradient=[0,0],H=[0,0,0];if(rs>0){
      const v=Math.log(h/Math.sqrt(rs))/w;
      if(v<=0)return null;
      if(v<1){const d=30*v*v*(1-v)**2,dd=60*v*(1-v)*(1-2*v);
        f=v**3*(10+v*(-15+6*v));gradient=[-dx/(rs*w),-dy/(rs*w)];
        const X=[dx,dy];H=[[0,0],[0,1],[1,1]].map(([j,k])=>dd*gradient[j]*gradient[k]+d*(-(j===k?1:0)/(rs*w)+2*X[j]*X[k]/(rs*rs*w)));gradient=gradient.map(y=>d*y);}}
    const ex=Math.exp(f*x),ez=Math.exp(f*z),d=x-z;
    const eg=m*ez*(d===0?f:Math.expm1(f*d)/d);
    const U=[ex*dx+eg*dy,ez*dy],MU=[x*U[0]+m*U[1],z*U[1]],M2U=[x*MU[0]+m*MU[1],z*MU[1]];
    const E=[[ex,0],[eg,ez]],ME=[[x*ex,0],[x*eg+m*ez,z*ez]];
    const out=[[p.cx+U[0],p.cy+U[1]],...E.map((v,j)=>v.map((a,i)=>a+MU[i]*gradient[j]))];
    for(const [index,[j,k]] of [[0,[0,0]],[1,[0,1]],[2,[1,1]]])
      out.push(MU.map((v,i)=>v*H[index]+M2U[i]*gradient[j]*gradient[k]+ME[j][i]*gradient[k]+ME[k][i]*gradient[j]));
    return out;
  }
  function pullback(q,p){
    const r=p[1],s=p[2];
    return q.map(old=>{const [v,x,y,xx,xy,yy]=old,second=(a,b,k)=>xx*a[0]*b[0]+xy*(a[0]*b[1]+a[1]*b[0])+yy*a[1]*b[1]+x*p[k][0]+y*p[k][1];
      return [v,x*r[0]+y*r[1],x*s[0]+y*s[1],second(r,r,3),second(r,s,4),second(s,s,5)];});}
  function actual(t,x,y){
    if(!myCache.has(t))myCache.set(t,coefficients(t));
    for(const h of myCache.get(t)){const dx=x-h.cx,dy=y-h.cy;if(dx*dx+dy*dy<h.h*h.h){
      const z=jets(h,dx,dy);return z?pullback(world(t,...z[0]),z):world(t,x,y);}}
    return world(t,x,y);
  }
  return {actual,coefficients};
}


function fullPrice(actual,shape,chart,sites,nt,nr,nu,radialOffset,angleOffset){
  const R=.270259, TAU=2*Math.PI,base=makeWorld(),cached=new Map(),clock=Array.from({length:nt},(_,j)=>j/(nt-1));
  const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
  function layer(q){const col=i=>q.map(z=>z[i]),T=col(1),U=col(2),N=cross(T,U),area=Math.hypot(...N),n=N.map(z=>z/area);
    return {p:col(0),n,G:[dot(T,T),dot(T,U),dot(U,U)],B:[dot(n,col(3)),dot(n,col(4)),dot(n,col(5))],det:area*area};}
  const ev=(g,d,H)=>{const tr=(H[0]*g[2]-2*H[1]*g[1]+H[2]*g[0])/d,pr=(H[0]*H[2]-H[1]**2)/d;
    const e=(tr+(tr>=0?1:-1)*Math.sqrt(Math.max(0,tr*tr-4*pr)))/2;return [e,e===0?0:pr/e];};
  const maxima={gram:0,focal:0,ordinary:0,hard:0};const where={};let exactGram=0,exactFocus=0;
  const update=(k,v,t,a,b)=>{if(v>maxima[k]){maxima[k]=v;where[k]=[t,...a,...(b||[])];}};
  for(const t of clock){
    let material=[],tags=[],seen=new Set();function insert(x,y,tag){
      const r=Math.hypot(x,y);if(r<.789999||r>1.060001)return;
      const key=x.toFixed(12)+','+y.toFixed(12);if(!seen.has(key)){seen.add(key);material.push([x,y]);tags.push(tag);}}
    sites.forEach(p=>insert(...p,'center'));
    for(let i=0;i<nr;i++)for(let j=0;j<nu;j++){const r=.79+.235*(i+radialOffset)/nr,u=TAU*(j+angleOffset)/nu;insert(r*Math.cos(u),r*Math.sin(u),'mesh');}
    const hh=shape.build(t),cc=chart.coefficients(t);
    hh.forEach((q,k)=>{const c=cc[k];
      const radii=[...([.22,.52,.83,1.13].map(v=>v*q.rr)),...([.13,.37,.63,.87].map(v=>c.h*Math.exp(-c.w*v)))];
      for(const r of radii)for(let j=0;j<10;j++){const a=TAU*(j+.309)/10;insert(q.x+r*Math.cos(a),q.y+r*Math.sin(a),'collar');}});
    const obj=material.map(([x,y])=>layer(actual(t,x,y)));
    const hard=Array.from({length:96},(_,i)=>[1.06*Math.cos(TAU*i/96),1.06*Math.sin(TAU*i/96),.315]);
    for(let j=0;j<material.length;j++){
      const [x,y]=material[j],key=x.toFixed(14)+','+y.toFixed(14);if(!cached.has(key))cached.set(key,layer(actual(0,x,y)));
      const init=cached.get(key),z=obj[j],g=Math.max(...ev(init.G,init.det,z.G).map(v=>Math.abs(v-1))),
        f=.270259*Math.max(...ev(z.G,z.det,z.B).map(Math.abs));update('gram',g,t,material[j]);update('focal',f,t,material[j]);
      if(tags[j]==='center'){exactGram=Math.max(exactGram,g);exactFocus=Math.max(exactFocus,f);}
      for(const p of hard){const a=p[0]-z.p[0],b=p[1]-z.p[1],c=p[2]-z.p[2],sd=a*a+b*b+c*c;
        update('hard',2*R*Math.max(Math.abs(a*z.n[0]+b*z.n[1]+c*z.n[2]),Math.abs(c))/sd,t,material[j],p);}
      // All retained positive-hemisphere points, plus their true opposite images.
      // Extremely close point pairs are already probed by the independent focal jets.
      for(let k=0;k<j;k++){const p=obj[k],a=p.p[0]-z.p[0],b=p.p[1]-z.p[1],c=p.p[2]-z.p[2],sd=a*a+b*b+c*c;
        if(sd<1.e-15)continue;const d=Math.max(Math.abs(a*z.n[0]+b*z.n[1]+c*z.n[2]),Math.abs(a*p.n[0]+b*p.n[1]+c*p.n[2]));
        update('ordinary',2*R*d/sd,t,material[j],material[k]);}
    }
  }
  return {maxima,where,exactGram,exactFocus};
}

function solveAndSave(folder,initialSites,maxStages){
  const fs=require('node:fs'),world=makeWorld(),p={spread:.18,flat:.81,twcore:.18},out={parameters:p,initialSites,stages:[]},
    file=folder+'/complete-Hu-graph-and-material-stations.json';fs.mkdirSync(folder,{recursive:true});
  const save=()=>{fs.writeFileSync(file+'.tmp',JSON.stringify(out));fs.renameSync(file+'.tmp',file);};
  let sites=initialSites.map(x=>x.slice());
  out.entireInitialDomain=certifyInitialDisk({...p,heightBudgetBillionths:700000},1250000000n);save();
  for(let k=0;k<maxStages;k++){
    const shape=heightRepair(world,p,sites),chart=registerLocalMetrics(shape.repaired,sites);
    const work=fullPrice(chart.actual,shape,chart,sites,13,21,36,.373,.208);
    const fine=fullPrice(chart.actual,shape,chart,sites,19,39,57,.726,.615);
    const entry={sites:sites.map(x=>x.slice()),work,independent:fine};out.stages.push(entry);save();
    console.log('CLOSED HU WORLD WITH SIMULTANEOUS TRUE INITIAL GRAMS AND PRINCIPAL-RATE WINDOWS',k,sites.length,
      JSON.stringify(fine.maxima),'centers',fine.exactGram,fine.exactFocus);
    let next=[];for(const name of ['gram','focal','ordinary','hard']){
      for(const r of [fine,work]){const q=r.where[name].slice(1,3),rad=Math.hypot(...q);if(rad<.79001||rad>1.02499)continue;
        if([...sites,...next].every(([x,y])=>Math.hypot(x-q[0],y-q[1])>.00015))next.push(q);}
    }
    if(!next.length)break;sites=[...sites,...next];}
  return out;
}
const sites=[[0,0.815],[-0.923021241834197,-0.172214744710022],[0.9221820810735384,0.032157265845678656],[-0.47128898452293344,-0.8862590463562823],[-0.978871762839906,-0.03413408279396063]];
if(require.main===module)solveAndSave(process.argv[2]||"responses",sites,7);
module.exports={heightRepair,registerLocalMetrics,fullPrice,solveAndSave};
