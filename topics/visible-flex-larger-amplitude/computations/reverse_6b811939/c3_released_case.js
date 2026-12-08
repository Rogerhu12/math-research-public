'use strict';
const fs=require('fs'),path=require('path'),G=require('./c3_released_gauss_shape'),W=require('./c3_weak_codazzi_fit'),A=require('./c3_released_world_audit');
const first={Q:64,rad:62,steps:150,K:13,J:5,cut:1.65,gaussWeight:.00032,target:1.988,goal:.030,cw:12,reference:.041,iters:10,disp:.09,Cmax:2.025,damp:.018};
const second={Q:64,rad:68,steps:160,K:13,J:5,cut:1.65,modes:3,blocks:4,gaussWeight:.00035,weakWeight:.0016,target:1.986,goal:.028,cw:14,reference:.038,iters:10,disp:.102,Cmax:2.010,damp:.01};
const fine={Q:128,rad:103,steps:220,K:13,J:5,cut:1.65,rays:32,raySteps:220,cloudRings:90};
function stage(name,get,read){
 const j=get('joint'),b=get('peak'),g=get('target');
 if(name==='gauss')return G.make(read,g,b,first.cut,first.K).fit(j.x,j,read,first);
 if(name==='weak')return W.fit(j,b,g,get('gauss').z,read,second);
 if(name==='audit-gauss'||name==='audit-weak')return A.audit(j.x,j,b,g,get(name.slice(6)).z,read,fine);
 throw Error('Unknown stage '+name);
}
module.exports={first,second,fine,stage};
if(require.main===module){const name=process.argv[2],folder=process.argv[3],get=n=>JSON.parse(fs.readFileSync(path.join(folder,n+'.json'),'utf8')),source=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8'),state=stage(name,get,source),output=JSON.stringify(state)+'\n';
 fs.writeFileSync(path.join(folder,name+'.json.part'),output);fs.renameSync(path.join(folder,name+'.json.part'),path.join(folder,name+'.json'));if(name.startsWith('audit-'))process.stdout.write(output);else console.log(JSON.stringify({stage:name,steps:state.logs.length,last:state.logs.at(-1)}));
}
