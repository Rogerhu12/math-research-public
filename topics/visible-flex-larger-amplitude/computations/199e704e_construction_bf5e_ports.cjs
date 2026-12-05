"use strict";
// Keep the original collocation, material labels and positive-side Cauchy data.
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const [action,dir,...args]=process.argv.slice(2),src=path.resolve(dir);
const get=n=>require(path.join(src,n)),read=p=>JSON.parse(fs.readFileSync(p));
const digest=p=>crypto.createHash("sha256").update(fs.readFileSync(p)).digest("hex");
const save=(p,v)=>fs.writeFileSync(p,JSON.stringify(v)+"\n"), print=v=>console.log(JSON.stringify(v));
const params=path.join(src,"parameters"),rawPath=path.join(params,"keep-shared-cap/raw-100.json"),geoPath=path.join(params,"null-original-returns/keep/annulus-final.json");
const core=get("common_cap_quintic_trial.cjs"),sh=get("shared_raw_shoulder.cjs");
function transfer(capPath,annulus,out){
 const data=core.load(rawPath,geoPath,capPath),w=read(path.join(annulus,"quintic.json"));
 core.validate(w,data.identity);
 const guard=get("joint_positive_annulus_guard.cjs"),dev=get("joint_radial_development.cjs");
 const {q,fl,dec,SCALE,Q}=guard, rows=read(path.join(annulus,"continuous-rows.json")),spin=read(path.join(annulus,"continuous-spins.json"))[0];
 const closure=guard.closure(rows,w.radial,w.jets),grad=closure.trial_gradient_upper,numer=Math.ceil(1000*grad)+1;
 if(numer>=1000||!rows.every((r,i)=>r[0]===i&&r[2]>0)||rows.length+1!==w.radial.length)throw Error("No complete positive chart");
 const G=q(numer,1000), den=q(1).sub(G.pow(2)).pow(3);
 let ci=1000;
 while(q(ci,1000).pow(2).mul(den).l<=SCALE)ci++;
 const C=q(ci,1000),E=dev.metricUpper(w.radial,data.raw,data.geo);
 if(E>=1.005)throw Error("Unexpected metric");
 let turn=Q.box(BigInt(spin.scaled_lower),BigInt(spin.scaled_upper)).abs(),error=q(0),worst=q(0);
 for(let i=0;i<rows.length;i++){
  const a=q(...w.radial[i]),h=q(...w.radial[i+1]).sub(a),f=fl(rows[i][1]).mul(C);
  error=error.add(dec("1.003").mul(turn.mul(h).add(f.mul(a.mul(h.pow(2)).div(q(2)).add(h.pow(3).div(q(6)))))));
  turn=turn.add(f.mul(h).mul(a.add(h.div(q(2)))));
  const x=error.div(a);if(x.h>worst.h)worst=x;
 }
 const res={stage:"directed_cap_transfer",canonical:w.canonical,field:digest(path.join(annulus,"quintic.json")),rows:digest(path.join(annulus,"continuous-rows.json")),
  native:w.collocation.history.at(-1),actual_gradient:grad,gradient_thousandths:numer,conversion_thousandths:ci,
  minimum_direction:Math.min(...rows.map(x=>x[2])),target_E_upper:E,scaled_denominator:SCALE.toString(),
  relative_spectral_upper_scaled:q(3).mul(worst).add(worst.pow(2)).h.toString()};
 save(out,res);print(res);
}
function tangent(fieldPath,controlPath,out){
 const data=core.load(rawPath,geoPath,controlPath),f=read(fieldPath),support=read(path.join(params,"keep-shared-shoulder/equator-support.json")),fixed=read(path.join(params,"keep-shoulder/fixed-target.json"));
 if(f.binding.raw!==data.identity.canonical||f.field.final.f>2e-10||f.field.K!==48)throw Error("Wrong native field");
 const raw=data.raw,field=f.field, modes=Array.from({length:64},(_,i)=>2*i+2);
 let base, cone={M:[],N:[]};
 const exact=(raw,K,r,col)=>{
  const v=get("analytic_raw_cone_derivatives.cjs").rightPortDirection(raw,96,r,col,1024);
  if(!base)base={M:Array.from(v.base.M),N:Array.from(v.base.N)};
  for(const a of ["M","N"])cone[a].push(Array.from(v.derivative[a]));
  return {M:v.derivative.M.slice(0,K),N:v.derivative.N.slice(0,K+1)};
 };
 const t=sh.originalFull(support,raw,fixed,48,290,field.c,field,null,
     ctx=>get("free_raw_joint_schur.cjs").endpointResponse(ctx,modes,null,exact),
     get("free_equator_geometry.cjs").freeGeometry,get("structured_shoulder_linear.cjs").structuredSolve,get("lobatto6_shoulder_cell.cjs").lobatto6Cell);
 if(Math.abs(t.gap-field.final.gap)>3e-13||t.columns.length!==128)throw Error("Wrong native waist");
 save(out,{field:digest(fieldPath),canonical:data.identity.canonical,...t,cone:{...cone,base}});
 print({stage:"fresh_descendant_jacobian",canonical:data.identity.canonical,field:digest(fieldPath),G:t.gap,interior:t.interior});
}
function cap(controlPath,warmPath,out){
 const w0=read(warmPath),data=core.load(rawPath,geoPath,controlPath);fs.mkdirSync(out,{recursive:true});
 core.trial(rawPath,geoPath,controlPath,warmPath,out);
 const seed=read(path.join(out,"seed.json")),rad=seed.radial.map(([a,b])=>a/b),N=rad.length-1,width=rad[N]-rad[0],shape=w0.jets[0][0].length,jet=w0.jets.map(node=>node.map(a=>a.slice())),shift=w0.base-seed.base;
 for(let k=0;k<shape;k++){
  const a=seed.jets[0][0][k]-w0.jets[0][0][k]-(k?0:shift),b=seed.jets[N][0][k]-w0.jets[N][0][k]-(k?0:shift);
  const d0=width*((seed.inner[1][k]||0)-(w0.inner[1][k]||0)),d1=width*((seed.outer.radial[k]||0)-(w0.outer.radial[k]||0));
  const c=3*(b-a)-2*d0-d1,d=2*(a-b)+d0+d1;
  for(let i=0;i<=N;i++){const t=(rad[i]-rad[0])/width;
   jet[i][0][k]+=(k?0:shift)+a+t*(d0+t*(c+t*d));jet[i][1][k]+=(d0+t*(2*c+3*d*t))/width;jet[i][2][k]+=(2*c+6*d*t)/(width*width);}
  jet[0][0][k]=seed.jets[0][0][k];jet[N][0][k]=seed.jets[N][0][k];
 }
 const solved=get("joint_quintic_equation.cjs").collocationTrial({rat:seed.radial,jets:jet},data.raw,data.geo,get("raw100_inward_height.cjs"),{angles:512,steps:30});
 let w={...seed,jets:solved.jets,collocation:{angular_nodes:512,history:solved.history}};
 core.validate(w,data.identity);save(path.join(out,"quintic.json"),w);save(path.join(out,"edge.json"),core.boundary(w));
 print({stage:"corrected_cap_original",canonical:w.canonical,field:digest(path.join(out,"quintic.json")),F_and_minB:solved.history.at(-1),bounds:core.boundary(w).difference_sizes});
 if(!(solved.history.at(-1)[1]>0))throw Error("Actual descendant left the positive chart");
 get("read_common_quintic_cartesian.cjs").run(rawPath,geoPath,controlPath,out,path.join(out,"cartesian.json"),1024,2);
 try{core.verify(rawPath,geoPath,controlPath,out);}catch(e){if(!String(e).includes("Gradient, convex direction, or grid"))throw e;}
 transfer(controlPath,out,path.join(out,"directed-gram.json"));
}
if(action==="tangent")tangent(...args);
else if(action==="transfer")transfer(...args);
else if(action==="cap")cap(...args);
else throw Error("Expected tangent, transfer or cap");
