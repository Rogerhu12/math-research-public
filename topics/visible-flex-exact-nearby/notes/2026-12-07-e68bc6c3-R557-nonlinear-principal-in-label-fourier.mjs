import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {currentConformalModel,currentConformalPrice} from './2026-12-07-e68bc6c3-R551-current-conformal-prices.mjs';
const sum=(...xs)=>xs.reduce(add,Z),pow=(x,n,d=1)=>exp(scale(log(x),n,d));

export function currentPrincipalFull(){
 const caps=[{side:'south',par:['.79296','1.56354','20.365','7224.063'],v:'2.520'},{side:'north',par:['.88214','1.16503','9.846','4010.974'],v:'1.297'}],rows=[],constants=[];
 const alpha=div(add(I(-1114),scale(sqrt(I(3)),3)),I(1693)),gammaTail=div(scale(U,5,324),sq(alpha));
 for(const c of caps){
 const [m,M,B,C]=c.par.map(I),v=I(c.v),L0=pow(M,1,3),L1=pow(M,4,3),
  Av=div(scale(B,5,2),mul(sqrt(v),pow(m,2,3))),H1v=sqrt(sum(sq(L0),sq(L1),sq(Av))),
  L23v2=mul(pow(L0,2,3),pow(H1v,4,3)),potential=mul(scale(v,7,27),L23v2),
  A1=div(scale(B,5,6),pow(m,2,3)),H11=sqrt(sum(sq(L0),sq(L1),sq(A1))),L23n2=mul(pow(L0,2,3),pow(H11,4,3)),gamma=add(scale(L23n2,1,4),gammaTail);
 const models=[];for(let d=1;d<=60;d++){const model=currentConformalModel(c.par,(d/2000).toFixed(4));if(model)models.push(model);}
 constants.push({side:c.side,potentialCoefficientQ160:potential.map(String),potentialUpper:toFloat(potential)[1],gammaCoefficientQ160:gamma.map(String),gammaUpper:toFloat(gamma)[1]});
 for(const J of [16777216,33554432,67108864,134217728,268435456]){
 let best=null;for(const model of models){const price=currentConformalPrice(model,J);if(!best||price[1]<best.price[1])best={delta:model.delta,price};}
 const p=div(potential,I(J)),g=div(gamma,I(J)),total=sum(best.price,p,g);
 rows.push({side:c.side,J,delta:best.delta,conformalQ160:best.price.map(String),conformalUpper:toFloat(best.price)[1],potentialUpper:toFloat(p)[1],gammaUpper:toFloat(g)[1],priceQ160:total.map(String),upper:toFloat(total)[1]});
 }
 }return {caps,constants,rows};
}