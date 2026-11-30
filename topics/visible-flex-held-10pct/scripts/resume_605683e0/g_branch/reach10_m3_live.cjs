'use strict';
const fs=require('node:fs'),path=require('node:path'),cp=require('node:child_process');
const {createInterface}=require('node:readline');
async function run(){
 const tmp=process.env.RUNNER_TEMP,repo=process.env.GITHUB_WORKSPACE,topic=process.env.TOPIC;
 const rules=path.join(tmp,'rules-worktree'),save=path.join(tmp,'pure3-save'),work=path.join(tmp,'pure3-work');
 const heads=path.join(tmp,'pure3-rule-heads.txt');
 const client=new (require(path.join(tmp,'resume-sdk/node_modules/@actions/artifact')).DefaultArtifactClient)();
 const options=['--kill-after=20s','300m','python','-u',path.join(repo,topic,'scripts/resume_605683e0/g_branch/reach10_m3_run.py'),
   '--archive',path.join(tmp,'g005'),'--physics',path.join(tmp,'pure3-source'),'--work',work,'--save',save,
   '--resume-first',path.join(tmp,'reach10-first-pre'),'--saved-terminal',path.join(tmp,'reach10-first-terminal')];
 const env=Object.fromEntries(Object.entries(process.env).filter(([key])=>!/token|password|secret/i.test(key)));
 const child=cp.spawn('timeout',options,{cwd:repo,env,detached:true,stdio:['ignore','pipe','inherit']});
 const end=new Promise((resolve,reject)=>{child.once('error',reject);child.once('close',resolve)});
 let changed=false;
 const timer=setInterval(()=>{
   const git=(...cmd)=>cp.spawnSync('git',['-C',rules,...cmd],{encoding:'utf8'});
   if(git('pull','--rebase','origin','main').status!==0||
      git('diff','--exit-code',process.env.RULES_READ,'HEAD','--','README.md',topic+'/README.md').status!==0){
        changed=true;try{process.kill(-child.pid,'SIGTERM')}catch{};return
   }
   fs.appendFileSync(heads,git('rev-parse','HEAD').stdout)
 },3000000);
 try{
   for await(const line of createInterface({input:child.stdout,crlfDelay:Infinity})){
     console.log(line);let row;try{row=JSON.parse(line)}catch{continue}
     if(row.event!=='detuned_snapshot')continue;
     if(!/^stage-\d{3}-(predictor|pre-j-\d{4}|post-step-\d{4}|finite-accept|unaccepted-return)$/.test(row.folder))throw Error('Invalid scientific return folder');
     const root=path.join(save,row.folder),files=fs.readdirSync(root).map(f=>path.join(root,f));
     fs.copyFileSync(heads,path.join(root,'rules-read-heads.txt'));files.push(path.join(root,'rules-read-heads.txt'));
     const name=['held10-reach10-m3',row.folder,process.env.GITHUB_RUN_ID,process.env.GITHUB_RUN_ATTEMPT].join('-');
     const opts={retentionDays:7,compressionLevel:1};
     try{await client.uploadArtifact(name,files,root,opts)}
     catch(error){console.error(error.message);await client.uploadArtifact(name+'-retry',files,root,opts)}
   }
   if(await end!==0||changed)throw Error('Original low-curvature M3 prefix stopped before the finite target')
 }finally{clearInterval(timer);if(child.exitCode===null)try{process.kill(-child.pid,'SIGTERM')}catch{}}
}
run().catch(e=>{console.error(e);process.exitCode=1});
