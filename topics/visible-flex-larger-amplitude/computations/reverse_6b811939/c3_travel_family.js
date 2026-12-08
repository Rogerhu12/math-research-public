'use strict';
const S=require('./c3_frozen_arc_design'),A=require('./c3_dynamic_shoulder_case'),I=require('./c3_inherit_time'),C=require('./c3_selected_case');
function travel(L,K,J,t){
 const m=S.controls(L,K,J),h=t*Math.PI/3,mean=(1-Math.cos(3*h))/2;
 function angular(p){const a=m.angular(p),b=m.angular(p+h);return a.map((v,j)=>v.map((x,k)=>j<2?x*mean:x-b[j][k]));}
 return {...m,angular};
}
function shifted(r,t){
 const M=r.M,Q=r.angle.length;let shift=0;while(shift<Q&&Math.abs(3*shift/Q-t/2-Math.round(3*shift/Q-t/2))>1e-12)shift++;if(shift===Q)throw Error('phase not exactly representable on angular mesh');
 const h=2*Math.PI*shift/Q,c=Math.cos(h),s=Math.sin(h),rows=M.rows.map(z=>({...z,e:z.e.map((v,i)=>({...v,base:z.e[(i+shift)%Q].base})),y:z.y.map((v,i)=>z.y[(i+shift)%Q].map(p=>[c*p[0]+s*p[1],-s*p[0]+c*p[1],p[2]]))}));
 return {...r,M:{...M,rows},shift,off:h};
}
const o={...A.options,k:14,j:6,rb:17,qb:5,gram:.018,curv:2,gauss:.7,diam:4.932,gw:1.4,cw:.12,kw:.0001,gmax:.75,cmax:.14,kmax:.00005,dw:.1,iters:12,damp:.002};
const grid={...A.train,Q:64,rad:60,steps:165},phases=[.125,.25,.375,.5,.625,.75,.875,1];
function build(get,read,gr,opt,ts,feedback=false){
 const b=I.compile(read).data(get,read,gr,0),tmp={exports:{}},body=read('c3_dynamic_shoulder_case'),h='full?controls:S.controls';
 if(!body.includes(h))throw Error('dynamic fitter basis signature');
 new Function('module','require','process','travel',body.replace(h,'(L,K,J)=>travel(L,K,J,portion)'))(tmp,n=>n.endsWith('c3_dynamic_material')?{data:(_,__,___,t)=>shifted(b,t)}:require(n),{argv:[]},travel);
 const mods=ts.map(t=>tmp.exports.plan(get,read,t,gr,opt).model),at=ts.indexOf(1),end=mods[at<0?mods.length-1:at];if(feedback)feedback(b);
 function evaluate(z,lin=false){const rr=mods.map(m=>m.evaluate(z,lin)),out={rows:[],loss:0,max:[0,0,0],D:0,C:0,CD:0,phases:rr.map((a,i)=>[ts[i],a.max[0],a.C,a.D,a.max[2]])};
  const k=rr.reduce((a,v,i)=>v.loss>rr[a].loss?i:a,0);for(let i=0;i<rr.length;i++){const v=rr[i],w=.75/rr.length+(i===k?.25:0);out.loss+=w*v.loss;if(lin)for(const r of v.rows)out.rows.push({...r,w:r.w*w});
  for(let j=0;j<3;j++)out.max[j]=Math.max(out.max[j],v.max[j]);out.D=Math.max(out.D,v.D);out.C=Math.max(out.C,v.C);out.CD=Math.max(out.CD,v.C*v.D);}return out;
 }return {evaluate,n:end.n,anchor:end.anchor,arc:b.arcCheck};
}
function solve(get,read,opt=o){
 const m=build(get,read,grid,opt,phases),v=C.solve(m,Array(m.n).fill(0),opt);return {...v,arc:m.arc};
}
module.exports={travel,shifted,o,grid,phases,build,solve};if(require.main===module){const fs=require('fs'),path=require('path'),dir=process.argv[2],get=n=>JSON.parse(fs.readFileSync(path.join(dir,n+'.json'),'utf8')),read=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8'),r=solve(get,read),out=path.join(dir,'travel.json');
 fs.writeFileSync(out+'.part',JSON.stringify(r)+'\n');fs.renameSync(out+'.part',out);console.log(JSON.stringify({...r,z:undefined}));}
