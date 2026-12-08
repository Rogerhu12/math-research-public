'use strict';
const fs=require('fs'),path=require('path');
const P=require('./c3_polar_pair_redesign'),C=require('./c3_local_shape_curvature'),G=require('./c3_local_gram'),Y=require('./c3_anchored_shape_solver'),J=require('./c3_joint_cap_shape'),F=require('./c3_frozen_arc_design'),U=require('./c3_frozen_arc_refine'),M=require('./c3_metric_shape_spline'),K=require('./c3_peak_refine'),T=require('./c3_single_metric_refine'),S=require('./c3_signed_moment_certificate');
const disk=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8');
const steps483=[[0.0025,0.0625],[0.008125,0.125],[0.00528125,0.25],[0.0034328125000000005,0.125],[0.0022313281250000002,0.25],[0.0014503632812500002,0.0625],[0.004713680664062501,0.0625],[0.0030638924316406255,0.25],[0.0019915300805664064,0.125],[0.0012944945523681642,0.125],[0.004207107295196534,0.125]],steps525=[[1,0.125],[0.65,0.5],[0.42250000000000004,0.5],[0.27462500000000006,0.25],[0.17850625000000006,0.25],[0.11602906250000004,0.25],[0.07541889062500003,0.125],[0.04902227890625002,0.125],[0.03186448128906252,0.0625],[0.020711912837890638,0.0625],[0.06731371672314457,0.0625],[0.04375391587004397,0.0625],[0.028440045315528583,0.0625],[0.09243014727546789,0.0625]];
function advance(m,start,steps){const a=m.anchor,dot=(v,w)=>v.reduce((s,x,i)=>s+x*w[i],0),c=dot(a,start)/dot(a,a);let z=start.map((v,i)=>v-c*a[i]);
 for(const [damping,f] of steps){const s=m.evaluate(z,true),solve=U.factor(s.H,4*m.model.d-1,damping),d=solve(s.b),dd=solve(a),c=dot(d,a)/dot(dd,a);z=z.map((x,i)=>x+f*(d[i]-c*dd[i]));}return z;
}
const names=['chord','twoDirections','curve','mix','shape','ray','joint','coarse','physical','metric','peak','target','certificate'];
function stage(name,get,read=disk){
 const active=Array.from({length:64},(_,i)=>i),base={Q:128,rad:72,steps:145,target:1.994,goal:.068,cw:18,gw:1,iters:11};
 switch(name){
 case 'chord':return P.run({Q:64,rad:28,steps:95,iters:9,active},read).x;
 case 'twoDirections':return P.run({Q:64,rad:32,steps:90,iters:8,active,start:get('chord'),wave:true},read).x;
 case 'curve':return C.fit(get('twoDirections'),read,{Q:128,rad:72,steps:145,iters:9,target:9.72/4.934});
 case 'mix':{const c=get('curve');return G.fit(C,get('twoDirections'),read,{Q:128,rad:52,steps:145,dirs:c.dirs,gw:1,cw:12,target:1.990,iters:6,start:c.z});}
 case 'shape':return Y.fit(C,get('twoDirections'),read,base);
 case 'ray':{const v=get('shape');return Y.fit(C,get('twoDirections'),read,{...base,target:1.990,cw:20,rays:30,raySteps:145,rayWeight:3,iters:8,start:v.z,dirs:v.dirs});}
 case 'joint':return J.fit(get('twoDirections'),get('shape'),get('curve'),get('mix'),get('ray'),read,{Q:64,rad:50,steps:115,iters:7});
 case 'coarse':{const j=get('joint');return F.fit(j.x,j,read,{Q:64,rad:44,steps:115,K:9,J:5,target:1.997,goal:.038,cw:10,iters:9});}
 case 'physical':{const j=get('joint');const a=U.prep(j.x,j,read,{Q:128,K:21,J:7,rad:67,steps:157,target:1.982,goal:.024,cw:13});return advance(a,U.refine(get('coarse').z,9,5,7),steps483);}
 case 'metric':{const j=get('joint');const a=M.compile(read).prep(j.x,j,read,{Q:128,K:21,J:7,rad:72,steps:160,target:1.990,goal:.040,cw:12,reference:.043});return advance(a,M.expand(get('physical'),21,7),steps525);}
 case 'peak':{const j=get('joint');return K.prepare(read,21).fit(j.x,j,read,{Q:128,rad:66,steps:165,K:21,J:7,target:1.986,goal:.038,cw:15,reference:.042,iters:7,start:get('metric'),disp:.075,Cmax:2.006,damp:.0023});}
 case 'target':{const j=get('joint');return T.target(j.x,j,get('peak'),read,{Q:256,rad:160,steps:260,K:21,J:7});}
 case 'certificate':return S.certify(get('target'),48);
 default:throw Error('Unknown cold stage: '+name);
 }}
function run(dir){
 const child=require('child_process'),os=require('os'),folder=dir?path.resolve(dir):fs.mkdtempSync(path.join(os.tmpdir(),'c3-moment-'));
 fs.mkdirSync(folder,{recursive:true});
 for(const name of names){const a=child.spawnSync(process.execPath,[...process.execArgv,__filename,'--part',name,folder],{stdio:'inherit'});if(a.status!==0)throw Error(name+' stopped ('+(a.signal||a.status)+') in '+folder);}
 return JSON.parse(fs.readFileSync(path.join(folder,'certificate.json'),'utf8'));
}
function writeStage(name,folder){
 const file=n=>path.join(folder,n+'.json'),get=n=>JSON.parse(fs.readFileSync(file(n),'utf8')),v=stage(name,get);
 const out=JSON.stringify(v)+'\n';fs.writeFileSync(file(name)+'.part',out);fs.renameSync(file(name)+'.part',file(name));
 const hash=require('crypto').createHash('sha256').update(out).digest('hex');console.error(name+' '+Buffer.byteLength(out)+' '+hash);
}
module.exports={stage,names,run};
if(require.main===module){if(process.argv[2]==='--part')writeStage(process.argv[3],path.resolve(process.argv[4]));else console.log(JSON.stringify(run(process.argv[2])));}
