/* State-dependent bidirectional root-chart eight-jet consumer. */
import{readFileSync,writeFileSync}from'node:fs';
import{createHash}from'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const pins={
 '2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs':'7f6bc48900087f2fd2fe174210849a15fe3d9ab9',
 '2026-12-08-e68bc6c3-R603-two-sided-base-jets-receipt.json':'ff5d8b4b6f7ce820c9cbe075c5f9d8e601a64182',
 '2026-12-08-e68bc6c3-R603-moving-root-metric-jets-receipt.json':'1b778da80d3646a1760d19a44fb8441da44198bb',
 '2026-12-08-e68bc6c3-R603-root-alignment-shoulders-receipt.json':'6ed9cf56e9d2639f86874873c14ffa366a0cd95d'};
for(const[p,sha]of Object.entries(pins)){const b=readFileSync(new URL(p,import.meta.url));
 if(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==sha)throw Error(p);}
function rootJetConversion(A,eta,zone){
 const{I,U,Z,add,sub,mul,div,exp,toFloat}=A,e=I(eta),
 j=zone==='platform'?Z:mul(I(64657),e),
 jt=zone==='platform'?Z:mul(I('3450000000'),e),
 du=mul(I('.008276'),e),q=exp(mul(I('.8276'),e)),q2=mul(q,q),
 jp=add(U,j),jm=sub(U,j),d=add(mul(I('.4'),j),du);
 if(jm[0]<=0n)throw Error('root chart orientation');
 const zero=()=>Array.from({length:8},()=>Array.from({length:8},()=>Z));
 const toReference=zero(),toPhysical=zero();
 toReference[0][0]=U;toReference[1][1]=mul(q,jp);toReference[2][2]=q;
 toReference[3][3]=mul(q2,mul(jp,jp));
 toReference[3][6]=mul(q2,add(jt,mul(jp,d)));
 toReference[4][4]=mul(q2,jp);toReference[4][7]=mul(q2,d);
 toReference[5][5]=q2;toReference[5][6]=mul(q2,d);
 toReference[6][6]=mul(q2,jp);toReference[7][7]=q2;
 toPhysical[0][0]=U;toPhysical[1][1]=div(q,jm);toPhysical[2][2]=q;
 toPhysical[3][3]=div(q2,mul(jm,jm));
 toPhysical[3][6]=mul(q2,add(div(d,mul(jm,jm)),div(jt,mul(mul(jm,jm),jm))));
 toPhysical[4][4]=div(q2,jm);toPhysical[4][7]=div(mul(q2,d),jm);
 toPhysical[5][5]=q2;toPhysical[5][6]=div(mul(q2,d),jm);
 toPhysical[6][6]=div(q2,jm);toPhysical[7][7]=q2;
 const describe=M=>{
  const sums=M.map(row=>row.reduce(add,Z));let max=Z;for(const v of sums)if(v[1]>max[1])max=v;
  const sparse=[];M.forEach((row,i)=>row.forEach((v,j)=>{if(v[1]!==0n)sparse.push([i,j,toFloat(v),v.map(String)]);}));
  return{uniformEightJetFactor:toFloat(max),sparseRows:sparse};
 };
 return{etaRadius:eta,zone,toReference:describe(toReference),toPhysical:describe(toPhysical)};
}
const rows=[];for(const r of ['1e-12','1e-11','1e-10','1e-9','1e-8','1e-7'])
 for(const z of ['platform','shoulder'])rows.push(rootJetConversion(A,r,z));
const text=JSON.stringify({pins,jetOrder:['k','k_tau/w','k_theta/w','H_ss','H_stheta','H_thetatheta','k_tau/w2','k_theta/w2'],rows},null,2)+'\n';
if(process.argv[2])writeFileSync(process.argv[2],text);else console.log(text);
