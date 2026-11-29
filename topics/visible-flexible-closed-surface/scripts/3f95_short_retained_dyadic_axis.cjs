'use strict';
// The finite R358 field, evaluated at the retained native knot and both D3 mirror axes.
function exactAxis(bytes,negative){
 const v=new DataView(bytes.buffer,bytes.byteOffset,bytes.byteLength),one=1n<<1074n;
 function dyad(i){const bits=v.getBigUint64(8*i,true),q=(bits>>52n)&2047n,s=bits>>63n?-1n:1n,m=bits&0xfffffffffffffn;
  if(q===2047n)throw Error('nonfinite source');return s*(q===0n?m:((1n<<52n)+m)<<(q-1n))}
 let R=0n,Z=one;for(let k=0;k<961;k++){const sign=negative&&(k%2)?-1n:1n;R+=sign*dyad(3*961+k);Z+=sign*dyad(5*961+k)}
 const a=R*R+Z*Z-one*one,d=one*one,Q=10n**25n,l=a*Q/d-(a<0n&&a*Q%d!==0n?1n:0n);
 return {angle:negative?'pi/3':'0',units:'1e-25',lower:String(l),upper:String(l+1n),positive:a>0n,above_9_16e_10:a*10n**12n>916n*d};
}
function main(){
 const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
 const sha=x=>crypto.createHash('sha256').update(x).digest('hex'),file=process.argv[2],raw=fs.readFileSync(file),m=JSON.parse(raw),
  all=fs.readFileSync(path.join(path.dirname(file),m.payload_file)),want='5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90';
 if(sha(raw)!=='7953a3b79fa2f372e34bb7fca033b4b7aaebe7fb72b235f1c3cd17861673531e'||sha(all)!==want||m.payload_sha256!==want||
  String(m.shape)!=='385,3,3,961'||all.length!==385*9*961*8)throw Error('different input');
 const j=m.s.indexOf(.7270937500000001);if(j<0||m.s[j+1]!==.732||j!==m.s.lastIndexOf(.7270937500000001))throw Error('different exact physical knot');
 const row=all.subarray(j*9*961*8,(j+1)*9*961*8),a=[false,true].map(x=>exactAxis(row,x));
 if(sha(row)!=='4777fcd87dc6defd0be22454d9273b056ac42f61760e20f9414ad684b6f7fa26'||!a[1].above_9_16e_10)throw Error('dyadic witness failed');
 console.log(JSON.stringify({field:want,knot:j,s:m.s[j],operand:'E−1',full_row_sha256:sha(row),coefficient_binary64:true,axes:a}));
}
if(typeof module!=='undefined')module.exports={exactAxis};
if(typeof require!=='undefined'&&require.main===module)main();