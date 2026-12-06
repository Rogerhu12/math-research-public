"use strict";
// Fixed nonzero-resultant certificate for R1988. No exceptional-prime scan.
// Run: node topics/serre-uniformity/scripts/r1988_negative_five_domains_certificate.js
function r1988Certificate(){
 const rows=[{"D":11,"a":4,"m":32,"A0":616,"G":["-2170108864","6769840","-111188","1"],"Hm":[629,249,535,358,245,155,1006,156,630,13,950,305,322]},{"D":19,"a":-4,"m":96,"A0":4104,"G":["-91405962432","367217712","-3859812","1"],"Hm":[754,295,645,412,598,978,441,373,610,320,105,665,805]},{"D":43,"a":8,"m":960,"A0":195048,"G":["-7422748702455744","-9125750175696","-5801605236","1"],"Hm":[202,165,251,714,908,355,222,140,571,446,974,48,805]},{"D":67,"a":-12,"m":5280,"A0":3140424,"G":["-30971747232756082368","8627993238409776","-1204867177668","1"],"Hm":[599,260,605,253,643,924,475,583,432,114,378,1001,81]},{"D":163,"a":-40,"m":640320,"A0":6541681608,"G":["-279942094680801609354154363584","1369907320015164779353008","-3351853303008434532","1"],"Hm":[865,835,586,595,881,765,424,422,124,330,759,753,119]}];
 const need=(v,m)=>{if(!v)throw Error(m);};
 const D3=a=>a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]);
 const q=1009,mod=a=>{a%=q;return a<0?a+q:a;};
 for(let n=2;n*n<=q;n++)need(q%n!==0,"fixed certificate prime");
 const inv=x=>{x=mod(x);need(x!==0,"invert nonzero");let n=q-2,y=1;for(;n;n>>=1,x=mod(x*x))if(n&1)y=mod(y*x);return y;};
 const trim=x=>{x=x.slice();while(x.length>1&&x[x.length-1]===0)x.pop();return x;};
 const add=(x,y)=>trim(Array.from({length:Math.max(x.length,y.length)},(_,i)=>mod((x[i]||0)+(y[i]||0))));
 const sc=(x,c)=>trim(x.map(t=>mod(t*c)));
 const neg=x=>sc(x,-1);
 const mul=(x,y)=>{const z=Array(x.length+y.length-1).fill(0);for(let i=0;i<x.length;i++)for(let j=0;j<y.length;j++)z[i+j]=mod(z[i+j]+x[i]*y[j]);return trim(z);};
 const pow=(x,n)=>{let y=[1];for(;n;n>>=1,x=mul(x,x))if(n&1)y=mul(y,x);return y;};
 function remainder(x,y){x=trim(x);const yy=inv(y[y.length-1]);while(!(x.length===1&&x[0]===0)&&x.length>=y.length){const k=x.length-y.length,c=mod(x[x.length-1]*yy);for(let j=0;j<y.length;j++)x[k+j]=mod(x[k+j]-c*y[j]);x=trim(x);}return x;}
 function pgcd(x,y){while(!(y.length===1&&y[0]===0)){[x,y]=[y,remainder(x,y)];}return sc(x,inv(x[x.length-1]));}
 const fixed=[];
 for(const row of rows){
   const a=BigInt(row.a),m=BigInt(row.m),A0=BigInt(row.A0),D=BigInt(row.D),f=[4n,a*a/2n,a,1n];
   const ai=(x,y)=>Array.from({length:3},(_,i)=>(x[i]||0n)+(y[i]||0n));
   const si=(x,c)=>x.map(y=>y*c);
   function mi(x,y){const z=Array(5).fill(0n);for(let i=0;i<3;i++)for(let j=0;j<3;j++)z[i+j]+=(x[i]||0n)*(y[j]||0n);for(let i=4;i>=3;i--){const c=z[i];for(let j=0;j<4;j++)z[i-3+j]-=c*f[j];}return z.slice(0,3);}
   function pi(x,n){let z=[1n,0n,0n];while(n--)z=mi(z,x);return z;}
   const u=[0n,1n,0n],x=si(pi(u,6),-1n);
   for(const rr of [-4n,-2n,-1n,1n,2n,4n])need(rr**3n+a*rr**2n+a*a/2n*rr+4n!==0n,"cubic irreducible");
   need(ai(ai(pi(u,6),si(pi(u,2),m)),[-16n,0n,0n]).every(z=>z===0n),"mother identity");
   need(A0*A0===D*(m*m*m+1728n),"CM signed square");
   const num=si(mi(pi(u,3),ai(x,[-512n,0n,0n])),A0),den=mi(x,ai(x,[-8n,0n,0n]));
   function mat3(v){const z=Array.from({length:3},()=>Array(3).fill(0n));for(let j=0;j<3;j++){const e=[0n,0n,0n];e[j]=1n;const c=mi(v,e);for(let i=0;i<3;i++)z[i][j]=c[i];}return z;}
   const mat=mat3(den),dd=D3(mat);need(dd!==0n,"CM denominator");
   const ns=Array.from({length:3},(_,j)=>D3(mat.map((r,i)=>r.map((v,k)=>k===j?num[i]:v))));
   const b=mat3(ns),tr=b[0][0]+b[1][1]+b[2][2];let mm=0n;
   for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)mm+=b[i][i]*b[j][j]-b[i][j]*b[j][i];
   const divisors=[dd**3n,dd**2n,dd,1n];
   const G=[-D3(b),mm,-tr,1n].map((v,i)=>{need(v%divisors[i]===0n,"integral CM polynomial");return v/divisors[i];});
   need(G.map(String).join(",")===row.G.join(","),"CM polynomial coefficients");
   const d=row.D,g=G.map(c=>Number((c%1009n+1009n)%1009n));
   const bm=c=>Number((c%1009n+1009n)%1009n);
   const Ex=[
    [bm(-2056275099648n*D**3n),0,bm(-153538560n*D**2n),0,d],
    [0,bm(-1002115072n*D**2n),0,mod(-1476*d)],
    [bm(-153538560n*D**2n),0,mod(-67770*d)],
    [0,mod(-1476*d),0,mod(-1)],
    [d]];
   function redX(v){v=v.map(x=>x.slice());for(let i=v.length-1;i>=3;i--){const c=v[i];for(let j=0;j<3;j++)v[i-3+j]=add(v[i-3+j],sc(c,-g[j]));}while(v.length<3)v.push([0]);return v.slice(0,3);}
   const cols=Array.from({length:3},(_,j)=>redX([...Array.from({length:j},()=>[0]),...Ex]));
   const e=Array.from({length:3},(_,i)=>cols.map(c=>c[i]));
   const h=add(add(mul(e[0][0],add(mul(e[1][1],e[2][2]),neg(mul(e[1][2],e[2][1])))),
       neg(mul(e[0][1],add(mul(e[1][0],e[2][2]),neg(mul(e[1][2],e[2][0])))))),
       mul(e[0][2],add(mul(e[1][0],e[2][1]),neg(mul(e[1][1],e[2][0])))));
   need(h.join(",")===row.Hm.join(","),"true Hecke resultant");
   const oddDiv=z=>trim(z.slice(1).map((v,i)=>i%2===0?v:0));
   const F=oddDiv(pow(g,6)),T=oddDiv(pow(h,6)),gg=pgcd(F,T);
   need(F.length-1===16&&T.length-1===70,"resultant degree preservation");
   need(gg.length===1&&gg[0]===1,"coprime all-domain original polynomials");
   fixed.push({D:d,G:G.map(String),Hmod1009:h,degrees:[F.length-1,T.length-1],gcd:gg});
 }
 return {certificatePrime:q,rows:fixed};
}
const certificateResult=r1988Certificate();
if(typeof console!=="undefined")console.log(JSON.stringify(certificateResult,null,2));
