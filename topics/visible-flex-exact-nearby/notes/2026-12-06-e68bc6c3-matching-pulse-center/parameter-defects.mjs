import path from "node:path";
import {readTrial} from "./common.mjs";
const [minusDir,zeroDir,plusDir]=process.argv.slice(2);
if(!plusDir)throw Error("parameter-defects.mjs MINUS-DIR CENTER-DIR PLUS-DIR");
const data=[minusDir,zeroDir,plusDir].map(d=>readTrial(path.join(d,"root.json.gz")));
const sums={},rnd=2**-52;
function evalRow(data,i,y,tag,sg){
 const p=data.root[i],q=data.root[i+1],a=p.s.y,b=q.s.y,h=b-a,t=(y-a)/h;
 if(!(h>0&&t>=-1e-11&&t<=1+1e-11))throw Error("material-coordinate interpolation");
 const pressure=tag==="P"||tag==="Py",differentiate=tag==="Py"||tag==="qy";
 const z=pressure?p.P:data.signed[sg][i].q,v=pressure?q.P:data.signed[sg][i+1].q,
   zd=pressure?p.Py:data.signed[sg][i].qy,vd=pressure?q.Py:data.signed[sg][i+1].qy;
 return z.map((u,j)=>{const A=h*zd[j],B=h*vd[j],D=v[j]-u,c=3*D-2*A-B,d=A+B-2*D;
 return differentiate?(A+t*(2*c+3*t*d))/h:u+t*(A+t*(c+t*d));});
}
const ids=[0,0,0],ys=data[1].root.slice(0,437).map(v=>v.s.y);
for(const y of ys){
 for(let i=0;i<3;i++)while(ids[i]+2<data[i].root.length&&data[i].root[ids[i]+1].s.y<y)ids[i]++;
 for(const sg of [-1,1])for(const tag of ["P","Py","q","qy"]){
 if((tag==="P"||tag==="Py")&&sg>0)continue;
 const rows=data.map((d,i)=>evalRow(d,ids[i],y,tag,sg));
 for(let n=0;n<=(tag==="q"?2:0);n++){
 let bend=0,half=0;for(let j=0;j<rows[1].length;j++){const [l,c,r]=rows.map(v=>v[j]),w=(2*j)**n;
 bend+=w*Math.abs((r+l)/2-c);half+=w*Math.abs(r-l)/2;}
 const key=tag+"/"+sg+"/"+n,st=sums[key]??={bend:0,half:0};if(bend>st.bend){st.bend=bend;st.y=y;}if(half>st.half)st.half=half;
 }
 }
}
console.log(JSON.stringify({parameters:[-.125,0,.125],centerRadialKnots:ys.length,angularL1:sums,
 uniformRootTrialCos4:data.map(v=>v.root[0].P[2]/(2*1.1498119348148124))},null,2));

