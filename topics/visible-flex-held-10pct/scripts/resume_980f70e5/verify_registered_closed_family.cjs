"use strict";
function verify(lib,original){
 let checks=0;const must=(x,m)=>{if(!x)throw Error(m);checks++;},near=(a,b,e,m)=>must(Math.abs(a-b)<=e,m);
 const m=lib.validateMarkers(original);must(JSON.stringify(m)===JSON.stringify(original),"Exact original fixed metric definition");
 for(let j=0;j<4;j++){const a=JSON.parse(JSON.stringify(original));a.markers[j].height="1";let failed=false;try{lib.validateMarkers(a);}catch(e){failed=true;}must(failed,"Changed marker rejected");}
 const peak="1/4000000000000000000000000000000000000",flat="1/50000000000000000000000000000000000";
 const rings=[{chart:"r",coordinate_exact:"1/64000000000000000000000000000000000000"},{chart:"r",coordinate_exact:peak},{chart:"r",coordinate_exact:flat},{chart:"r",coordinate_exact:"1/1000"},{chart:"r",coordinate_exact:"1/4"},{chart:"r",coordinate_exact:"1/2"},{chart:"ell",coordinate_exact:"1"},{chart:"ell",coordinate_exact:"1/2"},{chart:"ell",coordinate_exact:"1/8"}];
 let calls=0;const provider={exactFlatRadius:flat,poleHeight:1,unmarkedAt(p,u){calls++;const q=lib.number(p.coordinate_exact),r=p.chart==="r"?q:Math.cos(q),z=p.chart==="r"?Math.sqrt(1-r*r):Math.sin(q);return [1.1*r*Math.cos(u),.9*r*Math.sin(u),z];}};
 const z=lib.meshStates(provider,rings,96,m),N=z.labels.length;must(z.states.length===5,"Five times");
 const ref=z.states[0].vertices,edges=new Map();
 for(const f of z.faces){must(f.length===3&&new Set(f).size===3&&f.every(x=>x>=0&&x<N),"Triangle index");
  for(let k=0;k<3;k++){const a=f[k],b=f[(k+1)%3],key=Math.min(a,b)+","+Math.max(a,b),v=edges.get(key)||[0,0];v[0]++;v[1]+=a<b?1:-1;edges.set(key,v);}}
 must([...edges.values()].every(([n,s])=>n===2&&s===0),"Closed oriented mesh");must(N-edges.size+z.faces.length===2,"Euler sphere");
 for(let j=1;j<=4;j++){const ids=z.labels.flatMap((v,i)=>v.marker_id===j?[i]:[]);must(ids.length===1,"Unique original marker");const i=ids[0],side=j<4?"north":"south",target=m.markers[j-1];
 must(z.labels[i].side===side,"Three north, one south");
 for(const st of z.states){const a=st.vertices[i];must(a.base[0]===lib.number(target.center[0])&&a.base[1]===lib.number(target.center[1]),"Exact material marker xy");
 must(a.marker_z_offset===(side==="north"?1:-1)*lib.number(target.height),"Signed original marker height");
 must(JSON.stringify(a)===JSON.stringify(ref[i]),"Fixed markers at every time");}}
 for(let i=0;i<N;i++){const l=z.labels[i];if(l.chart==="r"&&lib.compare(l.coordinate_exact,flat)<=0)for(const st of z.states)must(JSON.stringify(st.vertices[i])===JSON.stringify(ref[i]),"Whole Cartesian cuff fixed");
 if(l.side==="equator")for(const st of z.states)must(st.vertices[i].base[2]===0,"Exact mirror equator");}
 for(let i=0;i<5;i++){const st=z.states[i],by=new Map(z.labels.map((l,k)=>[l.side+":"+l.chart+":"+l.coordinate_exact+":"+l.angular_index,k]));
 for(let k=0;k<N;k++){const l=z.labels[k];if(l.side!=="north")continue;const v=by.get("south:"+l.chart+":"+l.coordinate_exact+":"+l.angular_index);const a=st.vertices[k].base,b=st.vertices[v].base;
 must(a[0]===b[0]&&a[1]===b[1]&&a[2]===-b[2],"Unmarked reflection precedes marking");}}
 const at=lib.makeFamily(provider,m);for(let k=0;k<60;k++){const label={side:"north",chart:"ell",coordinate_exact:"1/2",angular_index:(k*7)%96,angular_count:96},t=(k+.3125)/61,u=2*Math.PI*label.angular_index/96,a=t*Math.PI/2,orig=provider.unmarkedAt(label,u-a),v=at(label,t).base,w=lib.rotate(orig,a);must(v.every((x,j)=>x===w[j]),"Continuous physical-angle conjugacy");}
 let invMax=0;for(let j=0;j<257;j++){const q=-7+14*j/256,ell=(j%19)/20,z=lib.inverseComputationalAngle(q,ell,[2,4],[.12,-.003],.8,.2),t=Math.min(1,ell/.8),eta=1-t*t*t*(10-15*t+6*t*t),f=z.value+eta*(-.18*Math.sin(2*z.value)+.01125*Math.sin(4*z.value))-q;invMax=Math.max(invMax,Math.abs(f));near(f,0,2e-14,"Independent numerical-angle inverse");}
 let rejection=false;try{lib.materialLabels(rings.filter(x=>x.coordinate_exact!==peak),96);}catch(e){rejection=true;}must(rejection,"Missing fixed marker-center ring rejected");
 return {checks,vertices:N,faces:z.faces.length,edges:edges.size,material_angles:96,real_fixed_marker_definition:true,maximum_inverse_residual:invMax,provider_calls:calls,scope:"Synthetic unmarked provider only. Verifies the existing material conjugacy, exact four-marker assignment, fixed cuff, and oriented closed mesh; not a bf5e field return, continuous geometry certificate, or refinement layer."};
}
if(typeof module!=="undefined")module.exports={verify};
if(typeof require!=="undefined"&&require.main===module){const fs=require("node:fs"),lib=require("./registered_closed_family.cjs"),[metric,out]=process.argv.slice(2);if(!metric)throw Error("Usage: checker ORIGINAL_FIXED_MARKED_METRIC [OUT]");const z=verify(lib,JSON.parse(fs.readFileSync(metric,"utf8")));if(out)fs.writeFileSync(out,JSON.stringify(z,null,2)+"\n");process.stdout.write(JSON.stringify(z)+"\n");}
