'use strict';
const {model}=require('./r940_verify_the_negative_waist_and_its_supporting_center_curve.js');
const {end}=model(8192,true);
let xMax=-1,zLine=-1;
for(let i=0;i<=5450;i++){
 for(let q of end[i]){
  const x=q[0]-.292*q[9],z=q[2]-.292*q[11];
  xMax=Math.max(xMax,x+.000481);
  zLine=Math.max(zLine,z+.605*x+.000481*1.605);
 }
}
if(!(xMax<1.0955&&zLine<1.021))throw Error('strong projection');
console.log(JSON.stringify({xMax,zLine}));
