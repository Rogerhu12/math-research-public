'use strict';
// Exact numerator identities from R250. The caller supplies exact or outward
// arithmetic. Passing ordinary numbers gives diagnostics, not a certificate.
function scaledBody(z, arithmetic) {
    const {add, sub, mul} = arithmetic;
    const {r, rp, rpp, M, N, J, V, Ms, Mx, Ns, Nx,
           e, es, ex, v, vs, vx} = z;
    const r2 = mul(r,r), n2 = mul(N,N), r2n2 = mul(r2,n2);
    const A = sub(mul(M,M),mul(r,rpp));
    const D = mul(J,r2n2);
    const B = mul(mul(J,M),mul(r,n2));
    const C = mul(mul(mul(J,r2),A),N);
    const T = (s,x) => mul(r2n2,sub(mul(J,s),mul(V,x)));
    const mmx = mul(M,Mx);
    const F = add(sub(T(Ms,Mx),
                      mul(r2,sub(mul(add(mmx,mmx),N),mul(A,Nx)))),
                  mul(rp,B));
    const K = sub(
        mul(mul(r,n2),sub(sub(mul(J,Ns),mul(V,Nx)),Mx)),
        add(mul(rp,C),mul(mul(mul(J,rp),N),n2)));
    return {
        denominator:D,
        e:[
            add(sub(T(es[0],ex[0]),mul(C,e[2])),K),
            sub(sub(T(es[1],ex[1]),mul(B,e[2])),F),
            add(add(T(es[2],ex[2]),mul(C,e[0])),mul(B,e[1]))
        ],
        v:[
            sub(T(vs[0],vx[0]),mul(C,v[2])),
            sub(sub(T(vs[1],vx[1]),mul(B,v[2])),mul(D,e[2])),
            add(add(add(T(vs[2],vx[2]),mul(C,v[0])),
                    mul(B,v[1])),mul(D,e[1]))
        ]
    };
}
module.exports = {scaledBody};
