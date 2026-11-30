import fs from 'node:fs';
import {createHash} from 'node:crypto';
export function capJacobi({radius=.295,slope=.06395095586840946,modes=24,steps=8192,logStart=-16}={}){
 const rho=x=>slope*(15-10*x*x+3*x*x*x*x)/8;
 const z=x=>15*(1-x*x)**2/(15-10*x*x+3*x*x*x*x);
 const dt=-logStart/steps,rows=[];
 for(let k=1;k<=modes;k++){
  const m=2*k;let y=m,I=0;const jet=new Float64Array((steps+1)*2);jet[0]=y;
  const rhs=(x,y)=>[y-y*y+z(x)*(m*m-y),y-m];
  for(let i=0;i<steps;i++){
   const t=logStart+i*dt,x=Math.exp(t),half=Math.exp(t+dt/2);
   const a=rhs(x,y),b=rhs(half,y+dt*a[0]/2),c=rhs(half,y+dt*b[0]/2),d=rhs(Math.exp(t+dt),y+dt*c[0]);
   y+=dt*(a[0]+2*b[0]+2*c[0]+d[0])/6;I+=dt*(a[1]+2*b[1]+2*c[1]+d[1])/6;
   jet[2*(i+1)]=y;jet[2*(i+1)+1]=I;
  }
  const derivative=new Float64Array(steps+2),ratio=new Float64Array(steps+2);
  for(let i=0;i<=steps;i++){
   const t=logStart+i*dt,x=Math.exp(t),l=jet[2*i+1]-I,w=x*rho(x);
   ratio[i+1]=Math.exp(m*t+l);derivative[i+1]=Math.exp((m-2)*t+l)*(jet[2*i]-(1+w*w)*m*m)/(radius*rho(x));
  }
  derivative[0]=m===2?(m-m*m)*Math.exp(-I)/(radius*rho(0)):0;
  rows.push({m,D:y/radius,H:ratio,dA:derivative,centerFactor:Math.exp(-I)});
 }
 return rows;
}

if(process.argv[2]){
 const raw=fs.readFileSync(process.argv[2]),cfg=JSON.parse(raw),meta=JSON.parse(fs.readFileSync(process.argv[3]));
 if(cfg.construction!=='regular-polar-cap-v1'||cfg.radius!==meta.cut_r||cfg.slope!==meta.cut_w||meta.H.length<24)throw Error('Incompatible actual cut');
 const H=meta.H.slice(0,24),solves=[];
 for(const steps of [8192,16384]){
  const rows=capJacobi({radius:cfg.radius,slope:cfg.slope,steps}),n=rows[0].H.length;
  let bound=-1,worst=0;
  for(let i=0;i<n;i++){const v=rows.reduce((s,row,j)=>s+Math.abs(row.dA[i]*H[j]),0);if(v>bound){bound=v;worst=i;}}
  solves.push({steps,D:rows.map(row=>row.D),centralFactors:rows.map(row=>row.centerFactor),max_absolute_mode_sum:bound,worst_radius:worst===0?0:cfg.radius*Math.exp(-16+16*(worst-1)/steps),linear_Hr:rows.map((row,i)=>row.D*H[i])});
 }
 const out={metric_sha256:createHash('sha256').update(raw).digest('hex'),cut_cartesian_sha256:meta.cartesian_sha256,
 linear_equation:"(w H_m')'=m² w' H_m/r, smooth axis solution H_m proportional to r^m",solves};
 fs.writeFileSync(process.argv[4],JSON.stringify(out,null,2)+'\n');console.log(JSON.stringify(out));
}
