function gaussianMarked(q,p,gen){
 const m=(a,l)=>(a%l+l)%l,pw=(a,n,l)=>{let r=1;for(;n;n>>=1,a=a*a%l)if(n&1)r=r*a%l;return r;};
 const rt=l=>Array.from({length:l},(_,i)=>i).find(i=>i*i%l===l-1);
 const mat=(h,l)=>{const {a,b,c,e}=h,I=rt(l);return [m(a+b*I,l),m(c+e*I,l),m(-c+e*I,l),m(a-b*I,l)];};
 const mm=(A,B,l)=>[m(A[0]*B[0]+A[1]*B[2],l),m(A[0]*B[1]+A[1]*B[3],l),m(A[2]*B[0]+A[3]*B[2],l),m(A[2]*B[1]+A[3]*B[3],l)];
 const line=(M,l)=>M[0]||M[2]?[M[0],M[2]]:[M[1],M[3]];
 const trans=(M,v,l)=>[m(M[0]*v[0]+M[1]*v[1],l),m(M[2]*v[0]+M[3]*v[1],l)];
 const read=(v,l)=>{const A=m(v[0]+v[1],l),B=m(v[0]-v[1],l);return A&&B?A*pw(B,l-2,l)%l:0};
 const leg=x=>x?pw(x,36,73)===1?1:-1:0;
 const dy=(b,c)=>((b+c)/2)%2?-1:1;
 function star(l){const r=Math.floor(Math.sqrt(l)),ans=[];for(let a=-r;a<=r;a++)if(m(a,4)===1)for(let b=-r;b<=r;b++)if(b%2===0)
 for(let c=-r;c<=r;c++)if(c%2===0){const s=Math.sqrt(l-a*a-b*b-c*c);if(Number.isInteger(s)&&s%2===0)for(const e of new Set([s,-s])){
 const h={a,b,c,e};ans.push({dy:dy(b,c),at73:mat(h,73),atq:mat(h,q),line:line(mat(h,l),l)});}}return ans;}
 const lg=[];for(let j=0,z=1;j<q-1;j++,z=z*gen%q)lg[z]=j%p;
 const id=[1,0,0,1],old3=[],old73=star(73),aux=star(q);
 for(const c of[1,-1])for(const e of[1,-1]){const h={a:0,b:1,c,e}; // i+j/k splitting at 3 as printed in the proof.
 const M=[m(c+e,3),m(1+c-e,3),m(-1+c-e,3),m(-c-e,3)],v=line(M,3),slope=v[1]?m(v[0]*pw(v[1],1,3),3):3;
 const sign=(slope===3||slope===2)?1:-1;old3.push({dy:dy(1,c)*sign,at73:mat(h,73),atq:mat(h,q),slope});}
 function calculate(tc,mark73,withq){
 const bins=Array(p).fill(0),A=tc?old3:[{dy:1,at73:id,atq:id}],L=mark73?old73:[{dy:1,atq:id}];
 for(const h of A)for(const v of L){const s=h.dy*v.dy*(mark73?leg(read(trans(h.at73,v.line,73),73)):1);if(!s)continue;
 if(!withq){bins[0]+=s;continue;}
 const M=mm(h.atq,v.atq,q);for(const z of aux){const a=read(trans(M,z.line,q),q);if(a)bins[lg[a]]+=s*z.dy;}}
 return bins;}
 const one=calculate(false,true,true),three=calculate(true,true,true),ref1=calculate(false,false,true),ref3=calculate(true,false,true);
 return {one,three,ref1,ref3,old:[calculate(false,false,false)[0],calculate(true,false,false)[0],calculate(false,true,false)[0],calculate(true,true,false)[0]],threeSigns:old3.map(x=>[x.slope,x.dy])};
}
const q=157,p=13,s=gaussianMarked(q,p,5);
function eq(a,b,label){if(JSON.stringify(a)!==JSON.stringify(b))throw Error(label);}
const cprod=(a,b)=>a.map((_,k)=>a.reduce((z,x,i)=>z+x*b[(k-i+a.length)%a.length],0));
const rev=a=>a.map((_,i)=>a[(a.length-i)%a.length]);
eq(s.old,[1,4,16,0],"complete old values");
eq(s.threeSigns,[[1,1],[0,1],[3,1],[2,1]],"inert three-neighbor packet");
eq(s.one,[128,-24,64,-16,40,16,48,48,16,40,-16,64,-24],"Gaussian first 73 packet");
eq(s.three,[320,-176,448,-304,16,-240,96,96,-240,16,-304,448,-176],"Gaussian second 73 packet");
for(const a of [s.one,s.three,s.ref1,s.ref3])eq(a,rev(a),"full Gaussian normalizer");
const plus=[89472,-79488,78528,-72768,44064,-32352,17280,17280,-32352,44064,-72768,78528,-79488];
// The full Hilbert sum in supplement 188 is its all-126157824-row bin table,
// independent of this rational enumeration.
eq(cprod(s.one,s.three).map(x=>3*x),plus.map(x=>4*x),"whole positive diagonal");
const jet=a=>(a.reduce((v,x,i)=>v+x*i*(i-1)/2,0)%p+p)%p;
eq(jet(s.three),11,"quadratic coefficient");eq(3*jet(s.three)%13,7,"one active Hilbert prime");
console.log(JSON.stringify(s));

