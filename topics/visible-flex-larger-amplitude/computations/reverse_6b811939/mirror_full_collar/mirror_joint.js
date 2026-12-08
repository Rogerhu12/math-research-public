'use strict';
const {run}=require('./division_free_collar');
function root(word,amp,opt,initial=null){const J=opt.J||5,mi=J+1,eps=opt.eps||.000005;let x=word.slice(),y=initial,hist=[];
 function loss(v){return Math.max(v.max,...v.m.map(Math.abs));}
 for(let it=0;it<(opt.iter||28);it++){const d=run(x,amp,{...opt,evalOnly:2},y);y=d.y;const m=d.m,er=loss(d);hist.push([x.slice(),er,m.slice()]);if(er<1e-10)return {x,y:Array.from(y),hist,err:er};
 const rhs=[d.res.map(v=>-v)];for(let j=0;j<2;j++){const X=x.slice();X[j]+=eps;const z=run(X,amp,{...opt,evalOnly:1},y);rhs.push(z.res.map((v,i)=>(d.res[i]-v)/eps));}
 const [v,a,b]=d.mat.solve(rhs),p=-m[0]-v[mi],q=-m[1]-v[mi+1],det=a[mi]*b[mi+1]-b[mi]*a[mi+1],dx=[(p*b[mi+1]-q*b[mi])/det,(a[mi]*q-a[mi+1]*p)/det];
 let ok=false;for(let h=1;h>1e-5;h/=2){const X=x.map((t,i)=>t+(i<2?h*dx[i]:0)),Y=y.map((t,i)=>t+h*(v[i]+dx[0]*a[i]+dx[1]*b[i]));try{const s=run(X,amp,{...opt,evalOnly:1},Y);if(loss(s)<er){x=X;y=Y;ok=true;break;}}catch{}}
 if(!ok)break;}return {x,y:Array.from(y),hist,err:hist.at(-1)[1]};}
module.exports={root};