
const ell=7;
const mod=(x,n)=>(x%n+n)%n;
const norm=([x,y])=>x*x-x*y+y*y;
const embPower=7**6;
let w=2,m=7;
while(m<embPower){while((w*w+w+1)%(7*m)!==0)w+=m;m*=7;}
const wc=mod(-1-w,embPower);
const emb=(x,y)=>[mod(x+y*w,embPower),mod(x+y*wc,embPower)];
const imat=(x,y,z,t)=>{let [a,b]=emb(x,y),[c,d]=emb(z,t);return [a,-34*c,d,b];};
const matrixMul=([a,b,c,d],[e,f,g,h])=>[a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h];
const mat=([a,b,c])=>[a,b,0,c];
const children=([a,b,c])=>[[a,mod(7*b,a),7*c],...Array.from({length:7},(_,t)=>[7*a,mod(a*t+b,7*a),c])];
const normL=([a,b,c])=>a*c;
const countCache=new Map();
function elements(m){
 if(countCache.has(m))return countCache.get(m);
 const target=new Map(), list=[];const bound=Math.ceil(2*Math.sqrt(m/3));
 for(let x=-bound;x<=bound;x++)for(let y=-bound;y<=bound;y++){let n=norm([x,y]);if(n>m)continue;if(!target.has(n))target.set(n,[]);target.get(n).push([x,y]);}
 const t=Math.ceil(2*Math.sqrt(m/102));
 for(let z=-t;z<=t;z++)for(let v=-t;v<=t;v++){const n=m-34*norm([z,v]);if(n<0)continue;for(const [x,y] of target.get(n)||[])list.push([x,y,z,v]);}
 countCache.set(m,list);return list;
}
function equiv(I,J,all=false){
 const ni=normL(I),nj=normL(J),N=ni*nj;
 const arrived=[];
 function inside(x,y){const c=nj*I[2],a=nj*I[0],b=nj*I[1];return y%c===0&&mod(x-b*(y/c),a)===0;}
 for(const gamma of elements(N)){const [a,b,c,d]=matrixMul(imat(...gamma),mat(J));if(inside(a,c)&&inside(b,d)){if(!all)return gamma;arrived.push(gamma);}}
 return all?arrived:undefined;
}
const reps=[[1,0,1]],rows=[],transfers=[];
for(let j=0;j<reps.length;j++){
 const row=[],tr=[];
 for(const I of children(reps[j])){
   let k=-1,g;
   for(let i=0;i<reps.length;i++){g=equiv(I,reps[i]);if(g){k=i;break;}}
   if(k<0){k=reps.length;reps.push(I);g=[normL(I),0,0,0];}
   row.push(k);tr.push([I,k,g]);}
 rows.push(row);transfers.push(tr);
 if(reps.length>10)throw Error("excess classes");
}
const output={w,reps,aut:reps.map(I=>equiv(I,I,true).length),B7:rows.map(r=>reps.map((I,j)=>r.filter(k=>k===j).length)),transfers};

const modp=(x,p)=>(x%p+p)%p;
function pw([a,b],p,ex) {let x=1,y=0;for(let j=0;j<ex;j++){[x,y]=[modp(x*a-y*b,p),modp(x*b+y*a-y*b,p)];}return [x,y];}
const roots=[[1,0],[1,1],[0,1],[-1,0],[-1,-1],[0,-1]];
const f9=[];let t=[1,0];
for(let j=0;j<8;j++){f9.push(t.join(','));t=[modp(t[0]-t[1],3),modp(t[0]+t[1],3)];}
function angle([a,b,c,d]){
 const x2=roots.findIndex((v,k)=>k%2===0&&modp(a-v[0],2)===0&&modp(b-v[1],2)===0);
 const y3=f9.indexOf([modp(a+b,3),modp(c+d,3)].join(','));
 const v17=pw([a,b],17,48), i17=roots.findIndex(([x,y])=>modp(x-v17[0],17)===0&&modp(y-v17[1],17)===0);
 if(x2<0||y3<0||i17<0)throw Error("bad angle");
 return [2*x2,3*y3,2*i17];
}


// Arithmetic in Z[h]/(h^4-h^2+1), with h a primitive twelfth root.
const zero=[0,0,0,0], one=[1,0,0,0];
const add=(a,b)=>a.map((v,i)=>v+b[i]);
const neg=a=>a.map(v=>-v);
function mul(a,b) {
 const c=Array(7).fill(0);
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)c[i+j]+=a[i]*b[j];
 for(let k=6;k>=4;k--){c[k-2]+=c[k];c[k-4]-=c[k];}
 return c.slice(0,4);
}
const h=[0,1,0,0], hp=[one];
for(let i=1;i<=12;i++)hp.push(mul(hp[i-1],h));
function check(a,b,label){
 if(JSON.stringify(a)!==JSON.stringify(b))throw Error(label+" "+JSON.stringify(a)+" != "+JSON.stringify(b));
}
check(output.reps,[[1,0,1],[7,1,1],[7,3,1],[49,8,1]],"representatives");
check(output.aut,[6,2,2,6],"stabilizers");
check(output.B7,[[2,3,3,0],[1,2,4,1],[1,4,2,1],[0,3,3,2]],"unmarked");
for(const s2 of [1,-1])for(const s3 of [1,-1])for(const s17 of [1,-1]){
 const matrix=Array.from({length:2},()=>[zero,zero]);
 for(let j=0;j<2;j++)for(const [I,k,g] of output.transfers[j+1]){
   if(k!==1&&k!==2)continue;
   const [x,y,z]=angle(g),n=mod(s2*x+s3*y+s17*z,12);
   matrix[j][k-1]=add(matrix[j][k-1],hp[n]);
 }
 const [[a,b],[c,d]]=matrix;
 check(add(a,d),[-4,0,0,0],"trace");check(add(mul(a,d),neg(mul(b,c))),[-5,0,0,0],"determinant");
 if(s2===1&&s3===1&&s17===1){
   check(a,[-2,0,0,0],"first diagonal");check(d,[-2,0,0,0],"second diagonal");
   check(b,hp[8].map(x=>3*x),"upper");check(c,hp[4].map(x=>3*x),"lower");
 }
}
// Point counts identify the two normalized eigenvalues independently.
for(const [B,expected] of [[17,-5],[17**5,1]]){
 let affine=0;for(let x=0;x<7;x++)for(let y=0;y<7;y++)if(mod(y*y-x*x*x-B,7)===0)affine++;
 check(7-affine,expected,"F7 trace");
}
console.log("Four representatives, stabilizers, 32 oriented transfers, eight exact cyclotomic characteristic polynomials and two point counts verified.");
