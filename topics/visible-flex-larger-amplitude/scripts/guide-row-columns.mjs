// Fixed row layouts and complete numeric columns for the R771 and R774 historical guide reports.
export function guideRowCodec() {
const tok=/\s+|"(?:\\(?:["\\/bfnrt]|u[0-9a-fA-F]{4})|[^"\\\x00-\x1F])*"|-?(?:0|[1-9]\d*)(?:\.\d+)?(?:[eE][+-]?\d+)?|true|false|null|[\[\]{},:]/gy;
function parse(s){
    let i=0;
    function take(){tok.lastIndex=i;const m=tok.exec(s);if(!m||m.index!==i)throw Error('token at '+i);i=tok.lastIndex;return /^\s/.test(m[0])?take():m[0]}
    function value(first){let t=first===undefined?take():first;
        if(t==='{'){let obj={kind:'object',children:[]},k=take();if(k==='}')return obj;
          while(true){if(k[0]!=='"'||take()!==':')throw Error('key');obj.children.push([k,value()]);let e=take();if(e==='}')return obj;if(e!==',')throw Error('comma');k=take()}}
        if(t==='['){let arr={kind:'array',children:[]},k=take();if(k===']')return arr;while(true){arr.children.push(value(k));let e=take();if(e===']')return arr;if(e!==',')throw Error('comma');k=take()}}
        if(/[{}\[\],:]/.test(t[0]))throw Error('scalar');return {kind:'scalar',t};
    }let n=value();if(s.slice(i).trim().length)throw Error('trailing byte');return n;
}
const scalar=t=>({kind:'scalar',t}),ary=children=>({kind:'array',children}),obj=children=>({kind:'object',children:children.map(([k,v])=>[JSON.stringify(k),v])});
function render(n){if(n.kind==='scalar')return n.t;if(n.kind==='array')return '['+n.children.map(render).join(',')+']';return '{'+n.children.map(([k,v])=>k+':'+render(v)).join(',')+'}'}
function number(n){const x=Number(n.t);if(!Number.isSafeInteger(x)||x<0)throw Error('bad index');return x}
const id=x=>scalar(String(x)),members=n=>Object.fromEntries(n.children.map(([k,v])=>[JSON.parse(k),v]));
function encode(s){
 let top=parse(s);if(render(top)+'\n'!==s)throw Error('source must be exact compact JSON + LF');const row=top.children.find(([k])=>k==='"rows"');const vals=row[1].children;
 const sigmap=new Map(),vectors=[];
 function trans(nodes){const n=nodes[0];if(nodes.some(z=>z.kind!==n.kind))throw Error('mixed slot');
   if(n.kind==='object'){if(nodes.some(z=>JSON.stringify(z.children.map(x=>x[0]))!==JSON.stringify(n.children.map(x=>x[0]))))throw Error('key layout');return {kind:'object',children:n.children.map(([k],i)=>[k,trans(nodes.map(z=>z.children[i][1]))])}}
   if(n.kind==='array'){if(nodes.some(z=>z.children.length!==n.children.length))throw Error('array layout');return ary(n.children.map((_,i)=>trans(nodes.map(z=>z.children[i]))))}
   const values=nodes.map(z=>z.t),key=JSON.stringify(values);
   if(sigmap.has(key))return id(sigmap.get(key));const ix=vectors.length;sigmap.set(key,ix);const unique=[...new Set(values)];
   if(unique.length===1)vectors.push(obj([['constant',nodes[0]]]));
   else{const vector=ary(nodes),dict=obj([['distinct_values',ary(unique.map(scalar))],['value_indexes',ary(values.map(v=>id(unique.indexOf(v))))]]);
        vectors.push(render(dict).length<render(vector).length?dict:vector)}
   return id(ix);
 }
 const layout=trans(vals);
 row[1]=obj([['schema',scalar('"exact-json-row-columns-v1"')],['row_count',id(vals.length)],['row_layout',layout],['columns',ary(vectors)]]);
 return render(top)+'\n';
}
function decode(s){const top=parse(s),row=top.children.find(([k])=>k==='"rows"'),d=members(row[1]);if(d.schema.t!=='"exact-json-row-columns-v1"')throw Error('schema');const count=number(d.row_count),cols=d.columns.children.map(v=>{
   if(v.kind==='array'){if(v.children.length!==count)throw Error('col width');return v.children}
   const map=members(v);if(map.constant!==undefined)return Array(count).fill(map.constant);
   const a=map.distinct_values.children,b=map.value_indexes.children;if(b.length!==count)throw Error('index width');return b.map(i=>{let j=number(i);if(j>=a.length)throw Error('index');return a[j]})
 });
 function recover(layout,i){if(layout.kind==='scalar'){const j=number(layout);if(j>=cols.length)throw Error('column');return cols[j][i]}if(layout.kind==='array')return ary(layout.children.map(v=>recover(v,i)));return {kind:'object',children:layout.children.map(([k,v])=>[k,recover(v,i)])}}
 row[1]=ary(Array.from({length:count},(_,i)=>recover(d.row_layout,i)));return render(top)+'\n';
}
return {parse,render,encode,decode}
}

import { readFileSync, writeFileSync } from "node:fs";
import { resolve } from "node:path";
import { createHash } from "node:crypto";
import { pathToFileURL } from "node:url";

// All scientific strings, keys and number spellings are emitted from their
// original lexical tokens. Only the nonnegative row/column indexes are cast.
function runCLI(args) {
  const [mode, input, output, expectedOriginalDigest] = args;
  if (!["encode", "decode"].includes(mode) || args.length !== 4 ||
      !/^[0-9a-f]{64}$/.test(expectedOriginalDigest)) {
    throw Error("usage: node guide-row-columns.mjs encode|decode INPUT OUTPUT|- EXPECTED_ORIGINAL_SHA256");
  }
  if (output !== "-" && resolve(input) === resolve(output)) {
    throw Error("choose a separate destination for this conversion");
  }
  const raw = readFileSync(input);
  const text = new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(raw);
  const codec = guideRowCodec();
  const original = mode === "encode" ? text : codec.decode(text);
  const encoded = mode === "encode" ? codec.encode(text) : text;
  const restored = codec.decode(encoded);
  const digest = createHash("sha256").update(restored, "utf8").digest("hex");
  if (original !== restored || digest !== expectedOriginalDigest ||
      !Buffer.from(text, "utf8").equals(raw)) {
    throw Error("the original bytes and supplied digest must match");
  }
  const value = mode === "encode" ? encoded : restored;
  if (output === "-") process.stdout.write(value);
  else writeFileSync(output, value, { flag: "wx" });
}
if (process.argv[1] && import.meta.url === pathToFileURL(resolve(process.argv[1])).href) {
  runCLI(process.argv.slice(2));
}
