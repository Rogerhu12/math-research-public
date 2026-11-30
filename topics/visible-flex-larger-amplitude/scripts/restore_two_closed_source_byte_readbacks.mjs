// Restore a completed historical administrative byte comparison, including its original publication layout.
import fs from 'node:fs';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';
const [file,layout] = process.argv.slice(2);
const document = JSON.parse(fs.readFileSync(file,'utf8'));
const shared = document.source_byte_checks;
if (shared.format !== 'closed-readback-source-byte-comparisons-v1') throw new Error('Unknown source table');
const git = (...args) => execFileSync('git',args);
const sha = b => crypto.createHash('sha256').update(b).digest('hex');
const oid = b => crypto.createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');
const proof = (b,id) => {
  if (b.length!==id.bytes || sha(b)!==id.sha256 || oid(b)!==id.git_blob_sha) throw new Error('Whole byte identity differs');
};
const ref=shared.source;
if (git('rev-parse',ref.commit+':'+ref.path).toString().trim()!==ref.git_blob_sha ||
    ref.bytes>=100000 || Number(git('cat-file','-s',ref.git_blob_sha))!==ref.bytes) throw new Error('Historical source differs');
const bytes=git('cat-file','blob',ref.git_blob_sha);
proof(bytes,ref);
const source=JSON.parse(bytes);
if (shared.kind==='dispatch-crosswalk') {
  document.source_byte_checks=source.files.map(({bytes,name,sha256})=>({actual_dispatch_receipt_matches:true,bytes,name,sha256}));
} else if (shared.kind==='source-by-name') {
  document.source_byte_checks=Object.fromEntries(shared.entries.map(entry=>{
    if (Array.isArray(entry)) return entry;
    const {name,sha256,bytes}=source.verified_sources[entry];
    return [name,{expected_sha256:sha256,actual_sha256:sha256,bytes,matches:true}];
  }));
} else throw new Error('Unknown comparison layout');
const compact=Buffer.from(JSON.stringify(document)+'\n');
const published=Buffer.from(JSON.stringify(document,null,2)+'\n');
proof(compact,shared.compact);
proof(published,shared.as_published);
if (layout && layout!=='--as-published') throw new Error('Use --as-published for the first printed version');
process.stdout.write(layout ? published : compact);
