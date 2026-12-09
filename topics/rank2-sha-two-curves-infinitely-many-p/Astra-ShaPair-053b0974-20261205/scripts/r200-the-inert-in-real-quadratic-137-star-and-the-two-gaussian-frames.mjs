function gaussianMarked(q,p,gen){
 const m=(a,l)=>(a%l+l)%l,pw=(a,n,l)=>{let r=1;for(;n;n>>=1,a=a*a%l)if(n&1)r=r*a%l;return r;};
 const rt=l=>Array.from({length:l},(_,i)=>i).find(i=>i*i%l===l-1);
 const mat=(h,l)=>{const {a,b,c,e}=h,I=rt(l);return [m(a+b*I,l),m(c+e*I,l),m(-c+e*I,l),m(a-b*I,l)];};
 const mm=(A,B,l)=>[m(A[0]*B[0]+A[1]*B[2],l),m(A[0]*B[1]+A[1]*B[3],l),m(A[2]*B[0]+A[3]*B[2],l),m(A[2]*B[1]+A[3]*B[3],l)];
 const line=(M,l)=>M[0]||M[2]?[M[0],M[2]]:[M[1],M[3]];
 const trans=(M,v,l)=>[m(M[0]*v[0]+M[1]*v[1],l),m(M[2]*v[0]+M[3]*v[1],l)];
 const read=(v,l)=>{const A=m(v[0]+v[1],l),B=m(v[0]-v[1],l);return A&&B?A*pw(B,l-2,l)%l:0};
 const leg=x=>x?pw(x,68,137)===1?1:-1:0;
 const dy=(b,c)=>((b+c)/2)%2?-1:1;
 function star(l){const r=Math.floor(Math.sqrt(l)),ans=[];for(let a=-r;a<=r;a++)if(m(a,4)===1)for(let b=-r;b<=r;b++)if(b%2===0)
 for(let c=-r;c<=r;c++)if(c%2===0){const s=Math.sqrt(l-a*a-b*b-c*c);if(Number.isInteger(s)&&s%2===0)for(const e of new Set([s,-s])){
 const h={a,b,c,e};ans.push({dy:dy(b,c),at137:mat(h,137),atq:mat(h,q),line:line(mat(h,l),l)});}}return ans;}
 const lg=[];for(let j=0,z=1;j<q-1;j++,z=z*gen%q)lg[z]=j%p;
 const id=[1,0,0,1],old3=[],old137=star(137),aux=star(q);
 for(const c of[1,-1])for(const e of[1,-1]){const h={a:0,b:1,c,e}; // i+j/k splitting at 3 as printed in the proof.
 const M=[m(c+e,3),m(1+c-e,3),m(-1+c-e,3),m(-c-e,3)],v=line(M,3),slope=v[1]?m(v[0]*pw(v[1],1,3),3):3;
 const sign=(slope===3||slope===2)?1:-1;old3.push({dy:dy(1,c)*sign,at137:mat(h,137),atq:mat(h,q),slope});}
 function calculate(tc,mark137,withq){
 const bins=Array(p).fill(0),A=tc?old3:[{dy:1,at137:id,atq:id}],L=mark137?old137:[{dy:1,atq:id}];
 for(const h of A)for(const v of L){const s=h.dy*v.dy*(mark137?leg(read(trans(h.at137,v.line,137),137)):1);if(!s)continue;
 if(!withq){bins[0]+=s;continue;}
 const M=mm(h.atq,v.atq,q);for(const z of aux){const a=read(trans(M,z.line,q),q);if(a)bins[lg[a]]+=s*z.dy;}}
 return bins;}
 const one=calculate(false,true,true),three=calculate(true,true,true),ref1=calculate(false,false,true),ref3=calculate(true,false,true);
 return {one,three,ref1,ref3,old:[calculate(false,false,false)[0],calculate(true,false,false)[0],calculate(false,true,false)[0],calculate(true,true,false)[0]],threeSigns:old3.map(x=>[x.slope,x.dy])};
}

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

