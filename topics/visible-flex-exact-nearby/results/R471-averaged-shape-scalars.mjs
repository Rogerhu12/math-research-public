import fs from "node:fs";
import crypto from "node:crypto";
const inputs={
  "notes/2026-12-06-e68bc6c3-matching-inner/scalar-overlap-receipt.json": "d8c5d3388536adc6ec28c8c1c1d66fab023b20b5be744f22fc14ccfc2ed23332",
  "notes/2026-12-06-e68bc6c3-matching-high-strip/narrow-root-receipt.json": "0466e0198a92662ebf35c9c1e9218eacb3c5d090c7757a5ed86e948ffdddd1a6",
  "notes/2026-12-06-e68bc6c3-matching-pulse-boundary-proxy.mjs": "48a440ce2b0a35fd083ac2f1f4cda80548f92fbe2152bda70f6d4d41d697387a",
  "notes/2026-12-05-a95a6ced-exact-384-mixed-cap-input.json": "08c787f9be9250848e0e8878661964a0958759f44903652f7d11f6df3d1fe556",
  "notes/2026-12-05-a95a6ced-negative-rim-circular-moments.md": "3297837346536588ece5f767f899ba217307949a7311463017d3051d0a293da3"
};
for(const [path,wanted] of Object.entries(inputs)){
 const full=new URL("../"+path,import.meta.url);
 const h=crypto.createHash("sha256").update(fs.readFileSync(full)).digest("hex");
 if(h!==wanted)throw Error("archived input mismatch "+path);
}
function gcd(a,b){if(a<0n)a=-a;while(b){const k=a%b;a=b;b=k;}return a;}
function frac(n,d=1n){if(d<=0n)throw Error("nonpositive denominator");const g=gcd(n,d);return {n:n/g,d:d/g};}
function q(x){
 if(typeof x==="object")return x;
 const s=String(x),neg=s.startsWith("-"),parts=(neg?s.slice(1):s).split("."),tail=parts[1]||"";
 return frac((neg?-1n:1n)*BigInt((parts[0]||"0")+tail),10n**BigInt(tail.length));
}
const add=(x,y)=>{x=q(x);y=q(y);return frac(x.n*y.d+y.n*x.d,x.d*y.d);},
 sub=(x,y)=>{x=q(x);y=q(y);return frac(x.n*y.d-y.n*x.d,x.d*y.d);},
 mul=(x,y)=>{x=q(x);y=q(y);return frac(x.n*y.n,x.d*y.d);},
 div=(x,y)=>{x=q(x);y=q(y);return frac(x.n*y.d,x.d*y.n);},
 sq=x=>mul(x,x),pow=(x,k)=>{let v=q(1);while(k--)v=mul(v,x);return v;},
 lt=(x,y)=>sub(x,y).n<0n;
const sum=(...z)=>z.reduce(add,q(0)),prod=(...z)=>z.reduce(mul,q(1));
function check(b,s){if(!b)throw Error(s);}
function up(x){x=q(x);if(x.n<0n)throw Error("positive reporting bound");return String((x.n*10n**12n+x.d-1n)/x.d);}
function down(x){x=q(x);if(x.n<0n)throw Error("positive reporting bound");return String(x.n*10n**12n/x.d);}
function budgets(){
 const piLo=q("3.14159"),piHi=q("3.14160"),u=q(".476"),turn=q(".272"),H=q("7.27"),M=q("1.1796");
 check(lt(add(sq(".568"),sq(div(".237","1.14"))),sq(".605")),"angular speed");
 check(lt(div(mul(".605",piHi),4),u)&&lt(div(mul(".605",piHi),2),".951"),"quadrant variation");
 const cosLow=x=>sum(1,mul(-1,div(sq(x),2)),div(pow(x,4),24),mul(-1,div(pow(x,6),720)));
 check(lt(".58",cosLow(".951")),"hemisphere margin");
 const c=cosLow(u),s=sum(u,mul(-1,div(pow(u,3),6)),div(pow(u,5),120));
 check(lt(sq(div(s,c)),sub(turn,div(pow(turn,3),6))),"projected angle bound");
 const rootMean=div(sum(1,div(mul(2,turn),piLo),mul(".568",div(sub(div(1,c),1),u))),mul("1.14",c));
 check(lt(rootMean,"1.31"),"whole-angle mean");
 const COD=sub(mul(H,"1.31"),mul("1.14",sub(H,"1.31")));
 check(lt(COD,"2.73"),"mean Codazzi numerator");
 check(lt(sum(".025",mul("3.817",".051")),".221")&&lt(sum(2,mul("3.817","6.1")),"25.29")
       &&lt(sum(".025",div(2,"5.3"),"3.817"),"4.23"),"first curvature bounds");
 const Y=q(".37"),l=q(".16"),T=q(".72"),half=q(".5");
 const moment=sum(mul(".221",sub(mul(Y,l),div(sq(l),2))),
                  mul("25.29",sub(div(mul(Y,sq(l)),2),div(pow(l,3),3))),
                  div(mul("4.23",sq(sub(Y,l))),2));
 const a37=sub(add("1.14",mul(".567",Y)),mul("1.31",moment));
 const at=q(".752"),a5=q(".972");
 check(lt(a5,sub(a37,sub(half,Y)))&&lt(at,sub(a37,sub(T,Y))),"positive radius envelopes");
 const R=div(add(piHi,".051"),"5.3"),Rt=add(R,".0623");
 check(lt(half,R)&&lt(Rt,T)&&lt(div(piHi,2),mul("5.3",sub(half,".0623"))),"outer phase range");
 check(lt(".050001",sub(".051",div(pow(".051",3),6))),"upper delayed support");
 const tail=sum(mul(".025",sub(T,half)),sq(sub(R,half)),div(prod("3.817","5.3",sq(sub(Rt,half))),2));
 check(lt(tail,".291"),"outer curvature mass");
 const meanWeighted=mul("2.73",add(div(1,a5),mul(sub(div(1,at),div(1,a5)),div(".291",M))));
 const lead=div(prod(piHi,H,meanWeighted),M),b=sum(".5",div(1,at)),D=add(b,div(2,at)),I=sum(div(half,sq(a5)),div(sub(T,half),sq(at)));
 check(lt(div("1.31",at),sq("1.321")),"sine/cosine mass quotient");
 const correction=div(mul(D,"1.321"),mul(4,piLo));
 const gain=n=>div(sum(lead,correction,div(sum(mul(2,b),mul(n*n,I)),piLo)),"1.14");
 check(lt(gain(2),"53.607")&&lt(gain(4),"56.684"),"true response constants");
 const delta=add(".000000090968",".00000001823609"),d1=mul(54,delta),d2=mul(57,delta),save=mul(40,delta);
 return {scale:"1e12",rimMeanUpper:up(rootMean),codazziNumeratorUpper:up(COD),
         a37Lower:down(a37),outerCurvatureMassUpper:up(tail),weightedMeanUpper:up(meanWeighted),
         energyLeadingUpper:up(lead),energyCorrectionUpper:up(correction),radialInverseSquareUpper:up(I),
         n2GainUpper:up(gain(2)),n4GainUpper:up(gain(4)),
         fullInputPricesUpper:[up(d1),up(d2)],lowFourthLower:down(add(".0000039461",save)),
         negativeHighFourthLower:down(add(".0000031445036",save))};
}
console.log(JSON.stringify(budgets()));
