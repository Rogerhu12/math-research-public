// Directed rational bounds; Node, no arguments. All scales are explicit in the proof.
function run(){
const D=10n**30n, h=400n, T=8n, sq=x=>x*x;
let a=1n,b=1n;for(let k=1n;k<=16n;k++){a*=6n*k;b*=6n*k+1n}
if((400000n*a*a*1000n)**3n*17n>=(314159n*b*b*1105n)**3n)throw Error("gamma");
let L=0n,B=0n;
for(let i=0n;i<T*h;i++){
 let t=sq(6n*i),u=sq(6n*(i+1n)),A=j=>sq(j*h);
 let z=D*(144n*256n-10n*17n)/(144n*256n);
 for(let j=0n;j<16n;j++){
 let k=j*12n,y=5n*(2n*t-2n*A(k+4n)+13n*h*h)*h*h,v=y>0n?u:t;
 let p=(A(k+2n)+v)*(A(k+6n)+v);
 z=z*(p+y)/p}
 let P=1105n*D*(4n*t+A(6n))/(1000n*(4n*t+A(2n)))+1n;
 for(let j=1n;j<=8n;j++){
 let c=A(j*12n+2n),d=A(j*12n+6n);
 P=P*(d+4n*t)*c/((c+4n*t)*d)+1n}
 let e=D-D*355n*(i+1n)/(113n*h*65536n)-1n;
 for(let j=0;j<16;j++)e=e*e/D;
 let f=D+e*D*D/(D*D+e*e);
 let gap=D-z*f/D;
 if(gap>0n)L+=P*gap/D+1n;
 if(z<D)B+=P*(D-z)/D+1n;
}
if(1000000n*L>=696044n*D*h || 1000000n*B>=1155353n*D*h)throw Error("quadrature");
return [L,B,h*D].map(String)
}
console.log(JSON.stringify(run()))
