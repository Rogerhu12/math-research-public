'use strict';
// The same exact sine-Gordon solution supplies every protected Fermi circle.
// Outer pieces are whole Cartesian positions, blended through two derivatives.
// The metric uses the specified finite angular rule outside the exact open input.
const S=require('./d2_sg_lightcone'),D=require('./ellipse_closed_xyz');
const c=.18,pi=Math.PI;
function makeProvider(config,controls) {
 const speed=config.speed??1.72,left=config.keep??.12,right=config.blend??.63;
 const pr=S.inputs(controls,config.native??8192),w=S.makeWave(pr,config.sgN??4096,config.sgV??.24),r0=pr.r0;
 function producer(Q,N,opt) {
  const outer=D.baseData(Q,N,{...opt,core:.012,end:.15,extraKnots:[left/speed,right/speed]});
  const s=outer.s,targets=s.filter(v=>v*speed<right+1e-14);
  const states=Array.from({length:Q+1},(_,i)=>{const [u,[y,z,ty,tz]]=pr.material(i*pi/(2*Q));return [u,0,0,0,y,z,1,0,0,0,ty,tz,0,tz,-ty];});
  const add=(y,h,k)=>y.map((v,j)=>v+h*k[j]),minstep=config.sgStep??.002;
  let at=0;
  for(let i=0;i<targets.length;i++){
   const t=s[i],proper=t*speed,end=proper-at,ns=Math.max(1,Math.ceil(end/minstep)),hh=end/ns;
   if(end)for(let n=0;n<ns;n++)for(let j=0;j<states.length;j++){
    const y=states[j],k=S.rhs(w,y),l=S.rhs(w,add(y,hh/2,k)),m=S.rhs(w,add(y,hh/2,l)),o=S.rhs(w,add(y,hh,m));
    states[j]=y.map((v,kx)=>v+hh*(k[kx]+2*l[kx]+2*m[kx]+o[kx])/6);
   }at=proper;
   const r=r0*Math.cosh(c*proper),p=r0*c*Math.sinh(c*proper);
   const [z,zd,zdd]=D.step(t,left/speed,right/speed);
   for(let j=0;j<states.length;j++){
    const y=states[j],U=y.slice(6,9),T=y.slice(9,12),normal=y.slice(12,15),[l,m,n]=S.shape(w,y).slice(3);
    const sg=[y.slice(3,6),U.map(x=>speed*x),T.map(x=>r*x),normal.map(x=>l*speed*speed*x),T.map((v,k)=>speed*(p*v+r*m*normal[k])),U.map((v,k)=>r*(-p*v+r*n*normal[k]))];
    const base=outer.rows[i][j],diff=base.map((v,h)=>v.map((x,k)=>x-sg[h][k]));
    const row=sg.map((v,h)=>v.map((x,k)=>x+z*diff[h][k]));
    for(let k=0;k<3;k++){row[1][k]+=zd*diff[0][k];row[3][k]+=2*zd*diff[1][k]+zdd*diff[0][k];row[4][k]+=zd*diff[2][k];}
    outer.rows[i][j]=row;
   }
  }return outer;
 }
 const roots={...config,core:left/speed,provider:producer,
 exactMetric:t=>t*speed<=left?[speed**2,(r0*Math.cosh(c*t*speed))**2]:null};
 return roots;
}
function solve(config,controls,previous,progress=()=>{}){const opt=makeProvider(config,controls);const w=D.run(opt,previous,progress);
 const audit=D.verify(w,config.auditN??410,config.auditQ??100);return {config,x:w.x,hist:w.hist,audit};}
module.exports={makeProvider,solve};
if(require.main===module){const fs=require('fs'),cfg=JSON.parse(process.argv[2]||'{}');const C=cfg.source?S.readControls(fs.readFileSync(cfg.source,'utf8')):S.ellipseControls();
 const out=solve(cfg,C,process.argv[4]?JSON.parse(fs.readFileSync(process.argv[4])).x:null,r=>console.log(JSON.stringify(r)));
 console.log(JSON.stringify(out.audit));if(process.argv[3])fs.writeFileSync(process.argv[3],JSON.stringify(out));}
