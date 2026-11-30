"use strict";
function run(cold=true){
 const model=require("./3f95_r262_spatial_tensor_priced_section.cjs"),tree=model.local(),text=tree.read("3f95_r262_spatial_tensor_geometry.cjs");
 if(tree.hash(text)!=="481fb84c9a4a4d17b9148a7de0121ecdb3b7385d8d0b5585173fe81aed68b21b")throw Error("different geometry source");
 let source=text.replace(" const up=m.n?m.number()+1e-15:0;if(binary(up).less(m))throw Error(\"failed upper conversion\");max.push(up);"," let up=m.number();while(binary(up).less(m)){const buf=new DataView(new ArrayBuffer(8));buf.setFloat64(0,up);buf.setBigUint64(0,buf.getBigUint64(0)+1n);up=buf.getFloat64(0);}max.push(up);").replaceAll(".000058","0.000069").replaceAll(".000014","0.000014").replaceAll("4cab5298da1e9baeffddae056c3c389557412d00c88c1911d32fb214eee84bb8",model.frozen);
 if(tree.hash(source)!=="0256d775ae7dceb51574e006966930cee789a55ff957116b43444f4098691f03")throw Error("different geometry specialization");
 function mounted(f){if(f!=="fs")return require(f);return {readFileSync(p,enc){return require("path").basename(p)==="3f95_r262_spatial_tensor_section.cjs"?tree.source:require("fs").readFileSync(p,enc);}};}
 return Function("module","require","__dirname",source+"\nreturn run;")({},mounted,__dirname)(cold);
}
module.exports={run};if(require.main===module)console.log(JSON.stringify(run()));