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
function oldQRows(){const q=157,aq=13,bq=2,p=13,gen=5;
 const d=dyadic(),W=[3,-1,1,-1],m=(a,n)=>(a%n+n)%n;
 const pw=(a,n,l)=>{let b=1;for(;n;n>>=1,a=m(a*a,l))if(n&1)b=m(b*a,l);return b;};
 const places=[[73,10,3],[73,10,-3],[q,aq,bq]].map(([l,a,b])=>{const s=m(-a*pw(m(b,l),l-2,l),l),I=Array.from({length:l},(_,x)=>x).find(x=>m(x*x+1,l)===0);return {l,s,I};});
 const evalZ=(z,s,u,l)=>m(z[0]+s*z[1]+u*(z[2]+s*z[3]),l);
 const mats=(r,o)=>{const {l,s,I}=o,v=(l+1)/2,u=m((s+I)*v,l),w=m((s-I)*v,l);return [evalZ(r[0],s,u,l),evalZ(r[1],s,u,l),m(-evalZ(r[1],s,w,l),l),evalZ(r[0],s,w,l)];};
 const proj=(x,y,l)=>y?m(x*pw(y,l-2,l),l):l;
 const image=(g,l)=>g[0]||g[2]?proj(g[0],g[2],l):proj(g[1],g[3],l);
 const mob=(g,x,l)=>x===l?proj(g[0],g[2],l):proj(m(g[0]*x+g[1],l),m(g[2]*x+g[3],l),l);
 const mm=(a,b,l)=>[m(a[0]*b[0]+a[1]*b[2],l),m(a[0]*b[1]+a[1]*b[3],l),m(a[2]*b[0]+a[3]*b[2],l),m(a[2]*b[1]+a[3]*b[3],l)];

const vals=new Map,leg=x=> x===0||x===73?0:pw(x,36,73)===1?1:-1;
for(const r of primeRows(73,0)){const l=leg(image(mats(r,places[0]),73)),s=leg(image(mats(r,places[1]),73));if(!l||!s)continue;
const v=d.from(r[0])+64*d.from(r[1]),fw=l*s*W[d.id.get(d.can(d.adj(v)))];const k=r.map(x=>x.join(",")).join(";");vals.set(k,fw);}
return [...vals];}
const gg=(a,b)=>b?gg(b,a%b):Math.abs(a),mT=(a,b)=>[a[0]*b[0]+3*a[1]*b[1],a[0]*b[1]+a[1]*b[0]],aT=(a,b)=>[a[0]+b[0],a[1]+b[1]],nT=a=>[-a[0],-a[1]],sT=a=>[3*a[1],a[0]];
const mD=(x,y)=>{let a=x.slice(0,2),b=x.slice(2),c=y.slice(0,2),d=y.slice(2),f=mT(b,d);return [...aT(mT(a,c),nT(f)),...aT(aT(mT(a,d),mT(b,c)),sT(f))];};
const bar=x=>[x[0]+3*x[3],x[1]+x[2],-x[2],-x[3]], norm=x=>mD(x,bar(x)).slice(0,2),keyQ=(x,y)=>{let n=mD(x,bar(y)),[a,b]=norm(y),den=a*a-3*b*b;if(!den)return null;let s=mD(n,[a,-b,0,0]).concat(den);const g=s.reduce((a,b)=>gg(a,b),0)*Math.sign(den);return s.map(t=>t/g).join(",");};
function getBins(rows){const b=new Map();for(const [key,w]of rows){const [z,v]=key.split(";").map(x=>x.split(",").map(Number));for(const s of[keyQ(z.map(x=>-x),bar(v)),keyQ(v,bar(z))])if(s!==null){b.set(s,(b.get(s)||0)+w);}}return [...b].filter(([s,w])=>w).map(([s,w])=>[s,w/24]);}

