function dyadic(){
 const m=(a,n)=>(a%n+n)%n;
 const R=(a,b)=>m(a,4)+4*m(b,2), ra=(x,y)=>R((x&3)+(y&3),(x>>2)+(y>>2)),rn=x=>R(-(x&3),-(x>>2)),rm=(x,y)=>R((x&3)*(y&3)+2*(x>>2)*(y>>2),(x&3)*(y>>2)+(y&3)*(x>>2));
 // S=R[zeta]/(zeta^2-sqrt(3)zeta+1), sqrt(3)=w-1.
 const s3=R(-1,1),sp=(a,b)=>a+8*b,sa=(x,y)=>sp(ra(x&7,y&7),ra(x>>3,y>>3)),sn=x=>sp(rn(x&7),rn(x>>3)),sm=(x,y)=>{let a=x&7,b=x>>3,c=y&7,d=y>>3,t=rm(b,d);return sp(ra(rm(a,c),rn(t)),ra(ra(rm(a,d),rm(b,c)),rm(s3,t)));},sb=x=>sp(ra(x&7,rm(s3,x>>3)),rn(x>>3));
 const qmul=(x,y)=>{let a=x&63,b=x>>6,c=y&63,d=y>>6;return sa(sm(a,c),sn(sm(b,sb(d))))+64*sa(sm(a,d),sm(b,sb(c)));};
 const adj=x=>sb(x&63)+64*sn(x>>6), unit=x=> (sa(sm(x&63,sb(x&63)),sm(x>>6,sb(x>>6)))&1)===1;
 const RU=[1,3,5,7],can=x=>Math.min(...RU.map(u=>qmul(u,x)));
 const gs=[];for(let x=0;x<4096;x++)if(unit(x)&&can(x)===x)gs.push(x);
 const tor=gs.filter(x=>x<64),j=64,normal=tor.concat(tor.map(t=>can(qmul(j,t)))),id=new Map(),cls=[];
 for(const x of gs)if(!id.has(x)){const s=new Set();for(const h of normal)for(const t of normal)s.add(can(qmul(h,qmul(x,t))));const n=cls.length;for(const v of s)id.set(v,n);cls.push([...s]);}
 const rlift=(a,b)=>R(a-b,b),from=z=>sp(rlift(z[0],z[1]),rlift(z[2],z[3]));
 return {R,gs,normal,tor,id,cls,can,qmul,adj,from};}
