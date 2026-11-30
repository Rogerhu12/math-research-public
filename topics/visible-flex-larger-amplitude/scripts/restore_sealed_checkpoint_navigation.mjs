// Restore the earlier complete navigation page for a sealed historical checkpoint.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';
const base='3c63aae11d4105ed1cb6f1df0638f3f252bad939';
const templates=[{"heading":"# 历史 HANDOFF 原文导航","path":"topics/visible-flex-larger-amplitude/notes/2026-11-12-HANDOFF-before-corrected-source.md","git":"79bcdb22faa9804c8ec0efb10529dbe81155310a","bytes":1164,"file":"2026-11-12-HANDOFF-before-corrected-source.md","commit":"8ef38046e8b04adc6da1093c0730e1fc8747c2c9","size":"9940","original_git":"5c63d489a55aa3a04431adc74c0cfe4540bbf41c","sha":"087ab05b776598b5e0462e87ecd7151b22a4069e96c1d6a9a8123e91564fdc42"},{"heading":"# 历史 open 完整记录入口","path":"topics/visible-flex-larger-amplitude/open-checkpoint-before-request79-publication-2026-11-15.md","git":"79591d5ddfb2bab4b40a94b96d8e37638c9c99f2","bytes":1783,"file":"open-checkpoint-before-request79-publication-2026-11-15.md","commit":"8812271350a322be655c783715399cab216a5c5e","size":"28616","original_git":"7e32ede95f89ad76cd2cd8a1edc93b6c4c00b651","sha":"79be0ec9c0a4f05cb1447314f52a18afa388dd3ed08a8e8c4a3630b776d72933"}];
const git=(...args)=>execFileSync('git',args);
const root=git('rev-parse','--show-toplevel').toString().trim();
const input=path.resolve(process.argv[2]),name=path.basename(input);
const rel=path.relative(root,input);
const compact=fs.readFileSync(input,'utf8');
const donor=templates.find(t=>compact.startsWith(t.heading+'\n'));
const id=compact.match(/原件 (\d+) B；Git \x60([0-9a-f]{40})\x60；SHA256 \x60([0-9a-f]{64})\x60/);
const link=compact.match(/https:\/\/github\.com\/Rogerhu12\/math-research-public\/blob\/([a-f0-9]{40})\//);
if(!donor||!id||!link||rel.startsWith('..'))throw Error('Missing historical navigation identity');
if(git('rev-parse',base+':'+donor.path).toString().trim()!==donor.git)throw Error('Historical template differs');
const original=git('cat-file','blob',donor.git);
if(original.length!==donor.bytes)throw Error('Incomplete historical template');
const expanded=original.toString().replaceAll(donor.file,name).replaceAll(donor.commit,link[1])
  .replaceAll(donor.original_git,id[2]).replaceAll(donor.sha,id[3]).replaceAll(donor.size,id[1]);
const bytes=Buffer.from(expanded);
const oid=crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
if(git('rev-parse',base+':'+rel).toString().trim()!==oid)throw Error('Complete previous navigation differs');
process.stdout.write(bytes);
