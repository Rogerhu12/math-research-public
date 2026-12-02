/** Rational inequalities for the existence and rotation bounds in R240. */
const I=(a,b=1n)=>[BigInt(a),BigInt(b)];
const mul=(x,y)=>I(x[0]*y[0],x[1]*y[1]);
const sub=(x,y)=>I(x[0]*y[1]-y[0]*x[1],x[1]*y[1]);
const add=(x,y)=>I(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
const div=(x,y)=>I(x[0]*y[1],x[1]*y[0]);
const lt=(x,y)=>x[0]*y[1]<y[0]*x[1];
const sq=x=>mul(x,x);
const one=I(1);
const S=I(6492,1000000), F=I(3442,100000000), q=I(27,1000), E=I(1005,1000);
const delta=I(6597,1000000000000), small=I(66,100000), large=I(5,1000);
function assert(v,msg){if(!v)throw Error(msg);}
assert(lt(S,sq(I(806,10000))) && lt(sub(E,one),sq(I(71,1000))),'published gradient bounds');
assert(lt(sq(I(993,1000)),div(sub(sub(one,S),div(F,q)),E)),'determinant cross term');
assert(lt(mul(I(806,10000),I(71,1000)),I(58,10000)),'gradient cross term');
const margin=sub(mul(small,mul(I(2),mul(q,sub(I(993,1000),I(58,10000))))),F);
assert(lt(I(7,10000000),margin),'strict subsolution');
assert(lt(add(I(806,10000),mul(large,I(71,1000))),I(81,1000)),'gradient of every barrier');
assert(lt(mul(mul(small,I(71,1000)),I(2386,10000)),I(112,10000000)),'minimum-parameter relative shift');
assert(lt(sq(I(728,100000)),I(53,1000000)),'minimum radial slope');
assert(lt(mul(E,mul(E,E)),sq(I(1008,1000))),'E power');
const minSpin=e=>sub(div(mul(mul(e,I(728,100000)),I(3,10000)),I(1008,1000)),delta);
assert(lt(I(-52,10000000000),minSpin(small)) && lt(I(42,10000000000),minSpin(large)),'lower rotations');
const D=sub(one,sq(I(81,1000)));
assert(lt(one,mul(sq(I(1011,1000)),mul(sq(D),D))),'inverse power D');
const maxSpin=add(delta,mul(mul(small,I(71,1000)),mul(I(1011,1000),add(I(81,1000),mul(small,I(71,1000))))));
assert(lt(maxSpin,I(386,100000000)),'upper rotation');
console.log('R240 rational guards passed');
