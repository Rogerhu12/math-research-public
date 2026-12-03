/* Replay the actual boundary development of a byte-identified paid cap field. */
"use strict";
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const {hex,radial,lattice}=require("./raw100_inward_height.cjs");
const {install,canonical}=require("./joint_cap_extended_dirichlet.cjs");
const {calculate,evaluateDevelopment,fourierTrace,radialData}=require("./common_cap_cartesian_development.cjs");
const {endpointAxisChange}=require("./common_cap_axial_variations.cjs");
const encode=x=>JSON.stringify(x)+"\n",hash=x=>crypto.createHash("sha256").update(x).digest("hex"),read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>hash(fs.readFileSync(p));
function run(rawPath,geoPath,controlPath,paid,out){
 const c=read(controlPath),shared=path.resolve(path.dirname(controlPath),c.shared_definition.file),raw=install(read(rawPath),c,read(shared)),geo=read(geoPath),curve=hash(encode(canonical(raw)));
 const report=read(path.join(paid,"trial.json")),saved=read(path.join(paid,"field.json")),portPacket=read(path.join(paid,"ports.json")),ports=portPacket.ports;
 const edge=read(path.join(paid,"height-edge.json")).edge,faces=[0,1,2].map(axis=>read(path.join(paid,`cartesian-edge-${axis}.json`)).edge);
 if(sha(rawPath)!==c.base_raw||sha(shared)!==c.shared_definition.sha256||curve!==c.complete_cartesian_words_sha256||report.identity.canonical_curve!==curve||report.identity.controls!==sha(controlPath)||report.identity.metric_windows!==sha(geoPath)||sha(path.join(paid,"field.json"))!==report.field_sha256||portPacket.field_sha256!==report.field_sha256||encode(portPacket.identity)!==encode(saved.identity)||encode(ports)!==encode(report.ports)||!(ports.original_residual<5e-12))throw Error("Different or unconverged paid common cap");
 const provider={edgeProvider:()=>edge,cartesianProvider:(r,g,o)=>faces[o.axis],dirichletProvider:()=>({...ports,material:saved.material})};
 const nr=report.identity.nr,nt=report.identity.nt,replays=[4096,8192].map(N=>calculate(raw,geo,c,nr,nt,N,provider));
 if(encode(replays[0])!==encode(report.development))throw Error("Paid original space development changed");
 const r=.2566,[E,,d]=radial(r,hex(raw.R_hex),hex(raw.W_hex),geo.coefficients_hex.map(hex)),rd=radialData(saved.material,geo,raw),truth=report.development.results.outer,count=ports.maxOuter/2+1;
 const reference=[];
 for(const [label,H,S]of [["original_height_cut_192",edge.height.slice(0,count),edge.radial.slice(0,count)],["original_height_cut_224",edge.height,edge.radial]])for(const N of [4096,8192]){
  const v=evaluateDevelopment(r,E,d,t=>fourierTrace(faces,t),truth.range_axisX,truth.range_axisY,[H,S],{signed:[]},rd.second.outer,lattice,N);
  reference.push({label,N,...v});
 }
 const H=edge.height.slice(0,count),S=edge.radial.slice(0,count),gap=ports.outer.signed;
 const linear=endpointAxisChange(r,E,H,S,[],gap,lattice,8192);
 const response={identity:{...report.identity,paid_field:report.field_sha256,paid_report:sha(path.join(paid,"trial.json")),driver:sha(__filename)},replays,reference,linear_slope_gap:{quarterAngle:linear.quarterAngle,axis:linear.axis},diagnosis:"These are evaluations of the same saved finite field and boundary words, not a new PDE grid or a continuous error certificate."};
 fs.mkdirSync(path.dirname(out),{recursive:true});fs.writeFileSync(out,encode(response));
 console.log(JSON.stringify({curve,sha256:hash(encode(response)),actual:replays.map(q=>({N:q.fineTheta,turn:q.results.outer.quarterAngleError,position:q.results.outer.max[0],radial:q.results.outer.max[1],angular:q.results.outer.max[2],endX:q.results.outer.quarterEndX,endYminusAxis:q.results.outer.quarterEndYminusAxis})),reference:reference.map(q=>({label:q.label,N:q.N,turn:q.quarterAngleError,position:q.max[0],angular:q.max[2]})),linear_slope_gap:response.linear_slope_gap}));return response;
}
if(require.main===module)run(...process.argv.slice(2));
module.exports={run};
