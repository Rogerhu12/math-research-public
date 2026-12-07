
const p=71,md=x=>(x%p+p)%p,trim=a=>{while(a.length&&!a[a.length-1])a.pop();return a;};
const add=(a,b)=>trim(Array.from({length:Math.max(a.length,b.length)},(_,i)=>md((a[i]||0)+(b[i]||0))));
const sc=(a,n)=>trim(a.map(v=>md(n*v))),sub=(a,b)=>add(a,sc(b,-1));
function mul(a,b){if(!a.length||!b.length)return [];const z=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)z[i+j]+=a[i]*b[j];return trim(z.map(md));}
const pow=(a,n)=>n?mul(a,pow(a,n-1)):[1];
const inv=x=>{for(let i=1;i<p;i++)if(md(i*x)===1)return i;throw Error("inv");};
function rem(a,b){const r=a.slice();while(r.length>=b.length){const j=r.length-b.length,n=md(r[r.length-1]*inv(b[b.length-1]));for(let i=0;i<b.length;i++)r[i+j]=md(r[i+j]-n*b[i]);trim(r);}return r;}
function gcd(a,b){while(b.length)[a,b]=[b,rem(a,b)];return sc(a,inv(a[a.length-1]));}
const x=[0,1],f=[1,0,0,1],mem={0:[],1:[1],2:[1],3:[0,12,0,0,3],4:[-16,0,0,40,0,0,2].map(md)};
function psi(n){if(mem[n])return mem[n];const k=Math.floor(n/2);if(n%2){let a=mul(psi(k+2),pow(psi(k),3)),b=mul(psi(k-1),pow(psi(k+1),3));if(k%2===0)a=mul(a,sc(pow(f,2),16));else b=mul(b,sc(pow(f,2),16));return mem[n]=sub(a,b);}return mem[n]=mul(psi(k),sub(mul(psi(k+2),pow(psi(k-1),2)),mul(psi(k-2),pow(psi(k+1),2))));}
function weber(n){const a=psi(n),low=a.findIndex(v=>v!==0),c=[];for(let i=low;i<a.length;i++){if((i-low)%3!==0){if(a[i])throw Error('type');}else c.push(a[i]);}
const d=[70,1];let z=[],power=[1];
for(let j=c.length-1;j>=0;j--){z=add(z,sc(power,c[j]));power=mul(power,d);}
return z;}
let U=mul(x,[-1,1]);for(const n of [4,6,7,13,21])U=mul(U,weber(n));
const w=md(9*inv(8)),rev=Array(U.length).fill(0);let f9=1;for(let i=0;i<U.length;i++){rev[U.length-i-1]=md(U[i]*f9);f9=md(f9*w);}
const g=gcd(U,trim(rev));const dg=g.slice(1).map((v,i)=>md((i+1)*v)),gdup=gcd(g,dg);
const simple=[];for(let v=0;v<71;v++)if(g.reduceRight((s,c)=>md(s*v+c),0)===0)simple.push(v);
if(U.length!==119||JSON.stringify(g)!=="[10,60,1]"||JSON.stringify(gdup)!=="[1]")throw Error("unexpected common fibre");
console.log(JSON.stringify({degree:U.length-1,gcd:g,simpleRoots:simple}));
