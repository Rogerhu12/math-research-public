"use strict";
// Batched numerical six-jets of the exact R414/R416 family on requested material rows.
// Default is the raw shell frame. held=true fixes every point of the complete rigid grip.
function build(source){
 function one(a,x,y){if(a.split(x).length!==2)throw Error("R414 numerical core marker: "+x);return a.replace(x,y);}
 let s=one(source,"ng=4,dx=1e-5) {","ng=4,dx=1e-5,request) {");
 s=one(s,"const edges=[...ticks.values()]","for(const y of request.ys){const v=y/W;push(v);obs.push(v);}\n const edges=[...ticks.values()]");
 s=one(s,"const t=Math.PI*j/(nt-1),c=Math.cos(t)","const t=request.phases[j],c=Math.cos(t)");
 s=one(s,"if(ng<3||nt<2||nx<0)","if(ng<3||nt<1||nx<0)");
 s=one(s,"const G=Array.from({length:4},()=>new Float64Array(NN));","const G=Array.from({length:4},()=>new Float64Array(NN)),E=new Float64Array(NN),F=new Float64Array(NN);");
 s=one(s,"function point(i,pr){","const hy=new Float64Array(NN),hay=new Float64Array(NN),ga2=new Float64Array(NN);\n  function point(i,pr){");
 s=one(s,"const hh=p*y,hx","hy[i]=y;hay[i]=ya;ga2[i]=pr[0]**2+pr[1]**2;\n   const hh=p*y,hx");
 s=one(s,"point(e.r,pre);}\n }","point(e.r,pre);}\n"+
   "  let pot=0,pota=0;function ef(i,uu,ua){const shift=pp*uu+p*p*ua;E[i]+=(shift*(shift-2)+p*p*ga2[i])/48;F[i]+=p*hy[i]*shift/48;}\n"+
   "  ef(0,0,0);for(const cell of intervals){for(let j=0;j<ng;j++){let u=pot,ua=pota;for(let k=0;k<ng;k++){const w=W*cell.h*iw[j][k];u+=w*hy[cell.n[k]];ua+=w*hay[cell.n[k]];}ef(cell.n[j],u,ua);}for(let k=0;k<ng;k++){const w=W*cell.h*ws[k];pot+=w*hy[cell.n[k]];pota+=w*hay[cell.n[k]];}ef(cell.r,pot,pota);}\n }");
 s=one(s,"return {a,p,pp,ppp,G,rho};","return {a,p,pp,ppp,G,rho,E,F};");
 s=one(s,"let top=0,site=[]","return ("+materialRows.toString()+")({spatialData,physicalJets,request,obsY,obsKeys,timed,W,T});\n let top=0,site=[]");
 s=one(s,"function start(nx,nt,ng,dx){","function start(nx,nt,ng,dx,request){");
 return one(s,"return observe(P,model,M,nx,nt,ng,dx);","return observe(P,model,M,nx,nt,ng,dx,request);");
}
function materialRows({spatialData,physicalJets,request,obsY,obsKeys,timed,W,T}){
 const nearest=y=>{let i=0;for(let j=1;j<obsY.length;j++)if(Math.abs(W*obsY[j]-y)<Math.abs(W*obsY[i]-y))i=j;
  if(Math.abs(W*obsY[i]-y)>6e-15)throw Error("material y lookup");return i;};
 const picks=request.ys.map(nearest),heldY=nearest(.005),native=spatialData(.111);native.x=0;
 const center=timed.map((_,j)=>physicalJets(native,j).out);
 const register=timed.map((row,j)=>({angle:T*row.c,grip:center[j][heldY][0].slice()}));
 const plateau=(x,y)=>[[x,y,0],[1,0,0],[0,1,0],[0,0,0],[0,0,0],[0,0,0]];
 function ring(x){
  if(!Number.isFinite(x)||Math.abs(x)>.42000000000000004)throw Error("outside original patch x");
  const ax=Math.abs(x),sgn=x<0?-1:1,fixed=ax>=.42,central=ax<=.111;
  let d=central?native:null;if(!fixed&&!central){d=spatialData(ax);d.x=ax;}
  const target=picks.map(i=>fixed?[1,0,1]:[1+d.E[obsKeys[i]],sgn*d.F[obsKeys[i]],1+d.G[0][obsKeys[i]]]);
  const jets=timed.map((_,j)=>{const all=fixed?null:central?center[j]:physicalJets(d,j).out,
    reg=register[j],c=Math.cos(reg.angle),s=Math.sin(reg.angle);
   return picks.map((i,k)=>{const y=request.ys[k],flat=fixed||Math.abs(y)>=4*W;
    const raw=flat?plateau(ax,y):all[i];return raw.map((v,k)=>{
     const h=(k===1||k===4)?sgn:1,a=sgn*h*(central&&k===0?ax:v[0]),b=h*v[1],d=h*v[2];
     if(!request.held)return [a,b,d];const Y=b-(k?0:reg.grip[1]),Z=d-(k?0:reg.grip[2]);
     return [a,(k?0:.005)+c*Y+s*Z,-s*Y+c*Z];});});});
  return {x,jets,target};
 }
 return {register,ring};
}
function create(request){
 const fs=require("fs"),path=require("path"),crypto=require("crypto"),file="3f95_r262_spatial_wing_analytic_jets.cjs",
 text=fs.readFileSync(path.join(__dirname,file),"utf8");
 if(crypto.createHash("sha256").update(text).digest("hex")!=="408f5f2618bf3528e3080db3abaa1009acf7df1233c7804d9fb1375ca00c068d")throw Error("analytic R414 physical source");
 if(!request||!Array.isArray(request.ys)||!request.ys.length||request.ys.some(v=>!Number.isFinite(v)||Math.abs(v)>.0388)||
    !Array.isArray(request.phases)||!request.phases.length||request.phases.some(v=>!Number.isFinite(v)||v<0||v>Math.PI)||
    !Number.isInteger(request.ng||5)||(request.ng||5)<3||(request.ng||5)>9)throw Error("ys, phases and order");
 const start=Function("module","require","__dirname",build(text)+"\nreturn start;")({},require,__dirname);
 return start(1,request.phases.length,request.ng||5,1e-5,request);
}
function main(input,prefix){
 const fs=require("fs"),conf=JSON.parse(fs.readFileSync(input,"utf8")),api=create(conf);
 if(!Array.isArray(conf.xs)||!conf.xs.length)throw Error("xs");
 const jf=fs.openSync(prefix+".jets.f64","wx"),gf=fs.openSync(prefix+".target.f64","wx");
 function write(fd,arr){const b=Buffer.alloc(8*arr.length);arr.forEach((v,i)=>{if(!Number.isFinite(v))throw Error("nonfinite physical table");b.writeDoubleLE(v,8*i);});fs.writeFileSync(fd,b);}
 try{for(const x of conf.xs){const r=api.ring(x);write(jf,r.jets.flat(3));write(gf,r.target.flat());}}finally{fs.closeSync(jf);fs.closeSync(gf);}
 return {layout:"little-endian float64 C order",jets:[conf.xs.length,conf.phases.length,conf.ys.length,6,3],
 target:[conf.xs.length,conf.ys.length,3],jetOrder:["P","V","U","A","B","C"],targetOrder:["E","F","G"],targetIdentity:"R407 original fixed 48-phase metric",held:Boolean(conf.held),register:api.register};
}
if(typeof module!=="undefined")module.exports={build,create,main};
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(main(process.argv[2],process.argv[3])));
