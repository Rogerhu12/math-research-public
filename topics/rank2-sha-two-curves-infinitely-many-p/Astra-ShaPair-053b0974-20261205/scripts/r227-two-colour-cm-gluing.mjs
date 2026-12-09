// Verify the regularized component gluing on the true projective mod-5 graph at l=101.
// Four integers (a,b,c,d) mean X=(a+bi)/2, Y=(c+di)/2.
const l=101, m=l*l;
const mod=(x,t=m)=>(x%t+t)%t;
function power(x,n,t){let y=1;for(;n;n=Math.floor(n/2),x=x*x%t)if(n%2)y=y*x%t;return y;}
const inv=x=>{if(mod(x,l)===0)throw Error('nonunit');return power(mod(x),l*(l-1)-1,m);};
const I=Array.from({length:l},(_,k)=>10+k*l).find(x=>mod(x*x+1)===0);
const v=(a,b)=>mod((a+b*I)*inv(2));
function shell(n){const out=[],h=Math.floor(Math.sqrt(4*n));
 for(let a=-h;a<=h;a++)for(let b=-h;b<=h;b++)for(let c=-h;c<=h;c++){
    const d2=(4*n-a*a-b*b-3*c*c)/3,d=Math.sqrt(d2);if(!Number.isInteger(d))continue;
    for(const e of(d?[d,-d]:[0]))if((a+c)%2===0&&(b+e)%2===0)out.push([a,b,c,e]);}
 return out;}
const mat=([a,b,c,d])=>[[v(a,b),mod(-3*v(c,d))],[v(c,-d),v(a,-b)]];
const act=(x,w)=>x.map(r=>mod(r[0]*w[0]+r[1]*w[1]));
const norm=w=>mod(w[0]*w[0]+3*w[1]*w[1],l);
const line=w=>mod(w[1],l)===0?l:mod(w[0]*power(mod(w[1],l),l-2,l),l);
const edges=new Map();for(const b of shell(l)){const M=mat(b);for(const w of [[M[0][0],M[1][0]],[M[0][1],M[1][1]]])if(w.some(x=>mod(x,l)!==0)){edges.set(line(w),b);break;}}
if(edges.size!==l+1)throw Error('incomplete sphere');

const ordUnits=shell(1);
const rm=(g,t,ii)=>{const [a,b,c,d]=g,half=(t+1)/2,ini=(x,y)=>mod((x+ii*y)*half,t);return [[ini(a,b),mod(-3*ini(c,d),t)],[ini(c,-d),ini(a,-b)]];};
const mm=(a,b,t)=>a.map(row=>[0,1].map(j=>mod(row[0]*b[0][j]+row[1]*b[1][j],t)));
const adjm=(b,t)=>[[b[1][1],mod(-b[0][1],t)],[mod(-b[1][0],t),b[0][0]]];
const normkey=M=>{const a=M.flat(),iv=power(a.find(x=>x),3,5);return a.map(x=>mod(x*iv,5)).join('');};
const finiteUnits=ordUnits.map(g=>[rm(g,5,2),rm(g,l,10)]);
const canon=B=>{let key='zzzz',ep;for(const [u,U] of finiteUnits){const k=normkey(mm(u,B,5));if(k<key){key=k;ep=U;}}return [key,ep];};
let Y=new Set();for(let a=0;a<5;a++)for(let b=0;b<5;b++)for(let c=0;c<5;c++)for(let d=0;d<5;d++)if(mod(a*d-b*c,5))Y.add(canon([[a,b],[c,d]])[0]);Y=[...Y].sort();
const dec=k=>[[+k[0],+k[1]],[+k[2],+k[3]]],w=d=>d===l?[1,0]:[d,1],cw=d=>d===l?[0,1]:[-1,0];
const pwr=x=>{if(!mod(x,l))throw Error('zero residue');return lg[mod(x,l)];},lg={};let gx=1;for(let j=0;j<l-1;j++,gx=2*gx%l)lg[gx]=j%25;if(Object.keys(lg).length!==l-1)throw Error('primitive');
const dot=(a,b)=>mod(a[0]*b[1]-a[1]*b[0],l),types=l+1;
const tab=[];for(const label of Y){const row=[];for(let d=0;d<types;d++){const b=edges.get(d),[g,U]=canon(mm(adjm(rm(b,5,2),5),dec(label),5)),N=mm(U,adjm(rm(b,l,10),l),l),B=act(N,cw(d)).map(x=>mod(x,l)),rev=line(B),sig=rev===l?B[0]:B[1];row.push({y:Y.indexOf(g),d:rev,sig,A:mod(pwr(norm(w(d)))+pwr(norm(w(rev)))+2*pwr(sig),25)});}tab.push(row);}
for(let y=0;y<Y.length;y++)for(let d=0;d<types;d++){const t=tab[y][d],u=tab[t.y][t.d];if(u.y!==y||u.d!==d||u.A!==t.A||pwr(u.sig)!==pwr(t.sig))throw Error('incidence or node orientation');}
const vtx=Y.map((_,i)=>1+((i*i+3*i)%13)),sum=arr=>arr.reduce((a,b)=>a+b,0),dd=(d,e)=>d===e?pwr(12):2*pwr(dot(w(d),w(e)))-pwr(norm(w(d)))-pwr(norm(w(e)));
const taper=tab.map((row,y)=>row.map((t,d)=>mod(sum(row.map((u,e)=>vtx[u.y]*(e===d?pwr(12)-u.A:u.A+dd(e,d)))),25)));
function lctable(tau){
 const lc=tab.map((row,y)=>row.map((_,d)=>{
   const deg=(l+1)*vtx[y]-tau*sum(row.map(t=>vtx[t.y]));
   return mod(deg*pwr(norm(w(d)))+sum(row.map((u,e)=>e===d?0:2*(tau*vtx[u.y]-vtx[y])*pwr(dot(w(e),w(d))))),25);}));
 return tab.map((row,y)=>row.map((t,d)=>mod(lc[y][d]-tau*lc[t.y][t.d]+2*(tau*vtx[t.y]-vtx[y])*(-2*pwr(t.sig)),25)));
}
let tests=0,live=0;for(const tau of [1,-1]){const table=lctable(tau);for(let y=0;y<Y.length;y++)for(let d=0;d<types;d++)for(let e=d+1;e<types;e++){
 const t=tab[y][d],u=tab[y][e];if(t.y!==u.y)continue;for(const s of [1,-1]){
 const evalC=F=>mod(F[y][d]-F[y][e]+s*(F[t.y][t.d]-F[u.y][u.d]),25),h=evalC(taper),z=evalC(table);
 if(mod(z-(tau===-s?2*tau*h:0),25))throw Error('toric coordinate');tests++;if(z)live++;
 }}}
if(!live||!tests)throw Error('empty test');console.log(JSON.stringify({vertices:Y.length,edges:Y.length*types,tests,live}));
