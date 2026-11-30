// Preserve each accepted physical response before advancing to the next requested amplitude.
const fs=require('node:fs'),path=require('node:path'),{spawn}=require('node:child_process'),{createInterface}=require('node:readline');
async function main(){
 const tmp=process.env.RUNNER_TEMP,repo=process.env.GITHUB_WORKSPACE,topic=process.env.TOPIC;
 const {DefaultArtifactClient}=require(path.join(tmp,'q20-sdk/node_modules/@actions/artifact'));
 const client=new DefaultArtifactClient(),dir=path.join(tmp,'cut-native-results'),run=path.join(dir,'actual-14125');
 const env=Object.fromEntries(Object.entries(process.env).filter(([k])=>!/token|secret|password/i.test(k)));
 const args=['-u',path.join(repo,topic,'scripts/resume_605683e0/q20/new_metric_cut.py'),'--source-topic',path.join(tmp,'new-tail-native/bundle/topics/visible-flexible-closed-surface'),
  '--work',dir,'--port',path.join(tmp,'cut-packet'),'--max-calls','25'];
 const child=spawn('python',args,{env,stdio:['ignore','pipe','inherit']});const done=new Promise(r=>child.on('close',r));let last=0;
 for await(const line of createInterface({input:child.stdout})){
  console.log(line);let ev;try{ev=JSON.parse(line);}catch{continue;}
  if(!ev.accepted||!ev.attempt||ev.attempt<=last)continue;
  const file=path.join(run,'call-'+String(ev.attempt).padStart(3,'0')+'.json.gz');
  if(fs.existsSync(file)){
   await client.uploadArtifact('new-q20-actual-cut-'+String(ev.attempt).padStart(3,'0')+'-'+process.env.GITHUB_RUN_ID+'-'+process.env.GITHUB_RUN_ATTEMPT,[file],run,{retentionDays:7});
   last=ev.attempt;
  }
 }
 const code=await done;if(code!==0)throw Error('Native process exited '+code);
}
main().catch(e=>{console.error(e);process.exitCode=1;});
