"use strict";
/* Same-map Gram consumer. The mathematical remainder proof is in
 * notes/signed-cartesian-bridge-gram.md. No field or Cartan solve occurs here. */
const p=require("./certified_signed_polynomial.cjs"),G=require("./joint_positive_annulus_guard.cjs");
const {Q}=require("./keep_macro_variable_anisotropy.cjs"),{algebra}=require("./joint_interface_wiener.cjs");
const S=p.SCALE,q=(n,d=1n)=>new Q(n,d),Z=q(0),O=q(1),join=q(1283,5000),maxWidth=q(7,250);
const max=(a,b)=>a>b?a:b,qs=x=>[x.n.toString(),x.d.toString()],intUp=x=>p.ceil(x.n*S,x.d),intDown=x=>p.floor(x.n*S,x.d);
const WINDOWS=[[50,250],[100,280],[100,280],[18,100],[150,285],[200,285],[30,160],[65,220],[45,120],[120,200],[200,250],[30,70],[240,285]];
function hex(s){
 const m=/^(-?)0x([0-9a-f]+)\.([0-9a-f]*)p([+-]?\d+)$/i.exec(s);
 if(!m)throw Error("Expected original hexadecimal word");
 const n=BigInt("0x"+m[2]+m[3])*(m[1]?-1n:1n),e=Number(m[4])-4*m[3].length;
 return e>=0?q(n<<BigInt(e)):q(n,1n<<BigInt(-e));
}
function knot(x){
 if(x===.28)return q(7,25);if(x===.285)return q(57,200);
 return q(...p.binary64(x));
}
function tick(x){if(!Number.isFinite(x))throw Error("Nonfinite collar word");return q(BigInt(Math.round(x*2**110)),1n<<110n);}
const sum=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]||Z).add(b[i]||Z));
const scale=(a,c)=>a.map(x=>x.mul(c));
function product(a,b){const c=Array(a.length+b.length-1).fill(Z);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]=c[i+j].add(a[i].mul(b[j]));return c;}
function power(a,n){let c=[O];for(let i=0;i<n;i++)c=product(c,a);return c;}
function derivative(a){return a.length===1?[Z]:a.slice(1).map((x,i)=>x.mul(q(i+1)));}
function affine(a,offset,width){let c=[Z];for(let i=a.length-1;i>=0;i--){c=product(c,[offset,width]);c[0]=c[0].add(a[i]);}while(c.length>1&&!c.at(-1).n)c.pop();return c;}
function scalar(a){return p.fromRationals(a.length-1,0,0,a.map(x=>[x.n,x.d]));}
function finiteHermite(a,b,h){
 const v=tick(a[0]),d=tick(a[1]).mul(h),dd=tick(a[2]).mul(h.pow(2)).div(q(2));
 const V=tick(b[0]),D=tick(b[1]).mul(h),DD=tick(b[2]).mul(h.pow(2)).div(q(2));
 const g=V.sub(v).sub(d).sub(dd),r=D.sub(d).sub(dd.mul(q(2))),s=DD.sub(dd);
 return [v,d,dd,g.mul(q(10)).sub(r.mul(q(4))).add(s),g.mul(q(-15)).add(r.mul(q(7))).sub(s.mul(q(2))),g.mul(q(6)).sub(r.mul(q(3))).add(s)];
}
function collarShape(field){
 if(!field||!Array.isArray(field.knots)||field.knots.length<2||!Array.isArray(field.axes)||field.axes.length!==3)throw Error("Incomplete finite collar");
 const knots=field.knots.map(knot);
 if(knots[0].cmp(join)>0||knots.at(-1).cmp(join.add(maxWidth))<0)throw Error("Original collar does not contain the complete outer bridge");
 for(let i=1;i<knots.length;i++)if(knots[i].cmp(knots[i-1])<=0)throw Error("Unordered exact collar knots");
 for(const axis of field.axes){
  if(axis.length!==knots.length||!axis[0][0].length)throw Error("Incomplete collar axes");
  const modes=axis[0][0].length;
  if(axis.some(v=>v.length!==3||v.some(r=>r.length!==modes||r.some(x=>!Number.isFinite(x)))))throw Error("Incomplete collar two-jet words");
 }
 return knots;
}
function collarSeries(raw,field,knots,cell,axis,left,right,radialOrder=0){
 const low=knots[cell],h=knots[cell+1].sub(low),offset=left.sub(low).div(h),width=right.sub(left).div(h);
 if(left.cmp(low)<0||right.cmp(knots[cell+1])>0)throw Error("Unsplit exact collar cell");
 return field.axes[axis][cell][0].map((_,j)=>{
  let a=finiteHermite(field.axes[axis][cell].map(v=>v[j]),field.axes[axis][cell+1].map(v=>v[j]),h);
  if(j===0){if(axis<2)a=sum(a,[low,h]);else a=sum(a,[hex(raw.z_mean_hex)]);}
  for(let k=0;k<radialOrder;k++)a=scale(derivative(a),O.div(h));
  return {frequency:2*j+(axis===2?0:1),power:affine(a,offset,width)};
 });
}
function seriesBall(series,parity,angularOrder=0){
 const order=Math.max(...series.map(x=>x.frequency)),degree=Math.max(...series.map(x=>x.power.length-1)),stride=2*order+1;
 const words=Array((degree+1)*stride).fill(null).map(()=>[0n,1n]),phase=(parity+angularOrder)%2;
 for(const row of series){const k=row.frequency;
  for(let j=0;j<row.power.length;j++){
   if(k===0){if(parity||angularOrder)continue;const x=row.power[j];words[j*stride+order]=[x.n,x.d];continue;}
   let plus=row.power[j].mul(q(parity?-1:1,2)),minus=row.power[j].div(q(2));
   for(let d=0;d<angularOrder;d++){const ph=(parity+d)%2;plus=plus.mul(q(ph?-k:k));minus=minus.mul(q(ph?k:-k));}
   words[j*stride+order+k]=[plus.n,plus.d];words[j*stride+order-k]=[minus.n,minus.d];
  }
 }
 return p.fromRationals(degree,order,phase,words);
}
function collarColumns(raw,field,knots,left,right){
 let cell=0;while(cell+1<knots.length-1&&left.cmp(knots[cell+1])>=0)cell++;
 const radial=[],angular=[];
 for(let axis=0;axis<3;axis++){
  const parity=axis===1?1:0;
  radial.push(seriesBall(collarSeries(raw,field,knots,cell,axis,left,right,1),parity));
  angular.push(seriesBall(collarSeries(raw,field,knots,cell,axis,left,right),parity,1));
 }
 return {cell,radial,angular};
}
function checkExactJoin(raw,field,knots,reference){
 const own=Array.from({length:3},(_,axis)=>Array.from({length:3},(_,d)=>
  collarSeries(raw,field,knots,0,axis,join,join,d).map(x=>x.power[0].toString())));
 if(JSON.stringify(own)!==JSON.stringify(reference.jet))throw Error("The exact collar restriction differs from the original port");
 return true;
}
function metric(raw,geo,left,right){
 if(geo.metric!=="c9ab14177a91a7cd49d5ba95f401032abee0d36fb0c2a9395ab4087d480a5159"||geo.coefficients_hex.length!==13)throw Error("Original fixed metric changed");
 const r=[left,right.sub(left)],u=scale(r,O.div(hex(raw.R_hex))),u2=product(u,u);
 const base=scale(product(u,sum([O],sum(scale(u2,q(-2,3)),scale(product(u2,u2),q(1,5))))),hex(raw.W_hex).mul(q(15,8)));
 let w=base;
 for(let j=0;j<WINDOWS.length;j++){
  const [a,b]=WINDOWS[j].map(x=>q(x,1000));
  if(left.cmp(b)>=0||right.cmp(a)<=0)continue;
  if(left.cmp(a)<0||right.cmp(b)>0)throw Error("Unsplit original metric window");
  const t=scale(sum(r,[a.neg()]),O.div(b.sub(a)));
  const bell=scale(power(product(t,sum([O],scale(t,q(-1)))),3),q(64).mul(hex(geo.coefficients_hex[j])));
  w=sum(w,j===1?scale(product(base,bell),q(-1)):bell);
 }
 return {E:scalar(sum([O],product(w,w))),r2:scalar(product(r,r))};
}
function packet(x){
 if(!x||x.den!==S.toString()||BigInt(x.lo)>BigInt(x.hi))throw Error("Invalid paid 240-bit packet");
 return {lo:BigInt(x.lo),hi:BigInt(x.hi)};
}
function widthsOf(bridge){
 if(bridge.side!=="outer"||!bridge.zero_tangent_kernel)throw Error("Expected the paid outer piecewise bridge");
 const a=bridge.zero_tangent_kernel.layer;if(!Array.isArray(a)||a.length!==2)throw Error("Missing exact zero-jet layer");
 const layer=q(a[0],a[1]);if(layer.n<=0n||layer.cmp(q(1,2))>=0)throw Error("Invalid exact zero-jet layer");
 if(bridge.widths.length!==6)throw Error("Incomplete paid six-term bridge");
 const widths=bridge.widths.map(row=>{
  if(![0,1,2].includes(row.d)||!["normal","tangent"].includes(row.type)||row.width.length!==2)throw Error("Invalid paid bridge term");
  const width=q(...row.width);
  if(width.n<=0n||width.cmp(maxWidth)>0)throw Error("Bridge escaped its own paid support");
  return {j:row.d,type:row.type,width};
 });
 if(new Set(widths.map(x=>x.j+"/"+x.type)).size!==6)throw Error("Repeated or missing bridge term");
 return {layer,widths};
}
function kernel(term,layer,left,right){
 const w=term.width,start=join,stop=start.add(w),h=right.sub(left);
 if(left.cmp(stop)>=0)return {value:p.zero(),radial:p.zero(),active:false};
 if(left.cmp(start)<0||right.cmp(stop)>0)throw Error("Unsplit actual bridge support");
 let powerCoefficients,lo=Z,span=O;
 if(term.j===0&&term.type==="tangent"){
  const middle=O.sub(layer),ratio=layer.div(middle),u0=left.sub(start).div(w),u1=right.sub(start).div(w);
  if(u1.cmp(layer)<=0){powerCoefficients=[O,Z,Z,ratio.neg(),ratio.div(q(2))];span=layer;}
  else if(u0.cmp(middle)>=0){powerCoefficients=[ratio.div(q(2)),ratio.neg(),Z,ratio,ratio.div(q(-2))];lo=middle;span=layer;}
  else if(u0.cmp(layer)>=0&&u1.cmp(middle)<=0){powerCoefficients=[O.sub(ratio.div(q(2))),O.sub(layer.mul(q(2))).div(middle).neg()];lo=layer;span=O.sub(layer.mul(q(2)));}
  else throw Error("Unsplit zero-jet quartic piece");
 }else{
  const h0=[1,0,0,-10,15,-6],h1=[0,1,0,-6,8,-3],h2=[0,0,1,-3,3,-1];
  powerCoefficients=(term.j===0?h0:term.j===1?h1:h2).map(x=>q(x,term.j===2?2:1));
 }
 const offset=left.sub(start).sub(w.mul(lo)).div(w.mul(span)),step=h.div(w.mul(span));
 const data=scale(affine(powerCoefficients,offset,step),w.pow(term.j));
 return {value:scalar(data),radial:scalar(scale(derivative(data),O.div(h))),active:true};
}
function partition(knots,terms,layer,subdivisions){
 if(!Number.isInteger(subdivisions)||subdivisions<1||subdivisions>64)throw Error("Invalid enclosure subdivision");
 const right=join.add(terms.reduce((a,x)=>a.cmp(x.width)>=0?a:x.width,Z)),points=[join,right];
 for(const x of knots)if(x.cmp(join)>0&&x.cmp(right)<0)points.push(x);
 for(const row of WINDOWS)for(const t of row){const x=q(t,1000);if(x.cmp(join)>0&&x.cmp(right)<0)points.push(x);}
 for(const term of terms){
  points.push(join.add(term.width));
  if(term.j===0&&term.type==="tangent")points.push(join.add(term.width.mul(layer)),join.add(term.width.mul(O.sub(layer))));
 }
 points.sort((a,b)=>a.cmp(b));
 const unique=points.filter((x,i)=>!i||x.cmp(points[i-1])!==0),result=[];
 for(let i=0;i<unique.length-1;i++){const l=unique[i],h=unique[i+1].sub(l).div(q(subdivisions));for(let j=0;j<subdivisions;j++)result.push([l.add(h.mul(q(j))),l.add(h.mul(q(j+1)))]);}
 return result;
}
function readH(z,K){
 if(!z||z.K!==K||z.P!==(1n<<160n).toString()||![0,1].includes(z.ph)||z.c.length!==2*K+1||BigInt(z.e)<0n)throw Error("Invalid signed Wiener packet");
 const c=z.c.map(BigInt),e=BigInt(z.e);
 for(let k=1;k<=K;k++)if(c[K-k]!==BigInt(z.ph?-1:1)*c[K+k])throw Error("Invalid real Laurent parity");
 if(z.ph&&c[K])throw Error("Nonzero sine constant");
 return {c,e,ph:z.ph};
}
function hBall(z,K,d=0){
 const factor=1n<<80n,c=z.c.map((x,i)=>{
  let n=x;for(let j=0;j<d;j++)n*=BigInt((z.ph+j)%2?-(i-K):i-K);return n*factor;
 });
 const tail=z.e*(d===0?1n:d===1?1024n:2098176n)*factor;
 return new p.Poly(0,K,(z.ph+d)%2,c,tail);
}
function preparedCenters(exported){
 if(exported.P!==(1n<<160n).toString()||exported.Q_scale!==S.toString()||JSON.stringify(exported.weight)!==JSON.stringify(["1025","1024"]))throw Error("Different signed-tail scales or analytic weight");
 const K=exported.K;if(!Number.isInteger(K)||K<1||K>2048)throw Error("Invalid signed center order");
 const H=algebra(K,G),normal=exported.normal.map(x=>readH(x,K));
 if(normal.length!==3||exported.projections.length!==3||exported.propagation_error.length!==3)throw Error("Incomplete Cartesian center export");
 const rows=exported.projections.map((row,j)=>{
  if(row.radial_derivative!==j||row.tan.length!==3)throw Error("Incomplete signed two-jet");
  const a=readH(row.a,K),N=normal.map(x=>H.mul(a,x)),T=row.tan.map(x=>readH(x,K));
  return {normal:N.map(x=>hBall(x,K)),normalTheta:N.map(x=>hBall(x,K,1)),tangent:T.map(x=>hBall(x,K)),tangentTheta:T.map(x=>hBall(x,K,1))};
 });
 const nb=normal.map(x=>hBall(x,K)),nt=normal.map(x=>hBall(x,K,1));
 const nxy=p.normUp(nb.slice(0,2).map(p.bound)),nxyTheta=p.normUp(nt.slice(0,2).map(p.bound)),n1=p.normUp(nt.map(p.bound));
 const errors=exported.propagation_error.map(row=>{
  if(row.length!==3)throw Error("Incomplete true propagation error");
  return row.map(x=>{if(x.scale!==S.toString()||BigInt(x.hi)<0n||BigInt(x.lo)>BigInt(x.hi))throw Error("Invalid independent propagation error");return BigInt(x.hi);});
 });
 return {K,rows,nxy,nxyTheta,n1,errors};
}
function spectral(a,b,c){if(a<0n||b<0n||c<0n)throw Error("Negative Gram bound");return (a+c+p.normUp([a-c,2n*b])+1n)/2n;}
function structuredRemainder(prepared,terms,kernels,left,right,bridge){
 const r0=intDown(left),normalRate=packet(bridge.normal_rate).hi,firstFactor=packet(bridge.first_factor).hi,d=packet(bridge.exact.differential).hi;
 if(r0<=0n||normalRate<0n||firstFactor<0n||d<0n)throw Error("Unpaid base norm");
 let derivativeError=0n,firstSum=0n;
 const rows=[];
 for(let k=0;k<terms.length;k++){
  const term=terms[k],f=kernels[k];if(!f.active)continue;
  const [e,et]=prepared.errors[term.j],F=p.bound(f.value),Fr=p.bound(f.radial);
  let D=0n,T=0n,normalPart=0n;
  if(term.type==="normal"){
   const a=p.productUp(prepared.nxy,e),at=p.productUp(prepared.nxy,et)+p.productUp(prepared.nxyTheta,e);
   D=p.normUp([p.productUp(Fr,a),p.quotientUp(p.productUp(F,at),r0)]);
   T=p.quotientUp(p.productUp(p.productUp(F,a),prepared.n1),r0);
   const dist=intUp(right.sub(join));normalPart=p.productUp(p.productUp(normalRate,dist),D);
   firstSum+=T+normalPart;
  }else{
   D=p.normUp([p.productUp(Fr,e),p.quotientUp(p.productUp(F,et+2n*p.productUp(prepared.n1,e)),r0)]);
   firstSum+=D;
  }
  derivativeError+=D+T;rows.push({j:term.j,type:term.type,derivative:D,normal_rotation:T,base_normal_cost:normalPart});
 }
 const first=p.productUp(firstFactor,firstSum),quadratic=2n*p.productUp(d,derivativeError)+3n*p.productUp(derivativeError,derivativeError);
 return {first,quadratic,derivative:derivativeError,total:first+quadratic,terms:rows};
}
function cellCertificate(raw,geo,field,knots,prepared,terms,layer,bridge,left,right){
 const base=collarColumns(raw,field,knots,left,right),target=metric(raw,geo,left,right),kernels=terms.map(t=>kernel(t,layer,left,right));
 const radial=[...base.radial],angular=[...base.angular];
 for(let k=0;k<terms.length;k++){
  const t=terms[k],f=kernels[k];if(!f.active)continue;
  const c=prepared.rows[t.j],values=c[t.type],angle=c[t.type+"Theta"];
  for(let axis=0;axis<3;axis++){
   radial[axis]=p.add(radial[axis],p.mul(f.radial,values[axis]));
   angular[axis]=p.add(angular[axis],p.mul(f.value,angle[axis]));
  }
 }
 const dot=(a,b)=>a.map((x,i)=>p.mul(x,b[i])).reduce(p.add);
 const grams=[p.sub(dot(radial,radial),target.E),dot(radial,angular),p.sub(dot(angular,angular),target.r2)];
 const r0=intDown(left),r02=p.floor(r0*r0,S);if(r0<=0n||r02<=0n)throw Error("Nonpositive original radius");
 const entries=[p.bound(grams[0]),p.quotientUp(p.bound(grams[1]),r0),p.quotientUp(p.bound(grams[2]),r02)],center=spectral(...entries);
 const extra=structuredRemainder(prepared,terms,kernels,left,right,bridge);
 return {left:qs(left),right:qs(right),collar_cell:base.cell,center_entries:entries,center_spectral:center,extra,metric_spectral:center+extra.total};
}
function prepare(raw,geo,field,exportReport,bridge,options={}){
 if(exportReport.contact.outer_R!=="1283/5000"||bridge.side!=="outer"||exportReport.identity.canonical!==bridge.canonical||
    exportReport.identity.stored_jet!==bridge.stored_jet)throw Error("Different actual outer interface and bridge");
 if(!exportReport.verification.paid_contact_identical||!exportReport.verification.original_math_prefix_restored_bitwise)throw Error("Unpaid signed center");
 if(bridge.inputs.interface_sha256!==exportReport.identity.paid_centered_interface)throw Error("Bridge and signed export consumed different complete contacts");
 if(packet(bridge.base.E).lo<S||packet(bridge.base.spectral).lo<0n)throw Error("Original radial normalization is unpaid");
 const knots=collarShape(field),{layer,widths}=widthsOf(bridge),prepared=preparedCenters(exportReport.exported);
 return {raw,geo,field,exportReport,bridge,knots,layer,terms:widths,prepared,cells:partition(knots,widths,layer,options.subdivisions||4)};
}
function certify(input,options={}){
 const a=prepare(input.raw,input.geo,input.field,input.exportReport,input.bridge,options),rows=[];let upper=0n;
 for(let k=0;k<a.cells.length;k++){
  const [left,right]=a.cells[k],r=cellCertificate(a.raw,a.geo,a.field,a.knots,a.prepared,a.terms,a.layer,a.bridge,left,right);
  r.cell=k;upper=max(upper,r.metric_spectral);rows.push(r);if(options.onCell)options.onCell(r);
 }
 return {rows,maximum:upper,cells:a.cells.length,same_true_bridge:true};
}
module.exports={hex,knot,tick,finiteHermite,collarShape,collarSeries,seriesBall,collarColumns,checkExactJoin,metric,widthsOf,kernel,partition,readH,hBall,preparedCenters,spectral,structuredRemainder,cellCertificate,prepare,certify};

