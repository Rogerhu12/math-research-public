import * as Q from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {readFileSync} from 'node:fs';
const read=s=>readFileSync(new URL('./2026-12-07-e68bc6c3-'+s,import.meta.url),'utf8');
const code=read('R588-forty-seven-control-prices.mjs');
const head=code.slice(code.indexOf('export function controlPrices'),code.indexOf('const manifest=')).replace('export ','');
const old="['1e-7','2e-7','3e-7','4e-7','5e-7','6e-7','7.5e-7','1e-6']";
if(head.split(old).length!==2)throw Error('changed control schedule');
const row=Function(head.replace(old,"['2.210535978e-7']")+'\nreturn controlPrices')()(Q,read('R580-interior-physical-lock.mjs')).rows[0];
if(row.operatorUpper>=3.60e-7||row.sourceUpper>=1.17e-11)throw Error('new control prices');
const {I,U,Z,add,mul,div,scale,toFloat}=Q,upper=x=>toFloat(x)[1],sum=(...xs)=>xs.reduce(add,Z),prod=(...xs)=>xs.reduce(mul,U);
function posterior(){
 let x=I('2.210535978e-7'),res=[];
 for(let i=0;i<8;i++){
  const mix=(a,b)=>add(I(a),mul(x,I(b)));
  const H=mix('1.684775e-11','1.236587e-5'),W=mix('1.157172e-15','7.824341e-9'),P=mix('1.158981e-11','8.860658e-6');
  const r=mix('1.963938e-17','1.473344e-11'),beta=mix('3.774255e-19','2.827149e-12');
  const V=add(add(W,I("4.954e-14")),prod(I(209199),sum(mul(I('1.000461'),r),beta,prod(I('1.000461'),I('4.283e-8'),P),mul(I('1.60320e-7'),add(H,W)),mul(I('.000128'),W),mul(x,I('1.17e-11')),mul(I('3.60e-7'),H),I('9.491e-19'))));
  const E=add(H,V),xn=div(add(I('2.535e-10'),mul(I('31.509222160'),E)),I('.00517906290'));
  res=[x,xn,E,scale(add(P,V),1,16),sum(I('4.362e-14'),mix('1.223e-17','9.551e-12'),V)].map(upper);
  x=xn;
 }
 return res;
}

console.log(JSON.stringify({operator:row.operatorUpper,column:row.sourceUpper,posterior:posterior()}));
