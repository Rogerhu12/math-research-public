'use strict';
const {exact,num,greater,decimalBounds}=require('./3f95_short_waist_d2_flat_graph_jacobian.cjs');
function prove(c,levels=4){
 const degree=11,angular=7,z=num(0),two=num(2);
 const control=Array.from({length:2},()=>Array.from({length:degree+1},()=>Array(angular+1).fill(z)));
 let j=0;
 for(let i=3;i<=degree-3;i++)for(let k=0;k<=angular;k++)for(const axis of (k?[0,1]:[0])){
   if(!Number.isFinite(c[j]))throw Error('invalid coefficient');
   control[axis][i][k]=exact(c[j++]);
 }
 if(c.length!==j||!Number.isInteger(levels)||levels<0||levels>10)throw Error('different material chart');
 function half(rows){
   const l=[],r=[];let t=rows;
   while(t.length){
     l.push(t[0]);r.unshift(t.at(-1));
     t=t.slice(0,-1).map((row,i)=>row.map((v,k)=>v.add(t[i+1][k]).div(two)));
   }
   return [l,r];
 }
 let cells=[control];
 for(let k=0;k<levels;k++)cells=cells.flatMap(row=>{
   const [a,b]=row.map(half);return [[a[0],b[0]],[a[1],b[1]]];
 });
 const max=[z,z];
 for(const a of cells)for(const axis of [0,1]){
   let rx=z,ru=z;const rows=a[axis];
   for(let i=0;i<rows.length;i++){
     let sx=z,su=z;
     for(let k=0;k<=angular;k++){
       const b=rows[i][k];su=su.add(num(k).mul(b.abs()));
       if(i<degree)sx=sx.add(rows[i+1][k].sub(b).abs());
     }
     rx=greater(rx,num(2**levels*degree).mul(sx));ru=greater(ru,su);
   }
   max[axis]=greater(max[axis],rx.add(ru));
 }
 if(max.some(v=>v.cmp(num(1))>=0))throw Error('the union bound does not prove injectivity');
 return {pieces:cells.length,coordinates:['normalized native meridian','real material angle'],
   lipschitz_row_upper_scaled_1e14:max.map(x=>decimalBounds(x)[1]),fixed_endpoint_two_jets:true};
}
module.exports={prove};
