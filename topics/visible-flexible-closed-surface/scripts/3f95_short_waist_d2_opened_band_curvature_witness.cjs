'use strict';
const fs=require('node:fs');
const F=require('./3f95_short_waist_d2_ninth_closed_positions.cjs');
const Gram=require('./3f95_short_waist_d2_marked_meridian_complete_gram.cjs');

function point(field,physical,j,t,step,n=16384){
 const I=require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs').interval,T=require('./3f95_short_waist_d2_marked_meridian_normal_tube.cjs'),sp=require('./3f95_short_waist_d2_sparse_normal_rows.cjs'),G=Gram.geometry;
 const ci=I.trig(n),cs=[],sn=[],mid=z=>(z[0]+z[1])*.5;let err=0;
 for(let k=0;k<=40;k++){const z=ci[k*step%n];cs.push([mid(z[0])]);sn.push([mid(z[1])]);err=Math.max(err,I.up(z[0][1]-z[0][0]),I.up(z[1][1]-z[1][0]));}
 const ch=field.charts[j-3],i=ch.knots.slice(1).findIndex((x,i)=>t>=ch.knots[i]&&t<=x),o=sp.setup(field,physical,8192,[[j,i,t,t,[[0,1]]]],true);
 const jet=sp.six(o,j,i,t,t,{n,m:1,cs,sn,err})[0],[p,v,u,a,b,d]=jet,
  cr=(x,y)=>[0,1,2].map(i=>I.sub(I.mul(x[(i+1)%3],y[(i+2)%3]),I.mul(x[(i+2)%3],y[(i+1)%3]))),
  dot=(x,y)=>x.reduce((s,t,i)=>I.add(s,I.mul(t,y[i])),I.zero),normal=cr(v,u),ar=dot(normal,normal),alen=[I.sqrtLo(ar[0]),I.sqrtUp(ar[1])],
  nn=normal.map(z=>G.intervalDiv(z,alen)),e=dot(v,v),f=dot(v,u),g=dot(u,u),
  l=dot(a,nn),b0=dot(b,nn),c=dot(d,nn),en=mid(e),fn=mid(f),gn=mid(g),E=mid(l),F=mid(b0),GG=mid(c),h=gn-fn*fn/en,
  L=E/en,M=(F-fn*E/en)/Math.sqrt(en*h),N=(GG-2*fn*F/en+fn*fn*E/en**2)/h;
 let best={lower:0},denom=65536;
 for(const sg of [1,-1]){const th=.5*Math.atan2(sg*2*M,sg*(L-N)),X=Math.cos(th)/Math.sqrt(en)-Math.sin(th)*fn/(en*Math.sqrt(h)),Y=Math.sin(th)/Math.sqrt(h),mag=Math.max(Math.abs(X),Math.abs(Y)),p=I.c(Math.round(denom*X/mag)/denom),r=I.c(Math.round(denom*Y/mag)/denom);
 const qt=(aa,bb,cc)=>I.sum(I.mul(I.mul(p,p),aa),I.scale(2,I.mul(I.mul(p,r),bb)),I.mul(I.mul(r,r),cc)),k=G.intervalDiv(qt(l,b0,c),qt(e,f,g)),low=Math.max(k[0],-k[1],0);
 if(low>best.lower)best={lower:low,q:[p[0],r[0]],interval:k};}
 return {j,t,step,n,...best,diameter_lower:j===5?I.down(2*I.sqrtLo(dot(p,p)[0])):null};
}
module.exports={point};
if(require.main===module){const [dir,fn,out]=process.argv.slice(2),{child}=F.input(dir),phase=JSON.parse(fs.readFileSync(fn));
 if(phase.sha!=='d7d24416a703038e1bca258281ab16084906ec26415e1125e19c9a382fcadfed'||F.id(phase.controls.flat())!==phase.sha||phase.origin!==child.tags.at(-1)||phase.R!==36||phase.M!==10)throw Error('different time-dependent family');
 const p=[...child.physical,{R:36,M:10,c:phase.controls[0],inner_equator_free:true}],I=require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs').interval;
 const proofs=[[child.tags.at(-1),child.physical,.8747321428571428,14965],[phase.sha,p,.8726785714285714,0]].map(([field,physical,t,k])=>{const K=point(child.field,physical,5,t,k),D=point(child.field,physical,5,.45209821428571434,4096),KD=I.down(K.lower*D.diameter_lower);return {field,K,D,KD,reach_ratio_upper:I.up(1/KD)};});
 if(proofs.some(p=>p.KD<=10))throw Error('global size-curvature witness is not separated');fs.writeFileSync(out,JSON.stringify(proofs)+'\n');console.log(JSON.stringify(proofs));
}
