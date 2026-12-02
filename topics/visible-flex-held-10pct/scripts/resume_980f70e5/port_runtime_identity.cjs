"use strict";
const fs=require("node:fs"),path=require("node:path");
const {install}=require("./joint_cap_extended_dirichlet.cjs");
function makeSource(complete){
 const d=__dirname,read=n=>JSON.parse(fs.readFileSync(path.join(d,n)));
 const old=read("parameters/keep-shared-cap/raw-100.json"),geo=read("parameters/null-original-returns/keep/annulus-final.json"),ctrl=read("parameters/keep-joint-polar-edge/joint-16.json");
 const raw=install(old,ctrl),src=fs.readFileSync(path.join(d,"raw100_inward_height.cjs"),"utf8");
 const marker="  const rhs=(r,z)=>{";
 if(src.split(marker).length!==2)throw Error("Unexpected source for initial Frenet probe");
 const probe=src.replace(marker,"  if(options.initialProbe) return {mu,speed,theta,y,c};\n"+marker);
 const data=JSON.stringify({raw,geo}),opt=JSON.stringify({nodes:1024,modes:224,step:.000035,stop:.2566,orders:192});
 return "const data="+data+",options="+opt+",scientificSource="+JSON.stringify(probe)+";"+
   SCIENCE+
   "const run=(settings)=>new Function('module','require','raw','geo','opts',scientificSource+';return solve(raw,geo,opts);')({},{},data.raw,data.geo,settings);"+
   "const f=run({...options,initialProbe:true}),output={math:fingerprint(),physics:[f.speed,f.c,f.theta,f.y,[f.mu]].map(a=>hash(words(a)))};"+
   "output.math_match=output.math.map((s,i)=>s===EXPECTED.math[i]);output.physics_match=output.physics.map((s,i)=>s===EXPECTED.physics[i]);"+
   "if("+JSON.stringify(complete)+"&&output.math_match.every(Boolean)&&output.physics_match.every(Boolean)){const end=run(options).records.at(-1);output.original_edge=hash(words([...end.height,...end.radial]));output.full_edge_match=output.original_edge==='9a056191c89e1046e28203eb60cd13b39966a81eaf213bac671a799761959178';}"+
   "return output;";
}
const SCIENCE="function words(vals){let b=new Uint8Array(8*vals.length),d=new DataView(b.buffer);for(let i=0;i<vals.length;i++)d.setFloat64(8*i,vals[i],true);return b;}function ascii(s){return Uint8Array.from(s,c=>c.charCodeAt(0));}function hash(bytes){const K=new Uint32Array(64),H=new Uint32Array(8);let cc=0;for(let n=2;cc<64;n++){let isprime=true;for(let k=2;k*k<=n;k++)if(n%k===0){isprime=false;break;}if(!isprime)continue;if(cc<8)H[cc]=(Math.sqrt(n)%1)*2**32;K[cc++]=(Math.cbrt(n)%1)*2**32;}const R=(x,n)=>(x>>>n)|(x<<(32-n)),L=bytes.length,blocks=Math.ceil((L+9)/64),B=new Uint8Array(64*blocks),V=new DataView(B.buffer);B.set(bytes);B[L]=128;V.setBigUint64(B.length-8,BigInt(L)*8n);const w=new Uint32Array(64);for(let k=0;k<B.length;k+=64){for(let j=0;j<16;j++)w[j]=V.getUint32(k+4*j);for(let j=16;j<64;j++){let a=w[j-15],b=w[j-2];w[j]=(R(a,7)^R(a,18)^(a>>>3))+w[j-16]+(R(b,17)^R(b,19)^(b>>>10))+w[j-7];}let [a,b,c,d,e,f,g,h]=H;for(let j=0;j<64;j++){let t=(h+(R(e,6)^R(e,11)^R(e,25))+((e&f)^(~e&g))+K[j]+w[j])>>>0,q=((R(a,2)^R(a,13)^R(a,22))+((a&b)^(a&c)^(b&c)))>>>0;h=g;g=f;f=e;e=(d+t)>>>0;d=c;c=b;b=a;a=(t+q)>>>0;}[a,b,c,d,e,f,g,h].forEach((v,i)=>H[i]+=v);}return Array.from(H,x=>x.toString(16).padStart(8,'0')).join('');}function fingerprint(){\n const a=[],b=[],c=[],d=[],e=[],f=[],g=[];\n for(let j=1;j<=2048;j++){\n   const t=(2*Math.PI*j/1024)*(1+(j%175)),x=(j-1000)/329,z=1.1+j*.001122334455667788;\n   a.push(Math.sin(t),Math.cos(t));b.push(Math.exp(x));c.push(Math.log(z));d.push(Math.hypot(x,z,1.127+j*.0001357913));e.push(z**1.5);f.push(Math.atan2(x,z));g.push(Math.sqrt(z));\n }\n return [a,b,c,d,e,f,g].map(x=>hash(words(x)));\n}const EXPECTED={\"math\":[\"6140d5827418e1a4a5ff7b608170b4104d94cd64c46a5e58f9ef0e580429deb2\",\"0712102fc75c0c52b2facbadcc9dffd07dd96bc4bd2748b265ca41bfeb750251\",\"2a7eb02358e9bc2aa699517264a5d1bb1506c8161c0008f14760457c2188ecb5\",\"e3b40c261bb93be72f96fbb6eb951fb9b10cab7d899f9369c99920e9abc46384\",\"56a7cd3e654555ec052acfbea5f6f5fe7b438d28d22f8a0f8e804a2b73e11d57\",\"9606a387bd95139ffa375b62ed175c0d14ae938b41670d7fcf3b4f7a8a8b4344\",\"24bf6b2e21be0cb90c7a30a1bb449ceebf8a1f9dd3b50e9d2730c7f22a69254a\"],\"physics\":[\"e28ae226dc824d05319ebee2d82f28890cc042426c9e80173e29eca0c7101190\",\"8c1d9457c75425dcc098ed256eb927d124dd6a8b8888bff4925ac68d58cc3057\",\"4b44fcf2664d923e6e92e0d15db11c08e33915a06baa4f8401d2708dde83c494\",\"77e72549062322da7662c7398a2818eeddad2a9a377982215e94baf64fcd24e0\",\"dc49e81f5dbb19ccf7a54d8e00163973858dcd75ef4a9b6bb8996b5220d5b216\"]};";
if(require.main===module){
 const [mode,target,flag]=process.argv.slice(2),source=makeSource(mode==="full"||flag==="full");
 if(mode==="html"){
   const encoded=JSON.stringify(source).replace(/</g,"\\u003c");
   const body="<!doctype html><meta charset=utf-8><pre id=out></pre><script>try{const z=(new Function("+encoded+"))();document.getElementById('out').textContent=JSON.stringify({runtime:navigator.userAgent,...z});}catch(e){document.getElementById('out').textContent=JSON.stringify({error:String(e)});}</script>";
   fs.writeFileSync(target,body);
 }else{
   const z=(new Function(source))();
   console.log(JSON.stringify({runtime:process.version,v8:process.versions.v8,flags:process.execArgv,...z}));
 }
}
