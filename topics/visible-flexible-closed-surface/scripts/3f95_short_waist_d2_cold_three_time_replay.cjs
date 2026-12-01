'use strict';
// Restore the R445 selected position from its original 180 controls. The
// band uses portable arithmetic. The finite three-chart body uses ordinary
// Node arithmetic, exactly as the producing job did.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),cp=require('node:child_process');
const sha=a=>crypto.createHash('sha256').update(a).digest('hex');
const ids={
 band:'9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e',
 seed:'59824cb2f29464252248452bf396e4664ad80e9f4fc0a7922882dc43b5238542',
 bare:'f6d0bf19c409a461fbdebc2b199744a053acc02fa35ea12fde07ae835733e19d',
 native:'d15d78277c3980e18f72d28f51fa2220bb3fe9c5b499d6b175a98678ba48dfc2',
 oldChart:'f0006a78fe6ce19f148d7635abef44cff50697e294295ed7c1dffc86cd4279f1',
 base:'6de70ee5f0ceebfa209c343b6b94de59555401157f38ad51261e62be81ac99a1',
 baseFine:'ee6ddef003cdfcc93b7c2321c8f6061ca1d8d9903a0fea25ec7ef77abb7b4c61',
 bending:'5bef209f288e9576f61d9226f3be48bc7c73f2607977a532b61fa1a6c3e2d61d',
 exchange:'6ad9a8302adf7febeca65e12626153ab18bfef1868e36ec6c8c5903db7060d62',
 inner:'b9216abc1d486fa4df374bc07c81ea427e26632a3c9ae5ab7373949bea47ba3e',
 repair:'06cfaff2b4b9ab92cc126ab493b2e04b14272cc6d4162ac81976be8a8b243e78',
 corrected:'e7c42f27594cbe0fc8d1beafb577294f9b66c03ff2e12ae2d9c9ad9a4ff97ce7',
 sixth:'93c5bd81d6bdeef00d20fa51393ddeea207dc27853909b4b16d7bcd99f85766e',
 chart:'235212138d4118d52ebd5a16e8451cad025401c1a4245dfc244e37627de2805e',
 bandOpened:'54a7156f0ed3b85c366aef9c234ce64fe1907f33fa406ea361bc6ed2476f961f',
 continued:'196262a58025aae63874672fb92ab19eca7b9931342de49b5e42c44adc7339eb',
 contact:'187bcfde4b7a91a702799ee78d67cf340c14ef938fb39ec61e1023f096eea8d8',
 parent:'7b60020dd3cb66f93c9c81f8f55557f82fa4c9f1b7904a1b23ebcc98b40e6d8e',
 field:'9b4b9f4598111ea926595237eb8dfba1568c75bc85faee5353de68fb8aba2a08'};
