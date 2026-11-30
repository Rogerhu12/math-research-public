'use strict';
// Correlated Taylor enclosure of the fixed normalized Gram residual.
function correlatedLevel(K,make,data,nt,nu,select=null,threshold=Infinity,batch=16,directional=null){
 const {pt,dec,add,sub,mul,scale,div,hull,sq}=K,zero=pt(0),one=pt(1);
 const abs=q=>Math.max(-q[0],q[1]),grow=(q,r)=>K.ball(q[0]-r,q[1]+r),
 dot=(x,y)=>x.reduce((v,a,i)=>add(v,mul(a,y[i])),zero);
 function sqrt(q){
  if(q[0]<=0)throw Error('positive known metric');
  let a=K.ball(Math.sqrt(q[0])-2e-13,Math.sqrt(q[1])+2e-13);
  if(sq(pt(a[0]))[1]>q[0]||sq(pt(a[1]))[0]<q[1])throw Error('Gram denominator');
  return a;
 }
 function supRoot(q){const a=Math.sqrt(Math.max(0,q[1]))+1e-7;
  if(sq(pt(a))[0]<q[1])throw Error('spectral radical');return a}
 const L=pt(data.phys.length),dS=div(L,pt(2*nt))[1],dU=div(K.U,pt(2*nu))[1]+2e-14;
 const leftEnd=dec(.0001)[1],C=dec(.49),e=dec(.0001),u0=dec(.4),w=dec(.018);
 const f0=add(one,mul(e,sq(sq(u0)))),p0=scale(4,mul(e,mul(u0,sq(u0)))),k0=scale(12,mul(e,sq(u0)));
 const f1=add(add(f0,mul(p0,w)),div(mul(add(scale(2,k0),C),sq(w)),pt(6)));
 const p1=add(p0,scale(.5,mul(add(k0,C),w))),mu=sqrt(div(C,f1));
 function nativeGerm(i,center){
  const t=div(center?pt(i+.5):[i,i+1],pt(nt));
  const x=mul(mu,sub(add(pt(data.phys.cut),mul(L,t)),add(u0,w)));
  if(x[0]<0||x[1]>.23)throw Error('restricted incoming metric germ');
  let c=one,s=x,co=one,si=x;
  for(let j=1;j<=10;j++){
   c=div(mul(c,sq(x)),pt((2*j-1)*2*j));s=div(mul(s,sq(x)),pt(2*j*(2*j+1)));co=add(co,c);si=add(si,s);
  }
  co=grow(co,1e-22);si=grow(si,1e-22);
  const f=add(mul(f1,co),mul(div(p1,mu),si)),p=add(mul(mul(f1,mu),si),mul(p1,co));
  return [sq(f),scale(2,mul(f,p))]
 }
 function slopes(J){
  const [_,V,U,A,B,D]=J;
  return [scale(2,dot(V,A)),scale(2,dot(V,B)),add(dot(A,U),dot(V,B)),
          add(dot(B,U),dot(V,D)),scale(2,dot(U,B)),scale(2,dot(U,D))];
 }
 const mids=Array.from({length:181},(_,k)=>Math.min(nu-1,Math.floor((2*k+1)*nu/362)));
 const wanted=new Set(mids.flatMap(j=>[Math.max(0,j-1),j,Math.min(nu-1,j+1)]));
 const pool=select?[...select]:Array.from({length:nt},(_,i)=>i);
 const prepared=make(nt,nu),cache=new Map();
 let maxUpper=0,lower=0,where=null,lowhere=null,paid=[];
 const failed=[];
 for(let base=0;base<pool.length;base+=batch){
  const ids=new Set(pool.slice(base,base+batch)),rs=new Map(),cs=new Map();
  for(const i of ids){rs.set(i,{full:[],center:[]});cs.set(i,[])}
  function run(side,center,visit){
   const actual=prepared[side][center?1:0];
   const inner=(i,n,u)=>actual(i,n,u);
   inner.onlyRows=ids;inner.metricOnly=true;inner.centerOnly=center;inner.domainCache=cache;
   inner.jetCell=visit;K.prove(nt,nu,prepared[side].kind,inner);
  }
  run('reference',false,(i,j,J,E,F,G)=>{
   if(wanted.has(j)){const [es,eu,,,gs,gu]=slopes(J);rs.get(i).full[j]=[es,eu,gs,gu,E,G]}
  });
  run('reference',true,(i,j,J,E,F,G)=>{if(wanted.has(j))rs.get(i).center[j]=[E,G]});
  for(const i of ids){
   const d=rs.get(i);let e0=zero,g0=zero,es=zero,gs=zero,ec=zero,gc=zero;
   for(let k=0;k<181;k++){
    const j=mids[k],neighbors=[Math.max(0,j-1),j,Math.min(nu-1,j+1)];
    const near=n=>neighbors.map(c=>d.full[c][n]).reduce(hull);
    if(directional){
     e0=add(e0,directional.meanSample(K,d.center[j][0],neighbors.map(c=>d.full[c][1]),k,j,nu));
     g0=add(g0,directional.meanSample(K,d.center[j][1],neighbors.map(c=>d.full[c][3]),k,j,nu));
    }else{
     const diff=Math.abs((k+.5)/181-(j+.5)/nu)*K.U[1]+2e-14;
     e0=add(e0,grow(d.center[j][0],diff*abs(near(1))*(1+1e-12)));
     g0=add(g0,grow(d.center[j][1],diff*abs(near(3))*(1+1e-12)));
    }
    es=add(es,near(0));gs=add(gs,near(2));ec=add(ec,near(4));gc=add(gc,near(5));
   }
   [e0,g0,es,gs,ec,gc]=[e0,g0,es,gs,ec,gc].map(q=>div(q,pt(181)));
   const phys=mul(div([i,i+1],pt(nt)),L),left=phys[0]<=leftEnd,right=sub(L,phys)[0]<=leftEnd;
   let germ=null;
   if(left){const f=nativeGerm(i,false),c=nativeGerm(i,true);germ=[one,c[0],zero,f[1]];ec=hull(ec,one);gc=hull(gc,f[0])}
   if(right){const f=sq(dec(.45));germ=[one,f,zero,zero];ec=hull(ec,one);gc=hull(gc,f)}
   d.goal=[e0,g0,es,gs,ec,gc,germ];d.full=null;d.center=null;
  }
  run('actual',false,(i,j,J,E,F,G)=>{cs.get(i)[j]=slopes(J)});
  const radialMax=new Map();
  run('actual',true,(i,j,J,E,F,G)=>{
   const [e0,g0,es,gs,ec,gc,germ]=rs.get(i).goal,d=cs.get(i)[j];
   function difference(z,q,rad,ang,der){return grow(sub(z,q),
      (dS*abs(sub(rad,der))+dU*abs(ang))*(1+1e-12)+1e-14)}
   let ex=difference(E,e0,d[0],d[1],es),gz=difference(G,g0,d[4],d[5],gs);
   const fy=grow(F,(dS*abs(d[2])+dU*abs(d[3]))*(1+1e-12)+1e-14);
   let ccX=sub(E,e0),ccZ=sub(G,g0),ce=e0,cg=g0;
   if(germ){ex=hull(ex,difference(E,germ[0],d[0],d[1],germ[2]));
     gz=hull(gz,difference(G,germ[1],d[4],d[5],germ[3]));
     ccX=hull(ccX,sub(E,germ[0]));ccZ=hull(ccZ,sub(G,germ[1]));ce=hull(ce,germ[0]);cg=hull(cg,germ[1]);}
   const X=div(ex,ec),Y=div(fy,sqrt(mul(ec,gc))),Z=div(gz,gc);
   const tr=scale(.5,add(X,Z)),di=scale(.5,sub(X,Z));
   let up=Math.min(K.ball(0,Math.max(abs(X),abs(Z))+abs(Y))[1],K.ball(0,abs(tr)+supRoot(add(sq(di),sq(Y))))[1]);
   if(!germ&&directional?.rotatedUpper&&!(up<directional.rotateAtOrAbove)){
    const radial=[sub(d[0],es),d[2],sub(d[4],gs)],angular=[d[1],d[3],d[5]];
    up=Math.min(up,directional.rotatedUpper(K,[ccX,F,ccZ],radial,angular,e0,g0,ec,gc,dS,dU));
   }
   if(up>maxUpper){maxUpper=up;where=[i,j]}
   radialMax.set(i,Math.max(radialMax.get(i)||0,up));
   // Rigorous point witnesses at the actual cell centers. Signed test
   // directions have exact rational Rayleigh denominator 1+q^2.
   const A=div(ccX,ce),B=div(F,sqrt(mul(ce,cg))),D=div(ccZ,cg);
   const cur=Math.max(A[0],-A[1],D[0],-D[1],0);
   if(cur>lower){lower=cur;lowhere=[i,j]}
   for(const q of [-2,-1,-.5,.5,1,2]){
     const ray=div(add(A,add(scale(2*q,B),scale(q*q,D))),pt(1+q*q));
     const l=Math.max(ray[0],-ray[1]);if(l>lower){lower=l;lowhere=[i,j]}
   }
  });
  for(const [i,v] of radialMax){if(v<threshold)paid.push([i,v]);else failed.push(i)}
  if(prepared.clear)prepared.clear();
 }
 return {nt,nu,rows:pool.length,upper:maxUpper,upper_cell:where,lower,lower_cell:lowhere,paid,failed};
}
function bindings(K,P,F,data,raw,field){
 return function make(nt,nu){
  const store=[new Map(),new Map()];
  const providers=[false,true].map(centerOnly=>P.prefixProvider(K,raw,data.phys.cut,{...data.phys,nu,centerOnly},data.kind));
  function family(f){return data.kind==='pairs'?{p:f.shape[0],q:f.shape[1]}:f.shape[0]}
  function bind(f){
   const result=[false,true].map((center,idx)=>{
    const spl=F.fittedSpline(K,f,data.phys.length,nu,center),cache=store[idx];
    return function(i,n,a){
     if(n!==nt||a!==nu)throw Error('mesh identity');
     if(!cache.has(i))cache.set(i,providers[idx](i,n,a));
     const native=cache.get(i),q=spl(i,n);if(native===null)return q;
     return q.map((jet,j)=>jet.map((axis,k)=>axis.map((v,b)=>K.add(v,native[j][k][b]))));
    };
   });
   result.kind=family(f);return result;
  }
  return {reference:bind(data.reference),actual:bind(field),clear:()=>store.forEach(m=>m.clear())};
 }
}
function main(){
 const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
 const K=require('./3f95_short_toroidal_arch_bounds.cjs'),P=require('./3f95_short_toroidal_incoming_bounds.cjs'),
 F=require('./3f95_short_toroidal_fitted_bounds.cjs');
 const [manifest,packet,output,nn='640',aa='512',depth='3']=process.argv.slice(2);
 if(!output)throw Error('Expected manifest fitted-packet out [initial-radial initial-angular levels]');
 const hash=bytes=>crypto.createHash('sha256').update(bytes).digest('hex');
 const base=fs.readFileSync(manifest),payload=fs.readFileSync(packet),rec=JSON.parse(base),data=JSON.parse(payload);
 const bytes=fs.readFileSync(path.join(path.dirname(manifest),rec.payload_file));
 const nt=Number(nn),nu=Number(aa),levels=Number(depth);
 if(!Number.isSafeInteger(nt)||nt<64||!Number.isSafeInteger(nu)||nu<512||(nu&(nu-1))||
    !Number.isSafeInteger(levels)||levels<1||levels>5||nu*2**(levels-1)>16384)throw Error('unregistered partition');
 if(hash(base)!=='7953a3b79fa2f372e34bb7fca033b4b7aaebe7fb72b235f1c3cd17861673531e'||
    hash(bytes)!=='5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90'||
    data.schema!=='real-torus-fit-and-frozen-reference-bernstein-v1'||data.donor!==rec.payload_sha256||
    data.phys.cut!==.7292||data.phys.length!==1.4679531693636219||data.phys.fraction!==.44||data.phys.threshold!==12||
    data.phys.rate!==.6||data.phys.width!==.0001||data.phys.reference_coefficients!==data.reference_coefficient||
    !data.parent_archive||!data.parent||!data.parent_coefficient||data.fitted_archive===data.parent_archive)throw Error('mathematical input identity');
 const m=rec.s.findIndex((v,i)=>v<=data.phys.cut&&rec.s[i+1]>data.phys.cut);
 if(m<0)throw Error('native cut leaves the certified positive-length sleeve');
 const raw=[...rec.s.slice(m,m+2)];for(const i of [m,m+1])raw.push(Array.from({length:9*961},(_,j)=>bytes.readDoubleLE((i*9*961+j)*8)));
 const makeParent=bindings(K,P,F,data,raw,data.parent),makeChild=bindings(K,P,F,data,raw,data.actual);
 const pt=4096,pu=Math.max(1024,nu),focus=[.045906474820143886,.16101438848920863,.15379646017699117,.19698561151079136,.04760176991150442,.02,.119];
 const indices=new Set(focus.map(x=>Math.floor(x*pt)));
 const parent=correlatedLevel(K,makeParent,data,pt,pu,indices,Infinity,Math.max(1,Math.floor(4096/pu)));
 const goal=.995*parent.lower;
 if(!(goal>0))throw Error('original parent lower witness is zero');
 console.log(JSON.stringify({stage:'true_frozen_torus_parent_continuous_witness',parent:data.parent_archive,
   target:data.target,point:parent.lower_cell,grid:[pt,pu],lower:parent.lower,requested:goal}));
 let pending=null,covered=0,maxPaid=0,maxAbs=Infinity,lower=0,bestPoint=null,history=[];
 const finest=nt*2**(levels-1);
 for(let j=0;j<levels;j++){
  const n=nt*2**j,a=nu*2**j;
  const row=correlatedLevel(K,makeChild,data,n,a,pending,goal,Math.max(1,Math.floor(4096/a)));
  if(row.lower>lower){lower=row.lower;bestPoint=[n,a,...row.lower_cell]}
  for(const [i,v] of row.paid){maxPaid=Math.max(maxPaid,v);covered+=finest/n}
  maxAbs=Math.min(maxAbs,Math.max(maxPaid,row.upper));
  const r={radial:n,angular:a,rows:row.rows,paid:row.paid.length,unresolved:row.failed,upper_current:row.upper,
    upper_past_and_current:maxAbs,upper_cell:row.upper_cell,child_lower:lower,parent_lower:parent.lower,
    covered_units:covered,total_units:finest};
  history.push(r);console.log(JSON.stringify({stage:'true_frozen_torus_correlated_level',...r,unresolved:row.failed.length}));
  if(!row.failed.length){pending=null;break}
  pending=new Set(row.failed.flatMap(i=>[2*i,2*i+1]));
 }
 if(covered>finest||(pending===null)!==(covered===finest))throw Error('nonpartition of the physical annulus');
 const complete=covered===finest,strict=maxAbs<parent.lower;
 const out={schema:'whole-torus-same-frozen-metric-correlated-continuous-Gram-v1',kind:data.kind,
  donor:data.donor,target:data.target,reference:data.reference_archive,actual:data.fitted_archive,
  actual_coefficient:data.fitted_coefficient,parent:data.parent_archive,parent_coefficient:data.parent_coefficient,
  parent_lower:parent.lower,parent_point:[pt,pu,...parent.lower_cell],child_upper:maxAbs,
  child_lower:lower,child_point:bestPoint,all_requested_cells:complete,strict_same_metric_decrease:strict,
  input:hash(payload),source:hash(fs.readFileSync(__filename)),kernels:['arch_bounds','incoming_bounds','fitted_bounds'].map(
    s=>hash(fs.readFileSync(require.resolve('./3f95_short_toroidal_'+s+'.cjs')))),history};
 fs.writeFileSync(output,JSON.stringify(out)+'\n',{flag:'wx'});
 console.log(JSON.stringify({stage:'true_torus_correlated_whole_Gram',target:data.target,parent:data.parent_archive,
  child:data.fitted_archive,old_lower:parent.lower,new_upper:maxAbs,new_lower:lower,strict_same_metric_decrease:strict,
  covered,finest,receipt:hash(fs.readFileSync(output))}));
 if(!strict)process.exitCode=1;
}
if(typeof module!=='undefined')module.exports={correlatedLevel,bindings};
if(typeof module!=='undefined'&&require.main===module)main();
