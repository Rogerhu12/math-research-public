'use strict';
const I=require('./3f95_short_waist_r433_opening_volterra.cjs').fixedPoint;
const {frac:F,add,sub,mul,div,times,power,sqrt,sqr}=I,S=I.scale;
const abs=x=>x<0n?-x:x,mag=a=>a[1]>-a[0]?a[1]:-a[0],hi=a=>[0n,mag(a)];
const max=(a,b)=>a>b?a:b;
const f0=F(0),one=F(1),two=F(2),D=F(9,200),end=F(16,25);
function exactNumber(buf,i){
 const u=buf.readBigUInt64LE(i*8),e=Number((u>>52n)&2047n);if(e===2047)throw Error('nonfinite archive');
 let m=u&((1n<<52n)-1n);if(e)m=(m+(1n<<52n))<<BigInt(e-1);return u>>63n?-m:m;
}
function endpoints(raw){
 const convert=m=>[m>>962n,-((-m)>>962n)]; // exact denominator 2^1074 to directed 2^112
 return Array.from({length:66},(_,i)=>Array.from({length:3},(_,d)=>Array.from({length:3},(_,a)=>
 Array.from({length:207},(_,k)=>{let s=0n;for(let l=0;l<17;l++)s+=exactNumber(raw,((((i*17+l)*3+d)*3+a)*207+k));return convert(s);}))));
}
function normDiff(q,r,z){
 let sums=[];for(let a=0;a<3;a++){let v=0n;
 for(let k=0;k<q[a].length;k++){
 const cc=(a===0&&k===1)||(a===1&&k===2)?r:a===2&&k===0?z:f0;v+=mag(sub(q[a][k],cc));
 }sums.push([v,v]);}
 return sqrt(sums.map(sqr).reduce(add,f0));
}
function fieldNorm(q){const r=q[0][1],z=q[2][0];return add(sqrt(add(sqr(r),sqr(z))),normDiff(q,r,z));}
function mapFrame(vs,weights){
 return vs[0].map((axis,a)=>axis.map((_,k)=>vs.reduce((p,q,i)=>add(p,mul(q[a][k],weights[i])),f0)));
}
function donate(rows){
 const h=F(-9,25*65),w=div(h,F(5)),tw=times(2,w),aw=div(sqr(h),F(20));let extent=0n;
 for(let i=0;i<65;i++){
 let [p,v,a]=rows[i],[q,s,b]=rows[i+1];
 let hull=[p,mapFrame([p,v],[one,w]),mapFrame([p,v,a],[one,tw,aw]),mapFrame([q,s,b],[one,times(-1,tw),aw]),mapFrame([q,s],[one,times(-1,w)]),q];
 for(const co of hull)extent=max(extent,fieldNorm(co)[1]);}
 return [0n,extent];
}
function profile(v,outer,early){
 const sign=outer?1:-1,base=outer?F(28,25):one;
 const beta=outer?[F(-3883029695,10000000000)[0],F(-3883029692,10000000000)[1]]:F(1,5);
 const w=sqrt(sub(two,sqr(v))),y=times(sign,mul(v,w));
 const t=sub(one,sqr(v)),yv=times(sign*2,div(t,w));
 const yy=times(sign,sub(times(2,div(mul(v,t),power(w,3))),times(4,div(v,w))));
 const r=add(add(base,mul(F(3,4),y)),mul(beta,power(y,6)));
 const ry=add(F(3,4),times(6,mul(beta,power(y,5)))),rv=mul(ry,yv),rr=add(mul(ry,yy),times(30,mul(mul(beta,power(y,4)),sqr(yv))));
 const H=mul(F(5,4),add(sub(one,D),mul(F(2,7),sqr(D))));
 let f,fp,fpp;
 if(early){const x=div(v,D);
 f=mul(mul(sqr(D),power(x,5)),add(sub(one,x),mul(F(2,7),sqr(x))));
 fp=mul(mul(D,power(x,4)),add(sub(F(5),times(6,x)),times(2,sqr(x))));
 fpp=mul(power(x,3),add(sub(F(20),times(30,x)),times(12,sqr(x))));
 }else{f=add(sub(sqr(v),mul(D,v)),mul(F(2,7),sqr(D)));fp=sub(times(2,v),D);fpp=F(2);}
 return [[r,sub(H,mul(F(5,4),f))],[rv,mul(F(-5,4),fp)],[rr,mul(F(-5,4),fpp)]];
}
function certify(neg,pos,panels=2048){
 // Use the true positive-side acceleration at the equator.
 pos[0][2]=mapFrame([neg[0][2],pos[0][1]],[one,F(800,391)]);
 const edge=profile(end,true,false),[r,z]=edge[0],[rv,zv]=edge[1],[rvv,zvv]=edge[2];
 const eps=[0,1,2].map(d=>[0n,max(normDiff(neg[65][d],edge[d][0],edge[d][1])[1],normDiff(pos[65][d],edge[d][0],times(-1,edge[d][1]))[1])]);
 const A=eps[0],B=div(A,z);
 const a1=div(times(2,rv),r),a2=times(2,add(div(rvv,r),sqr(div(rv,r))));
 const b1=add(zv,mul(z,div(rv,r))),b2=add(add(zvv,times(2,mul(zv,div(rv,r)))),mul(z,div(rvv,r)));
 const err1=add(eps[1],add(mul(hi(a1),A),mul(hi(b1),B))),err2=add(eps[2],add(mul(hi(a2),A),mul(hi(b2),B)));
 // Hermite endpoint derivative masks: the nonzero Bernstein control absolute
 // values are at most 2/5 and 1/20 respectively for first and second data.
 const glue=add(mul(mul(end,F(2,5)),err1),mul(mul(sqr(end),F(1,20)),err2));
 const mark=F(3,1000000);let complete=0n;
 function shell(a,b,outer,flat){
 const bare=sqrt(add(sqr(a),sqr(b))),ratio=div(hi(a),r);
 let q=add(bare,add(mul(sqr(ratio),A),mul(mul(hi(b),ratio),B)));
 if(outer)q=add(q,glue);if(flat)q=add(q,mark);complete=max(complete,q[1]);}
 for(const outer of [true,false])for(const early of [true,false]){
 const a=early?f0:D,b=early?D:outer?end:one;
 for(let i=0;i<panels;i++){const lo=add(a,mul(F(i,panels),sub(b,a))),up=add(a,mul(F(i+1,panels),sub(b,a)));
 const p=profile([lo[0],up[1]],outer,early)[0];shell(p[0],p[1],outer,false);}}
 shell([one[0],F(28,25)[1]],profile(f0,true,true)[0][1],false,true);
 const wings=max(donate(neg)[1],donate(pos)[1]),radius=max(wings,complete);
 const out=x=>({numerator:String(x),denominator:String(S),upper_decimal_1e12:String((x*10n**12n+S-1n)/S)});
 return {D:out(2n*radius),return_norm:out(complete),wing_norm:out(wings),endpoint_differences:eps.map(v=>out(v[1])),glue:out(glue[1]),panels};
}
function main(dir){
 const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),m=JSON.parse(fs.readFileSync(path.join(dir,'parents.json')));
 if(m.shape.join(',')!=='66,17,3,3,207')throw Error('wrong collar tensor layout');
 const rows=[-1,1].map((side,i)=>{const data=fs.readFileSync(path.join(dir,'trace-'+side+'.bin'));
 if(crypto.createHash('sha256').update(data).digest('hex')!==m.ids[i])throw Error('unknown physical bytes');return endpoints(data);});
 return {collars:m.ids,scope:'unfitted closed two-rim power-transfer parent at the initial time',...certify(...rows)};
}
module.exports={certify,endpoints,main};
if(require.main===module)console.log(JSON.stringify(main(process.argv[2])));
