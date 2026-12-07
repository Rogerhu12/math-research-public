# A rational point of order three on the full-depth CM comparison

Let \(u,v>0\) be coprime to each other and to six, with \(u\ne v\). Put
\[
 S=u^2-v^2,\quad D=u^2+v^2,\quad J=-432 S^2/(uv)^2,\qquad
 C:y^2=x^3-3S^2x+2DS^2 .
\]
Suppose a non-CM curve with this invariant has an exceptional \(p>37\) at actual nonsplit-normalizer depth \(h\). Its Cartan field is \(M=\mathbf Q(\sqrt{-3})\) and \(p\equiv2\bmod3\). The two-field theorem gives a rational sextic twist \(A_d:y^2=x^3+d\) with \(C[p^h]\simeq A_d[p^h]\). The assertion below determines the quadratic part of this twist for the particular \(C\) on which both horizontal-tangent points are rational. [Full-depth comparison](2026-12-07-the-gaussian-or-eisenstein-pole-and-fixed-supersingular-reductions-for-square-c4.md), [the two points and the matched Selmer condition](2026-12-07-two-horizontal-tangents-and-the-selmer-group-of-the-original-eisenstein-comparison.md).

**Theorem.** The square class of \(d\) is \(1\) or \(-3\). Within its rational three-isogeny class the comparison can be taken to be \(A_{b^2}:y^2=x^3+b^2\) with \(b\in\mathbf Q^\times\). The same original \(p^h\)-module and the same transported Kummer classes on this actual \(C\) are preserved under the isogeny. It follows that
\[
                         7\cdot13\cdot37\ \mid\ S .                    \tag{1}
\]
In particular \(13\nmid u^2-v^2\) suffices to give full mod-\(p\) image for every \(p>37\). Two genuinely inert denominator primes, both \(3\bmod4\) and satisfying all the required pole congruences at a prescribed \(p_0\equiv11\bmod12\), can still be excluded by (1).

## The quadratic part at every finite place

At \(\ell\ge5,\ \ell\ne p\), the curve \(C\) is either good, multiplicative at \(\ell\mid uv\), or potentially good at \(\ell\mid S\). In the latter case it acquires good reduction over a tame extension of ramification degree at most three: for \(w=v_\ell S\), scale \(x,y\) by \(\ell^{2w/3},\ell^w\), leaving a unit constant term and a linear coefficient of positive valuation. At a pole the actual \(p^h\)-torsion representation is unramified by the Tate parameter and \(p^h\mid v_\ell(uv)\). Hence at every such \(\ell\) the finite inertia on \(A_d[p^h]\) has order dividing three. Its lift to the Tate module of the potentially good \(A_d\) has the same order, since the congruence kernel is pro-\(p\) and the finite inertia has order prime to \(p\). The base curve \(A_1\) is good at these places. On inertia in \(G_M\) the two \(M\)-linear actions on \(A_d\) and \(A_1\) differ by the sixth-root Kummer factor for \(d\) or its inverse. Its cube is the quadratic character of \(d\). The extension \(M/\mathbf Q\) is unramified at \(\ell\), so the full inertia is in \(G_M\). Therefore \(v_\ell(d)\) is even.

At two, \(w=v_2S\ge3\) since both \(u,v\) are odd. The dyadic table and the square-\(c_4\) two-field calculation rule out \(w=3,4\): \(v_2J=4+2w\) would be 10, or 12 requiring two split in the Cartan field. Thus \(w\ge5\). Because \(D/2\equiv1\bmod4\), its square root lies in an unramified extension of \(\mathbf Q_2\). There take
\[
             \lambda^3=4S\sqrt{D/2},\qquad \lambda^6=8DS^2 .
\]
Adjoining this root has ramification dividing three. The substitutions \(x=\lambda^2 X,\ y=\lambda^3(Y+1/2)\) give the integral equation
\[
              Y^2+Y=X^3-3S^2\lambda^{-4}X .
\]
The displayed coefficient has valuation \((2w-8)/3>0\) with \(v_2(2)=1\). The reduction \(Y^2+Y=X^3\) is smooth. Thus all wild inertia acts trivially on \(C[p^h]\), and the tame image has order dividing three. The base \(A_1\) has the same order bound, by this latter change of variables with \(\lambda^6=4\) and no linear coefficient. The matched curve \(A_d\) inherits the bound by the \(p^h\)-comparison and faithfulness on potentially good finite inertia. Over \(M_2\), which is unramified, inertia acts on the CM line on each of \(A_d,A_1\) via a character of order dividing three. Their quotient, the sixth-root Kummer twist, has trivial cube on full inertia. This says that the rational quadratic character of \(d\) is unramified at two, including its unit part.

