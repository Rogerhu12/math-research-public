async function publishBatch({title,files}){
 const decode=eval("("+load("decodeGitHubBodySource")+")"),repo="Rogerhu12/math-research-public";
 const byteLength=s=>unescape(encodeURIComponent(s)).length;
 const rules=[["README.md","b9484a599d60e395cafa7258690df32bca330fc2"],["topics/visible-flex-new-mechanism/README.md","54ea7190110fd3437ef032ea4d51363d401ac264"]];
 async function read(path,ref,optional=false){
  for(let retry=0;retry<4;retry++)try{return decode(await tools.mcp__codex_apps__github_fetch_file({repository_full_name:repo,path,ref}));}
  catch(e){if(optional&&/404|not found/i.test(String(e)))return null;
   if(retry<3&&/RemoteProtocolError|disconnected|timeout|timed? ?out|502|503|504/i.test(String(e))){await new Promise(r=>setTimeout(r,1000*(retry+1)));continue;}throw e;}
 }
 for(let attempt=0;attempt<10;attempt++){
  const envelope=decode(await tools.mcp__codex_apps__github_fetch({url:"https://api.github.com/repos/"+repo+"/branches/main"}));
  const branch=typeof envelope.content==="string"?JSON.parse(envelope.content):envelope;
  const head=branch.commit?.sha,base=branch.commit?.commit?.tree?.sha;
  if(!/^[a-f0-9]{40}$/.test(head||"")||!/^[a-f0-9]{40}$/.test(base||""))throw Error("Actual branch head/tree missing");
  const reads=await Promise.allSettled([...rules.map(([p])=>read(p,head)),...files.map(f=>read(f.path,head,true))]);
  for(const q of reads)if(q.status==="rejected")throw q.reason;
  for(let i=0;i<rules.length;i++)if(reads[i].value.sha!==rules[i][1])throw Error("README changed; inspect exact diff: "+rules[i][0]+" "+reads[i].value.sha);
  const changed=[];
  for(let i=0;i<files.length;i++){
   const f=files[i],old=reads[rules.length+i].value;
   if(f.expected_blob&&old?.sha!==f.expected_blob)throw Error("Pinned old source changed: "+f.path);
   const content=f.edit?f.edit(old?.content||""):f.content;
   if(typeof content!=="string")throw Error("Missing UTF8 text");
   const bytes=byteLength(content),limit=f.path.endsWith("/HANDOFF.md")?10000:f.path.endsWith("/open.md")?30000:100000;
   if(bytes>=limit||/github_pat_[A-Za-z0-9_]+/.test(content))throw Error("Size or secret gate: "+f.path+" "+bytes);
   if(old?.content!==content)changed.push({path:f.path,content,bytes});
  }
  if(!changed.length)return {already_current:true,head};
  const tree=decode(await tools.mcp__codex_apps__github_create_tree({repository_full_name:repo,base_tree_sha:base,tree_elements:changed.map(f=>({path:f.path,mode:"100644",type:"blob",content:f.content}))}));
  const ts=tree.sha??tree.tree_sha;if(!/^[a-f0-9]{40}$/.test(ts||""))throw Error("Created tree SHA missing");
  const commit=decode(await tools.mcp__codex_apps__github_create_commit({repository_full_name:repo,parent_sha:head,tree_sha:ts,message:title}));
  const sha=commit.sha??commit.commit_sha;if(!/^[a-f0-9]{40}$/.test(sha||""))throw Error("Created commit SHA missing");
  try{
   const moved=decode(await tools.mcp__codex_apps__github_update_ref({repository_full_name:repo,branch_name:"main",expected_sha:head,sha,force:false}));
   const ms=moved.object?.sha??moved.sha??moved.commit_sha;
   if(ms&&ms!==sha)throw Error("Unexpected ref response");
   const result={commit:sha,parent:head,tree:ts,attempt,files:changed.map(f=>({path:f.path,bytes:f.bytes,blob:(tree.tree??[]).find(t=>t.path===f.path)?.sha??null})),ref_result:moved};
   store("LastBatchPublication",result);return result;
  }catch(e){if(/409|422|mismatch|expected|lease|not a fast|non.fast/i.test(String(e)))continue;throw e;}
 }
 throw Error("Ten fresh-head fast-forward CAS attempts conflicted; retain content and retry");
}
