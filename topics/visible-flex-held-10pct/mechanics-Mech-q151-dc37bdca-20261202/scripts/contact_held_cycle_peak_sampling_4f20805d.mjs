import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';

function rows(text){
  const clean=text.trimEnd().split(/\r?\n/);
  function split(line){
    const out=[];let quoted=false,value='';
    for(let i=0;i<line.length;i++){
      const c=line[i];
      if(c==='"'){
        if(quoted&&line[i+1]==='"'){value+='"';i++;}else quoted=!quoted;
      }else if(c===','&&!quoted){out.push(value);value='';}else value+=c;
    }
    assert.equal(quoted,false);out.push(value);return out;
  }
  const headers=split(clean.shift());
  return clean.map(line=>{
    const parts=split(line);assert.equal(parts.length,headers.length);
    return Object.fromEntries(headers.map((k,i)=>[k,parts[i]]));
  });
}

function envelope(records){
  const fields=['membrane_J','bending_J','shell_J','middle_abs','exterior_abs','interior_abs','surface_min','surface_max','surface_abs'];
  const result={};
  for(const f of fields){
    const values={};
    for(const level of ['coarse','fine']){
      let best=null;
      for(const r of records){
        const value=f==='surface_abs'?Math.max(Number(r[level+'_exterior_abs']),Number(r[level+'_interior_abs'])):Number(r[level+'_'+f]);
        assert.ok(Number.isFinite(value));
        if(best===null || (f==='surface_min'?value<best.value:value>best.value)){
          best={value,index:Number(r.index),theta_deg:Number(r.theta_deg),control:r.control,x_sha256:r.x_sha256};
        }
      }
      values[level]=best;
    }
    const abs_difference=Math.abs(values.fine.value-values.coarse.value);
    const relative_to_fine=values.fine.value!==0?abs_difference/Math.abs(values.fine.value):null;
    result[f]={...values,abs_difference,relative_to_fine,within_two_percent:relative_to_fine!==null&&relative_to_fine<=.02};
  }
  return result;
}

function extract(official,entries,hash){
  const receipt=JSON.parse(official);
  const known={
    '47063973325':{sha:'1dae13ba84b89b961e6d6ecb88304b71dc20c5d48024c582e45929956ae27648',job:144106169589,artifact:15699346118,zip:'483bbe8f72e37a9096b1d55f669b7abd4414e4bb32d1c0b4b07b2a4e9e01eebb'},
    '47067350701':{sha:'c6992d648ea73aed4c8860cadb962ff078f58b7547bc1927970c5e43215b44a5',job:144117707804,artifact:15702051234,zip:'a8400c72b8c8958abd8dad129ea3f15b98ae09aa3ca10aa31be06dab285dccfd'}};
  const src=known[receipt.run_id];assert.ok(src);assert.equal(hash(official),src.sha);
  const cases={};
  for(const [name,text] of entries){
    const parts=name.split('/');
    const key=parts[1];
    if(!cases[key])cases[key]={input_sha256:{},index_failures:{},envelopes:{}};
    const target=cases[key];
    const id=hash(text);
    assert.equal(id,receipt.outputs[name].sha256);
    assert.equal(text.length,receipt.outputs[name].bytes);
    target.input_sha256[parts[2]]=id;
    const states=rows(text);
    assert.ok(states.every((r,i)=>Number(r.index)===i));
    const loaded=parts[2]==='held_physical_loaded.csv';
    if(loaded)assert.equal(states.length,145);
    const groups=loaded?{loaded:states,increasing:states.filter(r=>r.control==='increasing'),decreasing:states.filter(r=>r.control==='decreasing')}:{release:states};
    for(const [group,list] of Object.entries(groups)){
      assert.ok(list.length>0);
      target.envelopes[group]=envelope(list);
    }
    target.index_failures[loaded?'loaded':'release']=states.filter(r=>r.field_measurement==='failed').map(r=>({
      index:Number(r.index),theta_deg:Number(r.theta_deg),control:r.control,fields:r.failed_physical.split(',')
    }));
  }
  for(const target of Object.values(cases)){
    target.control_states={};
    for(const [group,metrics] of Object.entries(target.envelopes)){
      for(const rec of Object.values(metrics)){
        for(const level of ['coarse','fine']){
          const hit=rec[level],id=(group==='release'?'release/':'loaded/')+hit.index;
          target.control_states[id]={index:hit.index,theta_deg:hit.theta_deg,control:hit.control,x_sha256:hit.x_sha256};
          rec[level]={value:hit.value,state:id};
        }
      }
    }
  }
  return {schema:'q151-held-archived-cycle-spatial-peak-comparisons-v1',source_run:receipt.run_id,source_sha:receipt.source_sha,
    job:src.job,artifact_id:src.artifact,zip_sha256:src.zip,
    official_sha256:hash(official),cases,
    scope:'These maxima reselect the controlling saved state separately on each independent sampling grid; the source coefficients stay fixed. Energy, strain and stress equilibrium, hand force, penalty, displacement-space and continuous angular extrema are separate questions. The strain minima are the most compressive event across both physical surfaces.'};
}

const [dir,out]=process.argv.slice(2);
if(!out)throw Error('Pass the official companion run directory and output JSON');
const official=fs.readFileSync(path.join(dir,'run.json'),'utf8');
const keys=Object.keys(JSON.parse(official).outputs).filter(k=>/\/held_physical_(loaded|release)\.csv$/.test(k));
const entries=keys.map(k=>[k,fs.readFileSync(path.join(dir,'output',k),'utf8')]);
const hash=s=>createHash('sha256').update(s).digest('hex');
fs.writeFileSync(out,JSON.stringify(extract(official,entries,hash),null,2)+'\n');
