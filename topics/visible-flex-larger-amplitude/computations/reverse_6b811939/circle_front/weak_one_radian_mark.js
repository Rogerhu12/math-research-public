'use strict';
const F=require('./weak_focal_cells'),I=require('./weak_verified_strip');
function certificate(N=8192){const t=F.worktable(N);function radial(num){const q=I.div(I.C(num),I.C(10));let a=0,b=N;while(a+1<N&&t.qs[a+1][1]<q[0])a++;while(b>1&&t.qs[b-1][0]>q[1])b--;if(!(t.qs[a][1]<q[0]&&t.qs[b][0]>q[1]))throw Error('angular inverse bracket');
 const p=F.columnCov(t,a,b).Cyl;return I.root(I.add(I.sq(p[0][0]),I.sq(p[1][0])));}
 const near=radial(3),far=radial(13),gap=I.sub(near,far);
 if(gap[0]<=.32495)throw Error('one-radian radial witness');return{N,near,far,gapLower:gap[0],DlimitLower:I.scale(gap,5)[0]};}
module.exports={certificate};if(require.main===module)console.log(JSON.stringify(certificate()));
