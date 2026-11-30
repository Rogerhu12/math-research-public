'use strict';
// Run the complete non-axisymmetric R372 bridge proof with an authenticated
// shortened-arm model. Original source files and their caches are untouched.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),NativeModule=require('node:module');
const family=require('./3f95_r262_f162_short_arm_family.cjs');
const hash=data=>crypto.createHash('sha256').update(data).digest('hex');
const text=name=>fs.readFileSync(path.join(__dirname,name),'utf8');
const pins={arch:'cfaeec3c3a1b72591975a6c6ddbcaeb2b0ab6f10a0bac64b8e8571fc899ff022',
 residual:'ca23dcdf4946cc8e5e0bf5c72d3531ee190112b2d499aa01c14e0afe67792056',
 main:'5fc3c13b1884a25cbc6bf24f3342eaafea6e9bbec76b87fcf698ba591bb46167'};
const names={arch:'3f95_short_toroidal_arch_bounds.cjs',residual:'3f95_short_toroidal_curvature_residual.cjs',
 main:'3f95_short_toroidal_composite_directed.cjs'};
function once(s,a,b){if(s.split(a).length!==2)throw Error('Changed directed expression: '+a);return s.replace(a,b)}
function sources(src){
 let a=once(src.arch,'reach=dec(.115),K=dec(8.65)','reach=dec(.1062),K=dec(9.41)');
 a=once(a,'out.W>.115&&out.norm<1.879&&out.mixed<3.759','out.W>.1062&&out.norm<1.707571&&out.mixed<3.634859');
 const r=once(src.residual,'kappa=8.65','kappa=9.41');
 let m=once(src.main,'b[1]>.115&&b[2]>.348&&b[3]>.115&&b[4]<1.879&&b[5]<3.759',
       'b[1]>.1062&&b[2]>.348&&b[3]>.1062&&b[4]<1.707571&&b[5]<3.634859');
 m=once(m,'const identity={field:full.actual','const identity={short_arm_certificate:mountedIdentity,field:full.actual');
 m=once(m,"const pi=prior.identity,keys=['field'","const pi=prior.identity,keys=['short_arm_certificate','field'");
 m=once(m,".map(n=>hash(read(require.resolve('./3f95_short_toroidal_'+n+'.cjs')))),",
    ".map(n=>n==='arch_bounds'?mountedIdentity.modified_arch:n==='curvature_residual'?mountedIdentity.modified_residual:hash(read(require.resolve('./3f95_short_toroidal_'+n+'.cjs')))),");
 return {arch:a,residual:r,main:m};
}
function evaluate(name,code,modules={},prelude=''){
 const filename=path.join(__dirname,name),m=new NativeModule(filename,module);
 m.filename=filename;m.paths=module.paths;
 const normal=m.require.bind(m);
 m.require=id=>Object.hasOwn(modules,id)?modules[id]:normal(id);
 m._compile(prelude+code,filename);
 return m.exports;
}
function run(){
 const raw=Object.fromEntries(Object.entries(names).map(([k,n])=>[k,text(n)]));
 for(const k of Object.keys(pins))if(hash(raw[k])!==pins[k])throw Error('Unexpected sealed parent '+k);
 const adjusted=sources(raw);
 const K=evaluate(names.arch,adjusted.arch),R=evaluate(names.residual,adjusted.residual);
 const actualGate=family.repository();
 if(actualGate.metric_sha!=='5725e8540481828f1d02a133f7005b02986370bf6e5ea36a0b7b02b9f2e3b418')throw Error('Wrong complete shortened-arm metric');
 const originalR=require('./'+names.residual);
 const cylinder=[[.45,0,1],[0,0,-1],[0,.45,0],[9,0,0],[0,0,0],[-.45,0,0]].map(z=>z.map(K.pt));
 const oldSign=originalR.sylvester(K,cylinder),newSign=R.sylvester(K,cylinder);
 if(!(oldSign<0&&newSign>0))throw Error('A genuine principal curvature at nine did not distinguish the two physical budgets');
 if(process.argv[2]==='fixture'){
   console.log(JSON.stringify({stage:'different_R372_full_shape_tube_fixture',metric:actualGate.metric_sha,
    family:actualGate.family_sha,old_margin:oldSign,new_margin:newSign,modified_arch:hash(adjusted.arch),modified_residual:hash(adjusted.residual)}));
   return;
 }
 const [mp,fp,cp,work,mode='both']=process.argv.slice(2);
 if(!work||!['oracle','cachecheck','pilot','both','geometry','currentpoint'].includes(mode))
    throw Error('Usage: this.js DONOR FITTED96 FULL_POSITION OUT both levels radial angles gram_goal cap or a same-budget geometry continuation');
 if(!process.argv[6])process.argv[6]='both';
 const fb=fs.readFileSync(fp),base=JSON.parse(fb),cb=fs.readFileSync(cp),full=JSON.parse(cb);
 const p=family.P;
 if(hash(fb)!==p.fitted||full.base_packet!==p.fitted||full.donor!==p.donor||full.target!==p.target||full.reference!==p.reference||
    full.spectral!==p.spectral||full.spectral_coefficient!==p.spectral_coef||full.native!==p.native||full.local!==p.local||
    full.chart?.length<5||full.chart[2].field!=='7c7a907bc3642c84e068869517d03c0c87a128c18bc606deb4921ccc88d539d9'||
    full.chart[3].field!=='443b0f2689ddcd4b8eef4d06fb1f49b9940d3f725c7a6e4bbec1dc0d756c83c6'||
    full.chart[4].field!==p.field||full.chart[4].coefficient!==p.coefficient||
    JSON.stringify(base.actual.shape)!==JSON.stringify(actualGate.fixed_image.actual_receiver_shape)||
    JSON.stringify(base.reference.shape)!==JSON.stringify(actualGate.metric.reference_shape))throw Error('Different R372 nonarm image or frozen receiver');
 const physical={...actualGate.family,physical:full.actual,coefficient:full.final_coefficient};
 const mounted={metric:actualGate.metric_sha,family:hash(JSON.stringify(physical)),canonical_f162:actualGate.family_sha,
    arm_sections:actualGate.arm_sections,budget:actualGate.continuation_geometry,
    wrapper:hash(fs.readFileSync(__filename)),modified_arch:hash(adjusted.arch),modified_residual:hash(adjusted.residual),modified_main:hash(adjusted.main)};
 const replacements={['./'+names.arch]:K,['./'+names.residual]:R};
 evaluate(names.main,adjusted.main,replacements,'"use strict";const mountedIdentity='+JSON.stringify(mounted)+';\n');
 if(!['both','geometry','pilot'].includes(mode))return;
 const out=JSON.parse(fs.readFileSync(path.join(work,'final.json')));
 if(out.identity.modules[0]!==mounted.modified_arch||out.identity.modules[4]!==mounted.modified_residual||
     JSON.stringify(out.identity.short_arm_certificate)!==JSON.stringify(mounted)||out.identity.packet!==hash(cb)||
     out.identity.field!==full.actual||out.identity.coefficient!==full.final_coefficient)throw Error('Different coverage / scaled-arm physical position');
 console.log(JSON.stringify({stage:'actual_62ea_shortened_shape_whole_geometry',complete_metric:mounted.metric,complete_family:mounted.family,
    geometry_budget:mounted.budget,actual:full.actual,coefficient:full.final_coefficient,position_packet:hash(cb),
    whole:out.whole,mode,covered_units:out.units,finest:out.finest,cells:out.cells,remaining_children:out.remaining_children.length,
    geometry:out.geometry_bounds,joint_metric_upper:out.paid_gram_upper,receipt:hash(fs.readFileSync(path.join(work,'final.json')))}));
}
module.exports={sources};
if(require.main===module)run();
