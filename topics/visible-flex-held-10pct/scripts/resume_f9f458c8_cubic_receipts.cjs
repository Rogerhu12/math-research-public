"use strict";

const path = require("node:path");
const fs = require("node:fs");
const {spawn, spawnSync} = require("node:child_process");
const readline = require("node:readline");

module.exports = async function run(core, branch="G001") {
  if (!["G001","G012","mixed15","plain64"].includes(branch)) throw Error("Unknown continuation");
  const repaired=branch==="G012";
  const mixed=branch==="mixed15";
  const plain64=branch==="plain64";
  const temp = process.env.RUNNER_TEMP;
  const repo = process.env.GITHUB_WORKSPACE;
  const topic = process.env.TOPIC;
  let client;
  try {
    const {DefaultArtifactClient} = require(path.join(temp, "held10-artifact-sdk/node_modules/@actions/artifact"));
    client = new DefaultArtifactClient();
  } catch (error) {
    core.warning("Live artifact service could not be initialized. The scientific run and final artifact remain enabled. "+error.message);
  }
  const fields = path.join(temp, plain64?"plain-gauge-fields":"slow36-cubic-bvp-fields");
  const rules = path.join(temp, plain64?"plain-gauge-rules":"slow36-cubic-bvp-rules");
  const env = Object.fromEntries(Object.entries(process.env).filter(([name]) =>
    !/token|secret|password/i.test(name)));
  const work=path.join(temp,plain64?"plain-gauge-physics":mixed?"mixed15-physics":repaired?"slow36-repair-4904-physics":"slow36-cubic-bvp-physics");
  const args = ["--kill-after=30s", "315m", "python", "-u",
    path.join(repo, topic, "scripts/resume_f9f458c8_gauge_ci.py"),
    "--repo", repo, "--work", work, "--save", fields, ...(plain64?[]:["--slow36"]),
    ...(plain64?["--plain64-restart",path.join(temp,"plain-original-archive"),"--plain64-diagnostic",path.join(temp,"plain-prej14-measurement","plain64-diagnostic.json")]:mixed?["--mixed15-anchor",path.join(temp,"mixed15-accepted-original"),"--mixed15-source-head",env.MIXED15_SOURCE_HEAD]:repaired?["--accepted-pair",path.join(temp,"accepted-slow36-pair")]:
      ["--small-cubic","--resonant-input",path.join(temp,"actual-cubic-seed")])];
  const child = spawn("timeout", args, {cwd: repo, env, detached:true, stdio:["ignore","pipe","inherit"]});
  const completion = new Promise((resolve, reject) => {
    child.on("error", reject);
    child.on("close", (code, signal) => resolve({code,signal}));
  });
  function checkRules() {
    const git = args => spawnSync("git", ["-C", rules, ...args], {env, encoding:"utf8"});
    const pull = git(["pull", "--rebase", "origin", "main"]);
    const head = git(["rev-parse", "HEAD"]);
    const difference = git(["diff","--exit-code",env.RULES_READ,"HEAD","--","README.md",topic+"/README.md"]);
    if (pull.status!==0 || head.status!==0 || difference.status!==0) {
      core.error("Scheduled rule check failed or the project rules changed.");
      try { process.kill(-child.pid, "SIGTERM"); } catch {}
      return;
    }
    fs.appendFileSync(path.join(fields,"rules-read-heads.txt"), head.stdout);
  }
  const timer = setInterval(checkRules, 3000000);
  const stopProgress=(mixed||plain64)?require("./resume_f9f458c8_mixed15_progress.cjs")
    .start(core,client,work,fields,branch):()=>{};
  const suffix = process.env.GITHUB_RUN_ID+"-"+process.env.GITHUB_RUN_ATTEMPT;
  const log = readline.createInterface({input:child.stdout, crlfDelay:Infinity});
  try {
    for await (const line of log) {
      console.log(line);
      let record;
      try { record=JSON.parse(line); } catch { continue; }
      if (!record.live_accepted || !client) continue;
      if (!/^gauge-\d+-M\d+-G[\d.]+$/.test(record.live_accepted)) {
        core.warning("Unexpected accepted stage name in the status stream.");
        continue;
      }
      const dir=path.join(fields,"stage-returns",record.live_accepted);
      const metrics=[["G",record.gauge.toPrecision(9)],...(mixed?[["c9",record.physical_a9_share.toPrecision(9)]]:[]),["d",record.delta.toPrecision(9)],
        ["r",record.rms.toExponential(3)],["b",record.physical_bc.toExponential(3)],
        ["e",record.metric.toExponential(3)],["M",record.modes],["n",record.nodes]]
        .map(([key,value])=>key+value).join("-");
      const name="held10-"+branch+"-a"+record.ordinal+"-"+metrics+"-"+suffix+"-run"+record.source_sha256+"-raw"+record.raw_sha256;
      try {
        const small=["run.json","acceptance.json"].map(file=>path.join(dir,file));
        const uploaded=await client.uploadArtifact(name,small,dir,{retentionDays:3,compressionLevel:1});
        console.log(JSON.stringify({accepted_stage:record.live_accepted,scalar_artifact_id:uploaded.id,
          artifact_bytes:uploaded.size}));
      } catch (error) {
        core.warning("The live scalar upload failed for "+record.live_accepted+". "+error.message);
      }
      try {
        const anchor=record.first?path.join(fields,"first-accepted"):path.join(dir,"complete-field");
        const files=fs.readdirSync(anchor,{withFileTypes:true}).filter(f=>f.isFile()).map(f=>path.join(anchor,f.name));
        const fullName=record.first?"held10-"+branch+"-first-field-"+suffix:
          "held10-"+branch+"-field-a"+record.ordinal+"-"+suffix;
        const full=await client.uploadArtifact(fullName,files,anchor,{retentionDays:3,compressionLevel:1});
        console.log(JSON.stringify(record.first?{complete_first_anchor:full.id,bytes:full.size}:
          {complete_anchor:full.id,ordinal:record.ordinal,bytes:full.size}));
        if (!record.first) fs.rmSync(anchor,{recursive:true,force:true});
      } catch (error) {
        core.warning("The live complete-field upload failed for "+record.live_accepted+". Its files remain for the final artifact. "+error.message);
      }
    }
  } finally {
    clearInterval(timer);
    stopProgress();
  }
  const end=await completion;
  if (end.code!==0) core.setFailed("Original scientific process returned "+JSON.stringify(end));
};
