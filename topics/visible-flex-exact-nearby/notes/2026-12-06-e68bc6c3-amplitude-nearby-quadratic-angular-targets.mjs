// Exact dyadic enclosures for the finite part of two quadratic nonresonance checks.
// h=j(j alpha-m-1/2), A alpha^2+B alpha+C=0. See the accompanying note.
const D=1n<<100n;
function floor(a,b){if(b<0n)return floor(-a,-b);let m=a/b;return a<0n&&a%b?m-1n:m;}
const ceil=(a,b)=>-floor(-a,b),lo=(a,b)=>floor(a*D,b),hi=(a,b)=>ceil(a*D,b);
function sqrtFloor(n){let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const ab=x=>x[0]>=0n?x:x[1]<=0n?[-x[1],-x[0]]:[0n,-x[0]>x[1]?-x[0]:x[1]];
const min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
function check(A,B,C,sg,H,J,bt,ht,N0,N1){let d=B*B-4n*A*C,g=sqrtFloor(d*D*D),cl=sg>0n?g:-g-1n,ch=sg>0n?g+1n:-g;
 let alpha=[floor(-B*D+cl,2n*A),ceil(-B*D+ch,2n*A)],b=[lo(688n,1000n),hi(711n,1000n)],hom=D,shift=D,sc=hi(3n,4n);
 for(let j=1n;j<400n;j++){let q=alpha.map(x=>j*x),m=floor(q[0],D);if(floor(q[1],D)!==m)throw Error('integer bracket');
 for(let p=m-2n;p<=m+2n;p++){let w=q.map(x=>j*(x-p*D));hom=min(hom,ab(w)[0]);if(j<J){let z=ab(w.map(x=>x-j*D/2n));shift=min(shift,max(0n,max(b[0]-z[1],z[0]-b[1])));}}}
 const homInf=floor(800n*D*D,800n*(g+1n)+A*D);const shiftInf=min(b[0]-ceil(N0*D*D,4n*g),floor(N1*D*D,4n*(g+1n))-b[1])-ceil(A*sc*sc,g*J*J);
 if(min(hom,homInf)<=hi(ht,10000n)||min(shift,shiftInf)<=hi(bt,10000n)||sc-b[1]<=hi(bt,10000n))throw Error('threshold');
 const N=(x,y)=>A*x*x+B*x*y+C*y*y,mod=(x,m)=>(x%m+m)%m,mods=[];
 for(const m of H){const residues=new Set();for(let x=1n;x<2n*m;x+=2n)for(let j=0n;j<m;j++)residues.add(Number(mod(N(x,2n*j),m)));mods.push([Number(m),[...residues].sort((a,b)=>a-b)]);}
 for(let n=N0+1n;n<N1;n++)for(let sign of [-1n,1n])if(mods.every(([m,S])=>S.includes(Number(mod(sign*n,BigInt(m))))))throw Error('unexcluded quadratic numerator');
 return {A:Number(A),B:Number(B),C:Number(C),discriminant:Number(d),alpha:alpha.map(String),moduli:mods,homFinite:String(hom),homAsymptotic:String(homInf),shiftFinite:String(shift),shiftAsymptotic:String(shiftInf),homogeneousThreshold:Number(ht)/10000,inhomogeneousThreshold:Number(bt)/10000};}
function checkTargets(){return {scalePower:100,b:['.688','.711'],targets:[check(306n,376n,115n,-1n,[16n],64n,214n,396n,66n,78n),check(1693n,2228n,733n,1n,[4n,3n],96n,284n,790n,27n,33n)]};}

console.log(JSON.stringify(checkTargets()));
