import {solveMatrix} from './2026-12-06-e68bc6c3-R487-physical-elliptic-collar-impedance.mjs';

const shape=[[1,-1,0,0],[0,1,0,0],[0,1,-1,0],[0,-1,3,-2]];
function bilinearWeights(x,y){
 let d0=0,d1=0,v0=0,v1=0;
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){
  const a=x[i]*y[j];v0+=a/(i+j+1);v1+=a/(i+j+2);
  if(i&&j){d0+=i*j*a/(i+j-1);d1+=i*j*a/(i+j);}
 }
 return [d0,d1,v0,v1];
}
const weight=shape.map(x=>shape.map(y=>bilinearWeights(x,y)));
const mass=(R,m,k)=>{const s=Math.abs(m-k);return s<R[0].length?9*m*k*R[1][s]+R[2][s]+3*s*R[3][s]:0;};
const grad=(R,m,k)=>R[0][Math.abs(m-k)]??0;
function multiplyAdd(A,B,C,rows,mid,cols,sign=1){
 for(let i=0;i<rows;i++)for(let k=0;k<mid;k++){const t=sign*A[i*mid+k];for(let j=0;j<cols;j++)C[i*cols+j]+=t*B[k*cols+j];}
}
function getBlock(A,n,i,j,m){
 const B=new Float64Array(m*m);
 for(let r=0;r<m;r++)for(let s=0;s<m;s++)B[r*m+s]=A[(i+r)*n+j+s];return B;
}
function element(left,right,h,first,d){
 const side=4*d,M=new Float64Array(side*side);
 for(let m=0;m<d;m++)for(let k=0;k<d;k++){
  const ma=first+m,ka=first+k,a=grad(left,ma,ka),da=grad(right,ma,ka)-a,v=mass(left,ma,ka),dv=mass(right,ma,ka)-v;
  for(let u=0;u<4;u++)for(let z=0;z<4;z++){
   const [A,Ax,V,Vx]=weight[u][z];M[(u*d+m)*side+z*d+k]=(a*A+da*Ax)/h+h*(v*V+dv*Vx);
  }
 }
 const e=2*d,BB=getBlock(M,side,e,e,e),BE=getBlock(M,side,e,0,e),EB=getBlock(M,side,0,e,e),C=getBlock(M,side,0,0,e),
  H=solveMatrix(BB,BE,e);
 multiplyAdd(EB,H,C,e,e,e,-1);
 return {H,LL:getBlock(C,e,0,0,d),LR:getBlock(C,e,0,d,d),RL:getBlock(C,e,d,0,d),RR:getBlock(C,e,d,d,d)};
}
function rowProduct(A,x,rows,cols){
 const z=new Float64Array(rows);
 for(let i=0;i<rows;i++)for(let j=0;j<cols;j++)z[i]+=A[i*cols+j]*x[j];return z;
}
const gx=[.033765242898424,.169395306766868,.380690406958402,.619309593041598,.830604693233132,.966234757101576],
 gw=[.085662246189585,.180380786524069,.233956967286346,.233956967286346,.180380786524069,.085662246189585];
function evaluate(a,x){let p=0;for(let j=a.length-1;j>=0;j--)p=p*x+a[j];return p;}
export function cubicPolarPort(collar,j,width,options={}){
 const d=2*width+1,first=j-width,source=collar.faceSymbols,el=[],stride=options.stride??1;
 if(!source)throw Error('transported face symbols are required');
 let D=null;
 for(let stop=collar.cells.length;stop>0;){
  const left=Math.max(0,stop-stride),h=collar.faces[stop]-collar.faces[left],k=element(source[left],source[stop],h,first,d);
  const next=D?solveMatrix(k.RR.map((v,i)=>v+D[i]),k.RL.map(v=>-v),d):new Float64Array(d*d);
  D=k.LL;multiplyAdd(k.LR,next,D,d,d,d);el.push({left,stop,h,next,H:k.H});stop=left;
 }
 el.reverse();
 const edge=source[0][0].length-1,all=d+2*edge,columns=[];
 for(const offset of options.columns??[width]){
  let l=new Float64Array(d);l[offset]=1;
  for(const it of el){
   const r=rowProduct(it.next,l,d,d),end=new Float64Array(2*d);end.set(l);end.set(r,d);
   const bubble=rowProduct(it.H,end,2*d,2*d),b=[l,r,bubble.slice(0,d).map(v=>-v),bubble.slice(d).map(v=>-v)];
   it.pol=Array.from({length:4},(_,k)=>Float64Array.from(l,(_,m)=>shape.reduce((s,row,q)=>s+row[k]*b[q][m],0)));l=r;
  }
  options.onColumn?.({incident:first+offset,first,count:d,elements:el.map(it=>({l:collar.faces[it.left],r:collar.faces[it.stop],pol:it.pol}))});
  const suffix=new Float64Array(all);let price=0,outside=0,lastEight=0,tail=0,minA=Infinity,maxA=0;
  for(let t=el.length-1;t>=0;t--){
   const it=el[t],L=source[it.left],R=source[it.stop],p=it.pol,aFloor=Math.min(...collar.radialCoefficientRanges.slice(it.left,it.stop).map(q=>q[0]));
   minA=Math.min(minA,aFloor);maxA=Math.max(maxA,...collar.radialCoefficientRanges.slice(it.left,it.stop).map(q=>q[1]));
   for(let n=0;n<all;n++){
    const m=first-edge+n,flux=[0,0,0,0],v=[0,0,0,0,0];
    for(let k=0;k<d;k++){const ka=first+k,a=grad(L,m,ka),da=grad(R,m,ka)-a,b=mass(L,m,ka),db=mass(R,m,ka)-b;
     for(let i=0;i<4;i++){const x=p[i][k];v[i]+=b*x;v[i+1]+=db*x;if(i){flux[i-1]+=i*a*x/it.h;flux[i]+=i*da*x/it.h;}}}
    const prim=v.map((x,q)=>x/(q+1)),int=prim.reduce((a,b)=>a+b,0),far=suffix[n];let contribution=0;
    for(let q=0;q<6;q++){const x=gx[q],G=evaluate(flux,x)+far+it.h*(int-x*evaluate(prim,x));contribution+=gw[q]*G*G;}
    contribution*=it.h/aFloor;price+=contribution;if(n<edge||n>=edge+d)outside+=contribution;
    if(n<8||n>=all-8)lastEight+=contribution;if(collar.faces[it.left]>=.08)tail+=contribution;
    suffix[n]+=it.h*int;
   }
  }
  const imp=D[offset*d+offset];columns.push({incident:first+offset,impedance:imp,primitivePrice:price,relativeToTrial:price/imp,
   conormalMidEntry:suffix[edge+offset],outsideTrialBandPrice:outside,lastEightOutputBandsPrice:lastEight,outerActiveStripPrice:tail,
   sampledMaxOverMinRadialCoefficient:maxA/minA,fieldSymbolHalfBandwidth:edge,outputModes:all});
 }
 return {boundary:D,columns};
}
