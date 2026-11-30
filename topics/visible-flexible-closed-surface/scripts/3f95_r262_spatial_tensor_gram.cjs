"use strict";
// A full-domain bound to the original 48-phase metric for the same tensor child.
const metric="J=5.757e-6\nJu=8.248e-7\nL=1.001\nbprime=2*a*(.000177+u*5.705e-8)\ngamY=.0388*(bprime+L*a*T^2)\ngamZ=.0388*(bprime*a*T+L*T)\nshift=.0388*(pp*a*J+v*(J+2*u*Ju))\nnativeE=2*shift+shift^2+v*(gamY^2+gamZ^2)\nnativeF=p*a*J*shift\nerrE=nativeE+2*Xx+Xx^2+Yx^2+Zx^2\nerrF=nativeF+(1+Xx)*dx*R+Yx*R+Zx*z*R\ndeltaX=amp^2/2+rate*dist\ndeltaZ=amp+rate*(ell*Pz+hz)\nnewE=errE+2*((1+Xx)*deltaX+Zx*deltaZ)+deltaX^2+deltaZ^2\nnewF=errF+R*(dx*deltaX+z*deltaZ)\nnorm=(newE+newF)/(1-nativeE-nativeF)";
function run(cold=true){
 const fs=require("fs"),path=require("path"),crypto=require("crypto"),text=fs.readFileSync(path.join(__dirname,"3f95_r262_spatial_tensor_geometry.cjs"),"utf8");
 if(crypto.createHash("sha256").update(text).digest("hex")!=="481fb84c9a4a4d17b9148a7de0121ecdb3b7385d8d0b5585173fe81aed68b21b")throw Error("different whole physical field");
 let src=text;function one(a,b){if(src.split(a).length!==2)throw Error("tensor geometry loop");src=src.replace(a,b);}
 one("let extraNorm=0","let eps=0,errE=0,errF=0,peak=null,extraNorm=0");
 one("extraNorm=Math.max","const gv=evalLines(metric,end);if(gv.norm[1]>eps){eps=gv.norm[1];peak=[j,i];}errE=Math.max(errE,gv.newE[1]);errF=Math.max(errF,gv.newF[1]);extraNorm=Math.max");
 one("return {extraNorm,","return {eps,errE,errF,peak,extraNorm,");
 const out=Function("module","require","__dirname","metric",src+"\nreturn run;")({},require,__dirname,metric)(cold);
 if(out.result.eps>=.00056741)throw Error("whole target comparison");return out;
}
module.exports={metric,run};
if(require.main===module)console.log(JSON.stringify(run()));