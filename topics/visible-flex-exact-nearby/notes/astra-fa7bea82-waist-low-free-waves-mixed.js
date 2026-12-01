// Analytically replace the one original free-row supplier in the R330 mixed observations.
const fs=require('node:fs'),crypto=require('node:crypto');
const raw=fs.readFileSync(process.argv[2]);
if(crypto.createHash('sha256').update(raw).digest('hex')!=='ddbe7eb82e075dc2dea6c2c36b535dfa000e21be9b444661e8352fae6295115e')throw Error('complete low physical read');
const receipt=JSON.parse(raw);
const S=10n**24n;
function dec(s){const [a,b='']=String(s).split('.');if(b.length>24)throw Error('exact decimal');return BigInt((a||'0')+b)*10n**BigInt(24-b.length)}
function lower(a,b){return a*b/S}
function upper(a,b){return (a*b+S-1n)/S}
function root(a){let x=1n<<BigInt(Math.ceil(a.toString(2).length/2));for(;;){let y=(x+a/x)/2n;if(y>=x)return x;x=y}}
function print(x){let t=((x*10n**12n+S-1n)/S).toString().padStart(13,'0');return t.slice(0,-12)+'.'+t.slice(-12)}
const out={};
for(const [d,oldS,oldR] of [[0,'.715430346','.671807433'],[6,'.398612664','.289082703'],[7,'.398612664','.289082703'],[17,'.398406417','.288666631']]){
 const all=d===0,rl=dec(all?'.000625459':'.000091227'),rh=dec(all?'.000625460':'.000091228');
 const x=212n*rl,t=440n*rl,y=root(t*t-x*x);
 const hlo=lower(dec('1.18'),t), slo=x+lower(dec('.585'),y);
 const hi=215n*rh,lo=dec(receipt[all?'all':'C6'].total);
 const sNew=upper(dec('1.0021'),hi)+upper(dec('.586'),lo);
 const rNew=upper(dec('.004063'),hi)+upper(dec('1.180704'),lo);
 out[d]={reverse:print(dec(oldR)-hlo+rNew),schur:print(dec(oldS)-slo+sNew)}
}
console.log(JSON.stringify(out))
