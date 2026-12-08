'use strict';
const M=require('./c3_long_mother_direction'),B=require('./c3_joint_mother_direction'),R=require('./c3_long_mother_refine');
const dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0);
function productCone(b,ref,gr,dD){
 const x=ref.x,D=ref.D,f=M.geom(b,x),points=[];for(const s of b.st){for(let j=0;j<=64;j++){const p=Math.PI*j/192,v=f(s,p)[15];if(v*D>9.62)points.push([s,p,v]);}}
 const cols=x.map((_,k)=>{const lo=x.slice(),hi=x.slice(),e=.0001;lo[k]-=e;hi[k]+=e;const a=M.geom(b,lo),c=M.geom(b,hi);return points.map(([s,p,v])=>D*(c(s,p)[15]-a(s,p)[15])/(2*e)+v*dD[k]);});
 const base=points.map(([s,p,c],j)=>{const a=cols.map(v=>v[j]);return [a,9.965-c*D,dot(a,a)];}).filter(r=>r[2]>1e-12);
 return trust=>{const mag=Math.max(...gr.map(Math.abs)),step=gr.map(v=>-trust*v/mag),rows=base.map(r=>[...r,0]);for(let k=0;k<x.length;k++)for(const sg of [-1,1]){const a=x.map((_,j)=>k===j?sg:0);rows.push([a,trust,1,0]);}let its=0;for(;its<500;its++){let gap=0;for(const r of rows){const n=Math.max(0,r[3]+(dot(r[0],step)-r[1])/r[2]),d=n-r[3];if(d){for(let k=0;k<x.length;k++)step[k]-=d*r[0][k];r[3]=n;gap=Math.max(gap,Math.abs(d)*Math.sqrt(r[2]));}}if(gap<1e-9)break;}return {step,its,sites:points.length,active:rows.filter(y=>y[3]>1e-8).length};};
}
function next(b,ref,rounds=10,log=()=>{}){
 const history=[];for(let it=0;it<rounds;it++){const x=ref.x,h=.003,rows=[];for(let k=0;k<x.length;k++){const a=x.slice(),c=x.slice();a[k]-=h;c[k]+=h;rows.push([M.state(b,a),M.state(b,c)]);}
  const gr=rows.map(([a,b])=>(b.cost-a.cost)/(2*h)),dD=rows.map(([a,b])=>(b.D-a.D)/(2*h)),project=productCone(b,ref,gr,dD),coarse=[],tested=[];for(const t of [.009,.025,.049,.075]){const z=project(t),v=M.state(b,x.map((n,k)=>n+z.step[k]));coarse.push({t,its:z.its,sites:z.sites,active:z.active,v});}
  let win=ref;const good=v=>v.CD<9.999&&v.ratio>.2005&&v.support>.53;for(const p of coarse.filter(k=>good(k.v)).sort((a,b)=>a.v.cost-b.v.cost)){const f=M.state(b,p.v.x,R.fine);tested.push(f);if(good(f)&&f.cost<win.cost)win=f;}
  history.push({it,rows:rows.map(pair=>pair.map(y=>[y.cost,y.D,y.CD])),coarse,tested,accepted:win!==ref});log({it,accepted:win!==ref,ref:win});if(win===ref)break;ref=win;
 }return {ref,history};
}
function run(get,read){const b=B.seed(get,read),one=M.run(get,read),ref=one.full.filter(R.pass).sort((a,b)=>a.cost-b.cost)[0],a=R.advance(b,ref,3);return next(b,a.ref);}
module.exports={productCone,next,run};
if(require.main===module){const fs=require('fs'),path=require('path'),dir=process.argv[2],get=n=>JSON.parse(fs.readFileSync(path.join(dir,n+'.json'),'utf8')),read=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8');console.log(JSON.stringify(run(get,read)));}
