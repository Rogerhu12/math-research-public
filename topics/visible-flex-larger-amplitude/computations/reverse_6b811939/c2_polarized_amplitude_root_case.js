'use strict';
const H=require('./c2_polarized_curve_family'),Q=require('./c2_polarized_amplitude_price'),M=require('./c2_polarized_rotation_design'),V=require('./c2_polarized_continuation'),S=require('./c2_polarized_signed_axis');
const base=[.4880175040558143,1.9494371276026403,-.33555463388501156,2.1458237531103492,.8613514845688836,.6416760235133111,-.08742559366862573,.03439182513910748,.05262615992491902,-.0063161572906848245,.015961972807037626,-.05753064316151766],b0=.15413857067187287;
function at(x,n,geom=false){let P=base.slice();P[1]+=x;const coarse=M.assess(P,32,12,false);if(!coarse)return null;let w={P,br:coarse.br,b:b0,freezeN:n};
 return H.call(()=>{let d=V.frozen(w,w.b,n),p=Q.price(w,n,16);if(!geom)return {x,value:p.price,w,t:d.w.t};let g=S.scan(d.w,w.b,60,true,Math.ceil(n/48));for(let j=0;j<5;j++){w={...w,b:w.b*.2019/g.ratio};g=S.scan(d.w,w.b,60,true,Math.ceil(n/48));}
 return {x,value:p.price,w,t:d.w.t,g,mean:p.motherMean,k4:p.mode4};});}
function solve(n=240,steps=16){let lo=-.011,hi=-.004,al=at(lo,n),ah=at(hi,n);if(!(al.value*ah.value<0))throw Error('no angular price bracket');for(let i=0;i<steps;i++){
 let x=(lo+hi)/2,r=at(x,n);if(r.value*al.value>0){lo=x;al=r;}else{hi=x;ah=r;}}return {n,steps,left:al,right:ah,root:at((lo+hi)/2,n,true)};}
module.exports={at,solve,b0,base};if(require.main===module)console.log(JSON.stringify(solve(240,16)));