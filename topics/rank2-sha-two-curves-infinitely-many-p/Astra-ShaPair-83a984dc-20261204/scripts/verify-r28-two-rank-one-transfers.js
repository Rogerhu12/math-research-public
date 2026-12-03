// Exact arithmetic certificate for R28. Run with Node.js; no dependencies.
console.log(JSON.stringify((function(){

function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){const c=a%b;a=b;b=c;}return a;}
class Q {
 constructor(n,d=1n){n=BigInt(n);d=BigInt(d);if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d;}const g=gcd(n,d);this.n=n/g;this.d=d/g;}
 static of(v){return v instanceof Q?v:new Q(v);}
 add(v){v=Q.of(v);return new Q(this.n*v.d+v.n*this.d,this.d*v.d);}
 neg(){return new Q(-this.n,this.d);}
 sub(v){return this.add(Q.of(v).neg());}
 mul(v){v=Q.of(v);return new Q(this.n*v.n,this.d*v.d);}
 div(v){v=Q.of(v);return new Q(this.n*v.d,this.d*v.n);}
 pow(n){let r=new Q(1),x=this;for(;n;n>>=1,x=x.mul(x))if(n&1)r=r.mul(x);return r;}
 eq(v){v=Q.of(v);return this.n===v.n&&this.d===v.d;}
 str(){return this.d===1n?""+this.n:this.n+"/"+this.d;}
}
let D=new Q(1);
class K {
 constructor(a=0,b=0){this.a=Q.of(a);this.b=Q.of(b);}
 static of(v){return v instanceof K?v:new K(v);}
 add(v){v=K.of(v);return new K(this.a.add(v.a),this.b.add(v.b));}
 neg(){return new K(this.a.neg(),this.b.neg());}
 sub(v){return this.add(K.of(v).neg());}
 mul(v){v=K.of(v);return new K(this.a.mul(v.a).add(D.mul(this.b).mul(v.b)),this.a.mul(v.b).add(this.b.mul(v.a)));}
 conj(){return new K(this.a,this.b.neg());}
 inv(){const n=this.a.pow(2).sub(D.mul(this.b.pow(2)));return new K(this.a.div(n),this.b.neg().div(n));}
 div(v){return this.mul(K.of(v).inv());}
 pow(n){let r=new K(1),x=this;for(;n;n>>=1,x=x.mul(x))if(n&1)r=r.mul(x);return r;}
 eq(v){v=K.of(v);return this.a.eq(v.a)&&this.b.eq(v.b);}
 str(){return this.a.str()+" + ("+this.b.str()+") sqrt(D)";}
}
const trim=a=>{while(a.length>1&&a.at(-1).eq(0))a.pop();return a;};
const pa=(a,b)=>trim(Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]||new Q(0)).add(b[i]||0)));
const pm=(a,b)=>{const r=Array.from({length:a.length+b.length-1},()=>new Q(0));a.forEach((x,i)=>b.forEach((y,j)=>r[i+j]=r[i+j].add(x.mul(y))));return trim(r);};
const ps=(a,c)=>a.map(x=>x.mul(c));
function pd(a,b){a=a.slice();const q=Array.from({length:Math.max(1,a.length-b.length+1)},()=>new Q(0));while(a.length>=b.length&&!a.every(x=>x.eq(0))){const k=a.length-b.length,c=a.at(-1).div(b.at(-1));q[k]=c;for(let i=0;i<b.length;i++)a[i+k]=a[i+k].sub(c.mul(b[i]));trim(a);}return [trim(q),a];}
function pe(a,t){let r=new K(0);for(let i=a.length-1;i>=0;i--)r=r.mul(t).add(a[i]);return r;}
const checks=[];
function check(name,ok){if(!ok)throw Error(name);checks.push(name);}
function add(P,Qp,n){if(P===null)return Qp;if(Qp===null)return P;const [x,y]=P,[u,v]=Qp;if(x.eq(u)&&y.add(v).eq(0))return null;const k=x.eq(u)?x.pow(2).mul(3).sub(BigInt(n)*BigInt(n)).div(y.mul(2)):v.sub(y).div(u.sub(x));const z=k.pow(2).sub(x).sub(u);return[z,k.mul(x.sub(z)).sub(y)];}
const on=(P,n)=>P===null||P[1].pow(2).eq(P[0].pow(3).sub(P[0].mul(BigInt(n)*BigInt(n))));
const eqp=(P,Qp)=>P===null?Qp===null:Qp!==null&&P[0].eq(Qp[0])&&P[1].eq(Qp[1]);
const qp=(x,y)=>[new K(x),new K(y)];