function singleHilbert137(q,aq,bq,p,gen){
 const d=dyadic(),m=(x,n)=>(x%n+n)%n;
 const pow=(x,n,l)=>{let z=1;for(;n;n>>=1,x=x*x%l)if(n%2)z=z*x%l;return z;};
 const tables=q=>{const inv=Array.from({length:q},(_,x)=>x?pow(x,q-2,q):0),lr=Array.from({length:q},(_,x)=>m(x*x+1,q)).indexOf(0);
 const proj=(a,b)=>b?a*inv[b]%q:q;return{inv,lr,proj,im:A=>A[0]||A[2]?proj(A[0],A[2]):proj(A[1],A[3]),mob:(A,x)=>x===q?proj(A[0],A[2]):proj((A[0]*x+A[1])%q,(A[2]*x+A[3])%q)};};
 const qs=tables(q),l=137,ls=tables(l);
 const sm=(a,b)=>m(a,l)+l*m(b,l),add=(x,y)=>sm(x%l+y%l,Math.floor(x/l)+Math.floor(y/l)),neg=x=>sm(-x%l,-Math.floor(x/l));
 const mu=(x,y)=>{let a=x%l,b=Math.floor(x/l),c=y%l,e=Math.floor(y/l);return sm(a*c+3*b*e,a*e+b*c);};
 const invf=Array.from({length:l*l},(_,x)=>{const a=x%l,b=Math.floor(x/l),d=ls.inv[m(a*a-3*b*b,l)];return sm(a*d,-b*d);});
 const sign=Array.from({length:l*l},(_,x)=>{let a=x%l,b=Math.floor(x/l);return x?pow(m(a*a-3*b*b,l),68,l)===1?1:-1:0;});
 const i=ls.lr,tmp=ls.inv[2],rtP=sm(tmp*i,tmp),rtM=sm(-tmp*i,tmp);
 function ev(z,rt){return add(sm(z[0],z[1]),mu(rt,sm(z[2],z[3])));}
 function lline(r){let A=ev(r[0],rtP),B=neg(ev(r[1],rtM));if(!A&&!B){A=ev(r[1],rtP);B=ev(r[0],rtM);}return B?mu(A,invf[B]):l*l;}
 const roots=[m(-aq*qs.inv[m(bq,q)],q),m(-aq*qs.inv[m(-bq,q)],q)];
 function mat(r,j){let s=roots[j],Ip=qs.lr,kp=m((s+Ip)*qs.inv[2],q),km=m((s-Ip)*qs.inv[2],q);
 const eq=(z,t)=>m(z[0]+z[1]*s+t*(z[2]+s*z[3]),q);return[eq(r[0],kp),eq(r[1],kp),m(-eq(r[1],km),q),eq(r[0],km)];}
 const IX=new Map(d.gs.map((x,i)=>[x,i])),mul=d.gs.map(x=>d.gs.map(y=>IX.get(d.can(d.qmul(x,y))))),W=[3,-1,1,-1],weight=d.gs.map(x=>W[d.id.get(d.can(d.adj(x)))]),dy=r=>IX.get(d.can(d.from(r[0])+64*d.from(r[1])));
 const vec=(A,b,j,n,k)=>{let ans=new Array(n+1),seen=0,rt=primeRows(A,b);for(const r of rt){const a0=j<0?lline(r):qs.im(mat(r,j));if(ans[a0])continue;ans[a0]={L:a0,u:dy(r),M:mat(r,0),N:mat(r,1)};seen++;}if(seen!==n+1||rt.length!==24*(n+1))throw Error('coverage '+[seen,n,rt.length]);return ans;};
 const L=vec(137,0,-1,l*l),Q=vec(aq,bq,0,q),S=vec(aq,-bq,1,q);
 const QW=Q.map(r=>r.u),SW=S.map(r=>r.u),wr=d.gs.map((x,k)=>SW.map(y=>weight[mul[k][y]]));
 const logs=new Int16Array(q);let last=1,fc=0;for(let j=0;j<q-1;j++){if(j&&last===1)throw Error('gen');logs[last]=j%p;last=last*gen%q;}
 const mm=(A,B)=>[(A[0]*B[0]+A[1]*B[2])%q,(A[0]*B[1]+A[1]*B[3])%q,(A[2]*B[0]+A[3]*B[2])%q,(A[2]*B[1]+A[3]*B[3])%q];
 const bins=Array.from({length:p},()=>new Float64Array(p));
 for(let lmark=1;lmark<l*l;lmark++){const ww=sign[lmark],u=L[lmark];
 for(let j=0;j<=q;j++){const z=qs.mob(u.M,j);if(!z||z===q)continue;const A=mm(u.N,Q[j].N),a=wr[mul[u.u][QW[j]]],row=bins[logs[z]];
 for(let k=0;k<=q;k++){const e=k===q?A[0]:(A[0]*k+A[1])%q,f=k===q?A[2]:(A[2]*k+A[3])%q;if(!e||!f)continue;
 row[logs[e*qs.inv[f]%q]]+=ww*a[k];fc++;}}}
 const plus=Array(p).fill(0),minus=Array(p).fill(0);let xy=0,xx=0;
 for(let i=0;i<p;i++)for(let j=0;j<p;j++){const b=bins[i][j];plus[(i+j)%p]+=b;minus[m(i-j,p)]+=b;xy+=b*i*j;xx+=b*i*(i-1)/2;}
 return{q,p,fc,expected:(l*l-1)*(q-1)*(q-1),plus,minus,xx:m(xx,p),xy:m(xy,p)};
}
function fperiod(q,p,gen){
const m=(x,n)=>(x%n+n)%n,pow=(x,j,n)=>{let b=1;for(;j;j>>=1,x=x*x%n)if(j&1)b=b*x%n;return b;};
const char=(z,l)=>z?pow(z,(l-1)/2,l)===1?1:-1:0;
function lines(l){let v=0,I=1;if(l!==137){v=1;while(v*v%l!==l-3)v++;}while(I*I%l!==l-1)I++;
const plus=[m(1+I,l),m(I-v,l)],minus=[m(1+I,l),m(I+v,l)];return {plus,minus,I};}
function star(l){const rows=[],k=(a,j)=>m(a,j),R=Math.floor(Math.sqrt(l)),{plus,minus,I}=lines(l);
for(let a=-R;a<=R;a++)if(m(a,4)===1)for(let b=-R;b<=R;b++)if(b%2===0)for(let c=-R;c<=R;c++)if(c%2===0){const d=Math.sqrt(l-a*a-b*b-c*c);if(!Number.isInteger(d)||d%2)continue;for(const e of new Set([d,-d])){
const mat=[m(a+b*I,l),m(c+e*I,l),m(-c+e*I,l),m(a-b*I,l)],v=mat[0]||mat[2]?[mat[0],mat[2]]:[mat[1],mat[3]];const dy=[(b+c)/2,(c+e)/2,(e+b)/2].map(x=>x%2?-1:1);
rows.push({a,b,c,e,mat,v,dy});}}return rows;}
const log=[];for(let i=0,z=1;i<q-1;i++,z=z*gen%q)log[z]=i%p;
const det=(a,b,l)=>m(a[0]*b[1]-a[1]*b[0],l),oq=lines(q),r=star(q),r73=star(137),bins=Array(p).fill(0),ref=Array(p).fill(0);
const read=(v,l,o)=>{const a=det(v,o.minus,l),b=det(o.plus,v,l);return a&&b?m(a*pow(b,l-2,l),l):0;};
for(const h of r){let x=read(h.v,q,oq);if(x)ref[log[x]]+=h.dy.reduce((a,b)=>a+b,0);
for(const u of r73){const i137=lines(137).I,w=m(u.v[1]*pow(m(1-i137,137),135,137),137),z=m(u.v[0]-i137*w,137),j=char(m(z*z+3*w*w,137),137);if(!j)throw Error("nonsplit positive norm");const {a,b,c,e}=u,{I}=oq,V=[m((a+b*I)*h.v[0]+(c+e*I)*h.v[1],q),m((-c+e*I)*h.v[0]+(a-b*I)*h.v[1],q)],y=read(V,q,oq);if(!y)continue;bins[log[y]]+=j*u.dy.reduce((s,v,i)=>s+v*h.dy[i],0);}}
return {bins,ref};}