function run(exportPath,piecewisePath,baselinePath,collarDir,geoPath,bindingPath,out){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
 const encode=x=>JSON.stringify(x,(_,v)=>typeof v==="bigint"?v.toString():v)+"\n",hash=x=>crypto.createHash("sha256").update(x).digest("hex");
 const sha=file=>hash(fs.readFileSync(file)),read=file=>JSON.parse(fs.readFileSync(file));
 const pins={
  "certified_signed_polynomial.cjs":"4461444a24cdcf6a2287c87144de30785e86302a47167714c3eec92dee38bb88",
  "joint_positive_annulus_guard.cjs":"e60cab5f5e3a8995c33c3976748f6da9b5c5e630c85d6c80294c70c2b480b48a",
  "keep_macro_variable_anisotropy.cjs":"b6f37d71a83d829f3ec43900162c9ec7e4fef87608695bc6f51f639247553c0e",
  "joint_interface_wiener.cjs":"01bb5e452f4322dd550fc049a9e83d98f79e5d6dc62fb7d9793b255fbcf60a0a",
  "common_finite_collar_verify.cjs":"3bfff6be6fe31e55946f76316905951150aefcb53706549e77a4969266e94100",
  "joint_cap_extended_dirichlet.cjs":"469599cae906a542b166b903a4bc271b0c893cf0aa507bffbe828929b2a79250",
  "common_piecewise_spatial_bridge.cjs":"ebcd3d3716a907dd867237db1c4d5babbd41db9dcab61df672f973effd19b488",
  "export_common_cap_signed_delta_centers.cjs":"426640ce3e17c58c140b11d6cbad1961c4b87027697b4b8944742c4abd9c6754",
  "common_bound_cap_centered_interfaces.cjs":"74cc309e7c89a6beefac0f0144ac018e6f4007d5a78b76de9b790a37f6d479f4"
 };
 for(const [name,want]of Object.entries(pins))if(sha(path.join(__dirname,name))!==want)throw Error("Changed frozen source "+name);
 const binding=read(bindingPath),files={export_sha256:exportPath,piecewise_bridge_sha256:piecewisePath,centered_bridge_sha256:baselinePath,
  collar_sha256:path.join(collarDir,"collar.json"),collar_raw_sha256:path.join(collarDir,"raw.json"),collar_receipt_sha256:path.join(collarDir,"receipt.json"),geometry_sha256:geoPath,source_sha256:__filename};
 for(const [key,file]of Object.entries(files))if(!/^[0-9a-f]{64}$/.test(binding[key]||"")||sha(file)!==binding[key])throw Error("Changed explicitly bound input "+key);
 for(const key of ["canonical","stored_jet"])if(!/^[0-9a-f]{64}$/.test(binding[key]||""))throw Error("Missing candidate identity "+key);
 if(binding.geometry_sha256!=="acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5")throw Error("The original fixed metric changed");
 const report=read(exportPath),bridge=read(piecewisePath),baseline=read(baselinePath),raw=read(files.collar_raw_sha256),field=read(files.collar_sha256),geo=read(geoPath),receipt=read(files.collar_receipt_sha256);
 if(report.identity.canonical!==binding.canonical||report.identity.stored_jet!==binding.stored_jet||report.identity.collar!==binding.collar_sha256||report.identity.geometry!==binding.geometry_sha256||
    report.identity.raw!=="9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7")throw Error("Different original signed field or collar");
 if(report.sources.driver!==pins["export_common_cap_signed_delta_centers.cjs"]||report.sources.wiener!==pins["joint_interface_wiener.cjs"]||
    report.sources.centered_kernel!=="2b1a01f27ea62fbe01aca61c805f297bc9686a4e593efb7a58c00510d25603b7")throw Error("Different proved signed export");
 if(bridge.inputs.source_sha256!==pins["common_piecewise_spatial_bridge.cjs"]||bridge.inputs.baseline_bridge_sha256!==binding.centered_bridge_sha256||
    baseline.inputs.interface_sha256!==report.identity.paid_centered_interface||baseline.inputs.collar_sha256!==binding.collar_sha256||
    baseline.inputs.collar_receipt_sha256!==binding.collar_receipt_sha256||baseline.driver_source!==pins["common_bound_cap_centered_interfaces.cjs"]||
    baseline.bridge_kernel_source!=="c1048d4d1663fbfb0b29141794758b6b4c560b174398996c1b43c0d6327ce2c3")throw Error("The paid geometry is not from the same actual collar");
 if(baseline.canonical!==binding.canonical||baseline.stored_jet!==binding.stored_jet||bridge.canonical!==binding.canonical||bridge.stored_jet!==binding.stored_jet)throw Error("Different complete bridge");
 const keys=["K","eta","spectral","nz","support","radius","det","E"];
 if(keys.some(k=>["lo","hi","den"].some(v=>bridge.base[k]?.[v]!==baseline.base[k]?.[v])))throw Error("Changed paid base geometry");
 if(receipt.canonical_curve!==binding.canonical||receipt.field!==binding.collar_sha256||!receipt.passes_metric||!receipt.passes_geometry)throw Error("Own collar geometry remains unpaid");
 if(hash(encode(require("./joint_cap_extended_dirichlet.cjs").canonical(raw)))!==binding.canonical)throw Error("Different exact original collar raw");
 const a=prepare(raw,geo,field,report,bridge,{subdivisions:binding.subdivisions||4});
 checkExactJoin(raw,field,a.knots,require("./common_finite_collar_verify.cjs").exactInner(raw,field));
 const identity={canonical:binding.canonical,stored_jet:binding.stored_jet,inputs:Object.fromEntries(Object.keys(files).map(k=>[k,binding[k]])),
  binding_sha256:sha(bindingPath),dependencies:pins,subdivisions:binding.subdivisions||4,cell_partition_sha256:hash(encode(a.cells.map(v=>v.map(qs)))),scale_bits:240};
 fs.mkdirSync(path.dirname(out),{recursive:true});
 const cp=out+".checkpoint.json",rp=out+".rows.jsonl",atomic=(name,value)=>{fs.writeFileSync(name+".next",encode(value));fs.renameSync(name+".next",name);};
 let paid=0,upper=0n,centerUpper=0n,extraUpper=0n,worst=0;
 if(fs.existsSync(cp)){
  const old=read(cp);if(encode(old.identity)!==encode(identity)||old.rows_sha256!==sha(rp))throw Error("Different signed Gram checkpoint");
  paid=old.cells;upper=BigInt(old.maximum);centerUpper=BigInt(old.center_maximum);extraUpper=BigInt(old.extra_maximum);worst=old.worst_cell;
  const text=fs.readFileSync(rp,"utf8").trim(),count=text?text.split("\n").length:0;
  if(count!==paid||paid<0||paid>a.cells.length)throw Error("Incomplete signed Gram checkpoint rows");
 }else{
  if(fs.existsSync(rp)||fs.existsSync(out))throw Error("Preserve existing results with an explicit matching checkpoint");
  fs.writeFileSync(rp,"",{flag:"wx"});
 }
 const save=()=>atomic(cp,{identity,cells:paid,maximum:upper,center_maximum:centerUpper,extra_maximum:extraUpper,worst_cell:worst,rows_sha256:sha(rp)});
 save();const fd=fs.openSync(rp,"a");
 for(let i=paid;i<a.cells.length;i++){
  const [left,right]=a.cells[i],row=cellCertificate(raw,geo,field,a.knots,a.prepared,a.terms,a.layer,bridge,left,right);row.cell=i;
  fs.writeSync(fd,encode(row));fs.fsyncSync(fd);
  if(row.metric_spectral>upper){upper=row.metric_spectral;worst=i;}centerUpper=max(centerUpper,row.center_spectral);extraUpper=max(extraUpper,row.extra.total);paid=i+1;save();
  console.log(JSON.stringify({stage:"same_map_signed_gram",cell:paid,total:a.cells.length,metric_decimal_upper:p.decimalUp(row.metric_spectral,24),maximum_decimal_upper:p.decimalUp(upper,24)}));
 }
 fs.closeSync(fd);
 const oldMetric=packet(bridge.exact.metric_spectral).hi,retained=upper<oldMetric?upper:oldMetric;
 const answer={identity,completed_cells:paid,complete_actual_bridge:paid===a.cells.length,same_true_bridge:true,mesh_refinement:false,
  direct_metric_scaled_upper:upper.toString(),direct_metric_decimal_upper:p.decimalUp(upper,24),retained_metric_scaled_upper:retained.toString(),retained_metric_decimal_upper:p.decimalUp(retained,24),
  preceding_metric_scaled_upper:oldMetric.toString(),center_scaled_upper:centerUpper.toString(),extra_scaled_upper:extraUpper.toString(),worst_cell:worst,
  geometry_reused_from_same_bridge:binding.piecewise_bridge_sha256,unchanged_geometric_bounds:bridge.exact,rows_sha256:sha(rp),scale_bits:240,closed_surface_complete:false};
 atomic(out,answer);console.log(encode(answer).trim());return answer;
}
module.exports.run=run;
if(require.main===module)run(...process.argv.slice(2));
