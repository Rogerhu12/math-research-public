/* Finite material modes 8..24 in order, southern rows and northern columns.
 * The four interval entries are the full proved R558 graph. The other integer
 * entries are prescribed reference values from physical wave run 47774611829.
 * If the discrepancy in the other entries has spectral norm less than the
 * returned uniform threshold, the true 17-column compression is invertible.
 * Determinant and each cofactor are affine in each of the four independent
 * entries. Since all vertex determinants have the same sign, every inverse
 * in the box is the convex combination of the vertex inverses with weights
 * proportional to the barycentric weights times the vertex determinants.
 */
const data={"scale":100000000,"orders":[8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24],"matrix":[[-83316306,1289545,747890,199812,139523,54667,12934,3510,980,138,13,-3,-2,-2,-1,0,0],[-2488308,75502615,3447418,1845738,714887,168090,46363,11593,1295,-85,-109,-69,-28,-10,-4,-1,0],[1202627,-7276619,27721497,3046130,368727,487053,39940,-17812,-2636,-2325,-1212,-314,-97,-35,-10,-2,0],[304940,735406,-8679681,-69090784,34038,-1614339,-298733,-76054,-29936,-275,1342,938,408,143,51,18,6],[-244954,765469,208204,1086397,52297432,-4810381,-726138,43716,133083,117596,49746,18287,7135,2199,658,213,59],[17474,-271623,487558,-57795,7613181,3399691,-2562514,2596423,1519092,700698,326577,114746,37713,12307,3638,1050,297],[17286,8373,-83447,-387434,-1100653,4263088,-76728832,8428366,5644126,2507820,1096601,370518,123308,39441,11042,3307,941],[-5817,13696,256,216183,-137235,-2833525,-1035857,64985372,13554964,4836507,1933248,771798,193208,66984,22356,5926,1970],[270,-3679,-6381,-41519,297699,1324610,-3639631,-5443465,30520896,4968718,377021,354954,83519,28135,22669,9422,4031],[243,487,3656,-12162,-157758,52111,2302375,-2097593,-4603288,-77167383,-5431675,-1367234,-252769,-69070,74276,33096,9673],[-82,-92,60,10600,30620,-274700,-254796,1753786,525091,2707659,38703995,-3121331,1855847,637921,284648,127965,20630],[12,2,-557,-2688,10638,93168,-249215,-344063,329548,769522,4124911,24601025,7640491,3122842,576713,108412,-115281],[-1,22,179,-225,-7515,2850,105802,-81864,-209388,-136317,-1157824,-3467581,-64209820,7654413,-1576432,-1537381,-784964],[-1,-10,5,341,1269,-10466,-6437,60036,33349,-119852,794457,-700312,-6610026,49511113,-6317513,-6099909,-2723387],[1,1,-18,-86,357,2677,-7945,-10962,29483,-13093,-243803,770131,2358003,260307,25993104,-12565519,-3728038],[0,1,5,-6,-210,181,2651,-2752,-13166,51996,-49532,-196388,-1356735,2540825,7743429,-80172332,-1411176],[0,0,0,8,28,-255,-85,1964,-781,-17039,46604,72223,440600,-2718127,-1392230,5352966,42374644]],"capCorners":[[26998867,28450516],[-431849,1405918],[-772891,1748345],[1946765,4858086]],"endpointRun":47774611829,"waveRun":47773900969,"geometry":"R540","certifiedCorner":"R558"};
// Fraction-free principal minors and determinant signs on exact integer inputs.
function elimination(matrix, positive) {
    const a=matrix.map(row=>row.slice());
    const n=a.length;
    let previous=1n,sign=1n;
    for(let k=0;k<n;k++) {
        if (!positive && a[k][k]===0n) {
            const i=a.findIndex((row,i)=>i>k&&row[k]!==0n);
            if(i<0)return 0n;
            [a[k],a[i]]=[a[i],a[k]];
            sign=-sign;
        }
        const p=a[k][k];
        if(positive&&p<=0n)return 0n;
        if(k===n-1)return sign*p;
        for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++) {
            const numerator=a[i][j]*p-a[i][k]*a[k][j];
            if(numerator%previous!==0n)throw Error('non-exact Bareiss division');
            a[i][j]=numerator/previous;
        }
        previous=p;
    }
    throw Error('empty matrix');
}
function singularFloor(data) {
    const n=data.orders.length,scale=BigInt(data.scale),places=[2,5];
    if(n!==17||data.orders.some((j,i)=>j!==8+i)||scale!==100000000n)throw Error('different finite input');
    const signs=[],floors=[];
    for(let mask=0;mask<16;mask++) {
        const a=data.matrix.map(r=>r.map(BigInt));
        data.capCorners.forEach((p,k)=>{a[places[k>>1]][places[k%2]]=BigInt(p[(mask>>k)&1])});
        const det=elimination(a,false);
        if(!det)throw Error('singular vertex');signs.push(det>0n?1:-1);
        const gram=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>
            a[i].reduce((z,x,k)=>z+x*a[j][k],0n)));
        const ok=m=>elimination(gram.map((r,i)=>r.map((x,j)=>i===j?x-BigInt(m)**2n:x)),true)>0n;
        let lo=0,hi=100000000;
        while(hi-lo>1){const mid=Math.floor((hi+lo)/2);if(ok(mid))lo=mid;else hi=mid;}
        if(!ok(lo)||ok(hi))throw Error('invalid directed floor');
        floors.push(lo);
    }
    if(signs.some(v=>v!==signs[0]))throw Error('determinant changes sign');
    return {scale:Number(scale),determinantSign:signs[0],strictSigmaMinCount:Math.min(...floors),vertexFloors:floors};
}

