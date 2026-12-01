'use strict';
// Only original scientific source and the pre-existing 180-number selection
// enter this reconstruction. Each numerical identity is derived from bytes.
const frozen={
  "3f95_short_waist_d2_prefix_finite.cjs": "0f51dcae9be6d1b81d43430c76b50fa677dfa9ca8a4955a366c9ee63d005a237",
  "3f95_short_waist_d2_prefix_six.cjs": "eb1cb1f08b1f27167b047c48ca553e910828b5a308121cdc462c9731eb4e5c18",
  "3f95_short_waist_d2_full_complement.cjs": "c40e3ad80de408dd5fef2da6cf41f16cf024aa2573dc0de173c92440691b72ca",
  "3f95_short_waist_d2_closed_position_steps.cjs": "acf6e9aaa111b13fa65ea042a35f195a0d733d2360a247ec6221614201214ba4",
  "3f95_short_waist_d2_fixed_prefix_positions.cjs": "2bc078cc660f547229961e00ba2aa8386f128e671686caff8842c7479037590d",
  "3f95_root_material_margin_d2_prefix.cjs": "6004282eeb85083d3df39ee358974ce9a89206c2bfa0f917407e2865f4929f5d",
  "3f95_r262_d2_planar_band_field.cjs": "aca6534d1e22159d17765ec26b96252dd6c3949e7dcd53fdfc4828f256c219ae",
  "3f95_r262_d2_planar_band_observe.cjs": "7cde56069301d0139906a2005d28ee4ace033b6dd4da38026911760db5609309",
  "3f95_short_waist_d2_periodic_cauchy_positions.cjs": "b7bf595e077b2335191317d3c3c70e9010777f358696ca69ebb102d7cf9a9ae2",
  "3f95_short_waist_nonplanar_inversion_cauchy.cjs": "4e177cde61c49dcc5372ba037503ed4a7469731dfe8f8c6d4c1cdbad5bb30723",
  "3f95_short_waist_d2_prefix_position_exchange.cjs": "af4224a148aec81a154975bafc6436a63c82360cd3be7727b7fa5711a4242c3d",
  "3f95_root_material_margin_d2_band.cjs": "a67b1bdb7be852771f4dcafe5c12de537f5f2a3fa617e434acbb325146f186a4",
  "3f95_short_waist_d2_circular_inner_rim.cjs": "872566a3df4157d2ec66ed39b8373aed126db732df885ed1be9dbcc3c2d0ae68"
};
const registered={
 band:'9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e',
 seed:'59824cb2f29464252248452bf396e4664ad80e9f4fc0a7922882dc43b5238542',
 bare:'f6d0bf19c409a461fbdebc2b199744a053acc02fa35ea12fde07ae835733e19d',
 native:'d15d78277c3980e18f72d28f51fa2220bb3fe9c5b499d6b175a98678ba48dfc2'
};
function loader(read,math,digestText,builtins){
 const cache=new Map();
 function dependency(name){
   if(name.startsWith('node:'))return builtins(name);
   const key=name.replace(/^\.\//,'');
   if(cache.has(key))return cache.get(key);
   if(!Object.hasOwn(frozen,key))throw Error('unregistered physical module '+key);
   const source=read(key);
   if(digestText(source)!==frozen[key])throw Error('changed source: '+key);
   const m={exports:{}};
   Function('module','require','Math',source)(m,dependency,math);
   cache.set(key,m.exports);return m.exports;
 }
 return dependency;
}
function rebuild(c,read,portableMath,nodeMath,digestText,digestNumbers,builtins){
 if(c.length!==180)throw Error('expected 180 original selected controls');
 const oldBand=loader(read,portableMath,digestText,builtins);
 const ordinary=loader(read,nodeMath,digestText,builtins);
 const body=oldBand('3f95_root_material_margin_d2_prefix.cjs').build();
 const hashes={band:digestNumbers(body.rows.flat(3)),seed:digestNumbers(c)};
 if(hashes.band!==registered.band||hashes.seed!==registered.seed)throw Error('different band or selected closure');
 const finite=ordinary('3f95_short_waist_d2_prefix_finite.cjs');
 const bare=finite.build(body,c,6,17),weights=[[.5,.92],[1,.08]];
 const numbers=z=>z.charts.flatMap(ch=>ch.rows.flat(3));
 hashes.bare=digestNumbers(numbers(bare));
 if(hashes.bare!==registered.bare)throw Error('historical finite position differs: '+hashes.bare);
 const native=ordinary('3f95_short_waist_d2_circular_inner_rim.cjs').circularInnerRim(bare,weights);
 hashes.native=digestNumbers(numbers(native));
 if(hashes.native!==registered.native)throw Error('historical inner rim differs: '+hashes.native);
 return {body,bare,native,weights,hashes};
}
module.exports={registered,frozen,loader,rebuild};
if(require.main===module){
 const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
 const log=process.argv[2],dir=process.argv[3];
 if(!log)throw Error('usage: node script.cjs ORIGINAL-JOB-142441195294.log [OUTPUT-DIRECTORY]');
 const read=n=>fs.readFileSync(path.join(__dirname,n),'utf8');
 const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
 const raw=values=>{const b=Buffer.alloc(8*values.length);values.forEach((x,i)=>b.writeDoubleLE(x,8*i));return b;};
 const c=require('./3f95_short_waist_d2_cold_three_time_replay.cjs').seed(fs.readFileSync(log,'utf8'));
 const portable=require('./3f95_r262_d2_portable_margin_prefix.cjs');
 if(hash(read('3f95_r262_d2_portable_margin_prefix.cjs'))!=='365d9b1207e25c63800d3c24bb7e067337df3bbb70ca71851a9f2384ac7d23fd')throw Error('different 220-bit trigonometric source');
 const p=portable.installPortableMath(Object.create(Math));
 const node=require('./3f95_short_waist_d2_node24_finite_arithmetic.cjs').arithmetic();
 const z=rebuild(c,read,p,node,hash,a=>hash(raw(a)),require);
 if(dir){
   fs.mkdirSync(dir,{recursive:true});
   const pack=require('./3f95_r262_d2_planar_band_export.cjs');
   pack.exportField(z.body,'material-margin-prefix-216',path.join(dir,'band'),40,{source_panels:224,
    source_angular_samples:96,source_angular_cutoff:40,parent_coefficient_sha256:'0794feadba4ff5329b44aac1698a2b74bee83e206838422fbf2ca7a612591f1e',
    verified_source_coefficients:80073});
   const finite=require('./3f95_short_waist_d2_prefix_finite.cjs');
   finite.write(z.bare,path.join(dir,'raw-native'),registered.seed,registered.band,6,17);
   const dest=path.join(dir,'canonical-rim');fs.mkdirSync(dest,{recursive:true});
   const buffer=raw(z.native.charts.flatMap(ch=>ch.rows.flat(3)));
   const parent=JSON.parse(fs.readFileSync(path.join(dir,'raw-native','identity.json')));
   fs.writeFileSync(path.join(dest,'pva.f64le'),buffer);
   fs.writeFileSync(path.join(dest,'identity.json'),JSON.stringify({...parent,sha256:registered.native,
     circular_inner_rim:{parent:registered.bare,source:frozen['3f95_short_waist_d2_circular_inner_rim.cjs'],weights:z.weights}})+'\n');
 }
 console.log(JSON.stringify({hashes:z.hashes,selected:180,band_doubles:z.body.rows.flat(3).length,native_bytes:z.native.charts.reduce((s,ch)=>s+ch.rows.length*369*8,0)}));
}