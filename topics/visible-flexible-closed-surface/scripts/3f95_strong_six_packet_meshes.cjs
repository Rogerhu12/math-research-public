'use strict';
// Actual three-frame sampling of the six-packet C2 sphere; generated buffers stay outside Git.
function geometry(source,emit){
 const S=Function('module','require',source+'\nreturn {gauss,taper,taperData,packet,moments,compensator,force};')({},undefined);
 const [nodes,weights]=S.gauss(12),N=nodes.length,soft=.025,quarter=.18;
 const qnodes=(a,b,f)=>nodes.reduce((v,x,i)=>v+(b-a)*weights[i]*f((a+b+(b-a)*x)/2)/2,0);
 // Polynomial density integrates to one. Integrate separately on every support-vertex interval.
 const corners=[[-.38,-.04],[.38,-.04],[.38,.04],[0,.67],[-.38,.04]];
 const tau=corners.map(([x,y],i)=>{const [X,Y]=corners[(i+1)%5];return Math.atan2(x-X,Y-y);});
 const d=.002,wgt=t=>(1-t*t)**6,normal=qnodes(-1,1,wgt);
 function bound(theta){
  const endpoints=[-d,d];for(const j of tau){const t=theta-j-2*Math.PI*Math.round((theta-j)/(2*Math.PI));if(t>-d&&t<d)endpoints.push(t);}
  endpoints.sort((a,b)=>a-b);
  let ax=.012*Math.cos(theta),ay=.012*Math.sin(theta);
  for(let j=1;j<endpoints.length;j++){
   const [a,b]=endpoints.slice(j-1,j+1),v=theta-(a+b)/2,c=Math.cos(v),s=Math.sin(v);
   let best=-Infinity,vert;for(const p of corners){const z=p[0]*c+p[1]*s;if(z>best){best=z;vert=p;}}
   const integral=f=>qnodes(a/d,b/d,t=>wgt(t)*f(t*d))/normal;
   const co=integral(Math.cos),si=integral(Math.sin);ax+=co*vert[0]-si*vert[1];ay+=si*vert[0]+co*vert[1];
  }
  return [ax,ay,Math.cos(theta),Math.sin(theta)];
 }
 function rim(phi){
  let lo=phi-Math.PI/2,hi=phi+Math.PI/2;
  for(let j=0;j<55;j++){
   const t=(lo+hi)/2,[x,y,c,s]=bound(t),a=t+Math.atan2(y*c-x*s,x*c+y*s);
   if(a<phi)lo=t;else hi=t;
  }
  return bound((lo+hi)/2);
 }
 function rimq(t){
  const F=v=>{const y=Math.min(v,1-v),z=(y<soft?y*y/(2*soft):y-soft/2)/(1-soft);return v<=.5?z:1-z;};
  let q=0,z=0;
  for(const [lo,end] of [[0,soft],[soft,1-soft],[1-soft,1]]){
   const hi=Math.min(t,end);if(hi<=lo)continue;
   q+=quarter*qnodes(lo,hi,v=>Math.cos(Math.PI/2*F(v)));
   z+=quarter*qnodes(lo,hi,v=>Math.sin(Math.PI/2*F(v)));
  }return [q,z];
 }
 const h=rimq(1)[1],width=.01,theta=.0415,plate=.108,end=.374,center=.005;
 const unique=x=>[...x].sort((a,b)=>a-b).filter((v,i,z)=>!i||v-z[i-1]>1e-13);
 const lin=(a,b,n)=>Array.from({length:n+1},(_,j)=>a+(b-a)*j/n);
 const xn=unique([...lin(-end,end,64),...lin(-.04,.04,48),-.38,.38,-plate,plate]);
 let yp=[-.04,.04,-.036,.036,-center,center];
 for(let j=0;j<3;j++)for(const z of [...lin(0,1,13),0,.47*.04,.47*.96,.47,.5,.53,1-.47*.96,1-.47*.04,1]){
  const y=width*(j+z);yp.push(-y,y);
 }
 const yn=unique(yp),nx=xn.length,ny=yn.length;
 const yt=yn.filter(y=>y>=-3*width-1e-14&&y<=3*width+1e-14);
 const partial=[];
 for(let j=0;j<N;j++){
  let cf=[1],den=1;
  for(let k=0;k<N;k++)if(k!==j){
   const d=Array(cf.length+1).fill(0);for(let l=0;l<cf.length;l++){d[l]-=nodes[k]*cf[l];d[l+1]+=cf[l];}cf=d;den*=nodes[j]-nodes[k];
  }
  for(let i=0;i<N;i++){
   if(!partial[i])partial[i]=[];
   partial[i][j]=cf.reduce((s,c,l)=>s+c/((l+1)*den)*(nodes[i]**(l+1)-(-1)**(l+1)),0);
  }
 }
 const mm=S.moments(),taper=S.taperData(.04);
 function trace(x,t){
  const [a,ap]=S.taper(x,plate,end,taper),bs=S.compensator(a,theta,t,mm);
  let g=[-3*width,0,0,0],U=0,zy=[[x,-3*width,0]];
  for(let iy=1;iy<yt.length;iy++){
   const lo=yt[iy-1],up=yt[iy],len=(up-lo)/2;
   const f=nodes.map(v=>S.force(lo+len*(v+1),a,theta,t,width,bs));
   let incr=0;
   for(let i=0;i<N;i++){
    const Ya=g[2]+len*partial[i].reduce((z,c,j)=>z+c*f[j][2],0);
    const Za=g[3]+len*partial[i].reduce((z,c,j)=>z+c*f[j][3],0);
    incr+=weights[i]*(Ya*f[i][0]+Za*f[i][1]);
   }
   U+=len*incr;
   g=g.map((q,k)=>q+len*weights.reduce((s,w,i)=>s+w*f[i][k],0));
   zy.push([x-ap*U,g[0],g[1]]);
  }
  const p=zy[zy.length-1];if(Math.max(Math.abs(p[0]-x),Math.abs(p[1]-3*width),Math.abs(p[2]))>1e-12)throw Error('closure');
  return zy;
 }
 const grid=(ix,iy)=>ix*ny+iy;
 const faces=[];
 for(let i=0;i<nx-1;i++)for(let j=0;j<ny-1;j++){
  const a=grid(i,j),b=grid(i+1,j),c=grid(i+1,j+1),d=grid(i,j+1);faces.push([a,b,c],[a,c,d]);
 }
 const edge=[];for(let i=0;i<nx;i++)edge.push(grid(i,0));for(let j=1;j<ny;j++)edge.push(grid(nx-1,j));
 for(let i=nx-2;i>=0;i--)edge.push(grid(i,ny-1));for(let j=ny-2;j>0;j--)edge.push(grid(0,j));
 const m=edge.length,dirs=edge.map(j=>rim(Math.atan2(yn[j%ny],xn[Math.floor(j/ny)])));
 const staticPoints=[];
 let last=edge;
 function addRing(q,z){
  const first=nx*ny+staticPoints.length,curr=[];
  for(let j=0;j<m;j++){const [x,y,c,s]=dirs[j];staticPoints.push([x+q*c,y+q*s,z]);curr.push(first+j);}
  for(let j=0;j<m;j++){
   const k=(j+1)%m;faces.push([last[j],curr[j],curr[k]],[last[j],curr[k],last[k]]);
  }last=curr;
 }
 for(const t of lin(0,1,18)){const [q,z]=rimq(t);addRing(q,-z);}
 for(const t of lin(1,0,18).slice(1)){const[q,z]=rimq(t);addRing(q,-2*h+z);}
 const pole=nx*ny+staticPoints.length;staticPoints.push([0,0,-2*h]);
 for(let j=0;j<m;j++)faces.push([last[j],pole,last[(j+1)%m]]);
 const nv=pole+1,adj=new Map;
 for(const f of faces)for(let i=0;i<3;i++){
  const a=f[i],b=f[(i+1)%3],k=Math.min(a,b)*nv+Math.max(a,b),s=adj.get(k)||[0,0];s[0]++;s[1]+=Math.sign(b-a);adj.set(k,s);
 }
 if(nv-adj.size+faces.length!==2||[...adj.values()].some(([c,s])=>c!==2||s))throw Error('incidence');
 const frames=[],fixed=[];
 for(let it=0;it<3;it++){
  const t=it*Math.PI/2,angle=-theta*Math.cos(t),c=Math.cos(angle),s=Math.sin(angle);
  const cen=trace(0,t)[yt.findIndex(y=>Math.abs(y-center)<1e-13)];
  const normal=p=>[p[0],center+c*(p[1]-cen[1])-s*(p[2]-cen[2]),s*(p[1]-cen[1])+c*(p[2]-cen[2])];
  let pts=[],fi=0;
  for(const x of xn){
   const row=trace(x,t);let j=0;
   for(const y of yn){
    let p=y<-3*width-1e-14||y>3*width+1e-14?[x,y,0]:row[j++];
    p=normal(p);
    if(Math.abs(x)<=plate&&y>=.47*width-1e-15&&y<=.53*width+1e-15){
     if(Math.max(Math.abs(p[0]-x),Math.abs(p[1]-y),Math.abs(p[2]))>1e-12)throw Error('grip');
     p=[x,y,0];if(!it)fixed.push(p);else if(p.some((z,i)=>z!==fixed[fi][i]))throw Error('grip bytes');fi++;
    }
    pts.push(p.map(Math.fround));
   }
  }
  pts=pts.concat(staticPoints.map(p=>normal(p).map(Math.fround)));
  if(pts.length!==nv)throw Error('size');
  const bytes=new Uint8Array(84+50*faces.length),view=new DataView(bytes.buffer);let off=84,v6=0,minArea=Infinity;
  const label='3f95 six true cylindrical packets C2 sphere '+it;for(let j=0;j<label.length;j++)bytes[j]=label.charCodeAt(j);
  view.setUint32(80,faces.length,true);
  for(const f of faces){
   const[a,b,c]=f.map(j=>pts[j]),B=b.map((z,i)=>z-a[i]),C=c.map((z,i)=>z-a[i]);
   const n=[B[1]*C[2]-B[2]*C[1],B[2]*C[0]-B[0]*C[2],B[0]*C[1]-B[1]*C[0]],size=Math.hypot(...n);
   minArea=Math.min(minArea,size);v6+=a.reduce((s,x,j)=>s+x*n[j],0);
   for(const x of [...n.map(v=>v/size),...a,...b,...c]){view.setFloat32(off,x,true);off+=4;}off+=2;
  }
  if(v6<=0||minArea<=1e-15||bytes.length>=5000000)throw Error('invalid mesh '+[minArea,v6,bytes.length]);
  frames.push({frame:it,volume:v6/6,bytes:bytes.length,sha256:emit(it,bytes)});
 }
 if(!(frames[0].volume>frames[2].volume))throw Error('expected strictly separated volumes');
 return {vertices:nv,triangles:faces.length,euler:2,common_grip_vertices:fixed.length,face_grid:[nx,ny],perimeter_points:m,frames};
}
if(typeof module!=='undefined'&&module.exports){
 module.exports={geometry};
 if(require.main===module){
  const fs=require('fs'),path=require('path'),crypto=require('crypto'),out=process.argv[2]||'.';
  const source=fs.readFileSync(path.join(__dirname,'3f95_strong_packet_strip.cjs'),'utf8');
  if(crypto.createHash('sha256').update(source).digest('hex')!=='823c8d2b4bf693cb6bdcd0fa099f9dcc8aef16d692abe6d3f379baf1f7051dd1')throw Error('scientific input');
  fs.mkdirSync(out,{recursive:true});console.log(JSON.stringify(geometry(source,(n,b)=>{
   fs.writeFileSync(path.join(out,['initial','middle','terminal'][n]+'.stl'),b);return crypto.createHash('sha256').update(b).digest('hex');
  })));
 }
}
