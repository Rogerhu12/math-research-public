/* Exact rational forward derivatives of the verified original six-parameter polar polynomial. */
"use strict";
const {Q:Rat}=require("./keep_macro_variable_anisotropy.cjs");
const zero=new Rat(0n),one=new Rat(1n);
class DualQ {
 constructor(a,b=1n){this.v=a instanceof Rat?a:new Rat(a,b);this.t=zero;}
 static pair(v,t){const q=new DualQ(v);q.t=t;return q;}
 get n(){return this.v.n||this.t.n;}
 add(b){return DualQ.pair(this.v.add(b.v),this.t.add(b.t));}
 neg(){return DualQ.pair(this.v.neg(),this.t.neg());}
 sub(b){return this.add(b.neg());}
 mul(b){return DualQ.pair(this.v.mul(b.v),this.t.mul(b.v).add(this.v.mul(b.t)));}
 div(b){const v=this.v.div(b.v);return DualQ.pair(v,this.t.sub(v.mul(b.t)).div(b.v));}
 pow(k){return DualQ.pair(this.v.pow(k),k?new Rat(k).mul(this.v.pow(k-1)).mul(this.t):zero);}
 num(){return this.v.num();}
}
let lifted;
function compile(){
 const fs=require("node:fs"),crypto=require("node:crypto"),whole=fs.readFileSync(require.resolve("./keep_extended_taylor_port.cjs"),"utf8");
 const marker="// Exact Cartesian trace of all three physical jets from the same six polar words.",end=whole.indexOf(marker);
 const original=end<0?whole:whole.slice(0,end)+'if(typeof module!=="undefined")module.exports={inner};\n';
 if(crypto.createHash("sha256").update(original).digest("hex")!=="a722715e43cefb428a058791a9861d93a58cef76573e0cfb6b721a2723836e48")throw Error("Changed original polar polynomial module");
 const cut=original.indexOf(" if(proof){const v=delta");if(cut<0)throw Error("Missing original polar boundary extraction");
 let code=original.slice(0,cut).replace('const {Q}=require("./keep_macro_variable_anisotropy.cjs");','const Q=DualQ;');
 code=code.replace('function inner(step=[],proof=false){','function inner(step=[],column,unit){');
 const seed='const changes=Array.from({length:6},(_,i)=>binary(step[i]||0));';
 if(!code.includes(seed))throw Error("Changed polar parameter installation");
 code=code.replace(seed,'const changes=Array.from({length:6},(_,i)=>{const x=binary(step[i]||0);if(i===column)x.t=binary(unit).v;return x;});');
 code+=`
 const jets=[0,1,2].map(j=>Array.from({length:7},(_,k)=>ring(X[2],2*k,j)));
 const base=jets.map(row=>row.map(x=>x.v.num())),derivative=jets.map(row=>row.map(x=>x.t.num()));
 base[0][0]+=1.2312483391024878+dz.v.num();derivative[0][0]+=dz.t.num();
 const terms=X.map((poly,axis)=>Array.from(poly,([k,c])=>[...two(k),c.v.num()]).filter(x=>x[2]!==0).concat(axis===2?[[0,0,1.2312483391024878+dz.v.num()]]:[]));
 const dterms=X.map((poly,axis)=>Array.from(poly,([k,c])=>[...two(k),c.t.num()]).filter(x=>x[2]!==0).concat(axis===2&&dz.t.n?[[0,0,dz.t.num()]]:[]));
 return {base,derivative,terms,dterms,column,unit,method:"exact rational forward derivative of the original polar polynomial"};
 }
 return inner;
 `;
 return new Function("DualQ",code)(DualQ);
}
function polarTangent(step,column,unit=1){
 if(!Number.isInteger(column)||column<0||column>5||!Number.isFinite(unit))throw Error("Invalid polar direction");
 lifted??=compile();return lifted(step,column,unit);
}
module.exports={polarTangent};