const rows=[
{D:"337686587764637398806359037",sf:["9249349592475","608440560676"],P:[["-38025","289"],["2151240","4913"]],Tx:-219,
 twistA:{n:"2464865604121440867199701",x:["2279309887172239036124877417","676"],y:["-74251924133878394779075036569862254723411","17576"]},
 twistB:{n:"1541947889336243830166023",x:["-1488226322108682159825283487","1156"],y:["-37846495844579345240862694706151038640105","39304"]},
 primes:[19,71,113,137,1579,2029,102217,225461],masks:[[238,17],[212,43],[205,50],[148,107],[141,114],[70,185],[10,245],[6,249],[2,253]],good:111},
{D:"15063706123629177238105677",sf:["136150426001232","3451751536321"],P:[["-3136","25"],["77112","125"]],Tx:0,
 twistA:{n:"109954059296563337504421",x:["17056041205963604547317277","121"],y:["44075953625168530149435733503241644264","1331"]},
 twistB:{n:"68784046226617247662583",x:["-1170769016548335735045729","25"],y:["-1362799957635448873076076348051208944","125"]},
 primes:[137,60029,155027,168899,319427],masks:[[31],[19,12],[7,24]],good:18}
];
const summaries=[];
function powmod(x,n,p){x=((x%p)+p)%p;let y=1n;for(;n;n>>=1n,x=x*x%p)if(n&1n)y=y*x%p;return y;}
function prime(n){if(n<2)return false;for(let x=2;x*x<=n;x++)if(n%x===0)return false;return true;}
function product(a){return a.reduce((x,y)=>x*BigInt(y),1n);}
function legendrePositive(a,p){p=BigInt(p);return p===2n?([1n,7n].includes(((a%8n)+8n)%8n)):powmod(a,(p-1n)/2n,p)===1n;}
function mod8(x){return Number(((x%8n)+8n)%8n);}
function matrixRank(rows,n){rows=rows.slice();let r=0;for(let c=0;c<n;c++){const k=rows.findIndex((x,i)=>i>=r&&(x&(1<<c)));if(k<0)continue;[rows[k],rows[r]]=[rows[r],rows[k]];for(let i=0;i<rows.length;i++)if(i!==r&&(rows[i]&(1<<c)))rows[i]^=rows[r];r++;}return r;}
function oddGenus(prs){const d=product(prs),disc=d%4n===3n?-d:-4n*d;const delta=prs.map(p=>BigInt(p)*(p%4===1?1n:-1n)),ram=prs.slice();if(product(delta)!==disc){delta.push(-4n);ram.push(2);}check("prime discriminants multiply to field discriminant",product(delta)===disc);
const r=ram.length,matrix=[];
for(let i=0;i<r;i++){let bits=0,diag=0;for(let j=0;j<r;j++)if(i!==j){const e=legendrePositive(delta[j],ram[i])?0:1;bits|=e<<j;diag^=e;}bits|=diag<<i;matrix.push(bits);}
const odd=matrixRank(matrix,r)===r-1;
let enumerate=true;for(let mask=1;mask<(1<<r)-1;mask++){let a=1n;for(let j=0;j<r;j++)if(mask>>j&1)a*=delta[j];const b=disc/a;if(ram.every((p,j)=>legendrePositive(mask>>j&1?b:a,p))){enumerate=false;break;}}
check("Redei matrix agrees with complete discriminantal decomposition",odd===enumerate);return odd;}
function partitions(prs){const full=(1<<prs.length)-1,good={},mod={};for(let mask=1;mask<=full;mask++){const block=prs.filter((_,i)=>mask>>i&1);good[mask]=oddGenus(block);mod[mask]=mod8(product(block));}
const result=[];function parts(rem,acc){if(!rem){result.push(acc);return;}const least=rem&-rem;for(let block=rem;block;block=(block-1)&rem)if((block&least)&&good[block]&&mod[block]===1)parts(rem^block,[...acc,block]);}
for(let k=full;k;k--)if(good[k]&&mod[k]===7)parts(full^k,[k]);return {good:Object.values(good).filter(Boolean).length,result};}
for(let index=0;index<rows.length;index++){
const row=rows[index];D=new Q(row.D);const P0=qp(new Q(...row.P[0]),new Q(...row.P[1]));const Qbase=qp(new Q(8833,16),new Q(762047,64));const Q0=add(Qbase,qp(row.Tx,0),219);
check("row "+index+" original points on curves",on(P0,137)&&on(Q0,219));
const a=new Q(137),b=new Q(219),s=new Q(60006),u0=P0[0].a.div(a),Y0=P0[1].a.div(a),v0=Q0[0].a.div(b),Z0=Q0[1].a.div(b);
const ust=new Q(1).sub(v0).div(v0.mul(3).add(1)),l=u0.mul(3).add(1).div(s),k=ust.mul(3).add(1).div(s),Hb=a.mul(9).mul(ust.mul(3).add(1)).mul(Z0).div(2);
const H=ps([Y0.mul(9).mul(k),Hb.mul(l).neg(),Y0.mul(-9),Hb],new Q(1).div(k.sub(l)));
const G=ps(pm(pm([new Q(-1),new Q(0),s],[new Q(-4),new Q(0),s]),[new Q(2),new Q(0),s]),411);
const [R,rem]=pd(pa(G,ps(pm(H,H),-1)),pm([l.neg(),new Q(0),new Q(1)],[k.neg(),new Q(0),new Q(1)]));
check("row "+index+" exact quadratic quotient",R.length===3&&rem.every(x=>x.eq(0)));
const sf=new Q(...row.sf),disc=R[1].pow(2).sub(R[2].mul(R[0]).mul(4));
check("row "+index+" exact square factor of discriminant",disc.eq(D.mul(sf.pow(2))));
const t=new K(R[1].neg().div(R[2].mul(2)),sf.div(R[2].mul(2))),h=pe(H,t);
check("row "+index+" chosen root",pe(R,t).eq(0));
const u=t.pow(2).mul(s).sub(1).div(3),Y=h.div(9),v=u.sub(1).mul(-1).div(u.mul(3).add(1)),Z=Y.mul(2).div(t.mul(137).mul(u.mul(3).add(1)));
const Up=add([u.mul(137),Y.mul(137)],P0,137),Vp=add([v.mul(219),Z.mul(219)],Q0,219);
check("row "+index+" residual root avoids branch/fibres",!h.eq(0)&&!t.pow(2).eq(l)&&!t.pow(2).eq(k));
for(const [e,point,wanted] of [[137,Up,row.twistA],[219,Vp,row.twistB]]){
check("row "+index+" anti point on original "+e,on(point,e)&&point[0].b.eq(0)&&point[1].a.eq(0));
const g=gcd(D.n,BigInt(e)),nt=D.mul(e).div(g*g);
check("row "+index+" twist parameter "+e,nt.eq(wanted.n));
const X=point[0].a.mul(D).div(g*g),Yt=point[1].b.mul(D.pow(2)).div(g*g*g);
check("row "+index+" twist coordinates "+e,X.eq(new Q(...wanted.x))&&Yt.eq(new Q(...wanted.y)));
check("row "+index+" rational twist equation "+e,Yt.pow(2).eq(X.pow(3).sub(nt.pow(2).mul(X))));
}
check("row "+index+" all factor primes independently trial certified",row.primes.every(prime)&&new Set(row.primes).size===row.primes.length);
check("row "+index+" factorization / squarefree D / residue seven",product(row.primes)===BigInt(row.twistB.n)&&D.n===219n*product(row.primes)&&row.primes.every(x=>x!==3&&x!==73)&&mod8(product(row.primes))===7);
const table=partitions(row.primes);check("row "+index+" exact contributing partitions",JSON.stringify(table.result)===JSON.stringify(row.masks));check("row "+index+" exact count of odd genus divisors",table.good===row.good);
summaries.push({row:index+1,R:R.map(x=>x.str()),H:H.map(x=>x.str()),discriminantSquare:sf.str(),...table});
}
return {checks:checks.length,summaries};

})(), null, 2));
