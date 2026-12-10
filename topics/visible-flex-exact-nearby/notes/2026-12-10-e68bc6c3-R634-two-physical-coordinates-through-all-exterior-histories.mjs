// Directed physical low rows of the complete R607 exterior. Every array entry is an interval.
const unit=1n<<164n;
function ceil(a,b){return -floor(-a,b)}
function floor(a,b){if(b<=0n)throw Error('signed denominator');return a>=0n?a/b:-((-a+b-1n)/b)}
function Q(v){
 if(Array.isArray(v))return v;
 if(typeof v==='bigint')return [v*unit,v*unit];
 let s=String(v),negative=s.startsWith('-');if(negative)s=s.slice(1);
 const [mant,ex='0']=s.toLowerCase().split('e'),[a,b='']=mant.split('.');
 const n=(negative?-1n:1n)*BigInt((a||'0')+b), power=b.length-Number(ex);
 if(power<0)return Q(n*10n**BigInt(-power));const d=10n**BigInt(power);
 return [floor(n*unit,d),ceil(n*unit,d)];
}
const minB=(a,b)=>a<b?a:b,maxB=(a,b)=>a>b?a:b;
function add(...xs){return xs.map(Q).reduce((a,b)=>[a[0]+b[0],a[1]+b[1]],Q(0))}
function neg(x){const [l,h]=Q(x);return [-h,-l]}
function sub(a,b){return add(a,neg(b))}
function mul(...xs){return xs.map(Q).reduce((a,b)=>{const p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [floor(p.reduce(minB),unit),ceil(p.reduce(maxB),unit)]},Q(1))}
function div(x,y){const a=Q(x),b=Q(y);if(b[0]<=0n)throw Error('positive division');const u=[a[0],a[1]].flatMap(z=>[b[0],b[1]].map(d=>[floor(z*unit,d),ceil(z*unit,d)]));return [u.map(z=>z[0]).reduce(minB),u.map(z=>z[1]).reduce(maxB)]}
function min(...ys){const a=ys.map(Q);return [a.map(x=>x[0]).reduce(minB),a.map(x=>x[1]).reduce(minB)]}
function max(...ys){const a=ys.map(Q);return [a.map(x=>x[0]).reduce(maxB),a.map(x=>x[1]).reduce(maxB)]}
function isqrt(n){if(n<0n)throw Error('negative square root');if(n<2n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)/2n;if(y>=x)return x;x=y}}
function rt(y){const a=Q(y);return [isqrt(a[0]*unit),isqrt(a[1]*unit)+1n]}
function exp(x){let a=Q(x);if(a[1]<0n)return div(1,exp(neg(a)));if(a[0]<0n)return [exp([a[0],a[0]])[0],exp([a[1],a[1]])[1]];
 let n=0;while(a[1]>unit/2n){a=div(a,2);n++}let t=Q(1),v=Q(1);for(let i=1;i<=40;i++){t=div(mul(t,a),i);v=add(v,t)}v=[v[0],add(v,div(mul(2,t,a),41))[1]];while(n--)v=mul(v,v);return v;}
