"use strict";
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const [src0,control,oldfile,od]=process.argv.slice(2),src=path.resolve(src0),imp=k=>require(path.join(src,k)),rd=p=>JSON.parse(fs.readFileSync(p)),sh=p=>crypto.createHash("sha256").update(fs.readFileSync(p)).digest("hex"),save=(f,v)=>fs.writeFileSync(path.join(od,f),JSON.stringify(v)+"\n");
fs.mkdirSync(od,{recursive:true});
const {createRequire}=require("node:module"),kernel=path.join(src,"common_cap_quintic_trial.cjs"),req=createRequire(kernel),source=fs.readFileSync(kernel,"utf8");
const mark=' const ret=require("./joint_quintic_equation.cjs").collocationTrial({rat:seed.radial,jets:seed.jets}';
if(source.split(mark).length!==2)throw Error("Unknown original quintic initialization");
const mod={exports:{}};new Function("require","module","__filename","__dirname",source.replace(mark," return seed;\n"+mark))(req,mod,kernel,src);
const param=path.join(src,"parameters"),rawPath=path.join(param,"keep-shared-cap/raw-100.json"),geoPath=path.join(param,"null-original-returns/keep/annulus-final.json");
mod.exports.trial(rawPath,geoPath,path.resolve(control),path.resolve(oldfile),path.resolve(od));
const seedfile=path.join(od,"seed.json");
const co=imp("common_cap_quintic_trial.cjs"),P=path.join(src,"parameters"),data=co.load(path.join(P,"keep-shared-cap/raw-100.json"),path.join(P,"null-original-returns/keep/annulus-final.json"),path.resolve(control)),old=rd(oldfile),seed=rd(seedfile),n=old.radial.length-1;
co.validate(seed,data.identity);if(JSON.stringify(old.radial)!==JSON.stringify(seed.radial))throw Error("changed radial cells");
const ds=seed.base-old.base,edge=i=>seed.jets[i][0].map((z,k)=>z-old.jets[i][0][k]+(k?0:ds));
const base={rat:old.radial,jets:old.jets};
const u=imp("common_cap_quintic_tangent.cjs").prepare(base,data.raw,data.geo,{angles:512}).solve(edge(0),edge(n),{restart:10,cycles:14,tolerance:2e-10});
if(u.relative>2e-5)throw Error("linear Dirichlet extension failed "+u.relative);
const jets=old.jets.map((x,i)=>x.map((q,j)=>q.map((z,k)=>z+u.jets[i][j][k])));
for(const i of [0,n])jets[i][0]=seed.jets[i][0].slice();
console.log(JSON.stringify({stage:"actual boundary response",raw:seed.canonical,parent:sh(oldfile),relative:u.relative,residual:u.max_projected_linear_residual,full:u.full_angular_linear_residual}));
const ret=imp("joint_quintic_equation.cjs").collocationTrial({rat:seed.radial,jets},data.raw,data.geo,imp("raw100_inward_height.cjs"),{angles:512,steps:30}),w={...seed,jets:ret.jets,collocation:{angular_nodes:512,history:ret.history}};
co.validate(w,data.identity);fs.mkdirSync(od,{recursive:true});save("quintic.json",w);save("edge.json",co.boundary(w));
console.log(JSON.stringify({stage:"native physical Dirichlet return",raw:w.canonical,field:sh(path.join(od,"quintic.json")),first:ret.history[0],last:ret.history.at(-1),dn:co.boundary(w).difference_sizes}));if(!(ret.history.at(-1)[1]>0))throw Error("New original annulus lost the positive chart");
imp("read_common_quintic_cartesian.cjs").run(rawPath,geoPath,path.resolve(control),od,path.join(od,"cartesian.json"),1024,2);
try{co.verify(rawPath,geoPath,path.resolve(control),od);}catch(e){if(!String(e).includes("Gradient, convex direction, or grid")&&!/^Error: tangential support [0-9]+$/.test(String(e)))throw e;}
const rowFile=path.join(od,"continuous-rows.json"),rows=rd(rowFile),bad=rows.filter(v=>v[2]<=0).map(v=>v[0]);
if(bad.length){
 const file=path.join(src,"joint_positive_annulus_guard.cjs"),gs=fs.readFileSync(file),oid=crypto.createHash("sha1").update("blob "+gs.length+"\0").update(gs).digest("hex");
 const gsCode=gs.toString("utf8"),markB="const bN=bcn-1.5*((bhi-blo)/2+eb)";
 if(oid!=="abe597f0247eb846d67016cf514eba59a2b611f6"||gsCode.split(markB).length!==2)throw Error("Unknown signed polynomial bounds");
 const g=imp("joint_positive_annulus_guard.cjs"),q=g.q,Nt=4096,Jt=512;
 const degree=2*(w.jets[0][0].length-1),angular=q(1).sub(q(degree*22,7*Nt).pow(2).div(q(2)));
 const radial=q(1).sub(q(40*22,14*Jt).pow(2).div(q(2))).sub(q(6400,1000000000000000));
 if(angular.mul(radial).mul(q(51,50)).l<=g.SCALE)throw Error("Invalid Bernstein norming factor");
 const mg={exports:{}};new Function("require","module","__filename","__dirname",gsCode.replace(markB,"const bN=bcn-1.025*((bhi-blo)/2+eb)"))(createRequire(file),mg,file,src);
 const refined=mg.exports.measure(w.jets,w.radial,data.raw,data.geo,imp("raw100_inward_height.cjs").hex,bad,Nt,Jt);
 save("continuous-rows-initial.json",rows);const changes=[];
 for(const t of refined){if(!(t[2]>0&&rows[t[0]][0]===t[0]))throw Error("Unresolved continuous tangential coefficient "+t[0]);changes.push([t[0],rows[t[0]][2],t[2]]);rows[t[0]][2]=t[2];}
 save("continuous-rows.json",rows);save("positive-direction-refinement.json",{bad,changes,Nt,Jt,reciprocal_norming_upper:"51/50",coefficient_used:1.025,base_git_blob:oid});
}
const run=require("node:child_process").execFileSync,proof=path.join(__dirname,"199e704e_construction_bf5e_true_gradient.cjs"),cert=JSON.parse(run(process.execPath,[proof,src,od,path.resolve(control)],{encoding:"utf8"}));save("direct-gram.json",cert);console.log(JSON.stringify(cert));
