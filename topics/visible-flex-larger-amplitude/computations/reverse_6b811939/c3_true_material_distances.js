'use strict';
const Polar=require('./threefold_receiver_north'),Cap=require('./c3_cap_height_band'),P=2*Math.PI/3;
function metricRows(m,time){
 const {b,o}=m,Q=o.Q,ring=new Map();if(o.offset||Q%2)throw Error('unshifted even graph grid required');
 for(const row of m.rows)if(row.time===time){if(!ring.has(row.x))ring.set(row.x,Array(Q));ring.get(row.x)[Math.round(Q*row.y)%Q]=[row.g[0]/b.L**2,row.g[1]/(b.L*P),row.g[2]/P**2];}
 return [...ring].sort((a,b)=>a[0]-b[0]).map(([x,g])=>({s:x*b.L,g}));}
function mirrors(m,time){
 const a=metricRows(m,time),r=[];
 for(const j of [0,m.o.Q/2])for(const [lo,hi] of [[0,m.b.mark],[m.b.mark,m.b.L]]){
  const v=a.filter(z=>z.s>=lo-1e-10&&z.s<=hi+1e-10);let length=0;
  for(let k=0;k<v.length-1;k++)length+=(v[k+1].s-v[k].s)*(Math.sqrt(v[k].g[j][0])+Math.sqrt(v[k+1].g[j][0]))/2;
  r.push(length);
 }
 return r;
}
function graph(m,time,C,steps){
 const rows=metricRows(m,time),Q=m.o.Q,L=m.b.L,S=.52,Sn=1.65,scale=Cap.input.lambda,Ls=S*scale;
 const rad=(a,cut,n)=>Polar.scalar({C:a[0],b0:a[1],S:cut,radial:4*n}).rows.filter((v,j)=>j%4===0);
 const sols=rad(Cap.input.S,S,C),soln=rad(Cap.input.N,Sn,C);
 const data=[],capRow=(s,r)=>data.push({s,g:Array(Q).fill([1,0,r*r])});
 for(let i=0;i<C;i++)capRow(Ls*i/C,scale*sols[i].r);
 const mark=data.length+rows.findIndex(t=>Math.abs(t.s-m.b.mark)<1e-10);
 for(const r of rows)data.push({s:Ls+r.s,g:r.g});
 for(let i=1;i<=C;i++)capRow(Ls+L+Sn*i/C,soln[C-i].r);
 const n=data.length,nang=3*Q,wrap=(j,k)=>(j%k+k)%k,gcd=(u,v)=>v?gcd(v,u%v):u,dir=[];
 for(let di=-steps;di<=steps;di++)for(let dj=-steps;dj<=steps;dj++)if(gcd(Math.abs(di),Math.abs(dj))===1){
  const w=new Float64Array(n*Q).fill(Infinity);
  for(let i=0;i<n;i++){const k=i+di;if(k<0||k>=n)continue;const si=data[i].s,sk=data[k].s,ds=sk-si,dq=P*dj/Q,mid=(si+sk)/2;
   let im=Math.min(i,k);while(im+1<n-1&&data[im+1].s<mid)im++;
   const inext=Math.min(im+1,n-1),du=inext===im?0:(mid-data[im].s)/(data[inext].s-data[im].s);
   const val=g=>Math.max(0,ds*ds*g[0]+2*ds*dq*g[1]+dq*dq*g[2]);
   for(let j=0;j<Q;j++){const it=j+dj/2,j0=Math.floor(it),q=it-j0,a=val(data[i].g[j]),b=val(data[k].g[wrap(j+dj,Q)]),v=r=>(1-q)*val(data[r].g[wrap(j0,Q)])+q*val(data[r].g[wrap(j0+1,Q)]);
    const c=(1-du)*v(im)+du*v(inext);w[i*Q+j]=(Math.sqrt(a)+4*Math.sqrt(c)+Math.sqrt(b))/6;
   }
  }dir.push({di,dj,w});
 }
 const labels=[0,(n-1)*nang,...[0,Q,2*Q,Q/2,3*Q/2,5*Q/2].map(j=>mark*nang+j)],names=['S','N','A0','A1','A2','B0','B1','B2'];
 function distances(start){
  const ds=new Float64Array(n*nang).fill(Infinity),heap=[];ds[start]=0;heap.push([0,start]);
  function push(d,v){let i=heap.length;heap.push(null);while(i){const up=(i-1)>>1;if(heap[up][0]<=d)break;heap[i]=heap[up];i=up;}heap[i]=[d,v];}
  function pop(){const q=heap[0],end=heap.pop();if(heap.length){let i=0;while(2*i+1<heap.length){let j=2*i+1;if(j+1<heap.length&&heap[j+1][0]<heap[j][0])j++;if(end[0]<=heap[j][0])break;heap[i]=heap[j];i=j;}heap[i]=end;}return q;}
  while(heap.length){const [d,v]=pop();if(d>ds[v])continue;const i=Math.floor(v/nang),j=v%nang,id=i*Q+j%Q;
   for(const e of dir){const w=e.w[id];if(!Number.isFinite(w))continue;const to=(i+e.di)*nang+wrap(j+e.dj,nang),nd=d+w;if(nd+1e-14<ds[to]){ds[to]=nd;push(nd,to);}}
  }return labels.map(v=>ds[v]);
 }
 return {Q,n,steps,vertices:n*nang,edgesPerNode:dir.length,names,dist:labels.map(distances)};
}
function compare(m,C,steps){
 const a=graph(m,0,C,steps),b=graph(m,1,C,steps),A=mirrors(m,0),B=mirrors(m,1),pairs=[];
 for(let i=0;i<a.names.length;i++)for(let j=0;j<i;j++){const d=a.dist[i][j],e=b.dist[i][j];pairs.push({labels:[a.names[i],a.names[j]],initial:d,end:e,signedSquaredRatio:(e/d)**2-1});}
 pairs.sort((a,b)=>Math.abs(b.signedSquaredRatio)-Math.abs(a.signedSquaredRatio));
 return {Q:a.Q,radial:a.n,vertices:a.vertices,stencil:steps,edges:a.edgesPerNode,mirrorInitial:A,mirrorEnd:B,restrictedMirrorCosts:B.map((v,j)=>(v/A[j])**2-1),largest:pairs.slice(0,8),polePairs:pairs.filter(p=>p.labels.some(x=>x==='N'||x==='S'))};
}
module.exports={metricRows,mirrors,graph,compare};