function log1(x){const z=div(sub(x,1),add(x,1)),zz=mul(z,z);let t=z,v=Q(0);for(let i=0;i<64;i++){v=add(v,div(t,2*i+1));t=mul(t,zz)}return [mul(2,v)[0],mul(2,add(v,div(t,mul(129,sub(1,zz)))))[1]]}
const LN2=log1(Q(2));
function log(x){const a=Q(x);function at(y){if(y<=0n)throw Error('log nonpositive');let u=[y,y],j=0;while(u[0]<unit){u=mul(u,2);j--}while(u[1]>2n*unit){u=div(u,2);j++}return add(log1(u),mul(j,LN2))}return [at(a[0])[0],at(a[1])[1]]}
const pow=(a,x)=>exp(mul(log(a),x)), sq=x=>mul(x,x), pos=[];
function lt(a,b,name){if(Q(a)[1]>=Q(b)[0])throw Error(name+' '+String(Number(Q(a)[1])/Number(unit)));pos.push(name)}
const at=(x)=>Number(Q(x)[1])/Number(unit);
function physical(side){
 const pick=(a,b)=>side?b:a;
 return {g0:pick('6.651','2.182'),g1:pick('6.092','1.926'),mu:pick('20.35','2.1964'),
  D:pick('2.361861','.813586444'),c:pick(58,49),J:pick('1.09360','1.004634968'),
  R:pick('1.719','1.399'),l:'.00589998',K:pick(['1.38857','4.47646','8.21419','11.47309','12.73621'],['.68041','2.38537','3.17554','3.60891','3.84033']),
  r:pick(['.00293021','.00061813','.00045645','.00034085','.00028289'],['.00102771','.00044347','.00042696','.00047835','.00051542']),
  b:pick(['.000241','.001393','.002739','.004086','.005437'],['.000072','.000200','.000392','.000588','.000783']),
  weak:pick(['.816993','.219347','.228673','.250573','.290787'],['.307337','.141311','.150967','.180510','.204620'])};
}
function realNorm(side){
 const p=physical(side), opp=physical(1-side);
 const k=(p,n)=>{const h=n?min(p.l,pow(div(mul(6,p.D),mul(9,p.c,sq(n))),div(1,3))):Q(p.l);
  return add(p.R,mul(p.J,add(div(p.D,h),div(mul(9,p.c,sq(n),sq(h)),12),mul(100,h))))};
 const sig=(p,n)=>{const b=add(mul(rt('4.7'),add(69000,mul(3,n,'19.7'))),mul(2,rt('19.7')));
  const ell=min('.00029',pow(div(rt(div('19.7',p.mu)),mul(2,b)),div(2,3)));
  return mul(p.g1,add(mul(ell,b),rt(div('19.7',mul(ell,p.mu)))))};
 const high=add(div(add(opp.R,mul(opp.J,add(div(opp.D,opp.l),mul(100,opp.l)))),pow(26,div(1,3))),
   mul('1.5',opp.J,pow(opp.D,div(2,3)),pow(div(mul(9,opp.c),6),div(1,3))));
 const low=max(...opp.K.map((x,i)=>div(x,pow(1+i*i,div(1,3)))));
 const lift=mul('1.69',rt(add(low,high))),ell=Q('.00029');
 const unitImpulse=mul(opp.g0,add(mul(ell,rt('19.7')),div(add(1,mul(21,ell),div(rt(52),3)),rt(mul(opp.mu,ell)))));
 const weak=add(mul(lift,min(...opp.weak.map((v,i)=>div(v,opp.r[i])))),
                 mul('1.42',opp.R,unitImpulse),mul('5.4',opp.g0));
 const strongAndNorm=[];
 for(const j of [2,3]){
  const r=p.r[j],b=add(p.b[j],'.000003'),c=k(p,128);
  const P=add(rt(mul(p.K[j],c)),p.R,mul(r,rt(c)),b);
  let sum=Q(0);
  for(const m of [0,...Array.from({length:23},(_,i)=>2**(i+1)-1)]){
   sum=add(sum,mul(sq(sig(p,m)),2,add(mul(sq(r),k(p,m)),sq(b))))}
  const strong=add(mul(sig(p,128),P),rt(sum),1000);
  strongAndNorm.push([strong,mul('.396',strong,weak)]);
 }
 return {rows:strongAndNorm,weak};
}
function capBudget(side,A){
 const pair=(x,y)=>side?y:x,s=div(A,3), q=pair('1.007005','.919528'),ql=pair('1.007003','.919527'),
 u=pair('.086','.391'),wm=pair('.995','1.58'),wM=pair('1.010','1.61'),bm=pair('.5506','.4723'),kt=pair(25,60),
 k0=pair('19.17','2.167'),km=pair('.125856','.04142'),g=pair('1.276','3.043'),wf=pair('.6443','1.1245'),
 l=Q(pair('.005999','.014999')),root=pair('1.667','1.739'),ra=pair('.556','.480'),r0=Q('.02386');
 const wr=mul(root,exp(mul(l,side?'.172':add(u,div(add(ra,'.534'),2))))),
 H=div(add(mul(u,'8.218'),div(mul(wM,'1.531','.14'),'.612')),'.242'),ht=mul(l,H);
 const h=b=>div(add(r0,b),sub(r0,b)),wu=(b,w)=>add(mul(h(b),add(w,'.000013')),'.000013'),
 cLo=(b,w)=>sub(div(sub(w,'.000053'),h(b)),'.000053'),
 Jac=b=>div(mul(q,exp(ht),rt(min('7.278',wu(b,wr)))),mul(wm,max(cLo(b,bm),'.242')));
 let integral=Q(0),b,Jb,step=Q('.000005');
 for(let i=1;i<990;i++){b=mul(i,step);Jb=Jac(b);integral=add(integral,div(step,Jb));if(integral[0]>s[1])break;}
 lt(s,integral,'curvature chart height');lt(b,'.0037','physical chart domain');
 const rat=div(wu(b,wf),wf),ang=add(div(mul(2,b),r0),div('.000013',sub(div(sub(wf,'.000013'),h(b)),'.000013')),ht);
 const nu=div(mul(A,q,exp(ht)),mul(2,l,rt(mul(l,k0))));
 const eig=sub(sub(1,div(sq(ang),2)),div(add(sq(nu),rt(add(sq(sq(nu)),mul(4,sq(mul(nu,ang)))))),2));
 const rel=div(mul(eig,exp(mul(-2,ht))),rat),am=div(mul(ql,exp(neg(ht))),mul(wM,wr)),
 dm=div(exp(neg(ht)),mul(q,wM,wr)),fc=mul(l,g,exp(mul(l,add(g,div(ra,2))))),ff=sq(add(1,fc));
 const V=div(mul(Jb,add(mul(2,km),div(mul(3,sq(wM),'.14'),'.612'))),mul('.612',rt('.612')));
 const crc=sub(1,add(mul(sub(1,rel),ff),div(mul(2,V,sq(l),ff),am),pair('.000123029','.004863755')));
 lt(0,crc,'curvature cap coercivity');
 const shear=div(A,mul(2,l,rt(mul(l,k0)))),beta=max(mul(div(mul(q,exp(ht)),mul(wm,'.612')),add(1,sq(shear))),
 div(exp(ht),mul(ql,wm,'.612')),V),K0=max(div(mul(add(1,sq(l)),ff),am),div(1,dm));
 lt(wu(b,wr),'2.23','physical W root upper at applied shift');
 return {mu:add(beta,div(mul(sq(beta),K0),crc)),l,kt};
}
function psi(side,x){
 const B=side?'1.057009':'8.248127',M=side?'1.139416560':'1.529222600',rr=Q('.000865'),ro=Q('.0032'),z=Q('1.031');
 const bd=mul(sq(z),x,B,pow(div('1.671',mul(B,sub('.00384893',ro))),div(mul(z,x),ro)));
 return add(bd,mul(M,pow(div(rr,sub(rr,x)),'.0305')));
}
function traceNorm(side,j,realcost){
 const opp=1-side,Acap=Q(side?'.00270':'.00288'),A=Q('.0023625'),Aout=mul(sub(A,'.00002'),'.7654'), obs=Q('.000864');
 const Ci=capBudget(side,Acap),C=Q(opp?'.0017452':'.0017441'),ac=div(add(Aout,C),2),Co=capBudget(opp,ac);
 const t=Q(opp?'.00000727':'.00000370'),m=Q(opp?'.9015611125':'.8103879867'),M=Q(opp?'1.139416560':'1.529222600');
 let im=Q(0);for(let i=1;i<=128;i++)im=add(im,mul(div(obs,128),psi(opp,mul(i,div(obs,128)))));
 const deriv=psi(opp,obs),lower=sub(add(m,M),deriv);
 lt('.41',lower,'nonvanishing final true label derivative');lt(mul('2.011',im),'.0054','physical receiving root strip');
 const f=div(pow(lower,div(-1,6)),rt(div('.91952',mul('1.61','2.23')))); // beta >=1
 const mread=div(mul(2,deriv,f),rt(m));
 function tent(kt,l,dp){return rt(add(div(1,l),div(l,3),div(mul(kt,sq(l),sq(dp)),12)))}
 function diffTent(cap,width){const v=div(3,mul('2.71828',width));const l=min(cap.l,pow(div(6,mul(cap.kt,sq(v))),div(1,3)));
  return tent(cap.kt,l,v);}
 const input=mul(rt(2),exp(mul(j,'.009')),tent(Ci.kt,Ci.l,mul(3,'2.011',j)));
 const P=mul(rt(2),Ci.mu,input,diffTent(Ci,sub(Acap,A)),rt(mul(side?'1.61':'1.010','2.23')));
 lt(64,P,'root height and weighted gradient below pressure allowance');
 const dynamic=mul(13000000,P),y=div(mul(dynamic,rt(mul(opp?'1.61':'1.010','2.23'))),'1.3'),p=div(dynamic,rt(mul('.995','.612')));
 const M1=mul(rt(2),add(p,mul(2,Co.mu,sq(diffTent(Co,sub(Aout,ac))),y)));
 const z=div(add(im,t),C),d=div(sub(1,z),3);lt(0,z,'interpolation lower');lt(z,1,'interpolation upper');
 const poly=max(1,mul(pow(div(d,mul('2.71828',t)),d),exp(t)));
 const norm=mul(mread,poly,pow(M1,z),pow(realcost,sub(1,z)));
 const bound=J=>div(mul(norm,pow(add(1,J),div(1,6))),mul('.44',exp(mul(obs,J))));
 lt(div(7,mul(6,45000)),obs,'monotone decaying high multiplier');
 return {low:bound(45000),rest:bound(64000),M1,z,im,realcost};
}
// Ceil of 10^6 times each archived upper dyadic, run 48443791476, job 148802024323.
const rawMicros=[[18915574817,5660041411,4356242068,3443836201,1040992306,1,1],[5632997450,4652747668,2728040426,1731744325,242470352,1,1],[4327337264,2726947212,2063407474,1313247359,185294141,1,1],[3413781212,1729021029,1312990419,1204253001,231390001,1,1],[1020018371,239302682,183321835,210971001,62203001,297744747,1],[1,1,1,1,332065158,96137055,62172152],[1,1,1,1,1,62200102,59398200]];
function firstExterior(){
 const th=[7190,6887,4464,850,425,85,26],lo=[45000,64000,68500,75000,2**19,2**28,2**34];
 const w=th.map((v,i)=>{const x=div(mul('3.141592',v),lo[i]),xx=sq(x);
  const sn=mul(x,add(1,neg(div(xx,6)),div(sq(xx),120),neg(div(mul(xx,sq(xx)),5040))));
  return div(1,rt(sub(mul(2,lo[i],sn),'.00000001')))});w.push(div(1,rt('.57145548')));
 const p=rawMicros.map(r=>r.map(x=>div(x,1000000)));
 for(const [i,j] of [[4,5],[5,4],[5,5],[5,6],[6,5],[6,6]])p[i][j]=sub(p[i][j],'25.64');
 const F=Array.from({length:8},(_,i)=>Array.from({length:8},(_,j)=>{if(i===7&&j===7)return Q('.253162');
  if(i===7||j===7)return i===6||j===6?Q('-.339062'):neg(mul('.00000001',w[i],w[j]));
  return sub(i===j?1:0,mul(w[i],w[j],add(div(add(p[i][j],p[j][i]),2),i===j&&i<5?2126:0)))}));
 F[0][0]=sub(F[0][0],'.025');
 const piv=[];for(let i=0;i<8;i++){const d=F[i][i];lt(0,d,'real dual pivot '+i);piv.push(at(d));
  for(let j=i+1;j<8;j++)for(let k=i+1;k<8;k++)F[j][k]=sub(F[j][k],div(mul(F[j][i],F[i][k]),d));}
 const pp=div(mul(40,sq(w[0])),rt(3));lt(pp,'.000534','true first-group inverse block');
 return {pp,piv};
}
function main(){
 const N=2**23,lambda=Q('.0000091');
 const ratio=mul(sq(add(1,div(1,N))),exp(neg(lambda)));
 lt(ratio,'.999992','pressure tail ratio');
 lt(div(mul(2e6,N+1500,N+1,exp(neg(mul(lambda,N)))),sub(1,ratio)),1,'strong cap-pressure tail');
 lt(mul('6.092',add(mul(9,rt(div('1.977',mul('1.0019','.612')))),mul(2,rt(div('5.227',mul('1.0019','.612')))))),135,'strong pure low height');
 lt(mul(rt(div('5.227',mul('1.0019','.612'))),'1.42'),'5.4','weak height');
 const jac=div('5.227','.91952'),inverse=mul('1.977','1.008');
 lt(rt(inverse),'1.42','test pullback zero order');
 lt(mul(pow(inverse,div(1,3)),pow(max(jac,inverse),div(1,6))),'1.69','test pullback one third');
 lt(exp('.0305'),'1.031','label exponential');
 const x=firstExterior(), arms=[0,1].map(e=>realNorm(e).rows.map((row,j)=>traceNorm(e,j+2,row[1])));
 const correction=arms[1].map(n=>arms[0].map(s=>add(mul(x.pp,n.low,s.low),
   mul(29,add(mul(n.rest,s.low),mul(n.low,s.rest))))));
 const lows=[[sub('2.81213',correction[0][0]),sub('2.03288',correction[0][1])],
             [sub('3.81193',correction[1][0]),sub('1.44229',correction[1][1])]];
 const maxabs=[['5.36679','5.05416'],['7.04071','5.24862']];
 const au=maxabs.map((row,i)=>row.map((v,j)=>add(v,correction[i][j])));
 const lowerRows=[['2.20565','1.39642'],['3.19168','.79138']];
 for(let i=0;i<2;i++)for(let j=0;j<2;j++)lt(lowerRows[i][j],lows[i][j],'signed entry '+i+j);
 const det=add(mul(lows[0][1],lows[1][0]),mul(lows[0][0],lows[1][1]));
 const norm=rt(add(...au.flat().map(sq))),inv=div(norm,det);
 lt('6.2025',det,'physical determinant magnitude');lt(inv,'2.0493','two-coordinate inverse');
 const la=rt(add(...arms[0].map(o=>sq(o.low)))),ra=rt(add(...arms[1].map(o=>sq(o.low))));
 const whole=mul(add(1,mul(29,ra)),add(1,mul(29,la)),max(29,inv));
 lt(whole,5.7460e7,'product-coordinates full augmented physical block inverse');
 const show=o=>Object.fromEntries(Object.entries(o).map(([k,v])=>[k,at(v)]));
 console.log(JSON.stringify({arms:arms.map(z=>z.map(show)),directedCorrection:correction.map(z=>z.map(at)),
  positiveMagnitudeLower:lows.map(z=>z.map(x=>Number(x[0])/Number(unit))),detLower:Number(det[0])/Number(unit),
  inverse:at(inv),augmented:at(whole),firstDualPivots:x.piv,firstDual:at(x.pp),
  oldDimension:61388,remaining:61386,gates:pos.length}));
}
main();