function traceTest(){
 const mod=(a,l)=>(a%l+l)%l, pow=(a,n,l)=>{let v=1;for(;n;n>>=1,a=a*a%l)if(n&1)v=v*a%l;return v;};
 const l=13,P=313;
 let g=2;while([2,3,13].some(r=>pow(g,(P-1)/r,P)===1))g++;
 const z=pow(g,(P-1)/13,P),eta=pow(g,(P-1)/3,P),lg=[];for(let i=0,x=1;i<12;i++,x=x*2%l)lg[x]=i;
 let count=0;
 for(const n of [0,1,2]){
 const f=(a,k)=>a?pow(eta,mod(n*k*lg[a],3),P):0;
 const ga=(b,k)=>{let v=0;for(let x=1;x<l;x++)v+=f(x,k)*pow(z,mod(b*x,l),P);return v%P;};
 const plus=Array.from({length:l},(_,x)=>ga(x,1)),minus=Array.from({length:l},(_,x)=>ga(-x,-1));
 for(let u=0;u<l;u++)for(let w=0;w<l;w++)for(let v=0;v<l;v++)for(let h=0;h<l;h++){
 const singular=mod(u*h-v*w,l)===0,sec=v!==0||h!==0,c1=f(u,1)*f(w,-1)%P,c2=f(v,1)*f(h,-1)%P;
 const tr=mod((!sec?c1:0)+(singular?plus[h]*minus[v]*pow(l,P-2,P):0),P);
 const im=singular?(sec?c2:c1):0,defect=n===0&&singular?mod((l-1)*pow(l,P-2,P)*((sec?0:l)-1),P):0;
 if(mod(tr-im-defect,P))throw Error("trace identity");count++;
 }}
 return count;
}
const rows=oldQRows(),bins=getBins(rows),P=4177;
if(Array.from({length:63},(_,i)=>i+2).some(i=>P%i===0))throw Error("4177 not prime");
const vals=new Map;let tensor=0,old=0;
for(const [k,h]of rows){old+=h;const [z,w]=k.split(";").map(x=>x.split(",").map(Number)),A=norm(z),B=norm(w),N=a=>a[0]*a[0]-3*a[1]*a[1];
 const a=N(A),b=N(B);if(!a||!b)throw Error("axis survived");
 if(a%P===0||b%P===0){const key=A+";"+B,r=vals.get(key)||[0,0];r[0]++;r[1]+=h;vals.set(key,r);
 const v=n=>{let e=0;for(;n%P===0;n/=P)e++;return e;};tensor+=2*h*(v(a)-v(b))**2;}}
