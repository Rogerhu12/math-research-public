'use strict';
const fs=require('node:fs'),path=require('node:path'),{spawn,spawnSync}=require('node:child_process');
const {createInterface}=require('node:readline'),{createHash}=require('node:crypto');
async function main(){
  const tmp=process.env.RUNNER_TEMP,repo=process.env.GITHUB_WORKSPACE,work=path.join(tmp,'stitch');
  const client=new (require(path.join(tmp,'q20-sdk/node_modules/@actions/artifact')).DefaultArtifactClient)();
  const env=Object.fromEntries(Object.entries(process.env).filter(([k])=>!/token|secret|password/i.test(k)));
  const args=['--repo',repo,'--archive',path.join(tmp,'q20-input'),'--outer',process.env.Q20_SPATIAL_SEED,'--outer-sha',process.env.Q20_SPATIAL_SHA,
    '--inner',path.join(tmp,'stitch-inner','response_0003.json.gz'),'--inner-sha','b8bcbf3c66c77fe93d189e7662e9aad960bb8387dd493177f97452efcb9627b0',
    '--inner-scale','.03','--work',work];
  if(process.env.Q20_RESTART_SHA)args.push('--restart',path.join(tmp,'stitch-restart','seed.json.gz'),'--restart-sha',process.env.Q20_RESTART_SHA);
  const child=spawn('timeout',['--kill-after=30s','305m','python','-u',path.join(__dirname,'stitch_full.py'),...args],{cwd:repo,env,detached:true,stdio:['ignore','pipe','inherit']});
  const ended=new Promise((resolve,reject)=>{child.on('error',reject);child.on('close',resolve);});
  const rules=path.join(tmp,'q20-rules'),git=(...a)=>spawnSync('git',['-C',rules,...a],{encoding:'utf8'});
  const timer=setInterval(()=>{
    const p=git('pull','--rebase','origin','main'),d=git('diff','--exit-code',process.env.RULES_READ,'HEAD','--','README.md',process.env.TOPIC+'/README.md');
    if(p.status!==0||d.status!==0){console.error('Rules recheck failed',p.stderr,d.stdout);try{process.kill(-child.pid,'SIGTERM');}catch{}return;}
    fs.appendFileSync(path.join(tmp,'q20-rules-heads.txt'),git('rev-parse','HEAD').stdout);
  },3000000);
  try{
    for await(const line of createInterface({input:child.stdout,crlfDelay:Infinity})){
      console.log(line);let row;try{row=JSON.parse(line);}catch{continue;}
      if(row.event!=='accepted_full_interface')continue;
      if(!Number.isFinite(row.level)||row.level<0||row.level>1||row.file!=='accepted-interface-'+row.level+'.json.gz')throw Error('Invalid interface return');
      const snapshot=fs.mkdtempSync(path.join(tmp,'stitch-live-')),seed=path.join(snapshot,'seed.json.gz');fs.copyFileSync(path.join(work,row.file),seed);
      if(createHash('sha256').update(fs.readFileSync(seed)).digest('hex')!==row.sha256)throw Error('Different full interface checkpoint');
      fs.writeFileSync(path.join(snapshot,'return.json'),JSON.stringify(row,null,2)+'\n');
      try{const v=await client.uploadArtifact('held10-q20-interface-'+row.level+'-'+process.env.GITHUB_RUN_ID+'-'+process.env.GITHUB_RUN_ATTEMPT,
        [seed,path.join(snapshot,'return.json')],snapshot,{retentionDays:5,compressionLevel:1});console.log(JSON.stringify({saved_interface:row.level,source_sha256:row.sha256,artifact:v.id}));}
      catch(e){console.error('Live archive failed. Terminal archive retains the full field.',e.message);}
    }
    if((await ended)!==0)process.exitCode=1;
  }finally{clearInterval(timer);}
}
main().catch(e=>{console.error(e);process.exitCode=1;});
