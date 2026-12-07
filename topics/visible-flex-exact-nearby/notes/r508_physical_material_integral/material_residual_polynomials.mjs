/* Material Hamilton defects with polynomial angular numerators.
 * Any commutative coefficient algebra with add/sub/mul, integer lift n,
 * and a material angular derivation theta can be used (e.g. convolution).
 * The caller supplies v including its constant physical shift.
 */
export function materialResidualPolynomials({add,sub,mul,n,theta},g,v,y) {
  const {J,u,k}=g,{v0,v1,v2}=v,{h,ht,P,Pt}=y;
  const scale=(i,z)=>mul(n(i),z), square=z=>mul(z,z);
  const vtheta=theta(v0),vthetatheta=theta(vtheta),ptheta=theta(v1);
  const C=sub(add(vthetatheta,mul(u,v1)),J);
  const M=sub(ptheta,mul(u,vtheta));
  const B=sub(sub(v2,mul(u,v1)),J);
  const W=sub(scale(2,mul(J,v0)),add(square(v1),square(vtheta)));
  const Wt=sub(scale(2,mul(J,add(v1,scale(2,mul(u,v0))))),
                scale(2,add(mul(v1,v2),mul(vtheta,ptheta))));
  const F=sub(sub(mul(B,C),square(M)),mul(k,W));
  const hx=theta(h), cx=theta(C), wx=theta(W);
  const G=sub(mul(sub(n(0),k),mul(W,hx)),mul(M,P));
  const E1=add(sub(mul(C,ht),mul(M,hx)),P);
  const E3=sub(mul(C,theta(E1)),mul(cx,E1));
  let E2=mul(square(C),sub(scale(2,mul(W,add(Pt,mul(u,P)))),scale(3,mul(Wt,P))));
  E2=add(E2,scale(2,mul(C,mul(W,theta(G)))));
  E2=sub(E2,scale(2,mul(W,mul(cx,G))));
  E2=sub(E2,scale(3,mul(C,mul(wx,G))));
  E2=add(E2,scale(2,mul(J,mul(square(C),mul(add(scale(3,F),scale(2,mul(k,W))),h)))));
  return {E1,E2,E3};
}
