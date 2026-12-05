import path from "node:path";
import fs from "node:fs";
import {readTrial,makeLibrary,width} from "./common.mjs";
const dir=process.argv[2];
if(!dir)throw Error("join.mjs DIR");
const outer=readTrial(path.join(dir,"root.json.gz")),inner=readTrial(path.join(dir,"inner.json.gz"));
const inn=inner.nodes,weight=inner.weights,root=outer.means;
const lib=makeLibrary(1700),table=lib.buildTable(),tab=lib.buildTrig(1024);
const {fi,metricLocal,section,onSegment,angular,boundPoly,minus,prod,add,sub,mul,div,pack,avg,shifted,shortjet,interval}=lib;
 const find=(a,y,k)=>{let i=0,j=a.length-1;while(j-i>1){let m=(i+j)>>1;if(k(a[m])<=y)i=m;else j=m;}return i;};
 const sgap={};for(const sg of [-1,1]){const gaps=[396,436].map(k=>{const z=outer.signed[sg][k].q,y=root[k].y,i=find(inn,y,x=>x.y),p=fi(y),mt=metricLocal(table,p,p),U=section(onSegment(inn[i],inn[i+1],null),p,p).U,wave=angular(z.slice(1).map(c=>[fi(c)]),'cos');
 const delta=minus(wave,prod(prod(mt.a,mt.a),U));return [boundPoly(delta,1,tab),-boundPoly(delta,-1,tab)];});sgap[sg]=gaps;}
 const first=root[396].y,last=root[436].y,knots=Array.from(new Set([first,last,...root.map(z=>z.y),...inn.map(z=>z.y),...weight.map(z=>z[0])].filter(y=>y>=first&&y<=last))).sort((a,b)=>a-b);let me=interval(0),wa=interval(0);
 for(let j=1;j<knots.length;j++){const l=fi(knots[j-1]),r=fi(knots[j]),yc=div(add(l,r),2),h=div(sub(r,l),2),mid=(knots[j-1]+knots[j])/2;
 const scalar=a=>{const i=find(a,mid,x=>x.y),p=a[i],q=a[i+1],hh=sub(fi(q.y),fi(p.y)),co=shortjet(fi(p.mean),fi(q.mean),fi(p.mean_y),fi(q.mean_y),hh);return pack(shifted(co,div(sub(yc,fi(p.y)),hh),div(h,hh)).map(x=>[x]),0);};
 const a=metricLocal(table,l,r).a,w=find(weight,mid,x=>x[0]),u=weight[w],v=weight[w+1],s=div(sub(fi(v[1]),fi(u[1])),sub(fi(v[0]),fi(u[0]))),wp=pack([[add(fi(u[1]),mul(s,sub(yc,fi(u[0]))))],[mul(s,h)]],0);
 me=add(me,mul(sub(r,l),avg(prod(a,minus(scalar(root),scalar(inn))))));wa=add(wa,mul(sub(r,l),avg(prod(a,wp))));}

const hj=[-1,1].map(s=>JSON.parse(fs.readFileSync(path.join(dir,"hj-"+s+".json"),"utf8")));
const toN=(p,i)=>Number(p[i])/1e30;
const a=hj[0],b=hj[1],ga=sgap[-1],gb=sgap[1],margin=[
 a[436].dl+ga[1][0]-a[396].dh-ga[0][1]+toN(me,0)-toN(wa,1)-1e-12,
 -b[436].dh-gb[1][1]+b[396].dl+gb[0][0]-toN(me,1)-toN(wa,1)-1e-12
];
if(!margin.every(v=>v>3.70e-7))throw Error("insufficient overlap "+margin);
const a0=lib.rootMetric(lib.sub(lib.rational(2,3),lib.rational('993993685275221','10000000000000000000')))[0];
const c4=div(fi(outer.root[0].P[2]),mul(2,a0));
const pressureFee=div(mul(2,interval(".00006600000000001")),mul(interval("3.14159265358979"),a0));
const transfer=mul(97,add(interval(".000000090968"),interval(".00000001823609")));
const donor=interval(".0030810858835361703"),surplus=sub(sub(sub(c4,pressureFee),transfer),donor);
if(!(surplus[0]>interval(".0000038")[1]))throw Error("cos4 sign "+surplus);
console.log({angularGap:sgap,mean:me.map(String),weight:wa.map(String),first,last,
  knots:knots.length,overlap:margin,pressureMoment:c4.map(String),pressureFee:pressureFee.map(String),
  transfer:transfer.map(String),trueSign:surplus.map(String)});