function vertical169(){
 const n=169,p=13,L=137,mod=(x,m)=>(x%m+m)%m,unit=(x,m)=>m===169?x%13!==0:x%m!==0;
 function inv(x,m){let a=mod(x,m),b=m,u=1,v=0;while(b){const h=Math.floor(a/b);[a,b]=[b,a-h*b];[u,v]=[v,u-h*v];}if(a!==1)throw Error("inverse");return mod(u,m);}
 const root=(a,m)=>Array.from({length:m},(_,i)=>i).find(i=>mod(i*i-a,m)===0);
 const mul=(A,B,m)=>[A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3]].map(x=>mod(x,m));
 const app=(A,v,m)=>[mod(A[0]*v[0]+A[1]*v[1],m),mod(A[2]*v[0]+A[3]*v[1],m)];
 const mat=([a,b,c,e],m)=>{const I=root(-1,m);return [a+b*I,c+e*I,-c+e*I,a-b*I].map(x=>mod(x,m));};
 const image=(A,m)=>unit(A[0],m)||unit(A[2],m)?[A[0],A[2]]:[A[1],A[3]];
 const det=(v,w,m)=>mod(v[0]*w[1]-v[1]*w[0],m);
 function slope(v,m,field){let den,num;if(field==="K"){[num,den]=[v[0]+v[1],v[0]-v[1]];}else{const I=root(-1,m),s=root(-3,m),plus=[1+I,I-s],minus=[1+I,I+s];num=det(v,minus,m);den=det(plus,v,m);}
 return unit(num,m)&&unit(den,m)?mod(num*inv(den,m),m):null;}
 const bits=([a,b,c,e])=>[(b+c)/2,(c+e)/2,(e+b)/2].map(x=>x%2?-1:1);
 function star(m){const r=Math.floor(Math.sqrt(m)),v=[];for(let a=-r;a<=r;a++)if(mod(a,4)===1)for(let b=-r;b<=r;b++)if(b%2===0)for(let c=-r;c<=r;c++)if(c%2===0){const u=Math.sqrt(m-a*a-b*b-c*c);if(Number.isInteger(u)&&u%2===0)for(const e of new Set([u,-u])){const t=[a,b,c,e];if(m===n&&t.every(z=>z%13===0))continue;v.push({m137:mat(t,L),m169:mat(t,n),line:image(mat(t,m),m),b:bits(t)});}}return v;}
 const v=star(L),w=star(n),id=[1,0,0,1],g3=[[1,1],[1,-1],[-1,1],[-1,-1]].map(([c,e])=>mat([0,1,c,e],n)),g3l=[[1,1],[1,-1],[-1,1],[-1,-1]].map(([c,e])=>mat([0,1,c,e],L));
 const square=new Set(Array.from({length:L-1},(_,j)=>(j+1)**2%L)),lg=[];let cur=1;for(let j=0;j<156;j++){if(lg[cur]!==undefined)throw Error('primitive');lg[cur]=j%13;cur=2*cur%n;}
 if(cur!==1||v.length!==138||w.length!==182)throw Error("coverage");
 const key=(z,m)=>{const [x,y]=z;return unit(y,m)?"A"+mod(x*inv(y,m),m):"B"+mod(y*inv(x,m),m);};
 if(new Set(v.map(j=>key(j.line,L))).size!==138||new Set(w.map(j=>key(j.line,n))).size!==182)throw Error("repeated image");
 for(const field of ["K","F"])if(w.filter(j=>slope(j.line,n,field)!==null).length!==156)throw Error("open cylinder");
 function read(field,mark3){const bins=Array(13).fill(0);for(let j=0;j<(mark3?4:1);j++){const D=mark3?g3[j]:id,E=mark3?g3l[j]:id;for(const a of v){const v137=app(E,a.line,L);let t;if(field==="K"){t=slope(v137,L,field);if(t===null)continue;}else{const I=root(-1,L),w=mod(v137[1]*inv(1-I,L),L),u=mod(v137[0]-I*w,L);t=mod(u*u+3*w*w,L);if(t===0)throw Error("bad nonsplit binary norm");}const s=square.has(t)?1:-1,M=mul(D,a.m169,n);
 for(const b of w){const x=slope(app(M,b.line,n),n,field);if(x!==null){const dy=field==="K"?a.b[0]*b.b[0]:a.b.reduce((v,z,i)=>v+z*b.b[i],0);bins[lg[x]]+=s*dy;}}}}return bins;}
 return {K1:read("K",false),K3:read("K",true),F:read("F",false)};
}
function cyclNorm(f){const d=12,A=Array.from({length:d},()=>Array(d).fill(0n));for(let j=0;j<d;j++){let coeff=Array(13).fill(0n);for(let k=0;k<f.length;k++)coeff[(k+j)%13]+=BigInt(f[k]);for(let k=0;k<d;k++)A[k][j]=coeff[k]-coeff[d];}let div=1n,sign=1n;for(let t=0;t<d-1;t++){let pivot=t;while(pivot<d&&A[pivot][t]===0n)pivot++;if(pivot===d)return 0n;if(pivot!==t){[A[pivot],A[t]]=[A[t],A[pivot]];sign=-sign;}for(let i=t+1;i<d;i++)for(let j=t+1;j<d;j++)A[i][j]=(A[i][j]*A[t][t]-A[i][t]*A[t][j])/div;div=A[t][t];}return sign*A[d-1][d-1];}