function primeRows(a,b){ // alpha=a+b sqrt(3)
 // For n=N(A+B*zeta) each |A|,|B| at either embedding is at most 2sqrt(n).
 // Both embeddings of alpha are at most a+2|b|. All comparisons below are integral.
 let bound=1;while(bound*bound<4*(a+2*Math.abs(b)))bound++;
 const pos=(x,y)=>x>=0&&x*x>=3*y*y;
 const ints=[];for(let c=-bound;c<=bound;c++)for(let d=-bound;d<=bound;d++)if(pos(4*a-c*c-3*d*d,4*b-2*c*d))ints.push([c,d]);
 const zs=new Map();for(const [c,d] of ints)for(const [e,f] of ints){const n=c*c+3*d*d+e*e+3*f*f+3*(c*f+d*e),m=2*c*d+2*e*f+c*e+3*d*f;
 if(!pos(a-n,b-m))continue;
 const k=n+","+m;if(!zs.has(k))zs.set(k,[]);zs.get(k).push([c,d,e,f]);}
 const rows=[];for(const [key,z] of zs){const [n,m]=key.split(",").map(Number),w=zs.get((a-n)+","+(b-m));if(w)for(const c of z)for(const d of w)rows.push([c,d]);}return rows;
}
function hecke(dy,a,b){const rs=primeRows(a,b).map(r=>dy.from(r[0])+64*dy.from(r[1]));
return dy.cls.map(c=>{const x=c[0],v=dy.cls.map(()=>0);for(const r of rs){const y=dy.can(dy.qmul(dy.adj(r),x)); v[dy.id.get(y)]++;}return v.map(x=>x/24);});}function threeStars(q=157,aq=13,bq=2,p=13,gen=5){
 const d=dyadic(),W=[3,-1,1,-1],m=(a,n)=>(a%n+n)%n;
 const pw=(a,n,l)=>{let b=1;for(;n;n>>=1,a=m(a*a,l))if(n&1)b=m(b*a,l);return b;};
 const places=[[73,10,3],[73,10,-3],[q,aq,bq]].map(([l,a,b])=>{const s=m(-a*pw(m(b,l),l-2,l),l),I=Array.from({length:l},(_,x)=>x).find(x=>m(x*x+1,l)===0);return {l,s,I};});
 const evalZ=(z,s,u,l)=>m(z[0]+s*z[1]+u*(z[2]+s*z[3]),l);
 const mats=(r,o)=>{const {l,s,I}=o,v=(l+1)/2,u=m((s+I)*v,l),w=m((s-I)*v,l);return [evalZ(r[0],s,u,l),evalZ(r[1],s,u,l),m(-evalZ(r[1],s,w,l),l),evalZ(r[0],s,w,l)];};
 const proj=(x,y,l)=>y?m(x*pw(y,l-2,l),l):l;
 const image=(g,l)=>g[0]||g[2]?proj(g[0],g[2],l):proj(g[1],g[3],l);
 const mob=(g,x,l)=>x===l?proj(g[0],g[2],l):proj(m(g[0]*x+g[1],l),m(g[2]*x+g[3],l),l);
 const mm=(a,b,l)=>[m(a[0]*b[0]+a[1]*b[2],l),m(a[0]*b[1]+a[1]*b[3],l),m(a[2]*b[0]+a[3]*b[2],l),m(a[2]*b[1]+a[3]*b[3],l)];
 function star(a,b,j){const vec=[];for(const r of primeRows(a,b)){const ms=places.map(o=>mats(r,o)),x=image(ms[j],places[j].l);
 if(vec[x])continue;const yy=d.can(d.from(r[0])+64*d.from(r[1]));vec[x]={ms,yy,x};}
 if(vec.length!==places[j].l+1||Array.from(vec).some(r=>!r))throw Error("incomplete star");return vec;}
 const v0=star(10,3,0),v1=star(10,-3,1),v2=star(aq,bq,2), leg=x=>x===0||x===73?0:pw(x,36,73)===1?1:-1;
 const log=[];for(let j=0,v=1;j<q-1;j++,v=m(v*gen,q))log[v]=j%p;
 if(log.filter(x=>x!==undefined).length!==q-1)throw Error("bad primitive root");
 const idx=new Map(d.gs.map((x,j)=>[x,j])),C=d.gs.map(x=>d.gs.map(y=>W[d.id.get(d.can(d.adj(d.qmul(x,y))))]));
 const weights=Array(q).fill(0), ref=Array(q).fill(0);
 let count=0;
 for(const a of v0){const sa=leg(a.x);if(!sa)continue;for(const b of v1){const sb=leg(mob(a.ms[1],b.x,73));if(!sb)continue;
 const ms=mm(a.ms[2],b.ms[2],q),drow=C[idx.get(d.can(d.qmul(a.yy,b.yy)))];
 for(const c of v2){const x=mob(ms,c.x,q);if(!x||x===q)continue;weights[x]+=sa*sb*drow[idx.get(c.yy)];count++;}}}
 for(const c of v2)if(c.x&&c.x!==q)ref[c.x]=W[d.id.get(d.can(d.adj(c.yy)))];
 const bins=Array(p).fill(0);for(let x=1;x<q;x++)bins[log[x]]+=weights[x];
 const numerator=bins.reduce((s,a,j)=>s+a*j*(j-1)/2,0);
 const sym=weights.every((v,x)=>!x||v===weights[pw(x,q-2,q)]);const refSum=ref.reduce((a,b)=>a+b);
 return {q,place:places[2],count,aug:bins.reduce((a,b)=>a+b),refSum,sym,bins,first:m(bins.reduce((s,a,j)=>s+a*j,0),p),second:m(numerator,p)};
}
const dy=dyadic(), sizes=dy.cls.map(c=>[c[0],c.length]);
const equal=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
if(!equal(sizes,[[1,24],[66,72],[68,144],[84,144]])||dy.gs.length!==384||dy.tor.length!==12||dy.normal.length!==24)throw Error("dyadic group");
const f=[3,-1,1,-1], H13=hecke(dy,4,1);
if(!equal(H13,[[2,0,12,0],[0,2,4,8],[2,2,6,4],[0,4,4,6]]))throw Error("degree-13 operator");
for(const [a,b,l,A] of [[4,1,13,6],[7,2,37,-2],[10,3,73,-6],[13,2,157,22]]){
 const rows=primeRows(a,b),H=hecke(dy,a,b); if(rows.length!==24*(l+1))throw Error("norm-one unit multiplicity");
 if(!equal(H.map(r=>r.reduce((v,z,j)=>v+z*f[j],0)),f.map(z=>z*A)))throw Error("fixed elliptic eigenvalue");
}
const answer=threeStars();
if(answer.aug!==0||answer.refSum!==60||!answer.sym||answer.count!==156*72*72||answer.first!==0||answer.second!==7||!equal(answer.bins,[-48,456,-48,-1320,816,1368,-1248,-1248,1368,816,-1320,-48,456]))throw Error("complete toric period");
console.log(JSON.stringify({group:dy.gs.length,normalizer:dy.normal.length,dyadic:sizes,H13,q157:answer}));
