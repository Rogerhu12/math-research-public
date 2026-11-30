"use strict";
const T=require('./3f95_strong_unequal_packet_whole_marked_endpoints.cjs'),buf=new DataView(new ArrayBuffer(8)),zero=[0,0],one=[1,1];
function ulp(x,s){if(x===0)return s*Number.MIN_VALUE;buf.setFloat64(0,x,false);buf.setBigUint64(0,buf.getBigUint64(0,false)+BigInt((x>0?1:-1)*s),false);return buf.getFloat64(0,false);}
const add=(a,b)=>[ulp(a[0]+b[0],-1),ulp(a[1]+b[1],1)],sub=(a,b)=>[ulp(a[0]-b[1],-1),ulp(a[1]-b[0],1)],mul=(a,b)=>{const q=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [ulp(Math.min(...q),-1),ulp(Math.max(...q),1)];},
scale=(a,k)=>mul(a,[k,k]),div=(a,b)=>{if(b[0]<=0)throw Error('nonpositive scale');return mul(a,[ulp(1/b[1],-1),ulp(1/b[0],1)]);},
hull=a=>[Math.min(...a.map(q=>q[0])),Math.max(...a.map(q=>q[1]))],upper=a=>Math.max(-a[0],a[1]),dot=(a,b)=>a.reduce((s,q,k)=>add(s,mul(q,b[k])),zero),cross=(a,b)=>[0,1,2].map((_,k)=>sub(mul(a[(k+1)%3],b[(k+2)%3]),mul(a[(k+2)%3],b[(k+1)%3]))),sum=a=>a.reduce(add,zero),mid=(a,b)=>scale(add(a,b),.5);
function ax(a,h){const s=a.length-1;return a.slice(1).map((row,i)=>row.map((v,j)=>div(scale(sub(v,a[i][j]),s),h)));}
function ay(a,h){const s=a[0].length-1;return a.map(row=>row.slice(1).map((v,j)=>div(scale(sub(v,row[j]),s),h)));}
function splitRow(row){const A=[],B=[];while(row.length>1){A.push(row[0]);B.unshift(row.at(-1));row=row.slice(1).map((v,i)=>mid(row[i],v));}return [[...A,row[0]],[row[0],...B]];}
function split(a,dim){if(!dim){const c=a[0].map((_,j)=>splitRow(a.map(row=>row[j])));return [0,1].map(i=>a.map((_,k)=>c.map(r=>r[i][k])));}const c=a.map(splitRow);return [0,1].map(i=>c.map(r=>r[i]));}
function check(p,maxDepth=4){const a=[.111,.111],b=[.420,.420],N=p.X.length-1,hx=div(sub(b,a),[N,N]),n=p.Y.length-1,raw=T.angularTable(p),den=Number(T.B),convert=v=>[ulp(Number(v[0])/den,-1),ulp(Number(v[1])/den,1)];
 const out={cells:0,leaves:0,unresolved:0,minSupport:2,curvatureTest:9.027,minNz:2,graphHessian:true,worst:[],depth:0},sum6=z=>div(sum(z),[6,6]),rad=[.1107,.1107],height=[ulp(.11394034610,-1),ulp(.11402823674,1)];
 function leaf(net,x,y,w,h,depth){
  const P=[],V=[],U=[],A=[],B=[],C=[];
  for(const f of net){const dx=ax(f,w),dy=ay(f,h);P.push(hull(f.flat()));V.push(hull(dx.flat()));U.push(hull(dy.flat()));A.push(hull(ax(dx,w).flat()));B.push(hull(ay(dx,h).flat()));C.push(hull(ay(dy,h).flat()));}
  P[0]=add(P[0],x);P[1]=add(P[1],y);P[2]=add(P[2],height);V[0]=add(V[0],one);U[1]=add(U[1],one);
  const normal=cross(V,U),nz=normal[2][0],norm=ulp(Math.sqrt(sum(normal.map(v=>mul([upper(v),upper(v)],[upper(v),upper(v)])))[1]),1),support=div(dot(P,normal),[norm,norm])[0];
  const vxy=V.slice(0,2),uxy=U.slice(0,2),e=dot(vxy,vxy),f=dot(vxy,uxy),g=dot(uxy,uxy),l=dot(normal,A),m=dot(normal,B),k=dot(normal,C);
  const curb=[0,0];for(let z=0;z<2;z++){const sig=z?1:-1,K=[ulp(9.027,-1),ulp(9.027,-1)],kn=mul(K,[nz,nz]),d0=add(mul(kn,e),scale(l,sig)),d1=add(mul(kn,g),scale(k,sig)),of=add(mul(kn,f),scale(m,sig));
   curb[z]=Math.min(d0[0],d1[0],sub(mul(d0,d1),[0,ulp(upper(of)**2,1)])[0]);}
  if(nz>0&&support>ulp(rad[1],1)&&Math.min(...curb)>0){out.leaves++;out.minNz=Math.min(out.minNz,nz);out.minSupport=Math.min(out.minSupport,support);out.depth=Math.max(out.depth,depth);return;}
  if(depth>=maxDepth){out.unresolved++;if(out.worst.length<4)out.worst.push([x,y,nz,support,curb]);return;}
  const xh=scale(w,.5),yh=scale(h,.5),xc=mid([x[0],x[0]],[x[1],x[1]]),yc=mid([y[0],y[0]],[y[1],y[1]]),q=net.map(v=>split(v,0).map(f=>split(f,1)));
  for(let i=0;i<2;i++)for(let j=0;j<2;j++)leaf(q.map(t=>t[i][j]),x,y,xh,yh,depth+1);
 }
 for(let j=0;j<n;j++){
  const yl=p.Y[j],yr=p.Y[j+1],dy=sub([yr,yr],[yl,yl]),rows=p.X.map((_,i)=>[0,1,2].map(k=>raw(i,j,k).map(convert))),empty=Array.from({length:6},()=>zero),ctr=(i,k)=>i<=1?rows[0][k]:i>=N-1?empty:rows[i][k].map((v,l)=>mid(v,rows[i+1][k][l]));
  const all=(i,k)=>{const [p,q,r,s]=[i-1,i,i+1,i+2].map(z=>ctr(z,k));return [p.map((z,l)=>sum6([z,scale(q[l],4),r[l]])),p.map((z,l)=>sum6([scale(q[l],4),scale(r[l],2)])),p.map((z,l)=>sum6([scale(q[l],2),scale(r[l],4)])),p.map((z,l)=>sum6([q[l],scale(r[l],4),s[l]]))];};
  for(let i=-1;i<N;i++){let net,x,w;if(i<0){net=[0,1,2].map(k=>[0,1,2,3].map(()=>rows[0][k]));x=[0,a[1]];w=a;}else{net=[0,1,2].map(k=>all(i,k));x=[add(a,scale(hx,i))[0],add(a,scale(hx,i+1))[1]];w=hx;}out.cells++;leaf(net,x,[yl,yr],w,dy,0);}
 }
 return out;}
module.exports={check};
if(require.main===module){const M=T.source().make(64,24,200);for(const t of [0,Math.PI]){const r=check(M.phase(t));console.log(JSON.stringify({t,...r}));if(r.unresolved)process.exitCode=1;}}