const four=["65,4;8,-4","65,-4;8,4","8,4;65,-4","8,-4;65,4"];
if(vals.size!==4||!four.every(k=>String(vals.get(k))==="288,288"))throw Error("valuation strata");
if(primeRows(73,0).length!==131424||rows.length!==124416||old||bins.length!==9984||!bins.every(([_,w])=>Number.isInteger(w))||tensor!==96*24)throw Error("fixed boundary");
console.log(JSON.stringify({localTraceTests:traceTest(),oldShell:131424,oldOpen:rows.length,oldTotal:old,slopeCount:bins.length,normPairs:[...vals].sort(),tensor:tensor/24,oneAngleSecond:tensor/48,doubleAngleSecond:tensor/12}));
function fast(q,aq,bq,p,gen){
 const d=dyadic(),W=[3,-1,1,-1],m=(a,n)=>(a%n+n)%n;
 const pw=(a,n,l)=>{let b=1;for(;n;n>>=1,a=m(a*a,l))if(n&1)b=m(b*a,l);return b;};
 const places=[[73,10,3],[73,10,-3],[q,aq,bq]].map(([l,a,b])=>{const s=m(-a*pw(m(b,l),l-2,l),l),I=Array.from({length:l},(_,x)=>x).find(x=>m(x*x+1,l)===0);return {l,s,I};});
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
 const v0=star(10,3,0),v1=star(10,-3,1),v2=star(aq,bq,2), leg=x=>x===0||x===73?0:pw(x,36,73)===1?1:-1;
 const log=[];for(let j=0,v=1;j<q-1;j++,v=m(v*gen,q))log[v]=j%p;
 if(log.filter(x=>x!==undefined).length!==q-1)throw Error("bad primitive root");
 const idx=new Map(d.gs.map((x,j)=>[x,j])),C=d.gs.map(x=>d.gs.map(y=>W[d.id.get(d.can(d.adj(d.qmul(x,y))))]));
 const weights=Array(q).fill(0),ref=Array(q).fill(0),ix=v2.map(i=>idx.get(i.yy)),invq=invs.get(q);
 let count=0;
 for(const a of v0){const sa=leg(a.x);if(!sa)continue;for(const b of v1){const sb=leg(mob(a.ms[1],b.x,73));if(!sb)continue;
 const ms=mm(a.ms[2],b.ms[2],q),drow=C[idx.get(d.can(d.qmul(a.yy,b.yy)))];
 for(let j=0;j<=q;j++){let X=(ms[0]*j+ms[1])%q,Y=(ms[2]*j+ms[3])%q;if(j===q){X=ms[0];Y=ms[2];}if(!X||!Y)continue;weights[(X*invq[Y])%q]+=sa*sb*drow[ix[j]];count++;}}}
 for(const c of v2)if(c.x&&c.x!==q)ref[c.x]=W[d.id.get(d.can(d.adj(c.yy)))];
 const bins=Array(p).fill(0);for(let x=1;x<q;x++)bins[log[x]]+=weights[x];
 const numerator=bins.reduce((s,a,j)=>s+a*j*(j-1)/2,0);
 const sym=weights.every((v,x)=>!x||v===weights[pw(x,q-2,q)]);const refSum=ref.reduce((a,b)=>a+b);
 return {q,place:places[2],count,aug:bins.reduce((a,b)=>a+b),refSum,sym,bins,first:m(bins.reduce((s,a,j)=>s+a*j,0),p),second:m(numerator,p)};
}
function source(q){const mod=x=>(x%q+q)%q,pow=(a,n)=>{let b=1;for(;n;n>>=1,a=mod(a*a))if(n&1)b=mod(b*a);return b;};const m=[[-5,5,-13],[13,-1,-7],[1,-13,-7],[7,-7,11]],f=m[0],dot=(x,y)=>x.reduce((t,n,i)=>t+n*y[i],0);const cross=(x,y)=>[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]];let a0=1,count=0;const b=Math.floor(Math.sqrt(q));for(let A=-b;A<=b;A++)if((A%4+4)%4===1)for(let x=-b;x<=b;x++)if(x%2===0)for(let y=-b;y<=b;y++)if(y%2===0){const z0=Math.sqrt(q-A*A-x*x-y*y);if(!Number.isInteger(z0)||z0%2)continue;for(const z of new Set([z0,-z0])){const v=[x,y,z],dv=dot(v,f),c=cross(v,f),n=f.map((r,j)=>(2*A*A-q)*r+2*v[j]*dv-2*A*c[j]);if(dot(n,n)!==219*q*q)throw Error('n');const h=v.reduce((h,w,j)=>((w%4+4)%4===2)?h^(j+1):h,0);for(let k=0;k<4;k++){let d=mod(dot(n,m[k]));if(!d)throw Error('axis');a0=mod(a0*pow(d,k===h?3:q-2));}count++;}}return {q,count,B:pow(a0,12)};}
const witness=fast(9829,119,38,13,10),other=source(9829);
let Jq=new Int16Array(9829).fill(-1);for(let j=0,z=1;j<9828;j++,z=z*10%9829)Jq[z]=j%13;
if(Jq.slice(1).some(v=>v<0)||Jq[5948]||Jq[3885]||witness.place.s!==5946||witness.count!==50948352||witness.aug||witness.first||witness.refSum!==84||witness.second!==8||String(witness.bins)!=="-11232,552,7080,-3696,5832,1992,-6144,-6144,1992,5832,-3696,7080,552"||other.count!==9830||other.B!==8573||Jq[other.B]!==4)throw Error("full unit-ray witness");
console.log(JSON.stringify({witness,other,J_B:Jq[other.B]}));
