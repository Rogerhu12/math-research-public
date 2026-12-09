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
return dy.cls.map(c=>{const x=c[0],v=dy.cls.map(()=>0);for(const r of rs){const y=dy.can(dy.qmul(dy.adj(r),x)); v[dy.id.get(y)]++;}return v.map(x=>x/24);});}function bi(q,aq,bq,p,gen){
 const d=dyadic(),W=[3,-1,1,-1],m=(a,n)=>(a%n+n)%n;
 const pw=(a,n,l)=>{let b=1;for(;n;n>>=1,a=m(a*a,l))if(n&1)b=m(b*a,l);return b;};
 const places=[[73,10,3],[73,10,-3],[q,aq,bq],[q,aq,-bq]].map(([l,a,b])=>{const s=m(-a*pw(m(b,l),l-2,l),l),I=Array.from({length:l},(_,x)=>x).find(x=>m(x*x+1,l)===0);return {l,s,I};});
 const evalZ=(z,s,u,l)=>m(z[0]+s*z[1]+u*(z[2]+s*z[3]),l);
 const mats=(r,o)=>{const {l,s,I}=o,v=(l+1)/2,u=m((s+I)*v,l),w=m((s-I)*v,l);return [evalZ(r[0],s,u,l),evalZ(r[1],s,u,l),m(-evalZ(r[1],s,w,l),l),evalZ(r[0],s,w,l)];};
 const invs=new Map;for(const l of [73,q]){let a=[0,1];for(let k=2;k<l;k++)a[k]=l-((Math.floor(l/k)*a[l%k])%l);invs.set(l,a);}
 const proj=(x,y,l)=>y?m(x*invs.get(l)[y],l):l;
 const image=(g,l)=>g[0]||g[2]?proj(g[0],g[2],l):proj(g[1],g[3],l);
 const mob=(g,x,l)=>x===l?proj(g[0],g[2],l):proj(m(g[0]*x+g[1],l),m(g[2]*x+g[3],l),l);
 const mm=(a,b,l)=>[m(a[0]*b[0]+a[1]*b[2],l),m(a[0]*b[1]+a[1]*b[3],l),m(a[2]*b[0]+a[3]*b[2],l),m(a[2]*b[1]+a[3]*b[3],l)];
 function star(a,b,j){const vec=[];for(const r of primeRows(a,b)){const ms=places.map(o=>mats(r,o)),x=image(ms[j],places[j].l);
 if(vec[x])continue;const yy=d.can(d.from(r[0])+64*d.from(r[1]));vec[x]={ms,yy,x};}
 if(vec.length!==places[j].l+1||vec.some(r=>!r))throw Error("incomplete star");return vec;}

 const v0=star(10,3,0),v1=star(10,-3,1),v2=star(aq,bq,2),v3=star(aq,-bq,3);
 const leg=x=>!x||x===73?0:pw(x,36,73)===1?1:-1, lg=new Int16Array(q),invq=invs.get(q);for(let j=0,z=1;j<q-1;j++,z=z*gen%q)lg[z]=j%p;
 const idx=new Map(d.gs.map((x,j)=>[x,j])), mult=d.gs.map(x=>d.gs.map(y=>idx.get(d.can(d.qmul(x,y)))));
 const cv=v2.map(r=>idx.get(r.yy)),dv=v3.map(r=>idx.get(r.yy)),ws=d.gs.map(x=>W[d.id.get(d.can(d.adj(x)))]);
 const wrows=d.gs.map((x,k)=>dv.map(y=>ws[mult[k][y]]));
 let cnt=0,s0=0,sx=0,sy=0,sxx=0,sxy=0,syy=0;const cols=Array.from({length:p},()=>new Float64Array(p));
 for(const a of v0){const sa=leg(a.x);if(!sa)continue;for(const b of v1){const sign=sa*leg(mob(a.ms[1],b.x,73));if(!sign)continue;
 const WQ=mm(a.ms[2],b.ms[2],q),WR=mm(a.ms[3],b.ms[3],q),k=mult[idx.get(a.yy)][idx.get(b.yy)];
 for(let j=0;j<=q;j++){const c=v2[j],x=mob(WQ,j,q);if(!x||x===q)continue;const e=lg[x],A=mm(WR,c.ms[3],q),w=wrows[mult[k][cv[j]]],row=cols[e];
 for(let h=0;h<=q;h++){
 const u=h===q?A[0]:(A[0]*h+A[1])%q,v=h===q?A[2]:(A[2]*h+A[3])%q;
 if(!u||!v)continue;const y=u*invq[v]%q,dd=lg[y];row[dd]+=sign*w[h];cnt++;}}}}
 for(let i=0;i<p;i++)for(let j=0;j<p;j++){const w=cols[i][j];s0+=w;sx+=i*w;sy+=j*w;sxx+=i*(i-1)/2*w;
 syy+=j*(j-1)/2*w;sxy+=i*j*w;}
 const anti=Array(p).fill(0),ref=Array(p).fill(0),plus=Array(p).fill(0);
for(let i=0;i<p;i++)for(let j=0;j<p;j++){anti[m(i-j,p)]+=cols[i][j];plus[m(i+j,p)]+=cols[i][j];}
for(const c of v2){const x=c.x;if(!x||x===q)continue;for(const e of v3){const y=mob(c.ms[3],e.x,q);if(!y||y===q)continue;ref[m(lg[x]-lg[y],p)]+=ws[mult[idx.get(c.yy)][idx.get(e.yy)]];}}
return {cnt,s0,jet:[m(sx,p),m(sy,p),m(sxx,p),m(sxy,p),m(syy,p),m(sxx+syy-sxy,p)],anti,ref,plus};
}
function fperiod(q,p,gen){
const m=(x,n)=>(x%n+n)%n,pow=(x,j,n)=>{let b=1;for(;j;j>>=1,x=x*x%n)if(j&1)b=b*x%n;return b;};
const char=(z,l)=>z?pow(z,(l-1)/2,l)===1?1:-1:0;
function lines(l){let v=1,I=1;while(v*v%l!==l-3)v++;while(I*I%l!==l-1)I++;
const plus=[m(1+I,l),m(I-v,l)],minus=[m(1+I,l),m(I+v,l)];return {plus,minus,I};}
function star(l){const rows=[],k=(a,j)=>m(a,j),R=Math.floor(Math.sqrt(l)),{plus,minus,I}=lines(l);
for(let a=-R;a<=R;a++)if(m(a,4)===1)for(let b=-R;b<=R;b++)if(b%2===0)for(let c=-R;c<=R;c++)if(c%2===0){const d=Math.sqrt(l-a*a-b*b-c*c);if(!Number.isInteger(d)||d%2)continue;for(const e of new Set([d,-d])){
const mat=[m(a+b*I,l),m(c+e*I,l),m(-c+e*I,l),m(a-b*I,l)],v=mat[0]||mat[2]?[mat[0],mat[2]]:[mat[1],mat[3]];const dy=[(b+c)/2,(c+e)/2,(e+b)/2].map(x=>x%2?-1:1);
rows.push({a,b,c,e,mat,v,dy});}}return rows;}
const log=[];for(let i=0,z=1;i<q-1;i++,z=z*gen%q)log[z]=i%p;
const det=(a,b,l)=>m(a[0]*b[1]-a[1]*b[0],l),oq=lines(q),o73=lines(73),r=star(q),r73=star(73),bins=Array(p).fill(0),ref=Array(p).fill(0);
const read=(v,l,o)=>{const a=det(v,o.minus,l),b=det(o.plus,v,l);return a&&b?m(a*pow(b,l-2,l),l):0;};
for(const h of r){let x=read(h.v,q,oq);if(x)ref[log[x]]+=h.dy.reduce((a,b)=>a+b,0);
for(const u of r73){const j=char(read(u.v,73,o73),73);if(!j)continue;const {a,b,c,e}=u,{I}=oq,V=[m((a+b*I)*h.v[0]+(c+e*I)*h.v[1],q),m((-c+e*I)*h.v[0]+(a-b*I)*h.v[1],q)],y=read(V,q,oq);if(!y)continue;bins[log[y]]+=j*u.dy.reduce((s,v,i)=>s+v*h.dy[i],0);}}
return {bins,ref};}
const hilbert=bi(157,13,2,13,5), rational=fperiod(157,13,5);
function check(a,b,name){
 if(JSON.stringify(a)!==JSON.stringify(b))throw Error(name+" got "+JSON.stringify(a));
}
const autocorrelation=values=>values.map((_,k)=>values.reduce((s,v,j)=>s+v*values[(j+values.length-k)%values.length],0));
check([hilbert.cnt,hilbert.s0,...hilbert.jet],[126157824,0,0,0,12,11,12,0],"full mixed response");
check(rational.bins,[12,60,60,12,-144,60,-48,84,-48,84,-48,60,-144],"rational old test");
check(rational.ref,[-12,0,0,-12,12,12,0,12,12,12,0,12,12],"rational reference");
check(hilbert.anti.map(n=>3*n),autocorrelation(rational.bins),"old Hilbert inverse diagonal");
check(hilbert.ref.map(n=>3*n),autocorrelation(rational.ref),"reference inverse diagonal");
console.log(JSON.stringify({hilbert,rational}));
