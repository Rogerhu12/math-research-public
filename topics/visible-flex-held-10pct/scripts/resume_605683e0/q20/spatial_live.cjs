'use strict';
const fs=require('node:fs');
const path=require('node:path');
const {spawn,spawnSync}=require('node:child_process');
const {createInterface}=require('node:readline');
const {createHash}=require('node:crypto');

async function main(){
  const tmp=process.env.RUNNER_TEMP,repo=process.env.GITHUB_WORKSPACE,work=path.join(tmp,'spatial');
  const seed=path.join(tmp,'spatial-start','seed.json.gz');
  const seedHash=createHash('sha256').update(fs.readFileSync(seed)).digest('hex');
  const {DefaultArtifactClient}=require(path.join(tmp,'spatial-sdk/node_modules/@actions/artifact'));
  const artifacts=new DefaultArtifactClient();
  const env=Object.fromEntries(Object.entries(process.env).filter(([k])=>!/token|secret|password/i.test(k)));
  const child=spawn('timeout',['--kill-after=30s','305m','python','-u',path.join(__dirname,'spatial.py'),
    '--repo',repo,'--archive',path.join(tmp,'q20-input'),'--work',work,'--parts','16','--iterations','32',
    '--restart',seed,'--restart-sha256',seedHash],{cwd:repo,env,detached:true,stdio:['ignore','pipe','inherit']});
  const ended=new Promise((resolve,reject)=>{child.on('error',reject);child.on('close',code=>resolve(code));});
  const rules=path.join(tmp,'spatial-rules');
  const git=(...args)=>spawnSync('git',['-C',rules,...args],{encoding:'utf8'});
  function checkRules(){
    const p=git('pull','--rebase','origin','main');
    const d=git('diff','--exit-code',process.env.RULES_READ,'HEAD','--','README.md',process.env.TOPIC+'/README.md');
    if(p.status!==0||d.status!==0){console.error('Rules checkpoint failed',p.stderr,d.stdout);try{process.kill(-child.pid,'SIGTERM');}catch{}return;}
    fs.appendFileSync(path.join(tmp,'spatial-rules.txt'),git('rev-parse','HEAD').stdout);
  }
  const timer=setInterval(checkRules,3000000);
  try{
    for await(const line of createInterface({input:child.stdout,crlfDelay:Infinity})){
      console.log(line);
      let row;try{row=JSON.parse(line);}catch{continue;}
      if(row.event!=='accepted_truncated_full_H')continue;
      if(!Number.isInteger(row.depth)||row.depth<1||row.depth>1152)throw Error('Invalid accepted depth');
      const file='accepted-depth-'+String(row.depth).padStart(4,'0')+'.json.gz';
      if(file!==row.file)throw Error('Unexpected native checkpoint filename');
      const snapshot=path.join(tmp,'spatial-depth-'+row.depth);fs.mkdirSync(snapshot);
      fs.copyFileSync(path.join(work,file),path.join(snapshot,'seed.json.gz'));
      const actual=createHash('sha256').update(fs.readFileSync(path.join(snapshot,'seed.json.gz'))).digest('hex');
      if(actual!==row.sha256)throw Error('Accepted complete spatial field SHA mismatch');
      fs.writeFileSync(path.join(snapshot,'return.json'),JSON.stringify(row,null,2)+'\n');
      for(const f of ['node-arithmetic.json','config.json','H.json'])fs.copyFileSync(path.join(work,f),path.join(snapshot,f));
      try{
        const files=fs.readdirSync(snapshot).map(s=>path.join(snapshot,s));
        const r=await artifacts.uploadArtifact('held10-spatial-'+row.depth+'-'+process.env.GITHUB_RUN_ID,files,snapshot,
          {retentionDays:5,compressionLevel:1});
        console.log(JSON.stringify({saved_depth:row.depth,source_sha256:actual,artifact:r.id,bytes:r.size}));
      }catch(error){console.error('Live upload failed. Full field remains in terminal artifact.',error.message);}
    }
    const code=await ended;if(code!==0)process.exitCode=1;
  }finally{clearInterval(timer);}
}
main().catch(error=>{console.error(error);process.exitCode=1;});