function vertical169(){
 const n=169,p=13,L=73,mod=(x,m)=>(x%m+m)%m,unit=(x,m)=>m===169?x%13!==0:x%m!==0;
 function inv(x,m){let a=mod(x,m),b=m,u=1,v=0;while(b){const h=Math.floor(a/b);[a,b]=[b,a-h*b];[u,v]=[v,u-h*v];}if(a!==1)throw Error("inverse");return mod(u,m);}
 const root=(a,m)=>Array.from({length:m},(_,i)=>i).find(i=>mod(i*i-a,m)===0);
 const mul=(A,B,m)=>[A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3]].map(x=>mod(x,m));
 const app=(A,v,m)=>[mod(A[0]*v[0]+A[1]*v[1],m),mod(A[2]*v[0]+A[3]*v[1],m)];
 const mat=([a,b,c,e],m)=>{const I=root(-1,m);return [a+b*I,c+e*I,-c+e*I,a-b*I].map(x=>mod(x,m));};
 const image=(A,m)=>unit(A[0],m)||unit(A[2],m)?[A[0],A[2]]:[A[1],A[3]];
 const det=(v,w,m)=>mod(v[0]*w[1]-v[1]*w[0],m);
 function slope(v,m,field){let den,num;if(field==="K"){[num,den]=[v[0]+v[1],v[0]-v[1]];}else{const I=root(-1,m),s=root(-3,m),plus=[1+I,I-s],minus=[1+I,I+s];num=det(v,minus,m);den=det(plus,v,m);}
 return unit(num,m)&&unit(den,m)?mod(num*inv(den,m),m):null;}
 const bits=([a,b,c,e])=>[(b+c)/2,(c+e)/2,(e+b)/2].map(x=>x%2?-1:1);
 function star(m){const r=Math.floor(Math.sqrt(m)),v=[];for(let a=-r;a<=r;a++)if(mod(a,4)===1)for(let b=-r;b<=r;b++)if(b%2===0)for(let c=-r;c<=r;c++)if(c%2===0){const u=Math.sqrt(m-a*a-b*b-c*c);if(Number.isInteger(u)&&u%2===0)for(const e of new Set([u,-u])){const t=[a,b,c,e];if(m===n&&t.every(z=>z%13===0))continue;v.push({m73:mat(t,L),m169:mat(t,n),line:image(mat(t,m),m),b:bits(t)});}}return v;}
 const v=star(L),w=star(n),id=[1,0,0,1],g3=[[1,1],[1,-1],[-1,1],[-1,-1]].map(([c,e])=>mat([0,1,c,e],n)),g3l=[[1,1],[1,-1],[-1,1],[-1,-1]].map(([c,e])=>mat([0,1,c,e],L));
 const square=new Set(Array.from({length:L-1},(_,j)=>(j+1)**2%L)),lg=[];let cur=1;for(let j=0;j<156;j++){if(lg[cur]!==undefined)throw Error('primitive');lg[cur]=j%13;cur=2*cur%n;}
 if(cur!==1||v.length!==74||w.length!==182)throw Error("coverage");
 const key=(z,m)=>{const [x,y]=z;return unit(y,m)?"A"+mod(x*inv(y,m),m):"B"+mod(y*inv(x,m),m);};
 if(new Set(v.map(j=>key(j.line,L))).size!==74||new Set(w.map(j=>key(j.line,n))).size!==182)throw Error("repeated image");
 for(const field of ["K","F"])if(w.filter(j=>slope(j.line,n,field)!==null).length!==156)throw Error("open cylinder");
 function read(field,mark3){const bins=Array(13).fill(0);for(let j=0;j<(mark3?4:1);j++){const D=mark3?g3[j]:id,E=mark3?g3l[j]:id;for(const a of v){const t=slope(app(E,a.line,L),L,field);if(t===null)continue;const s=square.has(t)?1:-1,M=mul(D,a.m169,n);
 for(const b of w){const x=slope(app(M,b.line,n),n,field);if(x!==null){const dy=field==="K"?a.b[0]*b.b[0]:a.b.reduce((v,z,i)=>v+z*b.b[i],0);bins[lg[x]]+=s*dy;}}}}return bins;}
 return {K1:read("K",false),K3:read("K",true),F:read("F",false)};
}
function cyclNorm(f){const d=12,A=Array.from({length:d},()=>Array(d).fill(0n));for(let j=0;j<d;j++){let coeff=Array(13).fill(0n);for(let k=0;k<f.length;k++)coeff[(k+j)%13]+=BigInt(f[k]);for(let k=0;k<d;k++)A[k][j]=coeff[k]-coeff[d];}let div=1n,sign=1n;for(let t=0;t<d-1;t++){let pivot=t;while(pivot<d&&A[pivot][t]===0n)pivot++;if(pivot===d)return 0n;if(pivot!==t){[A[pivot],A[t]]=[A[t],A[pivot]];sign=-sign;}for(let i=t+1;i<d;i++)for(let j=t+1;j<d;j++)A[i][j]=(A[i][j]*A[t][t]-A[i][t]*A[t][j])/div;div=A[t][t];}return sign*A[d-1][d-1];}
const V=vertical169();
eq(V.K1,[-64,0,64,128,128,32,-32,-32,32,128,128,64,0],"fixed K first");
eq(V.K3,[-128,64,-64,-192,320,-128,64,64,-128,320,-192,-64,64],"fixed K second");
eq(V.F,[-84,-12,72,-12,-84,84,-156,144,-12,-12,144,-156,84],"fixed F");
const norms=[cyclNorm(V.K1),cyclNorm(V.K3),cyclNorm(V.F)];
eq(norms.map(String),[2n**60n,2n**72n*13n**2n*53n**2n,2n**24n*3n**12n*13n**2n*350429n**2n].map(String),"three integral cyclotomic norms");
for(const n of [53,350429])for(let t=2;t*t<=n;t++)if(n%t===0)throw Error("composite exceptional divisor");
console.log(JSON.stringify({vertical:V,norms:norms.map(String)}));