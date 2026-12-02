"use strict";
/* Reconstruct the actual joint raw curve and solve a distinct fixed-metric radial grid.
   The returned jet words define the finite mathematical trial; no large array belongs in git. */
const fs=require('node:fs'), crypto=require('node:crypto');
const {hex,solve,lattice}=require('./raw100_inward_height.cjs');
const {changedRaw,changedPlanar}=require('./joint_cap_raw_dirichlet.cjs');
const {inner}=require('./keep_extended_taylor_port.cjs');
const {dirichlet}=require('./keep_positive_cap_dirichlet.cjs');
const hash=x=>crypto.createHash('sha256').update(x).digest('hex');
function words(a){const b=Buffer.alloc(8*a.length);a.forEach((v,i)=>b.writeDoubleLE(v,8*i));return b;}
function grid(maxStep=775){
 const cuts=[18000,30000,45000,50000,65000,70000,100000,120000,150000,160000,200000,220000,240000,250000,256600],rat=[];
 for(let j=1;j<cuts.length;j++){const dif=cuts[j]-cuts[j-1],n=Math.ceil(dif/maxStep);for(let i=0;i<n;i++)rat.push([n*cuts[j-1]+i*dif,n*1000000]);}
 rat.push([1283,5000]);return rat;
}
function produce(z,port,right,lattice,M) {
 const N=z.nt,r=z.r,jets=[];
 const dweight=(x,nodes,der)=>{const h=nodes.at(-1)-nodes[0];return nodes.map((xi,i)=>{let c=[1];for(let j=0;j<nodes.length;j++)if(j!==i){let a=Array(c.length+1).fill(0);for(let k=0;k<c.length;k++){a[k]+=c[k]*(x-nodes[j])/(xi-nodes[j]);a[k+1]+=c[k]*h/(xi-nodes[j]);}c=a;}return c[der]*(der===2?2:1)/h**der;});};
 const lat=lattice(N),co=[];
 for(let i=0;i<r.length;i++){let row=Float64Array.from(z.field.slice(N*i,N*(i+1))),im=new Float64Array(N);lat.fft(row,im,false);let a=Array.from(row.slice(0,M+1),(v,k)=>v*(k?2:1)/N);co.push(a);}
 co[0]=Array.from({length:M+1},(_,k)=>k?(port[0][k]||0):0);co[co.length-1]=Array.from({length:M+1},(_,k)=>k?(right.height[k]||0):right.height[0]-z.base);
 for(let i=0;i<r.length;i++){const st=Math.max(0,Math.min(i-3,r.length-7)),nodes=r.slice(st,st+7),wx=dweight(r[i],nodes,1),wxx=dweight(r[i],nodes,2);
 const ds=Array(M+1).fill(0),dss=Array(M+1).fill(0);for(let k=0;k<=M;k++)for(let j=0;j<7;j++){ds[k]+=wx[j]*co[st+j][k];dss[k]+=wxx[j]*co[st+j][k];}
 jets.push([co[i],ds,dss]);}return jets;
}
function generate(rawBytes,geoBytes,ctlBytes) {
 const raw=JSON.parse(rawBytes),geo=JSON.parse(geoBytes),control=JSON.parse(ctlBytes);
 if(hash(rawBytes)!=='9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7'||hash(geoBytes)!=='acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5'||control.base_raw!==hash(rawBytes))throw Error('primary field or metric');
 const changed=changedPlanar(changedRaw(raw,control.z_delta_hex.map(([k,v])=>[k,hex(v)]),hex),(control.planar_delta_hex||[]).map(([k,v])=>[k,hex(v)]),hex);
 for(const [k,v] of control.z_final_hex)if(changed.z_even_cos_hex[changed.even.indexOf(k)]!==v)throw Error('raw physical control');
 const port=inner(control.polar_delta_hex.map(hex)),right=solve(changed,geo,{nodes:1024,modes:224,step:.000035,stop:.2566,orders:192}).records.at(-1);
 const rat=grid(),r=rat.map(([a,b])=>a/b);
 const physical=dirichlet(changed,geo,port,right,{radii:r,nr:r.length-1,nt:256,maxOuter:192,field:true});
 const T=physical.material,field=T.relative_height;
 const jets=produce({nt:256,r,field,base:T.base},port,right,lattice,96);
 const arrays={field:hash(words(field)),jets:hash(words(jets.flat(2))),outer:hash(words([...right.height,...right.radial])),grid:hash(JSON.stringify(rat)+'\n')};
 delete physical.material;
 return {raw:hash(rawBytes),geometry:hash(geoBytes),control:hash(ctlBytes),arrays,radial:rat,base:T.base,jets,field,inner:port,outer:right,physical};
}
if(require.main===module){const [raw,geom,ctl,out]=process.argv.slice(2);const doc=generate(fs.readFileSync(raw),fs.readFileSync(geom),fs.readFileSync(ctl));fs.writeFileSync(out,JSON.stringify(doc)+'\n');}
module.exports={generate,grid,words,hash,produce};
