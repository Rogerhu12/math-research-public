'use strict';
const S=require('./c3_frozen_arc_design'),A=require('./c3_selected_case'),B=require('./c3_dynamic_material'),C=require('./c3_cap_height_band');
function controls(L,K,J){
 const old=S.controls(L,K,J),d=3+6*J;
 function angular(q){const a=old.angular(q);a.push([0,1,0,-1,0,0,0,-1,0]);
 for(let j=1;j<=J;j++){const k=3*j,s=Math.sin(k*q),c=Math.cos(k*q);a.push([s,0,0,k*c,s,0,-(k*k+1)*s,2*k*c,0],[0,c,0,-c,-k*s,0,2*k*s,-(k*k+1)*c,0],[0,0,s,0,0,k*c,0,0,-k*k*s]);}return a;}
 function radial(s){return old.radial(s).map(([k,...b])=>[k/old.d*d,...b]);}
 return {angular,radial,d,n:K*d};
}
const options={...A.options,k:13,j:5,rb:21,qb:6,gram:.017,curv:1.996,gauss:.65,diam:4.935,gw:1.6,cw:.05,kw:.00009,gmax:.7,cmax:.1,kmax:.00004,dw:.14,iters:12,damp:.0025,disp:.06,cloudRings:54,steps:175};
const train={Q:64,rad:70,steps:175,knots:false,K:16,J:5,cut:1.65},fine={Q:128,rad:106,steps:290,knots:true,K:16,J:5,cut:1.65};
function plan(get,read,portion,grid,o){
 const r=B.data(get,read,grid,portion),chi=get('true-chart'),M=r.M;
 let code=read('c3_selected_geometry'),swap=(x,y)=>{if(!code.includes(x))throw Error('phase world signature '+x.slice(0,30));code=code.replace(x,y);};
 const i=code.indexOf('const p=phi[j]+integr[j]-integr[0]'),j=code.indexOf('const jets=m.base.map',i);if(i<0||j<=i)throw Error('fixed world target signature');
 code=code.slice(0,i)+'const p=phi[j],I=m.I,K=m.Kg;'+code.slice(j);
 swap('basis=S.controls(L,o.k,o.j)','basis=phaseBasis(L,o.k,o.j)');
 swap('for(const comp of [0,2])','for(const comp of markComponents)');
 swap('for(let j=0;j<=Q/2;j++)','for(let j=0;j<(fullAngular?Q:Q/2+1);j++)');
 swap('fq=Math.min(par,2*Math.PI/3-par)','fq=fullAngular?par/2:Math.min(par,2*Math.PI/3-par)');
 swap('cap.push([l*x[0],l*x[1],h+sign*l*x[2]])','cap.push([l*(ca*x[0]+sa*x[1]),l*(-sa*x[0]+ca*x[1]),h+sign*l*x[2]])');
 const m={exports:{}},full=Math.abs(portion-1)>1e-12&&portion!==0;
 new Function('module','require','phaseBasis','fullAngular','markComponents','ca','sa',code)(m,require,full?controls:S.controls,full,full?[0,1,2]:[0,2],Math.cos(r.off),Math.sin(r.off));
 const model=m.exports.prepare(M,Array(M.model.n).fill(0),chi,{k:16,j:6},null,o);return {model,arc:r.arcCheck,shift:r.shift};
}
function stage(get,read,portion,mode){
 const fit=mode==='fit',o=fit?options:{...options,cloudRings:95,steps:fine.steps},p=plan(get,read,portion,fit?train:fine,o);
 if(fit){const r=A.solve(p.model,Array(p.model.n).fill(0),o);return {...r,portion,arc:p.arc,shift:p.shift};}
 const v=get(portion===1?'end-phase':'mid-phase'),start=p.model.evaluate(Array(p.model.n).fill(0)),last=p.model.evaluate(v.z);delete start.rows;delete last.rows;return {portion,arc:p.arc,shift:p.shift,start,last};
}
module.exports={stage,plan,options,train,fine,controls};if(require.main===module){const fs=require('fs'),path=require('path'),dir=process.argv[2],h=Number(process.argv[3]),mode=process.argv[4],get=n=>JSON.parse(fs.readFileSync(path.join(dir,n+'.json'),'utf8')),read=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8'),r=stage(get,read,h,mode);if(mode==='fit'){const p=path.join(dir,(h===1?'end-phase':'mid-phase')+'.json');fs.writeFileSync(p+'.part',JSON.stringify(r)+'\n');fs.renameSync(p+'.part',p);console.log(JSON.stringify({...r,z:undefined}));}else console.log(JSON.stringify(r));}
