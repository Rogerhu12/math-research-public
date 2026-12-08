'use strict';
const H=require('./c2_polarized_curve_family'),M=require('./c2_polarized_rotation_design'),A=require('./c2_polarized_amplitude_price');
const seed=[.2303349566390779,1.8592473751114116,-.37211692717080924,2.2586617912371993,.8959815739070741,.6957580945635177,-.07331500984570394,.012928464261692616,.06054273243825814,-.018198331496961682,-.036245953310013415,-.02390837064135576];
function assess(p,n=32){const v=M.assess(p,n,12);if(!v)return null;const pr=H.call(()=>A.price(v.w,n,12)),x=pr.price,P=v.P;
 return {P,w:v.w,b:v.b,root:v.root,CD:v.CD,h:v.h,ratio:v.ratio,sign:v.bad,price:x,mean:pr.motherMean,mode4:pr.mode4,rho:x*v.b**3};}
function run(num=432,emit=()=>{}){const init=assess(seed),pool=[{...init,score:Math.abs(init.price)}],good=[],all=[];let rng=619327;
 const z=()=>{rng=(Math.imul(1664525,rng)+1013904223)>>>0;return rng/4294967296;};
 let got=0,neg=0;for(let i=0;i<num;i++){const base=i<20?seed:pool[Math.floor(z()*Math.min(10,pool.length))].P,
 s=(i%4===0?1.4:i%4===1?.38:.8)*(.5+.8*z()),width=[.14,.052,.08,.12,.08,.12,.04,.04,.04,.055,.065,.055],p=base.map((v,j)=>v+s*width[j]*(z()+z()-1));let x;try{x=assess(p);}catch(e){}if(!x)continue;got++;
 const feasible=x.CD<=9.92&&x.h<.995&&x.ratio>=.2015&&x.sign===0,score=Math.abs(x.price)+4*Math.max(x.CD-9.73,0)**2+500*Math.max(x.h-.988,0)**2+600*Math.max(.2024-x.ratio,0);
 if(x.price<0)neg++;if(feasible)good.push({...x,i});pool.push({...x,i,score});pool.sort((a,b)=>a.score-b.score);pool.length=Math.min(pool.length,14);if(i%40===39)emit({i,got,feasible:good.length,neg,best:pool[0].price});}
 good.sort((x,y)=>Math.abs(x.price)-Math.abs(y.price));return {num,got,neg,feasible:good.length,top:good.slice(0,8),above:good.find(x=>x.price>0),below:good.find(x=>x.price<0),penalty:pool[0]};}
module.exports={seed,assess,run};if(require.main===module)console.log(JSON.stringify(run(432,x=>console.log(JSON.stringify(x)))));