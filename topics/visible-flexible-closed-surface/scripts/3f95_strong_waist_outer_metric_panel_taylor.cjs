'use strict';
// Directed Taylor polynomials of the original unmarked outer R395 metric.
// The locked 400-bit kernel computes its original Volterra solution forward
// from v=0. We expose only existing local operations plus the radius jets
// already formed in jets(), then visit explicitly requested rational stations.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),vm=require('node:vm');
function arithmetic(){
 const raw=fs.readFileSync(path.join(__dirname,'3f95_short_waist_d2_equator_metric_taylor.cjs'),'utf8');
 const blob=crypto.createHash('sha1').update('blob '+Buffer.byteLength(raw)+'\0').update(raw).digest('hex');
 if(blob!=='ed3f65b24e791b4410bccd2d290a9a162b35333f')throw Error('unexpected reference source '+blob);
 const old='return {F,Fv,A};';if(raw.split(old).length!==2)throw Error('missing radial jet export');
 const m={exports:{}};
 new vm.Script('(function(require,module){'+raw.replace(old,'return {F,Fv,A,rr,rv};')+
   '\nmodule.exports={SCALE,rational,add,sub,max,min,mag,mul,div,sqrt,z,one,d,b,jets,derivatives};})').runInThisContext()(require,m);
 return m.exports;
}
function target(a,J,P,S,n){const {rational:F,add,mul,sub,div,z}=a;
 const plus=(x,y)=>x.map((v,i)=>add(v,y[i])),sc=(x,s)=>x.map(v=>mul(v,s));
 const prod=(x,y)=>Array.from({length:n+1},(_,i)=>{let t=z;for(let j=0;j<=i;j++)t=add(t,mul(x[j],y[i-j]));return t;});
 const quot=(x,y)=>{const out=[];for(let i=0;i<=n;i++){let v=x[i];for(let j=1;j<=i;j++)v=sub(v,mul(y[j],out[i-j]));out.push(div(v,y[0]));}return out;};
 const pow2=x=>prod(x,x),amp=mul(mul(F(28,25),F(28,25)),mul(F(28,25),F(28,25))),coef=mul(F(-5,4),amp),ep=F(1,320000);
 const B=sc(S,coef),Bv=sc(prod(J.Fv,P),coef),C=sc(plus(prod(J.rr,P),sc(quot(prod(J.rv,S),J.Fv),F(8))),div(amp,F(3))),Cv=sc(prod(J.rv,P),mul(F(3),amp));
 const E=plus(plus(pow2(J.rv),sc(pow2(J.Fv),F(25,16))),sc(plus(sc(pow2(Bv),F(10)),pow2(Cv)),ep));
 const G=plus(pow2(J.rr),sc(plus(sc(pow2(B),F(64)),sc(pow2(C),F(9))),ep));return [E,G];
}
function advance(a,left,right,P,S,early,order,want=false){
 const {rational:F,z,one,add,sub,mul,div,mag,max,min,jets,derivatives}=a;
 const h=sub(right,left),box=[left[0],right[1]],J=jets(left,h,early,order-1),boxJ=jets(box,h,early,want?order:order-1);
 const B=div(S,J.F[0]),weight=mul(h,[0n,mag(boxJ.A[0])]),cap=div([0n,max(mag(P),mag(B))],sub(one,weight))[1],gap=mul(weight,[cap,cap])[1];
 const M=[P[0]-gap,P[1]+gap],Bwhole=[min(B[0],M[0]),max(B[1],M[1])],Sm=mul(boxJ.F[0],Bwhole);
 const low=derivatives(J,P,S,h,order-1),hi=derivatives(boxJ,M,Sm,h,order);
 const next=[add(low[0].reduce(add,z),hi[0][order]),add(low[1].reduce(add,z),hi[1][order])];
 if(!want)return {next};
 const e=target(a,J,...low,order-1),rem=target(a,boxJ,...hi,order);
 return {next,e:e.map((q,j)=>[...q,rem[j][order]])};
}
function tableWith(a,startNum,startDen,cells,order=10,count=1024){const {rational:F,SCALE,sub,add,mul,div,mag,min,one,z,jets}=a;
 if(!Number.isSafeInteger(startNum)||!Number.isSafeInteger(startDen)||!Number.isSafeInteger(cells)||cells<10||startNum<=0||startNum>=startDen||startNum/startDen<.4||order<4||order>16)throw Error('invalid outer grid');
 const pos=i=>F(BigInt(startNum*cells+(startDen-startNum)*i),BigInt(startDen*cells));
 const s=F(1,1n<<45n),A=jets([0n,s[1]],z,true,0),w=mul(s,[0n,mag(A.A[0])]),err=div(w,sub(one,w))[1];
 let P=[SCALE-err,SCALE+err],S=mul(P,jets(s,z,true,0).F[0]),left=s,n=0;
 function go(to,early){while(left[0]<to[0]){const hs=min(SCALE/BigInt(count),left[0]/64n),right=left[0]+hs>=to[0]?to:[left[0]+hs,left[0]+hs];
 const q=advance(a,left,right,P,S,early,9);[P,S]=q.next;left=right;n++;}}
 go(a.d,true);go(pos(0),false);const out=[];
 for(let i=0;i<cells;i++){const rt=pos(i+1),q=advance(a,left,rt,P,S,false,order,true);out.push(q.e);go(rt,false);}
 if(P[0]>0n||P[1]<0n)throw Error('shooting residual not enclosed');
 return{bits:400,start:[startNum,startDen],cells,order,integration_steps:n,polynomials:out};
}
module.exports={arithmetic,target,advance,tableWith};if(require.main===module){
 const [p=16,q=25,n=65,o=10,c=1024]=process.argv.slice(2).map(Number),a=arithmetic(),d=tableWith(a,p,q,n,o,c);
 for(const j of [0,1]){let max=0,site=0;for(let i=0;i<n;i++){const t=d.polynomials[i][j];let width=0n;for(let k=0;k<o;k++)width+=t[k][1]-t[k][0];width+=2n*a.mag(t[o]);const x=Number(width)/2**400;if(x>max){max=x;site=i;}}
 console.log(JSON.stringify({column:j,bits:d.bits,start:d.start,cells:n,order:o,integration_steps:d.integration_steps,uniform_error:max,worst:site}));}}