const pos=singleHilbert137(61,8,1,5,2),old=gaussianMarked(61,5,2),neg=fperiod(61,5,2),V=vertical169();
function check(a,b,s){if(JSON.stringify(a)!==JSON.stringify(b))throw Error(s+" "+JSON.stringify(a));}
const conv=(a,b)=>a.map((_,k)=>a.reduce((s,z,j)=>s+z*b[(k-j+a.length)%a.length],0)),flip=a=>a.map((x,j)=>a[(a.length-j)%a.length]); 
check(pos.fc,67564800,"the single old split-137^2 star and two original rational 61 stars");check(pos.plus,[3648,1344,-3168,-3168,1344],"positive calibration");
check(pos.minus,[47232,-38208,14592,14592,-38208],"inverse calibration");
check(old.old,[1,4,0,16],"conductor-free reference readings");
check(pos.plus.map(x=>4*x),conv(old.one,old.three).map(x=>3*x),"positive signed comparison");
check(pos.minus.map(x=>3*x),conv(neg.bins,flip(neg.bins)),"inverse signed comparison");
check(V.K1,[96,112,72,16,-96,-104,-48,-48,-104,-96,16,72,112],"169 norm K no 3");
check(V.K3,[-64,192,-64,0,176,16,0,0,16,176,0,-64,192],"169 norm K with 3");
check(V.F,[-48,0,48,0,-48,0,-96,96,24,24,96,-96,0],"169 norm F");
const norm=[cyclNorm(V.K1),cyclNorm(V.K3),cyclNorm(V.F)].map(String);
check(norm,[2n**36n*13n**2n*53n**2n*103n**2n,2n**48n*937n**2n*2081n**2n,2n**36n*3n**12n*5n**4n*13n**2n*131n**2n].map(String),"cyclotomic norms");
const q157=gaussianMarked(157,13,5),j=(A,n)=>(A.reduce((s,v,i)=>s+i*(i-1)/2*v,0)%n+n)%n;
check([q157.one.reduce((a,b)=>a+b,0),q157.three.reduce((a,b)=>a+b,0),j(q157.one,13)],[0,384,8],"original simultaneous 157 ray");
console.log(JSON.stringify({pos,old:[old.one,old.three],neg:neg.bins,vertical:V,norm,j157:j(q157.one,13)}));