import { readFileSync } from "node:fs";
const prior=readFileSync(new URL("./2026-12-06-e68bc6c3-amplitude-exact-annulus.mjs",import.meta.url),"utf8");
const marker="\nconsole.log(JSON.stringify(run()));\n";
if(!prior.endsWith(marker))throw Error("Unexpected source format");
const supplemental=String.raw`const c=dec("1.057829067375143038962104067092955397"),err=rat(1,10n**27n)[1];let y=[dec(".12"),add(c,I(-err,err)),dec(".25"),rat(2)];[y]=advance(70,60,y,60,13);const r=rat(60,100),[f,a,b,E]=y,R=div(r,E),W=sub(mul(R,b),mul(rat(4),f)),A=mul(R,a),H=div(mul(rat(2),mul(r,sub(b,div(f,r)))),sqrt(E));const r1=rat(83,100),R0=mul(sqrt(E),r);let low=S,lam=rat(4)[0],cm=one[0],worst=0n,kmax=0n,k0max=0n,umin=S;
for(let i=0;i<4096;i++){
 const cc=hull(rat(i-2048,2048),rat(i+1-2048,2048)),tmp=sub(one,mul(cc,cc)),s2=I(mx(0n,tmp[0]),mn(S,tmp[1])),D=add(A,mul(W,cc));const DD=add(mul(D,D),mul(mul(H,H),s2)),cb=div(D,sqrt(DD)),bp=div(mul(rat(2),mul(H,add(mul(A,cc),W))),DD),ps=add(div(one,sqrt(E)),bp);
 const cbR=mul(R0,cb),ell=sub(sqrt(add(mul(cbR,cbR),mul(E,sub(mul(r1,r1),mul(r,r))))),cbR);
 const j0=mul(r,cb),j=add(j0,mul(ell,ps)),ratio=hull(one,div(j,j0));low=mn(low,j[0]);lam=mn(lam,ratio[0]);cm=mn(cm,cb[0]);worst=mx(worst,ell[1]);
 const u=div(add(a,mul(b,cc)),sqrt(E)),vv=div(mul(rat(4),mul(mul(f,f),s2)),mul(r,r)),nz=sqrt(sub(sub(one,mul(u,u)),vv));
 const C=div(D,mul(mul(r,r),nz)),kg=div(C,mul(cb,cb)),sec=div(kg,nz);k0max=mx(k0max,sec[1]);kmax=mx(kmax,div(sec,ratio)[1]);
 const cosD=div(add(R0,mul(ell,cb)),mul(sqrt(E),r1)),signedProduct=neg(div(mul(mul(mul(ell,H),s2),mul(rat(2),f)),mul(mul(sqrt(DD),r),mul(sqrt(E),r1))));umin=mn(umin,add(mul(u,cosD),signedProduct)[0]);
}
const sites=[];for(const sg of [1,-1]){const u=div(add(a,mul(rat(sg),b)),sqrt(E));sites.push(sqrt(sub(one,mul(u,u))));}
const span=mul(mul(sqrt(E),sub(r1,r)),sub(sites[1],sites[0]));const [sx,sy]=supports(r,y),gap=sub(sy,sx),eta=add(A,W);
need(W[1]<0n && field(r,y,op,true)[0][0]>0n,"positive curvature at the cutoff");
need(eta[0]>dec(".00612")[1] && gap[0]>dec(".18023")[1],"noncharacteristic visible rim");
need(low>dec(".0818")[1] && lam>dec(".1875")[1] && cm>dec(".649")[1]&&worst<dec(".439")[0],"global ruling map");
need(k0max<dec("2.71")[0]&&kmax<dec("4.537")[0],"all section shapes");
need(div(sub(a,b),sqrt(E))[0]>dec(".57")[1]&&div(mul(rat(2),f),r)[1]<dec(".32")[0],"radial slope");
need(span[0]>dec(".13527")[1]&&add(gap,span)[0]>dec(".31550")[1],"entire cone support");
return {rimGap:show(gap),initialD:show(eta),gain:show(span),finalGap:show(add(gap,span)),bounds:[low,lam,cm,worst,k0max,kmax,umin].map(v=>show(I(v))[0])};`;
console.log(JSON.stringify(new Function(prior.slice(0,-marker.length)+"\n"+supplemental)()));
