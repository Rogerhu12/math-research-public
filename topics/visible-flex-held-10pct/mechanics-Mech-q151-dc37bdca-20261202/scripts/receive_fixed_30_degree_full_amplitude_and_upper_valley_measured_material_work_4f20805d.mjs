import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';

const fields=[
  {
    "body": "H060",
    "control": 0,
    "formal": "results/source_receipts/H060_fixed30_full_amplitude_three_measured_material_spaces_4f20805d.json",
    "formal_bytes": 25652,
    "formal_sha": "edab4cf27e9acf9f911b40748b896b3f4d6651a40d773fe74f565ccf3fae1a16",
    "physical_plan": "parameters/H060_fixed30_full_amplitude_three_measured_material_spaces_4f20805d.json"
  },
  {
    "body": "H020",
    "control": 0,
    "formal": "results/source_receipts/H020_fixed30_full_amplitude_at_the_stationary_3045_field_4f20805d.json",
    "formal_bytes": 17145,
    "formal_sha": "a0f387f7d1912e343528825f78b5f1e24a41146c8920af4d215f21b86f1e9e3d",
    "physical_plan": "parameters/H020_fixed30_full_amplitude_at_the_stationary_3045_field_4f20805d.json"
  },
  {
    "body": "H060",
    "control": 11,
    "formal": "results/source_receipts/H060_fixed30_completed_upper_valley_neighbor_and_three_measured_energy_samples_4f20805d.json",
    "formal_bytes": 19556,
    "formal_sha": "e0649c50063fe4f3f6fd82da388e17d7306a60c8f3e05bba17ce2d7b01287a89",
    "physical_plan": "parameters/H060_fixed30_completed_upper_valley_neighbor_and_three_measured_energy_samples_4f20805d.json"
  }
];
function check(condition, message){if(!condition) throw new Error(message);}
function equal(a,b){
  if(Object.is(a,b)) return true;
  if(!a || !b || typeof a!=='object' || typeof b!=='object' || Array.isArray(a)!==Array.isArray(b))return false;
  const keys=Object.keys(a);
  return keys.length===Object.keys(b).length && keys.every(k=>Object.hasOwn(b,k) && equal(a[k],b[k]));
}

export function records(readRaw,readFormal) {
  return fields.map(field=>{
    const raw=readRaw(field), formal=readFormal(field);
    const recorded={...raw};
    const shared=(key,reference)=>{
      check(equal(recorded[key],reference),'Changed measured '+key+' for '+field.body+' i'+field.control);
      delete recorded[key];
    };
    if(field.control===11){
      shared('source',formal.source);
      shared('source_rules_observables',formal.G3_to_G5);
      shared('old_to_new_at_G5',formal.G5_2985_to_3009);
      shared('parent',formal.parent);
      shared('field',formal.field);
    }else{
      shared('measured_sources',formal.measured_sources);
      shared('between_two_integrations',formal.source_comparison);
      if(field.body==='H060'){
        shared('actual_field',formal.actual_3045_field);
        shared('held_and_midpoint_comparison',formal.actual_3009_to_3045);
      }else{
        const {G5,...otherRules}=recorded.original_2985_to_3045;
        check(equal(G5,formal.original_2985_to_3045_G5),'Changed original 2985 to 3045 G5 comparison');
        recorded.original_2985_to_3045=otherRules;
      }
    }
    return {body:field.body,degree:30,control:field.control,stationary_response_and_comparisons:field.formal,
      recorded_material_work_and_field:recorded,original_response_registration:field.physical_plan};
  });
}

const base=path.resolve(process.argv[2] || '.');
function signed(ref){
  const local=path.join(base,ref.path);
  let raw=fs.existsSync(local)?fs.readFileSync(local):null;
  const good=x=>x && x.length===ref.bytes && createHash('sha256').update(x).digest('hex')===ref.sha256;
  if(!good(raw)){
    check(/^[a-f0-9]{40}$/.test(ref.ref) && !path.isAbsolute(ref.path) && !ref.path.split('/').includes('..'),'Invalid original source');
    try{execFileSync('git',['cat-file','-e',ref.ref+'^{commit}'],{cwd:base,stdio:'ignore'});}
    catch{execFileSync('git',['fetch','--no-tags','--depth=1','origin',ref.ref],{cwd:base});}
    raw=execFileSync('git',['show',ref.ref+':./'+ref.path],{cwd:base,maxBuffer:100000});
  }
  check(good(raw),'Changed original material source '+ref.path);
  return JSON.parse(raw);
}
const rows=records(field=>signed(JSON.parse(fs.readFileSync(path.join(base,field.physical_plan),'utf8')).sources.response),
  field=>signed({ref:'46b77b5feb47e696ae06e813e0ecf56b9f08a22e',path:field.formal,bytes:field.formal_bytes,sha256:field.formal_sha}));
fs.writeFileSync(path.join(base,'results/source_receipts/fixed_30_degree_full_amplitude_and_upper_valley_measured_material_work_4f20805d.json'),JSON.stringify({degree:30,controls:rows})+'\n');
