// Exact certificate for the Gaussian isogeny pencil of R136.
// Run as node r136-isogeny-pencil.mjs. All arithmetic is exact.
const A=["0","1360","674016","-13021952","-376694528","3056311680","-23350714880","138904600320","-262751276800","-1148127940416","-30276456064","43372087139584","-194297374089984","393982140237440","-457947003580416","441169120601856","-621715730332416","912404036069344","-925951475580352","604144588148480","-204163820877056","-56701520568704","123547636444672","-80747411880704","29315435836160","-5132401747776","-281575001216","288750765824","-24068899072","-7759604352","558281728","4855040","-1157376","-20144","-32"].map(a=>[BigInt(a),0n]);
function isogenyCoefficients(){
const max=34;
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a}
function g(a=0n,b=0n,d=1n){a=BigInt(a);b=BigInt(b);d=BigInt(d);const f=gcd(gcd(a,b),d)*(d>0n?1n:-1n);return [a/f,b/f,d/f]}
const zero=g(),one=g(1),add=(x,y)=>g(x[0]*y[2]+y[0]*x[2],x[1]*y[2]+y[1]*x[2],x[2]*y[2]),mul=(x,y)=>g(x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0],x[2]*y[2]),sub=(x,y)=>add(x,g(-y[0],-y[1],y[2])),pow=(x,n)=>{let y=one;for(;n;n=Math.floor(n/2)){if(n%2)y=mul(x,y);x=mul(x,x)}return y};
function ser(){return new Array(max+1).fill(zero)}
function dot(a,b,k){let v=zero;for(let i=0;i<=k;i++)v=add(v,mul(a[i],b[k-i]));return v}
const smul=(a,b)=>a.map((v,k)=>dot(a,b,k));
const R=ser(),V=ser(),U=ser();R[0]=U[0]=one;
for(let k=0;k<=max;k++){if(k)R[k]=mul(g(-6,0,(4*k+1)*(4*k+2)),dot(R,R,k-1));V[k]=mul(g(1,0,4*k+3),R[k]);if(k<max)U[k+1]=mul(g(1,0,4*k+4),dot(U,V,k))}
const gamma4=pow(g(11,-4),4),Ugamma=U.map((x,k)=>mul(x,pow(gamma4,k))),X=smul(R,R);X.pop();X.unshift(zero);
let denom=ser(),base=U;denom[0]=one;
for(let d=137;d;d=Math.floor(d/2)){if(d%2)denom=smul(denom,base);base=smul(base,base)}
let rem=Ugamma.slice(),col=denom.slice(),answer=[];
for(let k=0;k<=max;k++){const c=rem[k];answer.push(c);for(let j=k;j<=max;j++)rem[j]=sub(rem[j],mul(c,col[j]));col=smul(col,X)}
return answer.map(r=>{if(r[2]!==1n)throw Error("nonintegral coefficient");return r.slice(0,2)});
}
function sylvester(f,h){
function g(a=0,b=0){return [BigInt(a),BigInt(b)]};const zr=g(),un=g(1),m=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[1]*y[0]+x[0]*y[1]],s=(x,y)=>[x[0]-y[0],x[1]-y[1]],is0=x=>!x[0]&&!x[1],exact=(x,y)=>{const n=y[0]**2n+y[1]**2n;const z=m(x,[y[0],-y[1]]);if(z[0]%n||z[1]%n)throw Error('failed division');return [z[0]/n,z[1]/n]};
function res(f,h){const d=f.length-1,e=h.length-1,l=d+e;const rows=Array.from({length:l},(_,r)=>Array.from({length:l},(_,c)=>r<e?f[d-c+r]||zr:h[e-c+r-e]||zr));let den=un,sign=1n;for(let k=0;k<l-1;k++){if(is0(rows[k][k])){const i=rows.findIndex((row,z)=>z>k&&!is0(row[k]));if(i<0)return zr;[rows[k],rows[i]]=[rows[i],rows[k]];sign=-sign}const p=rows[k][k];for(let i=k+1;i<l;i++){for(let j=k+1;j<l;j++)rows[i][j]=exact(s(m(rows[i][j],p),m(rows[i][k],rows[k][j])),den);rows[i][k]=zr}den=p}return rows[l-1][l-1].map(v=>v*sign)}
return res(f.map(v=>g(...v)),h.map(v=>g(...v)))
}

const B=isogenyCoefficients(), C=B.map(([a,b])=>[a,-b]);
function same(x,y){if(x[0]!==y[0]||x[1]!==y[1])throw Error("failed certificate");}
function times(x,y){return [x[0]*y[0]-x[1]*y[1],x[1]*y[0]+x[0]*y[1]];}
const S=[268278606398927n,177237650841608n];
same(B[0],[1n,0n]);same(B[34],[-11n,4n]);
same(sylvester(B,C),[2n**2312n,0n]);
same(sylvester(B,A),times([2n**2312n,0n],S));
same(sylvester([[5n,0n],[-2n,0n],[1n,0n]],B),[2n**136n,0n]);
const dB=B.slice(1).map(([a,b],j)=>[a*BigInt(j+1),b*BigInt(j+1)]);
// deg 34 has discriminant -Res(B,B')/lc(B).
let disc=[-(2n**2244n),0n];
for(let j=0;j<33;j++)disc=times(disc,[-11n,4n]);
same(sylvester(B,dB),times(disc,[11n,-4n]));
const ns=S[0]**2n+S[1]**2n;
let lo=0n,hi=ns;
while(hi-lo>1n){const mid=(hi+lo)/2n;if(mid*mid<=ns)lo=mid;else hi=mid;}
if(lo*lo===ns||ns%2n===0n||ns%137n===0n)throw Error("old norm squareclass");
console.log("All Gaussian resultants accepted. Old absolute norm:",String(ns));
