'use strict';
function orbits(nr,mu,nt){
 const na=2*mu+1,nrslots=2*nr+1,n=3*na*nrslots*nt,used=new Uint8Array(n),kept=[],forbidden=[];
 function action(i){
  const w=i%3,slot=Math.floor(i/3),a=slot%na,radial=Math.floor(slot/na)%nrslots;
  const k=Math.ceil(a/2),turn=k%4,isCos=a%2===1,swap=a>0&&turn%2===1;
  const targetA=swap?(isCos?a+1:a-1):a;
  const angularSign=turn===2||turn===1&&a>0&&!isCos||turn===3&&isCos?-1:1;
  const radialSign=radial>0&&radial%2===0?-1:1;
  const worldSign=w===0?1:-1,targetWorld=w===2?2:1-w;
  return [3*(slot-a+targetA)+targetWorld,angularSign*radialSign*worldSign];
 }
 for(let i=0;i<n;i++)if(!used[i]){
  let j=i,sign=1;const q=[];
  do{if(used[j]||q.length>=4)throw Error('invalid order-four action');
   used[j]=1;q.push([j,sign]);const [next,m]=action(j);j=next;sign*=m;
  }while(j!==i);
  (sign===1?kept:forbidden).push(q);
 }
 return {n,kept,forbidden};
}
const view=new DataView(new ArrayBuffer(8));
function units(x){
 view.setFloat64(0,x,false);const u=view.getBigUint64(0,false),e=Number((u>>52n)&2047n);
 if(e===2047)throw Error('nonfinite field coefficient');
 let m=u&((1n<<52n)-1n);if(e)m=(m+(1n<<52n))<<BigInt(e-1);
 return u>>63n?-m:m;
}
function rounded(n){
 if(!n)return 0;const sign=n<0n?-1:1,a=n<0n?-n:n,shift=Math.max(2,a.toString(2).length-53);
 const b=BigInt(shift),low=a&((1n<<b)-1n),half=1n<<(b-1n);let kept=a>>b;
 if(low>half||low===half&&(kept&1n))kept++;
 return sign*Number(kept)*2**(shift-1076);
}
function canonical(c,nr,mu,nt){
 const group=orbits(nr,mu,nt);if(c.length!==group.n)throw Error('coefficient dimensions');
 const out=new Float64Array(c.length);
 for(const q of group.kept){
  const sum=q.reduce((v,[i,s])=>v+BigInt(s)*units(c[i]),0n),shift=q.length===1?2:q.length===2?1:0;
  const representative=rounded(sum<<BigInt(shift));
  for(const [i,sign] of q)out[i]=sign*representative;
 }
 return out;
}
module.exports={orbits,canonical,units,rounded};