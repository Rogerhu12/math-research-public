/* Read emitted PLY text independently of registered_closed_family.cjs.
   Verifies material labels, original fixed graphs, closed oriented incidence,
   stable times, and outward triangles.  No continuous geometry is inferred. */
"use strict";
function q(s){const a=s.split("/").map(BigInt);return [a[0],a[1]||1n];}
function val(s){const a=q(s);return Number(a[0])/Number(a[1]);}
function must(x,m){if(!x)throw Error(m);}
function parsePLY(s){
 const lines=s.trimEnd().split("\n");must(lines[0]==="ply"&&lines[1]==="format ascii 1.0","ASCII PLY header");
 let nv,nf,section,props=[],i=2;for(;i<lines.length;i++){const x=lines[i].trim().split(/\s+/);if(x[0]==="element"){section=x[1];if(section==="vertex")nv=+x[2];else if(section==="face")nf=+x[2];}
 else if(x[0]==="property"&&section==="vertex")props.push(x.at(-1));else if(x[0]==="end_header"){i++;break;}}
 must(JSON.stringify(props)===JSON.stringify(["x","y","z","z_base","marker_z_offset","material_id","chart","material_coordinate","angular_index","marker_id","axis_id"]),"Exact vertex property contract");
 must(Number.isInteger(nv)&&nv>0&&Number.isInteger(nf)&&nf>0&&lines.length===i+nv+nf,"No missing or trailing vertices/faces");
 const v=lines.slice(i,i+nv).map(x=>x.trim().split(/\s+/).map(Number));must(v.every(x=>x.length===11&&x.every(Number.isFinite)),"Finite complete vertices");i+=nv;
 const f=lines.slice(i).map(x=>x.trim().split(/\s+/).map(Number));must(f.every(x=>x.length===4&&x[0]===3&&x.slice(1).every(k=>Number.isInteger(k)&&k>=0&&k<nv)&&new Set(x.slice(1)).size===3),"Triangle indices");
 return {vertices:v,faces:f.map(x=>x.slice(1))};
}
function exactBinary(x){const b=new DataView(new ArrayBuffer(8));b.setFloat64(0,x,false);const hi=b.getUint32(0,false),lo=b.getUint32(4,false),e=(hi>>>20)&2047;let n=(BigInt(hi&1048575)<<32n)+BigInt(lo);if(e)n+=1n<<52n;if(hi>>>31)n=-n;const p=e?e-1075:-1074;return p<0?[n,1n<<BigInt(-p)]:[n<<BigInt(p),1n];}
function plus(a,b){return [a[0]*b[1]+a[1]*b[0],a[1]*b[1]];}
function minus(a,b){return [a[0]*b[1]-a[1]*b[0],a[1]*b[1]];}
function times(a,b){return [a[0]*b[0],a[1]*b[1]];}
function outward(a,b,c){const z=[a,b,c].map(v=>[exactBinary(v[0]),exactBinary(v[1]),plus(exactBinary(v[3]),exactBinary(v[4]))]);let det=[0n,1n];for(let i=0;i<3;i++)det=plus(det,times(z[0][i],minus(times(z[1][(i+1)%3],z[2][(i+2)%3]),times(z[1][(i+2)%3],z[2][(i+1)%3]))));return det[0]>0n;}
function materialXY(r,j,n){if(j<0)return [0,0];if(j===0)return [r,0];if(4*j===n)return [0,r];if(2*j===n)return [-r,0];if(4*j===3*n)return [0,-r];return [r*Math.cos(2*Math.PI*j/n),r*Math.sin(2*Math.PI*j/n)];}
function verify(rec,contents,original,digest){
 must(rec.schema==="HELD10-MATERIAL-MESH-PREVIEW-v1","Preview receipt");
 must(typeof digest==="function","Byte digest required");must(JSON.stringify(rec.marker_definition)===JSON.stringify(original),"Original fixed marker definition must be byte-equivalent");
 must(rec.files.length===5,"Exactly five time samples");const n=rec.angular_count,flat=val(rec.exact_flat_radius),result=[];let first=null,oldFaces=null;
 for(let k=0;k<5;k++){const f=rec.files[k],s=contents(f.file);must(f.time_exact===k+"/4"&&s.length===f.bytes&&f.bytes<5000000&&digest(s)===f.sha256,"Five file bytes and hashes");
 const {vertices:v,faces}=parsePLY(s);must(v.length===rec.vertices&&faces.length===rec.triangles,"Reported mesh counts");
 const edges=new Map();for(const tri of faces){for(let j=0;j<3;j++){const a=tri[j],b=tri[(j+1)%3],key=Math.min(a,b)+":"+Math.max(a,b),x=edges.get(key)||[0,0];x[0]++;x[1]+=a<b?1:-1;edges.set(key,x);}
 const [a,b,c]=tri.map(j=>v[j]),det=a[0]*(b[1]*c[2]-b[2]*c[1])+a[1]*(b[2]*c[0]-b[0]*c[2])+a[2]*(b[0]*c[1]-b[1]*c[0]);if(det<=1e-18)must(outward(a,b,c),"Strict outward preview face using split marker height");}
 must([...edges.values()].every(([c,s])=>c===2&&s===0),"Every edge has two opposite orientations");must(v.length-edges.size+faces.length===2,"Euler characteristic");
 if(!first){first=v;oldFaces=faces;}else must(JSON.stringify(faces)===JSON.stringify(oldFaces),"Same connectivity at every time");
 for(let i=0;i<v.length;i++){const a=v[i];must(a[5]===i&&a[2]===a[3]+a[4],"Stable material identity and split height");
 must(JSON.stringify(a.slice(4))===JSON.stringify(first[i].slice(4)),"Same material labels/local graph at all times");
 const chart=a[6],radial=Math.abs(chart)===1||Math.abs(chart)===3;
 if(radial&&a[7]<=flat)must(JSON.stringify(a)===JSON.stringify(first[i]),"Every sampled true-cuff material point is fixed");
 if(chart===0)must(a[3]===0&&a[4]===0,"Exact equator mirror plane");
 let offset=0;if(radial){const xy=materialXY(a[7],a[8],n),side=chart>0?"north":"south";for(const m of original.markers)if(m.side===side){const dx=xy[0]-val(m.center[0]),dy=xy[1]-val(m.center[1]),t=1-(dx*dx+dy*dy)/val(m.radius_squared);if(t>0)offset+=val(m.height)*t*t*t*t;}if(side==="south")offset=-offset;}
 must(Math.abs(a[4]-offset)<=Math.max(1e-300,Math.abs(offset)*8e-14),"Actual side-specific fixed graph values");
 }
 for(let j=1;j<=4;j++){const where=v.filter(x=>x[9]===j);must(where.length===1,"Exactly one vertex for each original marker");const a=where[0],m=original.markers[j-1];must((a[6]>0)===(m.side==="north")&&a[0]===val(m.center[0])&&a[1]===val(m.center[1])&&a[4]===(j===4?-1:1)*val(m.height),"Three north/one south exact peak assignment");}
 const eq=v.filter(x=>x[6]===0);must(eq.length===n&&eq.every((a,i)=>a[8]===i),"Single equator ring");
 const axis=[1,2,3,4].map(j=>{const rows=v.filter(x=>x[10]===j);must(rows.length===1&&rows[0][6]===0,"Fixed material axis witness");return rows[0].slice(0,3);});
 result.push({file:f.file,sha256:f.sha256,edges:edges.size,euler:2,half_chords:[Math.hypot(...axis[0].map((x,i)=>x-axis[2][i]))/2,Math.hypot(...axis[1].map((x,i)=>x-axis[3][i]))/2]});
 }
 return {schema:"HELD10-MATERIAL-MESH-READBACK-v1",readbacks:result,maximum_mesh_bytes:Math.max(...rec.files.map(x=>x.bytes)),material_identity_stable:true,four_original_markers_fixed:true,closed_oriented_euler_two:true,scope:"Independent byte readback of finite material samples. No continuous embedding, reach, C2 closure, or refinement conclusion is inferred from these meshes."};
}
module.exports={parsePLY,verify};
if(require.main===module){const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),[dir,marked]=process.argv.slice(2);if(!dir||!marked)throw Error("Usage: checker MESH_DIR ORIGINAL_MARKED_JSON");const sha=s=>crypto.createHash("sha256").update(s).digest("hex"),input=fs.readFileSync(path.join(dir,"mesh.json"),"utf8"),rec=JSON.parse(input),m=JSON.parse(fs.readFileSync(marked,"utf8"));const z=verify(rec,n=>fs.readFileSync(path.join(dir,n),"ascii"),m,sha);z.mesh_receipt_sha256=sha(input);z.source_sha256=sha(fs.readFileSync(__filename));fs.writeFileSync(path.join(dir,"mesh-readback.json"),JSON.stringify(z,null,2)+"\n");process.stdout.write(JSON.stringify(z)+"\n");}
