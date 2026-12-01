'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),Module=require('node:module');
const kernel='3f95_short_waist_d2_marked_meridian_size_and_material.cjs';
const blob='a01beab55325692a9483a1757f26d813ae820f1d';
function optimized(source) {
 const first=source.indexOf('function up('),last=source.indexOf('const down=');
 if(first<0||last<=first)throw Error('directed arithmetic kernel signature changed');
 return source.slice(0,first)+"const value = new Float64Array(1), words = new Uint32Array(value.buffer);\nvalue[0]=1;\nconst hi=words[0]===0?1:0, lo=1-hi;\nfunction up(x) {\n if(!Number.isFinite(x))throw Error('nonfinite diameter term');\n if(x===0)return Number.MIN_VALUE;\n value[0]=x;\n const a=words[lo];\n if(x>0){words[lo]=a+1;if(a===0xffffffff)words[hi]++;}\n else{words[lo]=a-1;if(a===0)words[hi]--;}\n return value[0];\n}\n"+source.slice(last);
}
function install(){
 const name=require.resolve('./'+kernel),raw=fs.readFileSync(name);
 const digest=crypto.createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex');
 if(digest!==blob||require.cache[name])throw Error('load the frozen binary64 kernel before all scientific modules');
 const m=new Module(name,module);m.filename=name;m.paths=module.paths;
 m._compile(optimized(raw.toString('utf8')),name);m.loaded=true;require.cache[name]=m;
 return m.exports;
}
function fixture(){
 const raw=fs.readFileSync(path.join(__dirname,kernel),'utf8'),m={exports:{}};
 Function('module','require',raw)(m,require);
 const old=m.exports.interval,fast=install().interval,bits=new DataView(new ArrayBuffer(8));
 let count=0,seed=0x12345678;
 for(const sign of [0,1])for(let exponent=0;exponent<2047;exponent++){
   for(const mantissa of [0,1,0x7ffff,0xfffff]){
     seed=(Math.imul(1664525,seed)+1013904223)>>>0;
     for(const low of [0,1,0x7fffffff,0xffffffff,seed]){
       bits.setUint32(0,sign*0x80000000+exponent*0x100000+mantissa);bits.setUint32(4,low);
       const x=bits.getFloat64(0);
       if(!Object.is(old.up(x),fast.up(x))||!Object.is(old.down(x),fast.down(x)))throw Error('directed endpoint mismatch');
       count+=2;
     }
   }
 }
 const a=old.trig(1536),b=fast.trig(1536);
 for(let k=0;k<1536;k++)for(let i=0;i<2;i++)for(let j=0;j<2;j++)if(!Object.is(a[k][i][j],b[k][i][j]))throw Error('angular enclosure mismatch');
 return {raw_blob:blob,endpoint_comparisons:count,angular_endpoints:6144};
}
module.exports={install,optimized,fixture};
if(require.main===module)console.log(JSON.stringify(fixture()));
else if(process.env.R395_WORD_ROUNDING==='1')install();
