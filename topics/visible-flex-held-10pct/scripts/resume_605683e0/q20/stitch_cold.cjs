'use strict';
const fs=require('node:fs'),path=require('node:path'),{spawn}=require('node:child_process');
const {createInterface}=require('node:readline'),{createHash}=require('node:crypto');
const historic='f89b074e95188aebea5b1b2785ad86ae4bc9abe568a43d33ec8761891453e042';
async function main(){
  const tmp=process.env.RUNNER_TEMP,repo=process.env.GITHUB_WORKSPACE;
  const client=new (require(path.join(tmp,'q20-sdk/node_modules/@actions/artifact')).DefaultArtifactClient)();
  let field36,hash36,final;
  async function segment(work,limit,extra){
    const env=Object.fromEntries(Object.entries(process.env).filter(([k])=>!/token|secret|password/i.test(k)));
    env.Q20_RETURN_AT_ACCEPTED='53';
    const p=spawn('python',['-u',path.join(__dirname,'spatial.py'),'--repo',repo,'--archive',path.join(tmp,'q20-input'),
      '--work',work,'--parts','16','--iterations','28','--limit',String(limit),...extra],{cwd:repo,env,stdio:['ignore','pipe','inherit']});
    const ended=new Promise((resolve,reject)=>{p.on('error',reject);p.on('close',resolve);});
    for await(const line of createInterface({input:p.stdout,crlfDelay:Infinity})){
      console.log(line);let r;try{r=JSON.parse(line);}catch{continue;}
      if(r.event!=='accepted_truncated_full_H')continue;
      if(!Number.isInteger(r.depth)||r.source_height_scale!==1||r.full_depth!==1152||r.rows!==48*(r.depth+1)||
         !(r.normalizedResidual<1e-9)||r.file!=='accepted-depth-'+String(r.depth).padStart(4,'0')+'.json.gz')throw Error('Wrong cold return');
      const f=path.join(work,r.file),b=fs.readFileSync(f),hash=createHash('sha256').update(b).digest('hex');
      if(hash!==r.sha256)throw Error('Cold checkpoint mismatch');
      if(r.depth===36){field36=f;hash36=hash;}
      const snap=fs.mkdtempSync(path.join(tmp,'q20-cold-')),seed=path.join(snap,'seed.json.gz');
      fs.writeFileSync(seed,b);fs.writeFileSync(path.join(snap,'return.json'),JSON.stringify({...r,historic_53_source:r.depth===53?historic:undefined},null,2)+'\n');
      let artifact;
      try{artifact=await client.uploadArtifact('held10-cold-depth-'+r.depth+'-'+process.env.GITHUB_RUN_ID+'-'+process.env.GITHUB_RUN_ATTEMPT,
        [seed,path.join(snap,'return.json')],snap,{retentionDays:7,compressionLevel:1});}
      catch(e){console.error('Immediate archive failed, final backup step retains every full field',e.message);}
      console.log(JSON.stringify({accepted_cold_spatial_depth:r.depth,sha256:hash,artifact:artifact?.id,historical_53_bytes:r.depth===53?hash===historic:undefined}));
      if(r.depth===53){const dest=path.join(tmp,'rebuilt-53');fs.mkdirSync(dest);
        fs.copyFileSync(seed,path.join(dest,'seed.json.gz'));fs.copyFileSync(path.join(snap,'return.json'),path.join(dest,'return.json'));
        fs.appendFileSync(process.env.GITHUB_OUTPUT,'sha='+hash+'\n');final=true;}
    }
    if((await ended)!==0)throw Error('Cold native solver exited unsuccessfully');
  }
  const first=path.join(tmp,'cold36'),long=path.join(tmp,'cold53');await segment(first,36,[]);
  if(!field36)throw Error('Missing genuine depth 36');
  await segment(long,1152,['--native-root',path.join(first,'recovered'),'--restart',field36,'--restart-sha256',hash36]);
  if(!final)throw Error('Missing genuine depth 53');
}
main().catch(e=>{console.error(e);process.exitCode=1;});
