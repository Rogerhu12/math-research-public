import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {gunzipSync} from 'node:zlib';

// Certified nonnegative jet differences are combined at a fixed outward 72-place scale.
const data=readFileSync(process.argv[2]);
if(createHash('sha256').update(data).digest('hex')!='1622d39f6f7591d8b1c661b134744961590938a5c530772c205add5ac5a6bd35')throw Error('original 2548 payload');
const record=JSON.parse(gunzipSync(data));
if(!record.complete||record.stage!='complete-correlated-phase-forcing-and-w1-2548'||record.payload.piece!=2548||record.payload.side!='negative')throw Error('original identity');
const receive=p=>{
const unit=10n**72n, ceilDiv=(x,y)=>(x+y-1n)/y;
function dec(s){s=String(s).trim();let mm=s.match(/^([+-]?)(\d*\.?\d*)(?:e([+-]?\d+))?$/i);if(!mm||mm[1]==='-')throw Error(s);let [a,b='']=mm[2].split('.');let n=BigInt((a+b)||0),pow=72+Number(mm[3]||0)-b.length;return pow>=0?n*10n**BigInt(pow):ceilDiv(n,10n**BigInt(-pow))}
function en(s){if(s==='0')return 0n;let v=s.replace(/^\[|\]$/g,'').split(' +/- ');return dec(v[0])+(v.length==2?dec(v[1]):0n)}
const mul=(a,b)=>ceilDiv(a*b,unit);
const add=(a,b)=>(r,f)=>{let x=a(r,f),y=b(r,f);return [x[0]+y[0],x[1]+y[1]]};
function product(a,b){return (r,f)=>{let v=0n,z=0n;for(let i=0;i<=r;i++)for(let j=0;j<=f;j++){let x=a(i,j),y=b(r-i,f-j);v+=mul(x[0],y[0]);z+=mul(x[0],y[1])+mul(x[1],y[0])+mul(x[1],y[1]);}return[v,z]}}
const num=(x)=>(r,f)=>[(r+f?0n:BigInt(x)*unit),0n];
const deriv=(x,i,j)=>(r,f)=>{let v=x(r+i,f+j),m=1;for(let k=1;k<=i;k++)m*=r+k;for(let k=1;k<=j;k++)m*=f+k;return v.map(z=>z*BigInt(m))};
const saved=(x,onlyBar=false)=>(r,f)=>[en(x.reference[r+','+f]),onlyBar?0n:en(x.difference[r+','+f])];
const sum=(...a)=>a.reduce(add),prod=(...a)=>a.reduce(product),times2=x=>product(num(2),x);
let x=saved(p.phase.x),y=saved(p.phase.y),q=saved(p.phase.Q),t=saved(p.phase.T),w=p.correction.w.map(v=>saved(v,true)),c=Object.fromEntries(Object.entries(p.forcing.operator).filter(([k,v])=>v.normalization).map(([k,v])=>[k,saved(v)]));
let kap=prod(saved(p.complete_background_difference_jets.eta),saved(p.complete_background_difference_jets.eta),saved(p.complete_background_difference_jets.K));
let H=[[x,prod(y,t)],[y,x]],hd=prod(q,t,y),off=prod(q,x),HD=[[hd,prod(off,t)],[off,hd]],D=z=>sum(deriv(z,1,0),prod(c.d,deriv(z,0,1)));
let tr=[],local=[];for(let j=0;j<2;j++){let out=num(0);for(let k=0;k<2;k++){let z=w[k];out=sum(out,times2(prod(HD[j][k],D(z))),times2(prod(kap,H[j][k],deriv(z,0,1))),prod(sum(D(HD[j][k]),prod(kap,deriv(H[j][k],0,1)),prod(c.T0,HD[j][k])),z));}tr.push(out);
let z=w[j];local.push(sum(deriv(z,2,0),times2(prod(c.d,deriv(z,1,1))),prod(c.c2,deriv(z,0,2)),prod(c.c1,deriv(z,0,1)),prod(c.T0,deriv(z,1,0)),prod(c.V0,z),prod(c.vartheta,q,j? w[0]:prod(t,w[1]))))}
function up(x){let n=ceilDiv(x,10n**57n);return n/10n**15n+'.'+String(n%10n**15n).padStart(15,'0')}

const get=(a,i=0,j=0)=>{let v=a(i,j);return v[0]+v[1]},div=(x,y)=>ceilDiv(x*unit,y),half=x=>ceilDiv(x,2n);
function lower(s){let v=s.replace(/^\[|\]$/g,'').split(' +/- '); if(v.length!=2)throw Error(s);return dec(v[0])-1n-dec(v[1]);}
function ratio(s){let [a,b]=s.split('/').map(BigInt);return [a*unit/b,ceilDiv(a*unit,b)]}
const L=(ratio(p.interval[1])[1]-ratio(p.interval[0])[0]);
const h=ratio(p.exact_min_root_distance)[0],end=h+ratio(p.interval[1])[0]-ratio(p.interval[0])[1];
const amag=lower(p.phase.A_gap_actual.ball),mugap=lower(p.forcing.mu_gap_actual.ball);
const a=dec('2.113'), e=dec('.007970'), b=dec('.003384'), tau=e*a/unit, T=end*(a*a/unit)/unit;
if(T<=dec('.00028320') || a*a*a>amag*unit*unit || e*e>end*unit || b*b>h*unit || tau==0n || T==0n)throw Error('gaps');
const DG=tr.map((z,j)=>z(0,0)[1]+saved(p.forcing.complete_unnormalized_leading_difference[j])(0,0)[0]);
const apply=(M,z)=>M.map(row=>row.reduce((v,x,i)=>v+mul(get(saved(x)),z[i]),0n));
const fa=apply(p.forcing.leading_inverse,DG.map(z=>div(z,mugap))).reverse();
const C=mul(get(q),get(x)+mul(get(saved(p.phase.tau)),get(y)));
const D1=get(saved(p.complete_background_difference_jets.d),0,1);
if(mul(D1,L)>dec('.00001'))throw Error('characteristics');
const strip=unit*5n/2048n,width=unit*3n/1024n;
if(div(strip,unit-mul(D1,L))>=width)throw Error('forcing strip');
const v=half(mul(C,mul(L,fa[0])+mul(div(2n*L,mul(a,e+b)),fa[1])));
const E=apply(p.forcing.leading_matrix,[v,div(v,tau)]);
const grad=E.map(z=>2048n*z);
const vb=DG.slice();for(let i=0;i<2;i++)for(let j=0;j<2;j++)vb[i]+=mul(get(sum(D(HD[i][j]),prod(kap,deriv(H[i][j],0,1)),prod(c.T0,HD[i][j]))),E[j]);
const invQ=div(get(q),mugap);
const D0=half(mul(invQ,mul(get(y),vb[0])+mul(get(x),vb[1])))+mul(get(q),mul(get(t),grad[1]));
const D1out=half(mul(invQ,mul(get(x),div(vb[0],T))+mul(get(y),vb[1])))+mul(get(q),grad[0]);
let report={};for(let k=0;k<3;k++)report[k]={deltaLocal:local.map(z=>up(z(0,k)[1]*BigInt(k==2?2:1))),deltaTransport:tr.map((z,j)=>up((z(0,k)[1]+saved(p.forcing.complete_unnormalized_leading_difference[j])(0,k)[0])*BigInt(k==2?2:1)))};
return {jets:report,net_ambiguity:up(v),actual_normalized_forcing:fa.map(up),new_exit_value:E.map(up),whole_angular_derivative:grad.map(up),actual_exit_material:[D0,D1out].map(up),C:up(C),length:up(L),T_lower_greater_than:'.00028320'};};
console.log(JSON.stringify(receive(record.payload)));