At the residual prime write \(s=v_pS\). Each true pole \(r\mid uv\) has \(r=\chi_M(r)\bmod p^h\) and \(p^h\mid v_r(uv)\). The binomial theorem gives \(u^2=v^2=1\bmod p^{2h}\), so \(s\ge2h,\ p\nmid Duv\). The cited full-depth local comparison between the original short model and its \(j=0\) approximation, twisted by \(S\) on both sides, is
\[
               C[p^h]\simeq A_{d'}[p^h]\quad\text{over }\mathbf Q_p,
                    \qquad d'=2DS^2 .
\]
Here one really obtains depth \(h\) from the congruent good equations; the residual computation in this paragraph only determines the finite twist on inertia. Put both \(A_d,A_{d'}\) on the two labelled CM lines over \(M_p\). On a common extension on which the sixth-root twist factors and the twists relative to \(A_1\) are unramified, the tame inertia has index at most six in the inertia of \(M_p\). The two residual characters of \(A_1\) are the niveau-two fundamental character and its \(p\)-th power; their ratio has order \(p+1\), greater than six. Hence they are still different on that subgroup. An isomorphism between the two CM representations must preserve the fixed labels on full inertia: after restriction the two labelled characters on each side are the same two distinct characters in the same positions. The quotient sixth-root character for \(d/d'\) is consequently trivial there on full inertia. Equivalently \(v_p(d)\equiv v_p(d')=2s\bmod6\). In particular this valuation is even. One may take the above common inertia subgroup by adjoining a sixth root of a uniformizer and unramified roots of units over the strict henselian field.

All primes other than 2 and 3 have now been treated. Among the rational square classes supported on 2 and 3, precisely \(1,-3\) are unramified at two (a rational unramified quadratic square class at two has even valuation and odd unit \(1\bmod4\)). This proves the asserted classification. The standard rational three-isogeny \(A_d\to A_{-27d}\) has kernel \(\{\mathcal O,(0,\sqrt d),(0,-\sqrt d)\}\). If \(d\) has class \(-3\), its target coefficient is a rational square. The isogeny induces an isomorphism on the full \(p^h\)-module and on all local and global \(p^h\)-Kummer/Selmer conditions because \(p\ne3\); the resulting curve has rational point \((0,b)\) of exact order three. This keeps the original non-CM source \(C\) fixed. Earlier comparisons after freely choosing a rational twist of the source do not impose rational three-torsion on the comparator of these two points.

## Three true auxiliary reductions

For \(q=7,13,37\) we have \(q\ne p\), \(q\nmid uv\), since a true pole is at least \(2p-1\). Suppose \(q\nmid S\). The original \(C\) is good, hence the potentially good \(A_{b^2}\) is good as well by detection of finite inertia on \(p\)-torsion. Over the residue field its coefficient can be taken to be a nonzero square: local rescaling to a good equation changes \(b^2\) by a sixth power. Set \(z=(u/v)^2\bmod q\). Rescaling \(x,y\) by \(v^2,v^3\) identifies the original reduction with
\[
             Y^2=X^3-3(z-1)^2X+2(z+1)(z-1)^2,\qquad z\ne0,1 .
\]
The traces on this equation and on \(A_{b^2}\) must agree as integers. They agree modulo \(p^h\), and their difference has absolute value at most \(4\sqrt q<p\). The following fixed table lists each possible trace, without multiplicities.

| \(q\) | the original curve for square \(z\ne0,1\) | the good square-coefficient CM curve |
|---|---|---|
| 7 | \(-3\) | \(-4,-1,5\) |
| 13 | \(-6,-5,1\) | \(-7,2,5\) |
| 37 | \(-11,-9,-6,-3,-2,1,2,3,5\) | \(-10,-1,11\) |

The rows are disjoint. The following finite point counts produce the table; only these three fixed auxiliary fields are used.

~~~javascript
function trace(q, a, b) {
  const squares = new Set();
  for (let x = 1; x < q; ++x) squares.add(x * x % q);
  let value = 0;
  for (let x = 0; x < q; ++x) {
    const f = ((x*x*x + a*x + b) % q + q) % q;
    if (f) value -= squares.has(f) ? 1 : -1;
  }
  return value;
}
for (const q of [7, 13, 37]) {
  const original = new Set(), marked = new Set();
  for (let x = 1; x < q; ++x) {
    const z = x*x % q;
    if (z !== 1) original.add(trace(q, -3*(z-1)**2, 2*(z+1)*(z-1)**2));
    marked.add(trace(q, 0, z));
  }
  const sorted = s => [...s].sort((x, y) => x-y);
  console.log(q, sorted(original), sorted(marked));
}
~~~

Already at \(q=13\) the role of the marked point is visible. The unmarked sextic-twist trace list is \(\{-7,-5,-2,2,5,7\}\), and \(z=4,10\) gives \(-5\) on the original curve. The rational three-torsion makes this trace impossible. At \(37\) the unmarked list is \(\{-11,-10,-1,1,10,11\}\), which also permits original traces excluded by the square-coefficient condition. The test at 7 already works with the unmarked list.

## Two poles passing their true depth-one congruences

Fix any prime \(p_0>37,\ p_0=11\bmod12\). Choose distinct arbitrarily large primes \(r,s\) such that
\[
 r=s=11\bmod12,\qquad r=s=-1\bmod p_0,\qquad
 (r/s)^{p_0}=2\bmod13 .
\]
These requirements are compatible: \(p_0\) is prime to 12, and both prescribed classes modulo 13 are units. Take \(u=r^{p_0},v=s^{p_0}\). The reduced denominator is \((uv)^2\), so \(J\) is nonintegral and non-CM. Both genuine poles are \(3\bmod4\), inert in \(M\), have valuation \(2p_0\), and pass their required Frobenius congruence at \(p_0\). Their orders allow no other exceptional prime above 37. The denominator sign \((3/uv)\) is positive. But \(13\nmid S\); in fact \(z=4\bmod13\) and the true trace is \(-5\). The theorem excludes \(p_0\). Thus all the curves in this family have full residual image at every prime above 37.

One can enforce \(r=s=-1\bmod p_0^3\), which gives \(v_{p_0}S\ge4\), so both individual tangent classes can vanish in the depth-one \(p_0\)-local quotient in this argument. One can also enforce \(7\cdot37\mid S\), and a separate prime \(\ell>17\) with \(v_\ell S=1\), by prescribing \(r/s\) modulo those primes and modulo \(\ell^2\). At another prime \(\ell'>p_0^2,\ \ell'=1\bmod12\), prescribe \(r/s\) to have reduction of order four and choose a lift with \(v_{\ell'}((r/s)^{2p_0}+1)=1\). This is possible by the nonzero derivative modulo \(\ell'\). Thus the \(1\bmod12\) part of the other contact can exceed \(p_0^2\), both reduced contact numerators can have a valuation two away from six, and the two split-pole congruences of the previous comparison are not needed for the trace contradiction.


For comparison with R2052, its auxiliary short equation uses \(k=J/(J-1728)=S^2/D^2\) and allows a quadratic twist of \(y^2=x^3-3kx-2k\). Here the two rational points fix the twist as its \((-D)\)-twist. The rational three-isogeny above changes only the CM target. The primitive-short-equation hypothesis in R2107 also differs. At an exceptional point the noncube condition for \(S\), away from six, in R2106 gives some \(\ell\ge5\) with \(3\nmid v_\ell S\). Then \(v_\ell J=2v_\ell S>0\) is not a multiple of three. A primitive integral short equation at \(\ell\) with positive \(j\)-valuation would have good reduction and \(v_\ell J=3v_\ell(c_4)\); its reduction is good because its linear coefficient is divisible by \(\ell\) and its constant coefficient is a unit. Thus that hypothesis cannot produce the comparison here.