function seed(log){
 const found=[];
 for(const l of log.split('\n')){
   const i=l.indexOf('{"stage":"R445-selected-controls"');if(i<0)continue;
   const z=JSON.parse(l.slice(i));if(z.stage==='R445-selected-controls'&&z.sha256===ids.seed&&z.finite_field===ids.bare)found.push(z);
 }
 if(found.length!==1||found[0].length!==180)throw Error('missing unique 180 selected controls in job 142441195294');
 const raw=Buffer.from(found[0].base64_f64le,'base64');
 if(raw.length!==1440||sha(raw)!==ids.seed)throw Error('selected control bytes differ');
 return Array.from({length:180},(_,i)=>raw.readDoubleLE(8*i));
}
function command(name,args){
 const file=path.join(__dirname,name+'.cjs');
 console.log(JSON.stringify({run:name,scriptSHA:sha(fs.readFileSync(file)),node:process.version,v8:process.versions.v8}));
 const v=cp.spawnSync(process.execPath,[file,...args.map(String)],{stdio:['ignore','ignore','inherit']});
 if(v.error)throw v.error;if(v.status!==0)throw Error(name+' failed '+(v.signal??v.status));
}
function actualJSON(file){
 const z=JSON.parse(fs.readFileSync(file)),a=z.coefficients??z.controls;
 if(Array.isArray(a)&&a.length&&typeof a[0]==='number')return sha(Buffer.from(Float64Array.from(a).buffer));
 if(Array.isArray(a)&&Array.isArray(a[0]))return sha(Buffer.from(Float64Array.from(a.flat()).buffer));
 throw Error('absent physical coefficients in '+file);
}
function replay(dir,logfile,radialFile,stop='field'){
 if(!Object.hasOwn(ids,stop))throw Error('unknown terminal stage');
 const p=f=>path.join(dir,f);fs.mkdirSync(dir,{recursive:true});
 const exact=(name,id)=>{console.log(JSON.stringify({stage:name,actual:id,expected:ids[name]}));
   if(id!==ids[name])throw Error('different numerical field at '+name);return name===stop;};
 const run=(stage,file,script,args)=>{
   if(!fs.existsSync(file))command('3f95_short_waist_d2_'+script,args);
   return exact(stage,actualJSON(file));
 };
 const band=p('band'),bare=p('raw-native'),native=p('canonical-rim');
 if(!fs.existsSync(path.join(band,'pva.f64le')))command('3f95_r262_d2_portable_margin_prefix',[band]);
 if(exact('band',sha(fs.readFileSync(path.join(band,'pva.f64le')))))return;
 const c=seed(fs.readFileSync(logfile,'utf8'));
 if(exact('seed',sha(Buffer.from(Float64Array.from(c).buffer))))return;
 if(!fs.existsSync(path.join(bare,'pva.f64le'))){
   const finite=require('./3f95_short_waist_d2_prefix_finite.cjs');
   const {literalBand}=require('./3f95_short_waist_d2_prefix_closed_production.cjs');
   const b=literalBand(band);finite.write(finite.build(b,c,6,17),bare,ids.seed,ids.band,6,17);
 }
 if(exact('bare',sha(fs.readFileSync(path.join(bare,'pva.f64le')))))return;
 if(!fs.existsSync(path.join(native,'pva.f64le')))command('3f95_short_waist_d2_circular_inner_rim',[bare,native,ids.bare]);
 if(exact('native',sha(fs.readFileSync(path.join(native,'pva.f64le')))))return;
 const map=p('new-chart.json'),first=p('new-physical.json'),warm=p('new-full-gram-normal.json'),fine=p('new-full-gram-fine.json');
 if(run('oldChart',map,'whole_meridian_mark_fit',[native,ids.native,map]))return;
 if(run('base',first,'canonical_meridian_fit',[native,map,first,'base']))return;
 if(!fs.existsSync(warm)&&!fs.existsSync(fine))command('3f95_short_waist_d2_canonical_meridian_fit',[native,map,warm,'normal',first]);
 if(run('baseFine',fine,'canonical_meridian_fit',[native,map,fine,'normal-fine',first,warm]))return;
 for(const [stage,file,mode] of [['bending','new-bending-position.json','bending'],['exchange','new-exchange-wide.json','exchange']]){
   if(run(stage,p(file),'curvature_priced_positions',[dir,mode,p(file)]))return;
 }
 for(const [stage,file,mode] of [['inner','free-rim-positions.json','initial'],['repair','native-knots-rim.json','repair']]){
   if(run(stage,p(file),'inner_equator_continuation',[mode,dir,p(file)]))return;
 }
 const fifth=p('cubic-knots-rim.json'),sixth=p('angular17-radial56.json'),chart=p('2352-material.json');
 if(run('corrected',fifth,'curvature_knot_price',[dir,fifth]))return;
 if(run('sixth',sixth,'sixth_physical_group',['solve',dir,sixth]))return;
 if(run('chart',chart,'six_increment_material_refit',['fit',dir,chart]))return;
 const rad=p('physical-56-cubic-sites.json');
 if(!fs.existsSync(rad)){
   if(radialFile==='native56'||radialFile==='sixth56'){
     const end=.5564285714285715;
     const guess=radialFile==='native56'?require('./3f95_short_waist_d2_physical_knot_contacts.cjs').generate(end,[24,28,30,36,56])
       :{knots:require('./3f95_short_waist_d2_sixth_physical_group.cjs').knots(end)};
     fs.writeFileSync(rad,JSON.stringify(guess)+'\n',{flag:'wx'});
     console.log(JSON.stringify({provisionalRadialLayout:radialFile,layoutFileSHA:sha(fs.readFileSync(rad))}));
   }else if(radialFile&&radialFile!=='-')fs.copyFileSync(radialFile,rad,fs.constants.COPYFILE_EXCL);
   else throw Error('specify an existing radial file, native56 or sixth56');
 }
 console.log(JSON.stringify({trainingLayoutFile:sha(fs.readFileSync(rad))}));
 const angular=p('open-outer-band-group.json'),cont=p('open-outer-band-1962.json'),gn=p('1962-to-contact-GN.json'),
  nine=p('187b-to-7b60-open-ninth.json'),time=p('7b60-to-full216-regular-time.json');
 if(run('bandOpened',angular,'open_outer_band_positions',['solve',dir,angular]))return;
 if(run('continued',cont,'continue_open_positions',['solve',dir,angular,cont]))return;
 if(run('contact',gn,'complete_metric_contact_steps',[dir,angular,cont,gn]))return;
 if(run('parent',nine,'ninth_contact_solve',[dir,nine]))return;
 run('field',time,'independent_phase_positions',['full',dir,time,3,40,11]);
}
module.exports={ids,seed,replay};
if(require.main===module){
 const [dir,logfile,radial,stage]=process.argv.slice(2);if(!dir||!logfile)throw Error('usage: FIELD_ROOT original-job-142441195294.log ORIGINAL_RADIAL_JSON [LAST_STAGE]');
 replay(path.resolve(dir),logfile,radial,stage);
}