function inverseBlockBounds(data){
 const S=BigInt(data.scale),n=data.orders.length,spots=[2,5],A=spots,D=Array.from({length:n},(_,i)=>i).filter(i=>!A.includes(i));
 const cells=[A,D], counts=[[0n,0n],[0n,0n]],den=100000n;
 for(let v=0;v<16;v++) {
  const m=data.matrix.map(row=>row.map(BigInt));
  data.capCorners.forEach((p,k)=>{m[A[k>>1]][A[k%2]]=BigInt(p[(v>>k)&1])});
  const z=m.map((r,i)=>r.concat(Array.from({length:n},(_,j)=>i===j?1n:0n)));
  let last=1n;
  for(let k=0;k<n;k++){
   const pivot=z[k][k]; if(!pivot)throw Error('zero pivot');
   for(let i=0;i<n;i++)if(i!==k){
    for(let j=0;j<2*n;j++)if(j!==k){
     const q=pivot*z[i][j]-z[i][k]*z[k][j];if(q%last)throw Error('non-exact division');
     z[i][j]=q/last;
    }
    z[i][k]=0n;
   }
   last=pivot;
  }
  if(last<=0n)throw Error('unexpected determinant sign');
  for(let i=0;i<n;i++)for(let j=0;j<n;j++){
   let u=0n;for(let k=0;k<n;k++)u+=m[i][k]*z[k][n+j];
   if(u!==(i===j?last:0n))throw Error('inverse identity failed');
  }
  const abs=x=>x<0n?-x:x,mx=x=>x.reduce((u,v)=>u>v?u:v,0n);
  for(let i=0;i<2;i++)for(let j=0;j<2;j++){
   const R=cells[i],C=cells[j],row=mx(R.map(k=>C.reduce((u,l)=>u+abs(z[k][n+l]),0n)));
   const col=mx(C.map(l=>R.reduce((u,k)=>u+abs(z[k][n+l]),0n)));
   const square=S*S*row*col*den*den;
   let lo=0n,hi=den*100n;
   while(hi-lo>1n){const mid=(lo+hi)/2n;if(mid*mid*last*last>=square)hi=mid;else lo=mid;}
   if(hi*hi*last*last<square)throw Error('upper norm not bracketed');
   counts[i][j]=mx([counts[i][j],hi]);
  }
 }
 return {scale:Number(den),upper:counts.map(r=>r.map(Number))};
}
export {data,singularFloor,inverseBlockBounds};
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('finite-material-reference-margin.mjs')){
    console.log(JSON.stringify({whole:singularFloor(data),blocks:inverseBlockBounds(data)}));
}
