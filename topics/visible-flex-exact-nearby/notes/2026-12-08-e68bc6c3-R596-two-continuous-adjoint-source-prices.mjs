import * as Q from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const {I,U,Z,add,mul,div,toFloat}=Q;
const S=(...v)=>v.map(x=>typeof x==='string'?I(x):x).reduce(add,Z);
const P=(...v)=>v.map(x=>typeof x==='string'?I(x):x).reduce(mul,U);
const rows=[
 ['8.03818554','.000807062','.000631294','.10232412','6.201e-20','8.943333e-16'],
 ['7.82275949','.00200244','.001900383','.44593216','2.712e-19','9.118617e-16']
];
const d='3.265e-12',speed='9.329e-12',transform=S(P('1.02e-8','2.056e-11'),P('1.6032e-7','1.425e-11'));
const other=S(transform,'6.491e-19','9.491e-19','1.40e-19',P('.000130',speed));
const result=rows.map(row=>{
 const [n,M,r,w,source,known]=row.map(I);
 const tested=S(P(M,'7.704e-16'),div(S(P(r,d),source,P(w,other)),n),P(M,'4.954e-14'));
 return {normalizedLow:toFloat(tested)[1],complete:toFloat(add(tested,known))[1]};
});
console.log(JSON.stringify(result));
