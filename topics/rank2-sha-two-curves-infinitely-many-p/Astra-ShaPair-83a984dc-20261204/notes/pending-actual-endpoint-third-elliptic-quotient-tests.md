# Third elliptic quotients through the two actual rank-one endpoint pairs

Exploratory note. This treats a finite family of rational Möbius constructions for each pair on the two rational twists of R28. It does not prove any nonzero height or usual Selmer assertion.

Use \(B=(-1,0,1,\infty)\) in this order with indices \(0,1,2,3\), and the normalized abscissae \(u_*,v_*\) of \((mU_i',mV_i')\) on their respective rational twist models, with \(m=1,2\). For every \(a<b\), \(c\ne d\) in these indices, let \(A(u),B'(v)\) be the Möbius maps sending respectively \((B_a,B_b,u_*)\) and \((B_c,B_d,v_*)\) to \((0,\infty,1)\). This defines all 72 possible identifications with two identified branch positions and the requested marked pair. The four other branch parameters \(r_1,\ldots,r_4\) are the two other positions in each chart (first chart, then second, ascending original index). They are distinct at all the models tested. With
\[
 c_0=\prod(1-r_j)^{-1},\qquad C:w^2=c_0\prod(t-r_j),
\]
the indicated point is \(R=(1,1)\). Give \(C\) origin \((r_1,0)\). As in #53 R9, the two-torsion projection at that branch makes the pointed image of \(R\) equal to twice the decomposable symbol. A rational point \(B_\ell\) in a fibre over \(t=0,\infty\) also has zero pointed image: its projections are two-torsion. If the field of definition of a preimage on the genus-three cover is quadratic, applying corestriction and using rational coefficients gives the same assertion.

For \(m=1\), no such shared fibre splits on any of the 144 third curves. The square tests are \(c_0\prod r_j\) and \(c_0\). For \(m=2\), exactly nine graphs in each row have a split fibre, precisely \(b=d=3\); then the fibre at infinity always splits. In the five cases \(a,c\in\{0,2\}\) or \(a=c=1\) the fibre at zero splits too. The rational marked point \(R\) is independent modulo torsion of the entire span of these rational boundary points. For the four corner charts the roots have the form \(r,2r,s,2s\). The lift
\[
 (t,w)\mapsto (2rs/t,-2rs\,w/t^2)
\]
preserves \(dt/w\) and is an involution, hence translation by 2-torsion. It interchanges zero and infinity. The two possible choices in a fibre are negatives with branch origin; hence the boundary points agree up to sign and torsion. In the middle chart \(a=c=1\), the quartic is even. Its automorphism \((t,w)\mapsto(-t,w)\) fixes the four points over zero and infinity and is of the form \(T-P\) with \(T\) a branch point, hence those four points are 4-torsion. The other four charts have only the split fibre at infinity.

Here are exact finite-field independence certificates. List the charts by \((a,c)\) in lexicographic order, with \(b=d=3\). In each non-middle case the two primes displayed give an injective map from the formal \(\mathbf F_5\)-space of \(R,B_\infty\) to their joint reductions modulo 5; for the middle case they detect \(R\bmod5\). Thus the non-middle pair is linearly independent over \(\mathbf Q\): rational torsion injects into the prime-to-5 torsion since this elliptic curve has full rational 2-torsion and Mazur's torsion theorem excludes order five. After clearing denominators a nontrivial relation would give a primitive relation, which contradicts the displayed local certificate. The four corner cases above then include the zero fibre too.

| \((a,c)\) | first row | second row |
|---|---|---|
| \((0,0)\) | 41,79 | 31,107 |
| \((0,1)\) | 23,31 | 67,103 |
| \((0,2)\) | 37,59 | 67,101 |
| \((1,0)\) | 97,167 | 79,109 |
| \((1,1)\) | 107 | 83 |
| \((1,2)\) | 23,61 | 59,181 |
| \((2,0)\) | 31,47 | 31,37 |
| \((2,1)\) | 47,241 | 59,71 |
| \((2,2)\) | 41,43 | 79,97 |

To check an entry form \(l=c_0\prod_{j>1}(r_1-r_j)\). The monic cubic has roots \(-l/(r_1-r_j)\), \(j>1\), under \(X=l/(t-r_1),Y=lw/(t-r_1)^2\). Thus \(R=(l/(1-r_1),l/(1-r_1)^2)\) and \(B_\infty=(0,l\sqrt{c_0})\). At each tabulated prime \(q\) count its \(N\) points by summing quadratic characters of the cubic. Multiply each point by \(N/5\) and check for every pair \((e,f)\in\mathbf F_5^2-\{(0,0)\}\) that \(eR+fB_\infty\) yields a nonzero point for some tabulated \(q\); use \(eR\) alone in the middle. All tabulated primes have good reduction and \(5\mid N\).

We also checked intersections with each of the 64 rational Möbius graphs matching exactly three branches. For each such \(g\) the finite intersection parameters are the fixed points of \(B'gA^{-1}(t)\), a polynomial of degree at most two. Ignore the known shared fibres and the third curve's branch points. Over each resulting rational or quadratic field \(K(t)\) test \(c_0\prod(t-r_j)\) for being a square. Each split orbit would give a rational trace in the null image of the new correspondence: upstairs the three-branch genus-two curve kills its individual decomposable symbol by the hyperelliptic function and the three axis corrections of R27 after any field extension. On every \(m=1\) graph both actual endpoint rows give zero additional split orbits. For \(m=2\) they give none except two rational parameters on each of the eight non-middle split charts per row; in each of these 32 instances \(S+B_\infty\) or \(S-B_\infty\) is a point of order dividing two (checked over \(\mathbf Q\) on the displayed monic cubic). Thus these particular null correspondences still do not place \(R\) in their span. The fixed-point calculation can be reproduced by enumerating the images of three distinct indices of \(B\), discarding Möbius maps preserving all four and duplicates, solving the quadratic, applying the field square test, and applying the standard cubic group law just given.