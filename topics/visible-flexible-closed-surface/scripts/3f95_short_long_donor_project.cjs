/* Project a complete finite W585 rim onto the three reflection-frame conditions.
 * The scale fixes the angle between the two symmetry tangents. A single tilt
 * then makes the second one horizontal. Translation puts the second endpoint
 * in its actual reflection plane. The scalar solve is numerical; its input
 * and the R341 exact PDE field are distinct.
 */
"use strict";
function projectRing(src){
 const rows=src.rows,n=rows.length,half=n/2,U=Math.PI/3,du=2*U/n,f=src.f,p=src.p;
 if(rows[1][0]>du+1e-12||rows.length!==src.fullAngleNodes/3)throw Error('Supply all angular rows.');
 function integrate(scale,keep){
  const z=[0,0,0,0,0,1,0,1,0,-1,0,0],s1=[],s2=[],s3=[],s4=[],w=[],out=[];
  function rhs(z,b,q,a){let n=scale/q,m=b*n;for(let j=0;j<3;j++){a[j]=f*z[6+j];a[3+j]=p*z[6+j]+f*m*z[9+j];a[6+j]=-p*z[3+j]+f*n*z[9+j];a[9+j]=-f*m*z[3+j]-f*n*z[6+j]}}
  for(let i=0;i<half;i++){
   let a=rows[i],e=rows[i+1],l=rows[(i+n-1)%n],h=rows[(i+2)%n],b=i===0?0:a[13],q=a[14],be=i+1===half?0:e[13],qe=e[14];
   if(keep)out.push([a[0],...z,b,q/scale]);
   let bm=(9*(b+be)-l[13]-h[13])/16,qm=(9*(q+qe)-l[14]-h[14])/16;
   rhs(z,b,q,s1);for(let j=0;j<12;j++)w[j]=z[j]+du*s1[j]/2;
   rhs(w,bm,qm,s2);for(let j=0;j<12;j++)w[j]=z[j]+du*s2[j]/2;
   rhs(w,bm,qm,s3);for(let j=0;j<12;j++)w[j]=z[j]+du*s3[j];
   rhs(w,be,qe,s4);for(let j=0;j<12;j++)z[j]+=du*(s1[j]+2*s2[j]+2*s3[j]+s4[j])/6;
  }
  if(keep)out.push([U,...z,0,rows[half][14]/scale]);return {z,out}
 }
 let lo=.99,hi=1.01,slopeSign=Math.sign(integrate(hi,false).z[7]-integrate(lo,false).z[7]),target=Math.cos(U);
 if(slopeSign*(integrate(lo,false).z[7]-target)>=0||slopeSign*(integrate(hi,false).z[7]-target)<=0)throw Error('No signed root bracket');
 for(let j=0;j<47;j++){let mid=(lo+hi)/2;if(slopeSign*(integrate(mid,false).z[7]-target)<0)lo=mid;else hi=mid;}
 let scale=.5*(lo+hi),{z,out}=integrate(scale,true);
 const tilt=Math.atan2(-z[8],-z[6]),c=Math.cos(tilt),s=Math.sin(tilt),ax=z[1]/Math.tan(U)-(c*z[0]+s*z[2]),az=src.axisXYZ[2];
 for(let row of out){for(let j=1;j<=10;j+=3){let x=row[j],z=row[j+2];row[j]=c*x+s*z;row[j+2]=c*z-s*x}row[1]+=ax;row[3]+=az;}
 const newRing=[...out],cm=Math.cos(2*U),sm=Math.sin(2*U);
 for(let i=half-1;i>0;i--){let row=out[i].slice();row[0]=2*U-row[0];row[13]=-row[13];for(let j=1;j<=10;j+=3){let x=row[j],y=row[j+1],sign=j===7?-1:1;row[j]=sign*(cm*x+sm*y);row[j+1]=sign*(sm*x-cm*y);row[j+2]*=sign}newRing.push(row)}
 const end=out[half];let discrepancy=Math.max(Math.abs(end[7]+Math.sin(U)),Math.abs(end[8]-Math.cos(U)),Math.abs(end[9]),Math.abs(-end[1]*Math.sin(U)+end[2]*Math.cos(U)));
 return {...src,rows:newRing,projected:true,scale,tilt,ax,positionShift:ax-src.axisXYZ[0],tiltShift:tilt-src.axisTilt,discrepancy};
}
if(typeof module!=="undefined")module.exports={projectRing};
if(typeof require!=="undefined"&&require.main===module){
 const fs=require("fs"),[input,output]=process.argv.slice(2);
 if(!input||!output)throw Error("Supply the full physical ring and an unused projected-ring JSON path.");
 const result=projectRing(JSON.parse(fs.readFileSync(input,"utf8")));
 fs.writeFileSync(output,JSON.stringify(result)+"\n",{flag:"wx"});
 process.stdout.write(JSON.stringify({scale:result.scale,tiltShift:result.tiltShift,positionShift:result.positionShift,discrepancy:result.discrepancy})+"\n");
}
