"use strict";
function spectrum(v,g){const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),[e,f,k]=g,[,V,U]=v,A=dot(V,V)-e,B=dot(V,U)-f,C=dot(U,U)-k,
 p=A/e,m=(B-A*f/e)/Math.sqrt(e*k-f*f),q=(C-2*f/e*B+(f/e)**2*A)/(k-f*f/e);
 return Math.abs((p+q)/2)+Math.hypot((p-q)/2,m);}
function run(){const actual=require("./3f95_r262_spatial_tensor_section.cjs"),old=require("./3f95_r262_spatial_wing_ring_rotations.cjs");
 const phases=Array.from({length:8},(_,j)=>Math.PI*(j+.5)/8),ys=Array.from({length:130},(_,j)=>-.0388+.0776*(j+.413)/130),
 req={ys,phases,ng:5,held:false},a=old.create(req),b=actual.build(req),rows=phases.map(()=>[0,0]),gerrors=[0,0];let same=0;
 for(let j=0;j<25;j++){const x=.111+.309*(j+.337)/25,l=a.ring(x),r=b.ring(x);
 for(let i=0;i<ys.length;i++){if(l.target[i].some((v,k)=>v!==r.target[i][k]))throw Error("target mismatch");
 for(let k=0;k<phases.length;k++){const v=[l.jets[k][i],r.jets[k][i]];
 for(let m=0;m<2;m++){rows[k][m]=Math.max(rows[k][m],spectrum(v[m],r.target[i]));gerrors[m]=Math.max(gerrors[m],Math.abs(v[m][2].reduce((s,x)=>s+x*x,0)-r.target[i][2]));}
 same++;}}}return {points:same,evaluations:2*same,rows,gerrors,max:[0,1].map(m=>Math.max(...rows.map(r=>r[m])))};
}
module.exports={spectrum,run};
if(require.main===module)console.log(JSON.stringify(run()));
