'use strict';
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const { spawnSync } = require('node:child_process');
const cfg = require('./inputs.json');
const stage = process.argv[2];
const root = process.argv[3];
const temp = process.env.RUNNER_TEMP;
if (!temp || !root) throw new Error('expected stage, frozen checkout and RUNNER_TEMP');
const code = path.join(temp,'sp-whole-disk-src');
const sha = raw => crypto.createHash('sha256').update(raw).digest('hex');
const git = raw => crypto.createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex');
function assertHash(raw, m) {
  if (raw.length !== m.bytes || sha(raw) !== m.sha256 || git(raw) !== m.oid) throw new Error('content verification failed '+m.oid);
}
async function loadPack(p) {
  const url='https://api.github.com/repos/'+cfg.repo+'/git/blobs/'+p.oid;
  const res=await fetch(url,{headers:{Accept:'application/vnd.github+json',Authorization:'Bearer '+process.env.GITHUB_TOKEN,'X-GitHub-Api-Version':'2022-11-28'}});
  if (!res.ok) throw new Error('GitHub source blob '+p.oid+' HTTP '+res.status);
  const encoded=await res.json();
  if(encoded.encoding!=='base64'||encoded.sha!==p.oid)throw new Error('unexpected source encoding or SHA');
  const raw=Buffer.from(encoded.content,'base64');assertHash(raw,p);
  const parsed=JSON.parse(raw);if(!parsed.files)throw new Error('missing source files');return parsed.files;
}
async function prepare(){
  fs.mkdirSync(code,{recursive:true});
  const packs=[];for(const p of cfg.packs)packs.push(await loadPack(p));
  for(const m of cfg.modules) {
    const file=m.file;
    if(/(^\/|(?:^|\/)\.\.(?:\/|$))/.test(file)||!file.endsWith('.js'))throw new Error('unexpected filename');
    const raw=m.pack==='main'?fs.readFileSync(path.join(root,cfg.source,file)):Buffer.from(packs[m.pack][file],'utf8');
    assertHash(raw,m);fs.mkdirSync(path.dirname(path.join(code,file)),{recursive:true});fs.writeFileSync(path.join(code,file),raw);
  }
  fs.copyFileSync(path.join(__dirname,'scientific.js'),path.join(code,'scientific.js'));
  const used = new Set(), edges=[];
  function walk(file){
    if(used.has(file))return;used.add(file);
    const src=fs.readFileSync(path.join(code,file),'utf8');for(const match of src.matchAll(/require\s*\(([^)]*)\)/g)){
      const name=/^\s*['"]([^'"]+)['"]\s*$/.exec(match[1]);
      if(!name)throw new Error('unresolved require '+file);
      if(!name[1].startsWith('.')){if(!cfg.builtin.includes(name[1]))throw new Error('unlisted builtin '+name[1]);continue;}
      let target=path.posix.normalize(path.posix.join(path.posix.dirname(file),name[1]));if(!target.endsWith('.js'))target+='.js';
      edges.push([file,target]);walk(target);
    }
  }
  for(const file of cfg.entries){walk(file);require(path.join(code,file));}
  if(edges.length!==cfg.requires || used.size!==cfg.modules.length||cfg.modules.some(m=>!used.has(m.file)))throw new Error('scientific closure mismatch');
  console.log(JSON.stringify({prepared:used.size,require_occurrences:edges.length,immutable_packs:cfg.packs.map(x=>x.oid),node:process.version}));
}
function science(route){
 const argv=route==='guard22'?['c2_tangent_fullcap_guard.js']:['scientific.js',route];
 const result=spawnSync(process.execPath,['--max-old-space-size=4096',...argv],{cwd:code,maxBuffer:32*1024*1024});
 if(result.error)throw result.error;const raw=result.stdout||Buffer.alloc(0);
 fs.writeFileSync(path.join(temp,'sp-whole-'+route+'.json'),raw);
 const receipt={route,argv,code:result.status,signal:result.signal,utc:new Date().toISOString(),size:raw.length,sha256:sha(raw)};
 if(result.status!==0){console.error(JSON.stringify(receipt));console.error((result.stderr||'').toString().slice(-6000));process.exitCode=result.status||1;return;}
 const body=JSON.parse(raw);if(route==='guard22'){receipt.result={iters:body.iters,opt:body.opt,calls:body.calls,history:body.hist,first:body.first,final:body.final,audits:body.audits};}
 else if(route==='fourth'){receipt.result={amps:body.amps,opt:body.opt,maxit:body.maxit,calls:body.calls,rows:body.rows};}
 else{const a=body.a;receipt.result={id:a.candidate.i,which:a.which,word:a.candidate.w,weak:a.r.weak,opt:a.r.opt,amps:a.r.amps,maxit:a.r.maxit,calls:a.r.calls,rows:a.r.rows,fine:body.fine};}
 console.log(JSON.stringify(receipt));
}
if(stage==='prepare')prepare().catch(e=>{console.error(e);process.exitCode=1;});
else if(['guard22','fourth','band69','band28'].includes(stage))science(stage);
else throw Error('unknown stage');
