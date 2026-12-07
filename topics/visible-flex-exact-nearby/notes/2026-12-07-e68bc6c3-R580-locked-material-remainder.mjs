/* Complete high residual at the R580 locked physical meridian.
 * R577 supplies the Q42 contour and Fourier summation implementation.
 */
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const file=new URL('./2026-12-07-e68bc6c3-R577-complete-material-remainder.mjs',import.meta.url);
const text=readFileSync(file,'utf8');
const digest=createHash('sha1').update('blob '+Buffer.byteLength(text)+'\0').update(text).digest('hex');
if(digest!=='ba22cc32f6ad7f58f7ac0af6ec8b88d6b6ddb41f')throw Error('unrecognized R577 contour estimator');
function change(s,a,b){if(s.split(a).length!==2)throw Error(a);return s.replace(a,b);}
let s=text.replace('export function highTail','function highTail');
s=change(s,"eta=div(q('2.6e-11'),q(16)),g=mul(q('1.234'),eta),g1=mul(q(14),eta),g2=mul(q('2499.092'),eta)",
 "g=q('6.4e-12'),g1=q('8.90e-10'),g2=q('1.071e-7')");
s=change(s,'2.185e-10,2.318e-7,2.028e-7,4.806e-6,4.396e-6,4.203e-6','3.335e-10,3.457e-7,3.019e-7,7.38e-6,6.534e-6,6.249e-6');
s=change(s,"mul(q(30000),q('2.6e-11'))","mul(q(30000),q('2.297958e-13'))");
s=change(s,"q('4e-12'),q('1.60e-12')","q('3.657098e-15'),q('9.431361e-16')");
s=change(s,"const Wlow=q('.5683')-dW","const Wlow=q('.56890833')-dW");
s=change(s,"return {ep:show(ep)",`
 const E0=q('4.505093e-11'),xi=q('2.482509e-7'),kappa=q('2.735e-13'),L=div(q(7),q(2048)),f=q(75);
 const ordinary=mul(E0,q('5.56')+div(q('99.11'),f))
    +div(mul(q(12),root(q('11.971')),kappa),f)
    +div(mul(xi,root(q('.01418')),q('.008768')+q('.0000002')+mul(L,q('1.025728'))+mul(sq(L),q('2.210117'))),f)
    +q('8.559e-13')+q('3.5e-13')+q('1e-15');
 return {ordinary:show(ordinary),ep:show(ep)`);
s=change(s,'console.log(JSON.stringify(highTail()));','return highTail();');
console.log(JSON.stringify(Function(s)()));
