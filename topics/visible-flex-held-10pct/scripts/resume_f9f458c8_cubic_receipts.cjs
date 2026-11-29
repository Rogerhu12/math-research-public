"use strict";

const path = require("node:path");
const fs = require("node:fs");
const {spawn, spawnSync} = require("node:child_process");
const readline = require("node:readline");

module.exports = async function run(core, branch="G001") {
  if (!["G001","G012","mixed15"].includes(branch)) throw Error("Unknown continuation");
  const repaired=branch==="G012";
  const mixed=branch==="mixed15";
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
  const fields = path.join(temp, "slow36-cubic-bvp-fields");
  const rules = path.join(temp, "slow36-cubic-bvp-rules");
  const env = Object.fromEntries(Object.entries(process.env).filter(([name]) =>
    !/token|secret|password/i.test(name)));
  const args = ["--kill-after=30s", "315m", "python", "-u",
    path.join(repo, topic, "scripts/resume_f9f458c8_gauge_ci.py"),
    "--repo", repo, "--work", path.join(temp,mixed?"mixed15-physics":repaired?"slow36-repair-4904-physics":"slow36-cubic-bvp-physics"),
    "--save", fields, "--slow36",
    ...(mixed?["--mixed15-anchor",path.join(temp,"mixed15-accepted-original"),"--mixed15-source-head",env.MIXED15_SOURCE_HEAD]:repaired?["--accepted-pair",path.join(temp,"accepted-slow36-pair")]:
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
  const stopProgress=mixed?require("./resume_f9f458c8_mixed15_progress.cjs")
    .start(core,client,path.join(temp,"mixed15-physics"),fields):()=>{};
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
        if (record.first) {
          const anchor=path.join(fields,"first-accepted");
          const files=fs.readdirSync(anchor,{withFileTypes:true}).filter(f=>f.isFile()).map(f=>path.join(anchor,f.name));
          const full=await client.uploadArtifact("held10-"+branch+"-first-field-"+suffix,files,anchor,
            {retentionDays:3,compressionLevel:1});
          console.log(JSON.stringify({complete_first_anchor:full.id,bytes:full.size}));
        }
      } catch (error) {
        core.warning("Live upload failed for "+record.live_accepted+". The original return remains in the final artifact. "+error.message);
      }
    }
  } finally {
    clearInterval(timer);
    stopProgress();
  }
  const end=await completion;
  if (end.code!==0) core.setFailed("Original scientific process returned "+JSON.stringify(end));
};
