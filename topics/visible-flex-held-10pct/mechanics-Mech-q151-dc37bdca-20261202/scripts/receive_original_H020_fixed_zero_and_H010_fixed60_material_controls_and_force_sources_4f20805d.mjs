import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';

function collectOriginalControls(plan,read) {
  const equal=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const check=(v,s)=>{if(!v)throw Error(s)};
  const columns=['control','source_group','source_row','C_mm','x_sha256','preceding_x_sha256','point_member','point_sha256','field_contract','state_member_sha256','G5_contract','G5_member_sha256','G5_cursor_sha256','G5_bank_row','G5_gradient_sha256'];
  const cases=[];
  for(const ref of plan.sources){
    const d=read(ref),entries=Object.entries(d.original_fields),groups=[],rows=[],special=[];
    check(d.body===ref.body && d.degree===ref.degree && entries.length===25 && !d.midpoint_recomputed,'Different measured fixed curve');
    for(const [key,x] of entries){
      check(x.i===Number(key) && d.body===x.body && x.degree===d.degree,'Different amplitude control reference');
      const standard=x.point_member && x.original_document.path.endsWith('/'+x.point_member) && x.original_document.sha256===x.point_sha256 && x.state_member===x.point_member.replace(/\/point_result\.json$/,'/states/'+x.x_sha256+'.npz') && !x.G3 && x.G5 && x.G5.member==='G5_corrected/'+x.G5.contract+'/source_block_556.npz' && x.G5.cursor==='G5_corrected/'+x.G5.contract+'/cursor.json' && x.G5.blocks===556;
      if(!standard){special.push({key,source:x});continue;}
      const g={source_archive_id:x.source_archive_id,index:x.index,preserved_member:x.preserved_member,preserved_member_sha256:x.preserved_member_sha256,original_commit:x.original_document.ref,original_directory:x.original_document.path.slice(0,-x.point_member.length)};
      let j=groups.findIndex(v=>equal(v,g));if(j<0){j=groups.length;groups.push(g);}
      const v=[x.i,j,x.shard_row,x.C_mm,x.x_sha256,x.preceding_csv_x_sha256,x.point_member,x.point_sha256,x.contract,x.state_member_sha256,x.G5.contract,x.G5.member_sha256,x.G5.cursor_sha256,x.G5.bank_row,x.G5.gradient_sha256];
      const G5={member:'G5_corrected/'+v[10]+'/source_block_556.npz',member_sha256:v[11],cursor:'G5_corrected/'+v[10]+'/cursor.json',cursor_sha256:v[12],contract:v[10],blocks:556,bank_row:v[13],gradient_sha256:v[14]};
      const s=groups[j],rebuilt={shard_row:v[2],body:d.body,degree:d.degree,i:v[0],C_mm:v[3],preceding_csv_x_sha256:v[5],x_sha256:v[4],point_member:v[6],point_sha256:v[7],contract:v[8],state_member:v[6].replace(/\/point_result\.json$/,'/states/'+v[4]+'.npz'),state_member_sha256:v[9],G5,G3:null,source_archive_id:s.source_archive_id,index:s.index,preserved_member:s.preserved_member,preserved_member_sha256:s.preserved_member_sha256,original_document:{path:s.original_directory+v[6],ref:s.original_commit,sha256:v[7]}};
      check(equal(x,rebuilt),'Different state reference or measured source in original curve');
      rows.push(v);
    }
    cases.push({body:d.body,h_mm:d.h_mm,degree:d.degree,accepted_midpoint:d.accepted_midpoint,midpoint_recomputed:d.midpoint_recomputed,source_groups:groups,source_rows:rows,other_source_records:special});
  }
  return {schema:'q151_original_fixed_curve_fields_and_their_material_force_sources_v1',source_row_columns:columns,state_member:'Replace /point_result.json in point_member with /states/<x_sha256>.npz.',standard_G5_members:['G5_corrected/<G5_contract>/source_block_556.npz','G5_corrected/<G5_contract>/cursor.json'],cases};
}
const base=path.resolve(process.argv[2] || '.');
const git=(args,options={})=>execFileSync('git',['-C',base,...args],options);
const prefix=git(['rev-parse','--show-prefix'],{encoding:'utf8'}).trimEnd();
const plan=JSON.parse(fs.readFileSync(path.join(base,'parameters/original_H020_fixed_zero_and_H010_fixed60_material_controls_and_force_sources_4f20805d.json'),'utf8'));
for(const commit of new Set(plan.sources.map(s=>s.ref))) {
  if(!/^[0-9a-f]{40}$/.test(commit)) throw new Error('Invalid source commit');
  try {git(['cat-file','-e',commit+'^{commit}'],{stdio:'ignore'});}
  catch {git(['fetch','--no-tags','--depth=1','origin',commit]);}
}
const result=collectOriginalControls(plan,ref=>{
  const name=ref.ref+':'+prefix+ref.path;
  if(ref.git_blob && git(['rev-parse',name],{encoding:'utf8'}).trim()!==ref.git_blob) throw new Error('Different original Git object');
  const raw=git(['show',name],{maxBuffer:100000});
  if(raw.length!==ref.bytes || crypto.createHash('sha256').update(raw).digest('hex')!==ref.sha256) throw new Error('Different source field document');
  return JSON.parse(raw);
});
fs.writeFileSync(path.join(base,'results/source_receipts/original_H020_fixed_zero_and_H010_fixed60_material_controls_and_force_sources_4f20805d.json'),JSON.stringify(result)+'\n');
