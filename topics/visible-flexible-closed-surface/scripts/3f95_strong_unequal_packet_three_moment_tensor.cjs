"use strict";
// Full position, with two displacement moments and a transverse length equation.
// Locked predecessors provide the same material mesh, grip, and rigid-shell glue.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
function source(file,hash){const s=fs.readFileSync(path.join(__dirname,file),'utf8');
 if(crypto.createHash('sha256').update(s).digest('hex')!==hash)throw Error('source mismatch '+file);return s;}
function once(s,a,b){if(s.split(a).length!==2)throw Error("assembly "+a);return s.replace(a,b);}
function closedTangent(cfg){
const {P,target,T,Td,span,dir:d,L0,Ly0,y0,ye,baseL,partition,nodes,weights,c,amplitude:A}=cfg,kappa=cfg.cap||8.6,delta=.00022,B=u=>16*u*u*(1-u)**2,Bu=u=>32*u*(1-u)*(1-2*u);
const dot=(a,b)=>a.reduce((s,x,k)=>s+x*b[k],0);const low=baseL(y0),high=baseL(ye);
function offset(s,del,g,sign){let z=Math.max(0,Math.min(1,s/.001)),h=z**3*(10-15*z+6*z*z),hp=30*z*z*(1-z)**2/.001;return [(del+sign*s*g)*(1-h),g*(1-h)-(del+sign*s*g)*hp*sign];}
function speed(y){const s=d*(y-y0),v=baseL(y),i=offset(s,L0-low[0],Ly0-low[1],d),e=offset(span-s,1-high[0],-high[1],-d);return [v[0]+i[0]+e[0],v[1]+i[1]+e[1]];}
const lattice=[];for(let j=1;j<partition.length;j++){const h=(partition[j]-partition[j-1])/2,m=(partition[j]+partition[j-1])/2;
 for(let k=0;k<nodes.length;k++){const y=m+h*nodes[k],s=d*(y-y0),u=s/span,l=speed(y)[0];lattice.push({s,u,l,w:weights[k]*Math.abs(h)});}}
const sum=f=>lattice.reduce((v,q)=>v+q.w*f(q),0),length=sum(q=>q.l),Ytar=d*(target[1]-P[1]),Ztar=d*(target[2]-P[2]),Xtar=d*(target[0]-P[0]),debt=length-Ytar;
function xrate(s){const u=s/span,z=Math.min(1,Math.max(0,s/.0006));return [T[0]*(1-u)**2*(1+2*u)+d*Td[0]*s*(1-z)**3,-6*T[0]*u*(1-u)/span+d*Td[0]*(1-z)**2*(1-4*z)];}
const dx=(Xtar-sum(q=>q.l*xrate(q.s)[0]))/sum(q=>q.l*B(q.u));
function piece(from,to,v0){const drift=to-from-.5*delta*v0,ell=delta+Math.hypot(drift,kappa*delta)/kappa,v=drift/(ell-delta),
 v1=from+delta*(v+v0)/2,H=t=>t*t*(3-2*t),p=t=>t**3*(1-t/2);
 return {ell,at(s){if(s<=delta){const t=s/delta;return [from+v0*s+(v-v0)*delta*p(t),v0+(v-v0)*H(t)];}
 if(s<=ell-delta)return [v1+v*(s-delta),v];const t=(s-ell+delta)/delta;
 return [to-v*delta/2+v*delta*(t-p(t)),v*(1-H(t))];}};}
function profile(r){const a=piece(T[2],r,d*Td[2]),b=piece(0,r,0),w=span-a.ell-b.ell;
 return {w,at(s){const u=(s-a.ell)/w;if(s<=a.ell)return [a.at(s),[0,0,0]];if(s>=span-b.ell){const p=b.at(span-s);return [[p[0],-p[1]],[0,0,0]];}
 return [[r,0],[B(u),2*u-1,Bu(u)/w]];}};}
let l=-.11,h=.11;for(let k=0;k<42;k++){const t=(l+h)/2,b=profile(t);if(b.w<=0){if(t<0)l=t;else h=t;continue;}
 if(sum(q=>q.l*b.at(q.s)[0][0])<Ztar)l=t;else h=t;}
const pr=profile((l+h)/2);if(pr.w<1e-8)throw Error("overlapping curvature transitions");
const hw=sum(q=>q.l*pr.at(q.s)[1][0]),hd=sum(q=>{const b=pr.at(q.s)[1];return q.l*b[0]*b[1];})/hw;
for(const q of lattice){const p=pr.at(q.s);q.ex=xrate(q.s)[0]+dx*B(q.u);q.z=p[0][0];q.h=p[1][0]*(p[1][1]-hd);}
const energy=v=>sum(q=>{const z=q.z+v*q.h,s=q.ex*q.ex+z*z;return q.l*s/(1+Math.sqrt(1-s));});
l=-.12;h=.12;for(let k=0;k<38;k++){const a=(2*l+h)/3,b=(l+2*h)/3;if(energy(a)<energy(b))h=b;else l=a;}
const mid=(l+h)/2,emin=energy(mid);let amp=mid;
if(emin<debt){l=0;h=.23;for(let k=0;k<37;k++){const b=(l+h)/2;if(energy(mid-b)<debt)l=b;else h=b;}amp=mid-(l+h)/2;}
const dy=(energy(amp)-debt)/sum(q=>B(q.u));
function tangent(y){const s=d*(y-y0),u=s/span,[ll,ld]=speed(y),xr=xrate(s),b=pr.at(s),zz=b[0][0]+amp*b[1][0]*(b[1][1]-hd),xx=xr[0]+dx*B(u),xxs=xr[1]+dx*Bu(u)/span,zzs=b[0][1]+amp*(b[1][2]*(b[1][1]-hd)+2*b[1][0]/pr.w),yy=Math.sqrt(1-xx*xx-zz*zz);
return [[ll*xx,ll*yy+dy*B(u),ll*zz],[ld*xx+d*ll*xxs,ld*yy-d*ll*(xx*xxs+zz*zzs)/yy+d*dy*Bu(u)/span,ld*zz+d*ll*zzs]];}
return {tangent,dy,emin,debt,amp};}
function make(nx=64,ny=512,fit=200){
 const centerFile='3f95_strong_unequal_packet_shifted_nonruled_grip.cjs',sectionFile='3f95_strong_unequal_packet_complete_shifted_sections.cjs',tensorFile='3f95_strong_unequal_packet_full_shifted_tensor_jets.cjs';
 let cs=source(centerFile,'67aa2ee2c1c90af96c923e7df19ef25a9a68d0645c4ce84bd1242e6bc66657ad');
 cs=once(cs,'function section(t,ys,steps=0){','function section(t,ys,steps=0,given=null){');
 cs=once(cs,'p=previous.polish(D,c,controls(t),steps)','p=given||previous.polish(D,c,controls(t),steps)');
 cs=once(cs,'return {section,controls,x,anchors};','return {section,controls,x,anchors,D};');
 const center=Function('module','require',cs+'\nreturn module.exports;')({},require);
 const centerModule={make(nfit,n){const z=center.make(nfit,n),grid=[];for(let k=0;k<=32;k++){const t=k*Math.PI/32,c=Math.cos(t),basic=z.controls(t);
   let r=z.D.solve(c,k%8&&grid.length?grid.at(-1):basic,50);
   if(r.data.score>.01){const a=z.D.solve(c,basic,70);if(a.data.score<r.data.score)r=a;}grid.push(r.p);}
  return {x:z.x,section(t,ys){const k=Math.min(31,Math.max(0,Math.floor(32*t/Math.PI))),u=32*t/Math.PI-k,w=u**3*(10-15*u+6*u*u);
   return z.section(t,ys,0,grid[k].map((v,i)=>v+w*(grid[k+1][i]-v)));}};}};
 let sec=source(sectionFile,'2da6ef5fd681e385e9f91df89f2bdfb704bfac0221f5e235d68f75c35f61af4e');
 sec=once(sec,'function make(n=64,nFit=200){\n const model=grip.make(nFit,n),','function make(n=64,nFit=200,model){\n const ');
 const i=sec.indexOf(' const mu=[0,0],eta='),j=sec.indexOf(' // The cumulative integral',i);if(i<0||j<0)throw Error('section moment block');
 const insert=' const {tangent,dy}=solver({P:pt,target:ed,T,Td,span,dir:d,L0:l0,Ly0:dot(C,T),y0,ye,baseL:y=>L(i,y),partition:ylist,nodes:gn,weights:gw,c,amplitude:a[i],cap:options.cap||8.6});\n';
 sec=sec.slice(0,i)+insert+sec.slice(j);const sections=Function('module','require','solver',sec+'\nreturn module.exports;')({},require,closedTangent);
 let ten=source(tensorFile,'643a1ab9e5bdba1a76f19b2a79a614f7f23f18248ccc97c7d0caedc751b9a4ee');
 ten=once(ten,'const f=mount().make(X.length,fit,S)','const f=sections.make(X.length,fit,S)');
 return Function('module','require','sections',ten+'\nreturn module.exports;')({},n=>n.endsWith(centerFile)?centerModule:require(n),sections).make(nx,ny,fit);}
module.exports={make};
if(require.main===module){const m=make(+(process.argv[2]||48),+(process.argv[3]||384));for(const t of [0,.37*Math.PI,Math.PI]){const p=m.phase(t);
 console.log(JSON.stringify({t,knots:[m.xKnots.length,m.yKnots.length],grip:p.grip_center_in_static_shell,max_speed_residue:Math.max(...p.section_stats.map(s=>Math.abs(s.dy))),max_join:Math.max(...p.section_stats.map(s=>s.join))}));}}
