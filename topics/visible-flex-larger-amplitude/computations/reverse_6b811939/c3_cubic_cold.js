'use strict';
const A=require('./c3_cubic_audit'),C=require('./c3_cubic_return'),J=require('./c3_active_cold'),F=require('./c3_fourth_return');
function run(n=160,q=64,order=3){if(order!==3&&order!==4)throw Error("use order 3 or 4");if(q<8||(q&(q-1)))throw Error("use a power-of-two azimuthal grid");const w=C.solve(n),block=order===3?{blocks:A.compile(w),fits:[]}:F.build(w),rows=block.blocks,scales=[.001,.002,.004,.008,.015,.15];let results=[];
 for(let e of scales){const v=A.audit(w,rows,e,q),d=J.diameter(v.cloud.concat([[0,0,0],[0,0,w.M.w.H]]));delete v.cloud;results.push({...v,finiteDiameter:d.D,diameterSamples:d.n,CD:v.C*d.D,markRatio:v.mark/d.D});}
 return {N:n,q,order,higher:block.fits,mean:w.mid,unpaid:w.unpaid,transverse:w.transverse,det3:w.resonance,det9:w.det9,fit3:w.fit3,fit9:w.fit9,results};}
module.exports={run};if(require.main===module)console.log(JSON.stringify(run(Number(process.argv[2]||160),Number(process.argv[3]||64),Number(process.argv[4]||3))));
