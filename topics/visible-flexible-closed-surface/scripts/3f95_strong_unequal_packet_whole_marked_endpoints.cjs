"use strict";
// Embedded whole graph and endpoint displacement from the literal finite coefficients.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const B=1n<<72n, ZERO=[0n,0n], ONE=[B,B], dataView=new DataView(new ArrayBuffer(8));
const floor=(n,d)=>n>=0n?n/d:-((-n+d-1n)/d),ceil=(n,d)=>-floor(-n,d),rat=(a,b)=>[floor(a*B,b),ceil(a*B,b)];
function num(x){if(!Number.isFinite(x))throw Error('nonfinite field');if(x===0)return ZERO;
 dataView.setFloat64(0,x,false);const v=dataView.getBigUint64(0,false),s=v>>63n?-1n:1n,b=(v>>52n)&2047n,i=v&((1n<<52n)-1n),m=s*(b?i+(1n<<52n):i),e=(b?Number(b)-1023:-1022)-52;
 return e>=0?[m*(1n<<BigInt(e))*B,m*(1n<<BigInt(e))*B]:rat(m,1n<<BigInt(-e));}
const plus=(a,b)=>[a[0]+b[0],a[1]+b[1]],minus=(a,b)=>[a[0]-b[1],a[1]-b[0]],times=(a,b)=>{const p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]],mi=p.reduce((x,y)=>x<y?x:y),ma=p.reduce((x,y)=>x>y?x:y);return [floor(mi,B),ceil(ma,B)];},idiv=(a,n)=>[floor(a[0],n),ceil(a[1],n)],div=(a,b)=>{if(b[0]<=0n)throw Error('positive divisor');return times(a,[floor(B*B,b[1]),ceil(B*B,b[0])]);},mag=a=>a[1]>-a[0]?a[1]:-a[0];
function sqrt(n){if(n<0n)throw Error('sqrt');if(n<2n)return n;let a=1n<<BigInt((n.toString(2).length+1)>>1);for(;;){const b=(a+n/a)>>1n;if(b>=a)return a;a=b;}}
function unit(s){const q=s.map(num),m=q.reduce((v,b)=>plus(v,times(b,b)),ZERO),l=[sqrt(B*m[0]),sqrt(B*m[1])+1n];return q.map(b=>div(b,l));}
function bern(l,r,h){
 const a=idiv(times(h,l[1]),5n),b=idiv(times(h,r[1]),5n),h2=idiv(times(h,h),20n);
 return [l[0],plus(l[0],a),plus(plus(plus(l[0],a),a),times(h2,l[2])),plus(minus(minus(r[0],b),b),times(h2,r[2])),minus(r[0],b),r[0]];
}
const sup=(a,b)=>a>b?a:b;
function bound(p){
 const {rows,X,Y}=p,N=X.length-1,H=p.grip_center_in_static_shell.map(num),d=unit(p.grip_basis[1]),a=num(.111),end=num(.420),hx=idiv(minus(end,a),BigInt(N));
 if(mag(H[0])>1n||mag(d[0])>1n)throw Error('grip symmetry');
 const y=Y.map(num),gy=num(.005),low=num(-.0388),high=num(.0388);
 const xMax=[0n,0n,0n],yMax=[0n,0n,0n],disp=[0n,0n,0n],ints=X.map(()=>ZERO);
 function node(i,j,k,b){
  if(j===0||j===Y.length-1||i===0&&k===0)return ZERO;
  if(i===0&&Y[j]>=.0046172-1e-14&&Y[j]<=.0050828+1e-14){if(!b){const py=plus(H[k],times(d[k],minus(y[j],gy)));return k===1?minus(py,y[j]):py;}if(b===1)return k===1?minus(d[k],ONE):d[k];return ZERO;}
  return num(rows[i][j][b][k]);}
 function row(i,j,k){return [0,1,2].map(b=>node(i,j,k,b));}
 for(let j=0;j<Y.length-1;j++){const h=minus(y[j+1],y[j]);for(let k=0;k<3;k++){
  let last=null,prev=null;for(let i=0;i<X.length;i++){const r=bern(row(i,j,k),row(i,j+1,k),h);
   for(let b=0;b<6;b++){disp[k]=sup(disp[k],mag(r[b]));if(b<5)yMax[k]=sup(yMax[k],mag(div(times(num(5),minus(r[b+1],r[b])),h)));}
   // The radial derivative is a convex combination of successive control differences.
   const cr=i===0?r:i===1?r.map((v,b)=>idiv(plus(v,last[b]),2n)):r.map((v,b)=>idiv(plus(v,last[b]),2n));
   // Control 0 and control 1 are row zero. Control i >=2 averages rows i and i+1.
   if(i===0)prev=r;else if(i>=3&&i<=N-1){for(let b=0;b<6;b++)xMax[k]=sup(xMax[k],mag(div(minus(cr[b],prev[b]),hx)));prev=cr;}
   if(i===N-1){for(let b=0;b<6;b++)xMax[k]=sup(xMax[k],mag(div(prev[b],hx)));}
   if(k===2)ints[i]=plus(ints[i],idiv(times(h,r.reduce(plus,ZERO)),6n));last=r;
  }
 }}
 function ic(j){return j<=1?ints[0]:j>=N-1?ZERO:idiv(plus(ints[j],ints[j+1]),2n);}
 let zz=times(a,ints[0]);for(let i=0;i<N;i++){const z=[1,11,11,1].map((w,j)=>times(num(w),ic(i-1+j))).reduce(plus,ZERO);zz=plus(zz,idiv(times(hx,z),24n));}zz=plus(zz,zz);
 const err=xMax[0]+yMax[1]+ceil(xMax[0]*yMax[1]+xMax[1]*yMax[0],B),area=times(plus(end,end),minus(high,low)),volErr=times(area,times([0n,disp[2]],[0n,err]))[1];
 return {H,d,disp,xMax,yMax,detError:err,volume:[zz[0]-volErr,zz[1]+volErr],inside:disp[0]+end[1]<rat(425n,1000n)[0]&&disp[1]+high[1]<rat(4n,100n)[0]&&disp[2]<rat(1n,100n)[0],embedding:err<B};
}
function receipt(p0,p1){
 const f=bound(p0),g=bound(p1),cs=plus(times(f.d[1],g.d[1]),times(f.d[2],g.d[2])),sn=minus(times(f.d[2],g.d[1]),times(f.d[1],g.d[2])),h=rat(11402823674n,100000000000n),y=rat(70960n,100000n);
 const held=minus(plus(times(minus(y,f.H[1]),sn),times(f.H[2],cs)),plus(g.H[2],times(plus(h,h),minus(ONE,cs)))),vol=minus(f.volume,g.volume),D=rat(110577112168139n,100000000000000n);
 return {initial:f,terminal:g,held,minimumVolumeDifference:vol[0]>0n?vol[0]:vol[1]<0n?-vol[1]:0n,ratio:div(held,D),pass:f.inside&&g.inside&&f.embedding&&g.embedding&&held[0]>idiv(D,20n)[1]};
}
function source(){
 const wrap=fs.readFileSync(path.join(__dirname,'3f95_strong_unequal_packet_stencil_cooriented_wings.cjs'),'utf8'),i=wrap.indexOf('module.exports=Function(');
 let raw=Function('module','require','__dirname',wrap.slice(0,i)+'return complete;')({},require,__dirname);
 if(crypto.createHash('sha256').update(raw).digest('hex')!=='2b1040178acf3c9da74c2cc66a38107ff67cac892b7e210ee439a0a4f08c0f86')throw Error('physical source');
 const needle='return {sample,t,grip_center_in_static_shell:H';if(raw.split(needle).length!==2)throw Error('table access');
 raw=raw.replace(needle,'return {rows,X,Y,sample,t,grip_center_in_static_shell:H');
 return Function('module','require','__dirname',raw+'\nreturn module.exports;')({},require,__dirname);
}
function angularTable(p){
 const H=p.grip_center_in_static_shell.map(num),d=unit(p.grip_basis[1]),Y=p.Y,ys=Y.map(num),mid=num(.005);
 function at(i,j,k,b){
  if(!j||j===Y.length-1||(!i&&!k))return ZERO;
  if(!i&&Y[j]>=.0046172-1e-14&&Y[j]<=.0050828+1e-14){if(!b){const a=plus(H[k],times(d[k],minus(ys[j],mid)));return k===1?minus(a,ys[j]):a;}if(b===1)return k===1?minus(d[k],ONE):d[k];return ZERO;}
  return num(p.rows[i][j][b][k]);
 }
 return function(i,j,k){const h=minus(ys[j+1],ys[j]);return bern([0,1,2].map(b=>at(i,j,k,b)),[0,1,2].map(b=>at(i,j+1,k,b)),h);};
}
module.exports={source,bound,receipt,B,angularTable};
if(require.main===module){const m=source().make(64,24,200),r=receipt(m.phase(0),m.phase(Math.PI));console.log(JSON.stringify(r,(_,v)=>typeof v==='bigint'?v.toString():v));if(!r.pass)process.exitCode=1;}
