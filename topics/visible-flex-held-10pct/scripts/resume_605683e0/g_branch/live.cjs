"use strict";

const fs = require("node:fs");
const path = require("node:path");
const {spawn,spawnSync} = require("node:child_process");
const {createInterface} = require("node:readline");

async function main() {
  const temp=process.env.RUNNER_TEMP, repo=process.env.GITHUB_WORKSPACE, kind=process.env.BRANCH_KIND;
  if (!["g","s36","mixed64"].includes(kind)) throw Error("Unknown continuation");
  const work=path.join(temp,"resume-physics"), save=path.join(temp,"resume-fields");
  const input=path.join(temp,"resume-original"), scripts=path.join(repo,process.env.TOPIC,"scripts");
  const rules=path.join(temp,"rules-worktree");
  const {DefaultArtifactClient}=require(path.join(temp,"resume-sdk/node_modules/@actions/artifact"));
  const client=new DefaultArtifactClient();
  const heads=path.join(temp,"resume-rules-heads.txt");
  const gauge=kind!=="s36";
  const args = kind==="mixed64"
    ? [path.join(scripts,"resume_f9f458c8_gauge_ci.py"),"--slow36","--resume-mixed64",input,
       "--mixed64-port",path.join(temp,"resume-port","cold-seed","linear-port.json")]
    : kind==="g"
    ? [path.join(scripts,"resume_f9f458c8_gauge_ci.py"),"--slow36","--resume-slow36-terminal",input]
    : [path.join(scripts,"resume_20261128/design/ci_short_window_bvp.py"),"--case","r111",
       "--prepared-bootstrap","--resume-r111-terminal",input];
  const env=Object.fromEntries(Object.entries(process.env).filter(([key])=>!/token|secret|password/i.test(key)));
  const child=spawn("timeout",["--kill-after=30s","305m","python","-u",...args,
                               "--repo",repo,"--work",work,"--save",save],
                    {cwd:repo,env,detached:true,stdio:["ignore","pipe","inherit"]});
  const ended=new Promise((resolve,reject)=>{
    child.on("error",reject);
    child.on("close",(code,signal)=>resolve({code,signal}));
  });
  function updateRules() {
    const git=(...args)=>spawnSync("git",["-C",rules,...args],{encoding:"utf8"});
    const pull=git("pull","--rebase","origin","main");
    const diff=git("diff","--exit-code",process.env.RULES_READ,"HEAD","--","README.md",process.env.TOPIC+"/README.md");
    if (pull.status!==0||diff.status!==0) {
      console.error("Scheduled rule check failed or the read rules changed.",pull.stderr,diff.stdout);
      try {process.kill(-child.pid,"SIGTERM");} catch {}
    } else {
      const head=git("rev-parse","HEAD").stdout.trim();
      fs.appendFileSync(heads,new Date().toISOString()+" "+head+"\n");
      console.log("Read repository rules at",head);
    }
  }
  const initial=spawnSync("git",["-C",rules,"rev-parse","HEAD"],{encoding:"utf8"});
  if (initial.status!==0) throw Error("Cannot record initially checked rule revision");
  fs.writeFileSync(heads,new Date().toISOString()+" "+initial.stdout.trim()+"\n");
  const timer=setInterval(updateRules,3000000);
  const out=createInterface({input:child.stdout,crlfDelay:Infinity});
  try {
    for await (const line of out) {
      console.log(line);
      let row;
      try {row=JSON.parse(line);} catch {continue;}
      const stage=gauge?row.live_accepted:(row.event==="prefix_result"&&row.accepted?row.stage:null);
      if (!stage) continue;
      if (!/^(prefix|gauge)-[\dA-Za-z.-]+$/.test(stage)) throw Error("Invalid accepted stage name");
      const snapshot=path.join(save,"accepted-"+stage);
      fs.cpSync(path.join(save,"accepted"),snapshot,{recursive:true,errorOnExist:true,force:false});
      if (kind==="s36" && row.initializer) fs.copyFileSync(row.initializer,path.join(snapshot,"initializer.npz"));
      fs.writeFileSync(path.join(snapshot,"acceptance-event.json"),JSON.stringify(row,null,2)+"\n");
      const files=fs.readdirSync(snapshot).map(n=>path.join(snapshot,n));
      const name="held10-605683e0-"+kind+"-"+stage+"-"+process.env.GITHUB_RUN_ID+"-"+process.env.GITHUB_RUN_ATTEMPT;
      try {
        const uploaded=await client.uploadArtifact(name,files,snapshot,{retentionDays:5,compressionLevel:1});
        console.log(JSON.stringify({new_complete_field:stage,artifact:uploaded.id,bytes:uploaded.size}));
        fs.rmSync(snapshot,{recursive:true});
      } catch (error) {
        console.error("Live upload deferred to terminal archive:",error.message);
      }
    }
    const result=await ended;
    if (result.code!==0) process.exitCode=1;
    console.log(JSON.stringify({original_process_return:result}));
  } finally {
    clearInterval(timer);
    updateRules();
    fs.mkdirSync(save,{recursive:true});
    fs.copyFileSync(heads,path.join(save,"rules-read-heads.txt"));
  }
}
main().catch(error=>{console.error(error);process.exitCode=1;});
