'use strict';
// s increases from the south to the north seam; p is the frozen material angle.
// All six returned vectors share the same unmoving ambient Cartesian frame.
const I=require('./c3_inherit_time'),D=require('./c3_dynamic_shoulder_case'),P=require('./threefold_receiver_north'),C=require('./c3_cap_height_band');
const add=(a,b,f=1)=>a.map((v,i)=>v+f*b[i]),scale=(x,a)=>x.map(v=>a*v),dot=(x,y)=>x.reduce((v,a,k)=>v+a*y[k],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],rot=(v,q)=>[Math.cos(q)*v[0]-Math.sin(q)*v[1],Math.sin(q)*v[0]+Math.cos(q)*v[1],v[2]];
function initial(get,read,options=D.fine){
 const data=I.compile(read).data(get,read,options,0),Q=data.angle.length;
 return {L:data.L,Q,angle:data.angle,stations:data.M.rows.map(r=>r.s),at:(i,j)=>{const r=data.M.rows[i],p=data.angle[j];return [r.y[j][0].slice(),...r.e[j].base.map(v=>rot(v,p))];}};
}
function capRim(side,h,Q=128,steps=290,cutAt){
 if(!['south','north'].includes(side))throw Error('cap side');const south=side==='south',cut=cutAt??(south?.52:1.65),p=south?C.input.S:C.input.N,l=south?C.input.lambda:1,H=south?C.input.H:0,flip=south?-1:1,sg=south?1:-1;
 if(!(cut>0))throw Error('polar rim chart requires positive radial coordinate');const z=P.run({C:p[0],b0:p[1],S:cut,Q,steps,phase:h,cloud:true,meshRings:1}),a=z.edge,real=x=>[x[0],x[1],flip*x[2]],f=P.setup(p[0],p[1]);
 return z.rim.map((y,j)=>{const q=h+2*Math.PI*j/Q,[u,t,n]=[3,6,9].map(k=>real(y.slice(k,k+3))),[ell,m,nn]=f.coeff(a,q),X=scale(real(y.slice(0,3)),l);X[2]+=H;return [X,scale(u,sg),scale(t,l*a.r),scale(n,ell/l),scale(add(scale(t,a.p),n,a.r*m),sg),scale(add(scale(u,-a.p),n,a.r*nn),l*a.r)];});
}
function scalar(jets,o=[0,0,2.4]){
 const [X,U,V,ss,sq,qq]=jets,E=dot(U,U),F=dot(U,V),G=dot(V,V),b=cross(U,V),det=dot(b,b);
 if(!(det>0&&Number.isFinite(det)))throw Error('degenerate material chart');const normal=scale(b,1/Math.sqrt(det)),a=add(X,o,-1),B=[ss,sq,qq],II=B.map(z=>dot(normal,z)),K=(II[0]*II[2]-II[1]*II[1])/det,Gamma=B.map(z=>{const u=dot(z,U),v=dot(z,V);return [(G*u-F*v)/det,(E*v-F*u)/det];}),g=[E,F,G],dw=[dot(a,U),dot(a,V)],ddw=B.map((z,i)=>g[i]+dot(a,z)),sigma=dot(a,normal);
 if(![...II,...dw,...ddw,K,sigma,...Gamma.flat()].every(Number.isFinite))throw Error('nonfinite scalar data');return {g,det,Gamma,II,K,w:dot(a,a)/2,dw,ddw,sigma,B0:scale(II,sigma)};
}
function initialDiameter(get,read,o={...D.fine,cloudRings:83},data=null){
 const d=data||initial(get,read,o),cloud=[],Q=d.Q,po=C.input;
 for(const [p,cut,l,sg,H] of [[po.N,1.65,1,1,0],[po.S,.52,po.lambda,-1,po.H]]){const cap=P.run({C:p[0],b0:p[1],S:cut,Q,steps:o.steps,cloud:true,meshRings:o.cloudRings});for(const ring of cap.cloud)for(const x of ring)cloud.push([l*x[0],l*x[1],H+sg*l*x[2]]);}
 const ids=new Set(Array.from({length:o.cloudRings+1},(_,i)=>d.stations.reduce((best,v,k)=>Math.abs(v-i*d.L/o.cloudRings)<Math.abs(d.stations[best]-i*d.L/o.cloudRings)?k:best,0)));
 for(const i of ids)for(let j=0;j<Q;j++)cloud.push(d.at(i,j)[0]);const box=require('./c3_active_cold').diameter(cloud);return {D0:box.D,cloud:box.n,Q,stations:d.stations.length,rings:o.cloudRings,capSteps:o.steps};
}
function check(get,read,o=D.fine){
 const v=initial(get,read,o),Q=v.Q,ends=['south','north'].map(name=>capRim(name,0,Q,o.steps)),err=ends.map((row,k)=>{const peaks=Array(6).fill(0),i=k?v.stations.length-1:0;for(let j=0;j<Q;j++){const f=v.at(i,j);for(let a=0;a<6;a++)peaks[a]=Math.max(peaks[a],Math.hypot(...add(row[j][a],f[a],-1)));}return peaks;});
 return {rows:v.stations.length,Q,L:v.L,endJetErrors:err};
}
module.exports={initial,capRim,scalar,check,initialDiameter};if(require.main===module){const fs=require('fs'),path=require('path'),dir=process.argv[2],get=n=>JSON.parse(fs.readFileSync(path.join(dir,n+'.json'),'utf8')),read=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8');console.log(JSON.stringify(check(get,read)));}
