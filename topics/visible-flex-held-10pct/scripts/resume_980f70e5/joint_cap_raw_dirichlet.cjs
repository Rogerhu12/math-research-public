"use strict";
function floatHex(x){
 if(x===0)return "0x0.0p+0";
 const v=new DataView(new ArrayBuffer(8));v.setFloat64(0,Math.abs(x));let b=v.getBigUint64(0),e=Number((b>>52n)&2047n),m=(b&((1n<<52n)-1n)).toString(16).padStart(13,"0");
 return (x<0?"-":"")+"0x"+(e?"1":"0")+"."+m+"p"+(e>=1023?"+":"")+(e?e-1023:-1022);
}
function changedRaw(raw,steps,hex){
 const v={...raw,z_even_cos_hex:raw.z_even_cos_hex.slice()};
 for(const [mode,step]of steps){let j=raw.even.indexOf(mode);if(j<0)throw Error("Missing raw index "+mode);v.z_even_cos_hex[j]=floatHex(hex(v.z_even_cos_hex[j])+step);}
 return v;
}
function changedPlanar(raw,steps,hex){
 const ans={...raw,x_odd_cos_hex:raw.x_odd_cos_hex.slice(),y_odd_sin_hex:raw.y_odd_sin_hex.slice()};
 const x=new Map(),y=new Map();
 for(const [m,p] of steps)for(const [k,a,b] of [[m-1,.5,-.5],[m+1,.5,.5]]){
    x.set(k,(x.get(k)||0)+a*p);y.set(k,(y.get(k)||0)+b*p);
 }
 for(const [j,k] of raw.odd.entries()){
    if(x.has(k))ans.x_odd_cos_hex[j]=floatHex(hex(raw.x_odd_cos_hex[j])+x.get(k));
    if(y.has(k))ans.y_odd_sin_hex[j]=floatHex(hex(raw.y_odd_sin_hex[j])+y.get(k));
 }
 return ans;
}
function run(raw,geo,control){
 const {hex,solve}=require("./raw100_inward_height.cjs");
 const {dirichlet}=require("./keep_positive_cap_dirichlet.cjs");
 const {inner}=require("./keep_extended_taylor_port.cjs");
 const polar=control.polar_delta_hex.map(hex),kernel=inner(polar,true);
 if(!kernel.pass)throw Error("The actual marked inner kernel exceeds the target budget");
 let changed=changedRaw(raw,control.z_delta_hex.map(([k,h])=>[k,hex(h)]),hex);
 changed=changedPlanar(changed,(control.planar_delta_hex||[]).map(([k,h])=>[k,hex(h)]),hex);
 const words=(z,k)=>z.z_even_cos_hex[z.even.indexOf(k)];
 for(const [k,w] of control.z_final_hex)if(words(changed,k)!==w)throw Error("Mismatch in actual common raw mode "+k);
 const port=inner(polar),records=[];
 for(const level of control.levels){
    const [nr,nt,modes,maxOuter,step]=level;
    const right=solve(changed,geo,{nodes:1024,modes,step,stop:.2566,orders:Math.max(maxOuter,128)}).records.at(-1);
    const physical=dirichlet(changed,geo,port,right,{nr,nt,maxOuter});
    const rms=Math.hypot(...physical.inner.signed.map((v,j)=>v*(j?Math.SQRT1_2:1)),...physical.outer.signed.map((v,j)=>v*(j?Math.SQRT1_2:1)));
    records.push({level,physical,joint_two_end_rms:rms,outer_height:right.height,outer_slope:right.radial,outer_minimum_normal_z:right.minimum_normal_z});
 }
 return {base_raw:control.base_raw,unmarked_metric:control.unmarked_metric,marked_metric:control.marked_metric,kernel,records};
}
if(typeof module!=="undefined"&&require.main===module){
 const fs=require("node:fs"),crypto=require("node:crypto"),[raw,geom,ctl,out]=process.argv.slice(2),read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>crypto.createHash("sha256").update(fs.readFileSync(p)).digest("hex");
 const c=read(ctl);
 if(sha(raw)!=="9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7"||sha(raw)!==c.base_raw||sha(geom)!=="acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5")throw Error("Wrong primary curve or physical windows");
 const result=run(read(raw),read(geom),c);Object.assign(result,{source:sha(__filename),controls:sha(ctl),physical_windows:sha(geom),algorithm_sources:Object.fromEntries(["raw100_inward_height.cjs","keep_positive_cap_dirichlet.cjs","keep_extended_taylor_port.cjs","keep_macro_variable_anisotropy.cjs"].map(n=>[n,sha(require.resolve("./"+n))]))});
 fs.writeFileSync(out,JSON.stringify(result,null,2)+"\n");
}
if(typeof module!=="undefined")module.exports={run,changedRaw,changedPlanar,floatHex};
