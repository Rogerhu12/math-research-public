'use strict';
// Physical rings of the exactly specified large reciprocal body and the raised rigid dome.
const edge=.045,L=.63;
function F(x) {
 const y=Math.min(x,1-x);
 const v=(y<edge?y*y/(2*edge):y-edge/2)/(1-edge);
 return x<=.5?v:1-v;
}
function T(x) {
 const y=Math.min(x,1-x), e=.2,d=.05, t=Math.min(y/e,1),v=Math.min(t,1-t);
 const r=(v<d?v**3/(6*d):v*v/2-d*v/2+d*d/6)/(1-d);
 const R=t<=.5?r:r+t-.5;
 let z=(e*R+Math.max(0,y-e))/(1-e);
 return x<=.5?z:1-z;
}
function widthAt(t){
 // Eight-point Gauss-Legendre per subinterval, split at both analytic breakpoints.
 const nd=[.1834346424956498,.5255324099163290,.7966664774136267,.9602898564975363];
 const wt=[.3626837833783620,.3137066458778873,.2223810344533745,.1012285362903763];
 let r=0,z=0;
 for(const [a,b] of [[0,edge],[edge,1-edge],[1-edge,1]]){
  const h=(Math.min(t,b)-a)/2;if(h<=0)continue;
  for(let j=0;j<4;j++)for(const sign of [-1,1]){
   const phi=Math.PI/2*F(a+h*(1+sign*nd[j])),w=wt[j]*h*L;
   r+=w*Math.cos(phi);z+=w*Math.sin(phi);
  }
 }
 return [r,z];
}
function mark(x,v,mode){
 if(x===0||x===1||!mode)return [x,v];
 if(typeof mode==='number'){
  const t=Math.max(0,Math.min(1,Math.min(x,1-x)/.12));
  return [x+(x-.5)*t**3*(10+t*(-15+6*t))*Math.cos(2*v)/mode,v];
 }
 const p=mode.degree,m=mode.modes,coef=mode.coefficients;let A=0,H=0,bin=1;
 for(let j=0;j<=p;j++){
  const b=bin*x**(j+3)*(1-x)**(p-j+3);
  for(let k=0;k<m;k++){
   A+=b*coef[j*m+k]*Math.cos(2*(k+1)*v);
   H+=b*coef[(p+1)*m+j*m+k]*Math.sin(2*(k+1)*v);
  }
  bin=bin*(p-j)/(j+1);
 }
 return [x+A,v+H];
}
function field(kind,mode){
 const mast=kind==='mast', [W,H]=widthAt(1),B=mast?.05:21/400,ell=mast?.5:7/6;
 const a=mast?2*W:3/8,R=a*Math.exp(ell),Z=mast?1.46:1.55,ref=mast?.1+H:0;
 const blocks=mast?['north','post','return','annulus','side','waist','lower','fixed']:['fixed','annulus','side','post','lower','south'];
 function ring(n,t,u,phase){
  let r=0,z=0,b=0,z0=0,h=0,v=u;
  if(n==='annulus'){
   h=phase;
   let x=t;v=u-h;
   [x,v]=mark(x,v,mode);
   r=a*Math.exp(ell*x);b=B*(mast?1-T(x):T(x));z0=ref;
  } else if(n==='fixed'){
   const inner=mast?R:a;r=inner*(mast?1-t:t);z=-ref;b=(mast?-.022:.02)*(1-(r/inner)**2)**3;
   // The fixed lower tilted disk is rotated about its rim's plane, rather than about world z=0.
   z0=z;z=0;
  } else if(n==='north'){
   const [q,d]=widthAt(t);r=q;z=Z+2*H-d;b=B;h=phase;z0=ref;
  } else if(n==='return'){
   const [q,d]=widthAt(1-t);r=2*W-q;z=d;b=B;h=phase;z0=ref;
  } else if(n==='side'){
   const [q,d]=widthAt(t);r=R+q;z=-d;
   if(mast)z0=ref;else{b=B;h=phase;}
  } else if(n==='lower'){
   const [q,d]=widthAt(1-t);r=R+q;
   if(mast)z=-ref+d;else{z=-Z-2*H+d;b=B;h=phase;}
  } else if(n==='post'){
   r=mast?W:R+W;z=mast?(1-t)*Z+H:-H-t*Z;h=phase;b=B;z0=ref;
  } else if(n==='waist'){r=R+W;z=.1*(1-2*t);}
  else if(n==='south'){r=R*(1-t);z=-Z-2*H;b=B;h=phase;}
  else throw Error(n);
  if(n!=='annulus')v=u-h;
  const y=r*Math.sin(v)*Math.cos(b)-z*Math.sin(b);
  return [r*Math.cos(v)*Math.cos(h)-y*Math.sin(h),r*Math.cos(v)*Math.sin(h)+y*Math.cos(h),z0+r*Math.sin(v)*Math.sin(b)+z*Math.cos(b)];
 }
 return {ring,blocks};
}
function mesh(kind,mode,emit) {
 const {ring,blocks}=field(kind,mode);
 const n=144,rows=blocks.map(b=>b==='annulus'?32:b==='post'||b==='waist'?16:24);
 const nrow=rows.reduce((a,b)=>a+b,0),nr=nrow-1,N=2+n*nr;
 const ix=(i,j)=>1+n*i+(j%n),faces=[];
 for(let j=0;j<n;j++)faces.push([0,ix(0,j),ix(0,j+1)]);
 for(let i=0;i<nr-1;i++)for(let j=0;j<n;j++){
  const a=ix(i,j),b=ix(i+1,j),c=ix(i+1,j+1),d=ix(i,j+1);
  faces.push([a,b,c],[a,c,d]);
 }
 for(let j=0;j<n;j++)faces.push([ix(nr-1,j),N-1,ix(nr-1,j+1)]);
 const counts=new Map;
 for(const tri of faces)for(let j=0;j<3;j++){
  const a=tri[j],b=tri[(j+1)%3],key=Math.min(a,b)*N+Math.max(a,b);
  const s=counts.get(key)||[0,0];s[0]++;s[1]+=Math.sign(b-a);counts.set(key,s);
 }
 if(N-counts.size+faces.length!==2||[...counts.values()].some(([c,s])=>c!==2||s))throw Error('topology');
 const rec=[],prevFixed=[],phases=[0,Math.PI/2,Math.PI];
 let seam=0,fixed=0;
 for(let k=0;k<3;k++){
  const verts=[],h=phases[k];let offset=0,fixedCount=0;
  for(let i=0;i<blocks.length;i++){
   const b=blocks[i],num=rows[i];
   for(let j=0;j<=num;j++){
    if(i>0&&j===0)continue;
    const pole=(j===0&&i===0)||(j===num&&i===blocks.length-1),m=pole?1:n;
    for(let v=0;v<m;v++){
     const u=v*2*Math.PI/n,p=ring(b,j/num,u,h);
     if(i+1<blocks.length&&j===num){
      const p2=ring(blocks[i+1],0,u,h);
      for(let z=0;z<3;z++)seam=Math.max(seam,Math.abs(p[z]-p2[z]));
     }
     if(b==='fixed'&&j>0&&j<num){
      if(k===0)prevFixed.push(p);else if(p.some((q,z)=>q!==prevFixed[fixedCount][z]))throw Error('hold');
      fixedCount++;
     }
     verts.push(p.map(Math.fround));offset++;
    }
   }
  }
  fixed=fixedCount;
  if(verts.length!==N)throw Error('point count');
  const bytes=new Uint8Array(84+50*faces.length),dv=new DataView(bytes.buffer);
  const label='3f95 '+kind+' actual closed family phase '+k;
  for(let j=0;j<label.length;j++)bytes[j]=label.charCodeAt(j);dv.setUint32(80,faces.length,true);
  let offsetBytes=84,vol=0,minarea=1e9;
  for(const tri of faces){
   const [a,b,c]=tri.map(j=>verts[j]),B=b.map((x,i)=>x-a[i]),C=c.map((x,i)=>x-a[i]);
   const v=[B[1]*C[2]-B[2]*C[1],B[2]*C[0]-B[0]*C[2],B[0]*C[1]-B[1]*C[0]];
   const len=Math.hypot(...v);minarea=Math.min(len,minarea);vol+=a.reduce((s,x,i)=>s+x*v[i],0);
   for(const value of [...v.map(x=>x/len),...a,...b,...c]){dv.setFloat32(offsetBytes,value,true);offsetBytes+=4;}
   offsetBytes+=2;
  }
  if(vol<=0||minarea<=1e-8||bytes.length>=5000000)throw Error('oriented geometry');
  rec.push({phase:k,length:bytes.length,hash:emit(k,bytes)});
 }
 if(seam>2e-12)throw Error('seam '+seam);
 return {kind,vertices:N,faces:faces.length,euler:2,coherent_edges:true,seam_max:seam,fixed_vertices:fixed,frames:rec};
}
if(typeof module!=='undefined'&&module.exports){
 module.exports={field,mesh,mark};
 if(require.main===module){
  const fs=require('fs'),pth=require('path'),crypto=require('crypto');
  const [kind,out,parameter]=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});
  const mode=parameter&&parameter.endsWith('.json')?JSON.parse(fs.readFileSync(parameter)):Number(parameter)||null;
  console.log(JSON.stringify(mesh(kind,mode,(k,bytes)=>{
   fs.writeFileSync(pth.join(out,kind+'-'+['initial','middle','terminal'][k]+'.stl'),bytes);
   return crypto.createHash('sha256').update(bytes).digest('hex');
  })));
 }
}
