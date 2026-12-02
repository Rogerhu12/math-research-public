"use strict";
function factor(A){
 const n=A.length,m=A[0].length,cols=Array.from({length:m},(_,k)=>Float64Array.from(A.map(row=>row[k]))),V=[],R=Array.from({length:m},()=>new Float64Array(m));
 const dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0);
 for(let j=0;j<m;j++){
   let w=cols[j];
   for(let pass=0;pass<2;pass++)for(let i=0;i<j;i++){let p=dot(w,V[i]);R[i][j]+=p;for(let h=0;h<n;h++)w[h]-=p*V[i][h];}
   R[j][j]=Math.sqrt(dot(w,w));if(!(R[j][j]>1e-24))throw Error("Degenerate direction "+j);
   V.push(w.map(v=>v/R[j][j]));
 }
 return function(rhs){
   let z=V.map(w=>dot(w,rhs));
   for(let j=m-1;j>=0;j--){for(let k=j+1;k<m;k++)z[j]-=R[j][k]*z[k];z[j]/=R[j][j];}
   return z;
 };
}
function gradients(base,columns,ports=["inner","outer"]){
 const rows=[],res=[];
 for(const name of ports)for(let i=0;i<base[name].signed.length;i++){
   const ref=base[name].signed[i],weight=(i?Math.SQRT1_2:1);
   res.push(weight*ref);rows.push(columns.map(col=>(col[name].signed[i]-ref)*weight));
 }
 return {rows,res};
}
function project(closure,controls){
 const m=closure.rows[0].length,n=closure.rows.length,h=controls.rows[0].length;
 const reduce=factor(closure.rows),ones=[controls.res,...Array.from({length:h},(_,k)=>controls.rows.map(x=>x[k]))];
 const residual=[],compensating=[];
 for(let vec of ones){let c=reduce(vec.map(x=>-x));compensating.push(c);residual.push(vec.map((v,j)=>v+closure.rows[j].reduce((e,t,i)=>e+t*c[i],0)));}
 const matrix=Array.from({length:n},(_,i)=>residual.slice(1).map(r=>r[i]));
 return {residual:residual[0],matrix,compensating};
}
function physics(A,coefficients){
 return A.res.map((v,i)=>v+A.rows[i].reduce((z,x,j)=>z+x*coefficients[j],0));
}

function derivativePacket(raw,geo,allPlanar=false){
 const {solve,hex}=require("./raw100_inward_height.cjs");
 const {dirichlet}=require("./keep_positive_cap_dirichlet.cjs");
 const {inner}=require("./keep_extended_taylor_port.cjs");
 const {changedRaw,changedPlanar}=require("./joint_cap_raw_dirichlet.cjs");
 const zModes=Array.from({length:16},(_,i)=>2*i+2),pModes=allPlanar?zModes:[20,22,24,26],scale=[2e-5,5e-5,5e-5,5e-5,5e-5,1e-8];
 const options={nr:144,nt:128,maxOuter:100},core=inner();
 const edge=curve=>solve(curve,geo,{nodes:1024,modes:112,step:.00013,stop:.2566,orders:128}).records.at(-1);
 const originalEdge=edge(raw),base=dirichlet(raw,geo,core,originalEdge,options),material=[],polar=[];
 for(const m of zModes){const curve=changedRaw(raw,[[m,1e-9]],hex);material.push(dirichlet(curve,geo,core,edge(curve),options));}
 for(const m of pModes){const curve=changedPlanar(raw,[[m,1e-11]],hex);material.push(dirichlet(curve,geo,core,edge(curve),options));}
 for(let i=0;i<6;i++){const v=Array(6).fill(0);v[i]=scale[i];polar.push(dirichlet(raw,geo,inner(v),originalEdge,options));}
 const full=gradients(base,material),local=gradients(base,polar),reduced=project(local,full);
 const columns=[...material.map((_,j)=>reduced.matrix.map(row=>row[j]*1e6)),reduced.residual.map(x=>x*1e6)];
 const orth=[],upper=[];
 for(let j=0;j<columns.length;j++){
   let w=columns[j].slice();upper.push(Array(columns.length).fill(0));
   for(let pass=0;pass<2;pass++)for(let i=0;i<j;i++){let v=w.reduce((a,z,k)=>a+z*orth[i][k],0);upper[i][j]+=v;w=w.map((z,k)=>z-v*orth[i][k]);}
   const norm=Math.hypot(...w);upper[j][j]=norm;orth.push(w.map(v=>v/norm));
 }
 return {z_modes:zModes,z_unit:1e-9,planar_modes:pModes,planar_unit:1e-11,local_units:scale,
         rows:"Each edge uses cosine frequencies 0,2,...126. The mean has weight one; all other coefficients have weight 1/sqrt(2).",
         raw_order:"Change the original vertical dyadic word or its horizontal radial cosine component, recompute material arclength, the Cauchy frame, and both Dirichlet edges.",
         peak_original_residual:Math.max(base.original_residual,...material.map(c=>c.original_residual),...polar.map(c=>c.original_residual)),
         base,raw_columns:full,polar_columns:local,eliminated_polar_coefficients:reduced.compensating,qr_microunits:upper};
}
if(require.main===module){
 const fs=require("node:fs"),crypto=require("node:crypto"),[initial,geometry,out]=process.argv.slice(2),read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>crypto.createHash("sha256").update(fs.readFileSync(p)).digest("hex");
 if(sha(initial)!=="9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7"||sha(geometry)!=="acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5")throw Error("Wrong raw curve or fixed metric input");
 const d=derivativePacket(read(initial),read(geometry),process.argv.includes("--all-planar"));d.source=sha(__filename);d.inputs=[sha(initial),sha(geometry)];fs.writeFileSync(out,JSON.stringify(d)+"\n");
}
module.exports={derivativePacket,project,factor};
