// Universal rank-one contacts, cyclic norm-101^2 lifts, and the full signed count.
const l=101,m=25,L=l*l,mod=(a,n)=>((a%n)+n)%n;
const pow=(a,b,n)=>{let r=1; for(;b;b=Math.floor(b/2),a=a*a%n)if(b%2)r=r*a%n;return r};
const inv=(a,n)=>pow(mod(a,n),n===l?l-2:l*(l-1)-1,n);
const check=(v,label)=>{if(!v)throw Error(label)};
const I=515;check(mod(I*I,L)===L-1,'i lift');
const logs=Array(l).fill(-1);let t=1;for(let j=0;j<l-1;j++,t=t*2%l)logs[t]=j%m;
check(t===1&&logs.slice(1).every(x=>x>=0),'generator');
const H=Array(m).fill(0);for(let k=0;k<l;k++)H[logs[(3+k*k)%l]]++;
let frameCount=0;for(let a=0;a<l;a++)for(let b=0;b<l;b++){
 if(!a&&!b)continue;const c=b?mod(-inv(b,l),l):0,d=b?0:inv(a,l);
 const normB=(a*a+3*b*b)%l;let prod=1;
 for(let k=0;k<l;k++){const x=mod(c+k*a,l),y=mod(d+k*b,l);prod=prod*((x*x+3*y*y)%l)%l}
 check(prod*normB%l===12,'matched fiber');frameCount++;
}
const table=Array.from({length:l},()=>Array(m).fill(0));for(let k=0;k<l;k++)for(let u=1;u<l;u++)
 table[u][(logs[(3+k*k)%l]+2*logs[u])%m]++;
for(let u=1;u<l;u++)for(let v=1;v<l;v++)table[(u+v)%l][(logs[12]+logs[u]+logs[v])%m]++;
for(let j=0;j<m;j++){table[0][j]-=(1-l)/m;check(table.every(row=>row[j]===table[0][j]),'cyclotomic constant')}
const mm=(X,Y)=>[0,1,2,3].map(j=>(X[2*(j>>1)]*Y[j%2]+X[2*(j>>1)+1]*Y[2+j%2])%L);
const slope=(A,n)=>{const i=[0,1].find(k=>A[k+2]%l!==0);return i===undefined?-1:mod(A[i]*inv(A[i+2],n),n)};
const blocks=new Map();for(let a=-20;a<=20;a++)for(let b=-20;b<=20;b++)for(let c=-11;c<=11;c++)for(let d=-11;d<=11;d++){
 if(a*a+b*b+3*(c*c+d*d)!==4*l||mod(a-c,2)||mod(b-d,2))continue;
 const A=[a+b*I,-3*(c+d*I),c-d*I,a-b*I].map(x=>mod(x*inv(2,L),L));blocks.set(slope(A,l),A)
}
check(blocks.size===l+1,'all first ideals');let cyclic=0;for(const [u,B] of blocks){
 if(u<=0)continue;const seen=new Set();
 for(const C of blocks.values()){const A=mm(B,C),sl=slope(A,L);if(sl<0)continue;
 const den=mod(3*A[2]*A[2]+A[3]*A[3],L),num=mod(3*A[0]*A[2]+A[1]*A[3],L);
 check(den%l!==0&&num*inv(den,L)%L===sl&&sl%l===u,'cyclic lift');seen.add(sl);cyclic++}
 check(seen.size===l,'l cyclic successors')
}
const N=16,scale=3,shift=[7,11],lm=BigInt(l),S=(lm**BigInt(N/4)-1n)/BigInt(m);
let bins=Array(m*m).fill(0n);bins[shift[0]*m+shift[1]]=1n;
for(let r=0;r<2;r++)for(let z=0;z<N;z++){
 const sx=z<N/2?0:((z%2)?1:-1)*scale,sy=z<N/2?0:((Math.floor(z/2)%2)?1:-1)*scale;
 const next=Array(m*m).fill(0n);
 for(let x=0;x<m;x++)for(let y=0;y<m;y++)if(bins[x*m+y])
 for(let j=0;j<m;j++)if(H[j])next[mod(x+sx*j,m)*m+mod(y+sy*j,m)]+=bins[x*m+y]*BigInt(H[j]);
 bins=next
}
let peaks=0;for(let x=0;x<m;x++)for(let y=0;y<m;y++){
 const a=mod(x-shift[0],m),b=mod(y-shift[1],m),d=bins[x*m+y];
 const plus=a===b,minus=mod(a+b,m)===0;
 check(d===lm**BigInt(3*N/2)*(S+BigInt(plus))*(S+BigInt(minus)),'two norm lines');
 if(plus&&minus)peaks++
}check(peaks===1&&bins.reduce((a,b)=>a+b,0n)===lm**BigInt(2*N),'total');
console.log(JSON.stringify({l,m,frames:frameCount,firstIdeals:blocks.size,cyclic,fullBins:m*m,peaks}));