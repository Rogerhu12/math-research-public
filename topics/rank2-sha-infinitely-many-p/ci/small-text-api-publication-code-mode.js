// Administrative small-text publication helper for functions.exec code mode.
// No mathematical computation; no credentials. Read and update execution notes before reuse.
// It checks both repositories' README blobs and QUEUE, preserves prior files, and never force-writes a changed file.
store("api_write_small_fn", (async function(e,message){
 const repo="Rogerhu12/math-research-public";
 for(let attempt=0;attempt<8;attempt++){
  const q=await tools.mcp__codex_apps__github_fetch_file({repository_full_name:repo,path:e.path,ref:"main"});
  let current;
  if(!q.isError&&q.structuredContent?.sha)current=q.structuredContent;
  else if(q.structuredContent?.error_code!=="NOT_FOUND")throw Error("Read blocked "+e.path+" "+JSON.stringify(q));
  if(current?.content===e.content)return{already_exact:true,content_sha:current.sha};
  if(current&&!e.old_sha)throw Error("Unexpected existing different file "+e.path);
  if(current&&current.sha!==e.old_sha)throw Error("Concurrent file change "+e.path+" "+current.sha);
  if(!current&&e.old_sha)throw Error("Expected old file missing "+e.path);
  const args={repository_full_name:repo,branch:"main",path:e.path,content:e.content,message};
  const r=current?await tools.mcp__codex_apps__github_update_file({...args,sha:current.sha}):await tools.mcp__codex_apps__github_create_file(args);
  if(!r.isError&&r.structuredContent?.commit_sha)return r.structuredContent;
  const msg=JSON.stringify(r);
  if(/rate limit|FORBIDDEN|403|permission/i.test(msg))throw Error("Write blocked "+e.path+" "+msg);
  if(!/CONFLICT|409|Internal error|UNKNOWN|timeout/i.test(msg))throw Error("Write failed "+e.path+" "+msg);
  store("last_publication_retry",{path:e.path,attempt,error:r});
  if(attempt<7)await new Promise(resolve=>setTimeout(resolve,Math.min(500*(attempt+1),3000)));
 }
 throw Error("Write retry exhausted "+e.path);
}).toString());
store("api_publish_small_fn", (async function(m){
 const repo="Rogerhu12/math-research-public",priv="Rogerhu12/math-research",base="topics/rank2-sha-infinitely-many-p",index=base+"/notes/PROOF-INDEX-R1051-R1100-CONTINUATION-5.md";
 const bytes=s=>encodeURIComponent(s).replace(/%[A-F\d]{2}/gi,"_").length;
 const heads=await Promise.allSettled([repo,priv].map(repository=>tools.mcp__codex_apps__github_fetch({url:"https://api.github.com/repos/"+repository+"/git/ref/heads/main"})));
 const head=[];
 for(let i=0;i<heads.length;i++){const r=heads[i];if(r.status!=="fulfilled"||r.value.isError)throw Error("head blocked "+i);head.push(JSON.parse(r.value.structuredContent.content).object.sha);}
 const keys=[["h",repo,base+"/HANDOFF.md"],["log",repo,base+"/log.md"],["results",repo,base+"/results.md"],["open",repo,base+"/open.md"],["index",repo,index],["pr",repo,"README.md"],["pt",repo,base+"/README.md"],["qr",priv,"README.md"],["qt",priv,base+"/README.md"],["queue",priv,"QUEUE.md"]];
 const reads=await Promise.allSettled(keys.map(async([key,r,path])=>{
   let x;
   for(let i=0;i<3;i++){
    x=await tools.mcp__codex_apps__github_fetch_file({repository_full_name:r,path,ref:head[r===repo?0:1]});
    if(!x.isError&&x.structuredContent?.sha)break;
    if(!/Internal error|UNKNOWN|timeout/i.test(JSON.stringify(x)))break;
    if(i<2)await new Promise(resolve=>setTimeout(resolve,500));
   }
   if(x.isError||!x.structuredContent?.sha)throw Error(key+" "+JSON.stringify(x));
   return{key,path,...x.structuredContent};
 }));
 const all={};for(let i=0;i<reads.length;i++){const r=reads[i];if(r.status!=="fulfilled")throw Error(keys[i][0]+" "+String(r.reason));all[r.value.key]=r.value;}
 const expected={pr:"7995ed481ede27c17bd5bc67b80604612403a328",pt:"2f3b3c9264fbba8189f85716e68f768830e921bc",qr:"ed9da425aff9f33396e31bb43abfdf086c20f3f7",qt:"452d0127a4c3879807d70550d3eafd46c8fac642"};
 for(const k of Object.keys(expected))if(all[k].sha!==expected[k]){store("changed_rule_"+k,all[k]);throw Error("README changed "+k+"; read and apply actual diff before writes");}
 const rows=all.queue.content.split("\n").filter(s=>s.includes("`"+base+"`"));
 if(rows.length!==1||!rows[0].includes("进行中（Astra-rank2-Sha-0b097461-20261127 / 2026-11-27）"))throw Error("QUEUE assignment conflict");
 const now=(await tools.clock__curr_time({})).current_time;
 const archive="HANDOFF-before-api-"+m.id+"-20261201.md";
 let h=all.h.content.split("## 本轮已核并逐条发表")[0].trimEnd();
 h=h.replace(/\[此前完整交接与已推结论\]\([^)]+\)，逐字正常归档并保全部旧读点与档链。/g,"[此前完整交接与已推结论]("+archive+")，逐字正常归档并保全部旧读点与档链。");
 const execution="执行端20:51中断，23:18/23:19仍无环境。23:12:44 API限额403，退避至23:18:29恢复；23:19临时运行时重置，已核321未写、H仍320后恢复。最新真pull尝试私22:40:06、公22:44:27均无回执。本次四README按API公"+head[0]+"、私"+head[1]+"核未变，QUEUE保持；API不计pull。恢复先查/dev/shm/rank2-native-20261201-2042两库及旧70050发表进程，勿重复282。22:58:45公开15 runs未完jobs38（账户下界），禁新CI。旧记录保档。";
 h=h.replace(/(## 执行与恢复\n\n)[\s\S]*?(?=## 最后成功真实拉取)/,"$1"+execution+"\n\n");
 h+="\n\n## 本轮已核并逐条发表\n\n"+m.handoff_summary+" 依根8/17在执行端中断时以Contents小文本发表；本次不计终端pull/push。\n";
 if(m.handoff_replace)for(const x of m.handoff_replace){if(!h.includes(x.old))throw Error("H replacement missing");h=h.replace(x.old,x.new);}
 if(bytes(h)>=10000)throw Error("H too large "+bytes(h));
 const entries=[...m.files,{path:base+"/"+archive,content:all.h.content},{path:base+"/HANDOFF.md",content:h,old_sha:all.h.sha}];
 for(const [path,txt] of Object.entries(m.append||{})){
  const old=Object.values(all).find(x=>x.path===path);if(!old)throw Error("Unknown append "+path);
  let prior=old.content;
  if(path===base+"/open.md"&&bytes(prior+"\n\n"+txt)>=29000){
   const name="OPEN-before-api-"+m.id+"-20261201.md";
   entries.push({path:base+"/"+name,content:prior});
   if(!prior.includes("## 本卷新结论"))throw Error("Missing open archive heading");
   prior=prior.split("## 本卷新结论")[0].trimEnd()+"\n\n[此前完整未闭门及本卷新结论]("+name+")，逐字正常归档；旧未闭问题不作已解。\n\n## 本卷新结论\n";
  }
  if((path===base+"/results.md"||path===index)&&bytes(prior+"\n\n"+txt)>=97000){
   const slash=path.lastIndexOf("/"),stem=path.slice(slash+1,-3),name=stem+"-before-api-"+m.id+"-20261201.md";
   entries.push({path:path.slice(0,slash+1)+name,content:prior});
   prior=(path===index?"# R1051–R1100 证明续索引":"# 已证结论")+"\n\n[此前完整记录]("+name+")，逐字正常分卷，保全部证明链接。\n";
  }
  entries.push({path,content:prior.includes(txt)?prior:prior.trimEnd()+"\n\n"+txt+"\n",old_sha:old.sha});
 }
 let priorLog=all.log.content;
 if(bytes(priorLog)>=96000){const name="log-before-api-"+m.id+"-20261201.md";entries.push({path:base+"/"+name,content:priorLog});priorLog="# 研究日志\n\n[此前完整日志]("+name+")，逐字正常分卷。\n";}
 const log=priorLog.trimEnd()+"\n\n- "+now+"｜Astra-rank2-Sha-0b097461-20261127："+m.log+" 本条依根8/17在执行端中断时以Contents小文本发表，不冒称终端push；四README按明确两库提交API复核未变，QUEUE保持，最后真实pull读点保H。主目标未完成，继续。\n";
 entries.push({path:base+"/log.md",content:log,old_sha:all.log.sha});
 for(const e of entries)if(bytes(e.content)>=100000)throw Error("File too large "+e.path);
 store("api_entries_"+m.id,entries);store("api_preflight_"+m.id,{...all,heads:head,utc:now});store("api_manifest_"+m.id,m);
 text({preflight:m.id,utc:now,heads:head,sizes:entries.map(e=>({path:e.path,bytes:bytes(e.content)}))});
 const w=eval("("+load("api_write_small_fn")+")");const receipts=[];
 for(const e of entries){const result=await w(e,m.message);receipts.push({path:e.path,result});store("api_receipts_"+m.id,receipts);text({written:e.path,result});}
 return receipts;
}).toString());
store("current_proof_index", "topics/rank2-sha-infinitely-many-p/notes/PROOF-INDEX-R1051-R1100-CONTINUATION-5.md");
