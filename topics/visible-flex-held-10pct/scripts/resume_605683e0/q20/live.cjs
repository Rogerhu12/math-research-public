"use strict";
const fs=require('node:fs');
const path=require('node:path');
const {spawn,spawnSync}=require('node:child_process');
const {createInterface}=require('node:readline');

async function main(){
  const temp=process.env.RUNNER_TEMP,repo=process.env.GITHUB_WORKSPACE;
  const work=path.join(temp,'q20-next'),rules=path.join(temp,'q20-rules');
  const rulesFile=path.join(temp,'q20-rules-heads.txt');
  const {DefaultArtifactClient}=require(path.join(temp,'q20-sdk/node_modules/@actions/artifact'));
  const client=new DefaultArtifactClient();
  const env=Object.fromEntries(Object.entries(process.env).filter(([key])=>!/token|secret|password/i.test(key)));
  const fine=process.env.Q20_FINE_ARCHIVE,spatial=process.env.Q20_SPATIAL_SEED;
  if(fine&&spatial)throw Error('Select exactly one scientific restart source');
  const script=spatial?'couple_spatial.py':fine?'continue_fine.py':'resume.py';
  const extra=spatial?['--seed',spatial,'--sha256',process.env.Q20_SPATIAL_SHA]:fine?['--fine',fine]:[];
  const child=spawn('timeout',['--kill-after=30s','305m','python','-u',path.join(__dirname,script),
    '--repo',repo,'--archive',path.join(temp,'q20-input'),'--work',work,...extra],
    {cwd:repo,env,detached:true,stdio:['ignore','pipe','inherit']});
  const ended=new Promise((resolve,reject)=>{
    child.on('error',reject);child.on('close',(code,signal)=>resolve({code,signal}));
  });
  function checkRules(){
    const git=(...args)=>spawnSync('git',['-C',rules,...args],{encoding:'utf8'});
    const pulled=git('pull','--rebase','origin','main');
    const diff=git('diff','--exit-code',process.env.RULES_READ,'HEAD','--','README.md',process.env.TOPIC+'/README.md');
    if(pulled.status!==0||diff.status!==0){
      console.error('Project rule check needs root attention.',pulled.stderr,diff.stdout);
      try{process.kill(-child.pid,'SIGTERM');}catch{}
    }else{
      const sha=git('rev-parse','HEAD').stdout.trim();
      fs.appendFileSync(rulesFile,sha+'\n');console.log(JSON.stringify({rules_read_head:sha}));
    }
  }
  const timer=setInterval(checkRules,3000000);
  const lines=createInterface({input:child.stdout,crlfDelay:Infinity});
  try{
    for await(const line of lines){
      console.log(line);
      let row;try{row=JSON.parse(line);}catch{continue;}
      if(!['warmup','rejected_warmup'].includes(row.event))continue;
      const call=Number(row.tail_call);
      if(!Number.isSafeInteger(call)||call<1)throw Error('Invalid original tail call number');
      const snapshot=path.join(temp,'q20-live-'+call);
      fs.mkdirSync(snapshot);
      const response='response_'+String(call).padStart(4,'0')+'.json.gz';
      for(const name of [response,'summary.json','effective-tail-config.json']){
        fs.copyFileSync(path.join(work,'actual',name),path.join(snapshot,name));
      }
      for(const name of ['literal-first-FJ.json','config.json','node-arithmetic.json','original-worker-height.json']){
        fs.copyFileSync(path.join(work,name),path.join(snapshot,name));
      }
      fs.writeFileSync(path.join(snapshot,'original-event.json'),JSON.stringify(row,null,2)+'\n');
      const name='held10-605683e0-q20-'+row.event+'-'+call+'-'+process.env.GITHUB_RUN_ID;
      try{
        const files=fs.readdirSync(snapshot).map(n=>path.join(snapshot,n));
        const result=await client.uploadArtifact(name,files,snapshot,{retentionDays:5,compressionLevel:1});
        console.log(JSON.stringify({saved_full_tail_call:call,accepted:row.event==='warmup',artifact:result.id,bytes:result.size}));
        fs.rmSync(snapshot,{recursive:true});
      }catch(error){console.error('Live save retained locally; terminal field also remains:',error.message);}
    }
    const result=await ended;console.log(JSON.stringify({scientific_return:result}));
    if(result.code!==0)process.exitCode=1;
  }finally{clearInterval(timer);}
}
main().catch(error=>{console.error(error);process.exitCode=1;});
