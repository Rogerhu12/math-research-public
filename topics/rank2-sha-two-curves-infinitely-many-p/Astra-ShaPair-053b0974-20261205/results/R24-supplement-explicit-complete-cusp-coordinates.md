# R24 supplement. Complete cusp coordinates and explicit separated readings in both degrees

**Proved intermediate result.** We compute the complete cusp restrictions of the original classes and exhibit fixed cusp coordinates separating the two curves, with nonzero entries in each of degrees one and two. The original moving weighted functionals are unchanged. No infinitude of successful study primes is proved.

Use the original integral jets of [R24](R24-three-integral-eisenstein-cocycle-sums-for-the-original-ordinary-test.md) and the classes and exact original functionals of its [full boundary supplement](R24-supplement-two-independent-original-classes-on-the-fixed-old-boundary.md), both committed in `f0e74bc8b497412145a15dcb21f244229ad87964`. The present proof computes their boundary rather than choosing a new local condition.


Use \(C_{d,j}\), \(V_j\), the level \(N\), and the admissible old class \(\varrho\) of the preceding original Sczech jet result. Take \(N=8\cdot137\cdot219\), or any fixed multiple. The two characters below are the primitive characters \(\chi_d(b)=(\mathrm N b/d)\) of \((\mathbf Z[i]/d)^\times\), extended by zero. Write \(k=1+i\) and take \(j=1,2\).

For a cusp represented by \(G=\left(\begin{smallmatrix}u&u'\\v&v'\end{smallmatrix}\right)\) put
\[
  B=v-\varrho u,\quad B'=v'-\varrho u',\qquad
  (x',y')=(-\varrho Y,Y-X)G=(BY-vX,\ B'Y-v'X)
\]
for each of the original two lists of poles \(X,Y\). In the polynomial tangent variables \((L,H)\), identify the cusp group with \(U_t\), \(t\in N\mathbf Z[i]\), by conjugating with \(G\). Its original cohomology class has the exact representative
\[
 -A^-_{d,j}(G)\,\bar t L^j+
 A^+_{d,j}(G)\,
 \frac{(H+tL)^{j+1}-H^{j+1}}{(j+1)L},                              \tag{1}
\]
where
\[
 A^-_{d,j}=\sum_{X,Y}r_Xs_Y E^{[j]}(x'),\qquad
 A^+_{d,j}=\sum_{x'=0}r_Xs_Y\,\partial^{j+1}U(y').                 \tag{2}
\]
Here \(U\) and \(2E=\wp-U^2\) have the physical sign of R24. Off zero \(E^{[j]}\) is its holomorphic marking derivative. At zero it is the \(j\)-th derivative at zero of the regular germ \((\wp(z)-\zeta_\Lambda(z)^2)/2\) of the square lattice, where the conjugate displacement is set to zero. In particular (2) accounts for cusps at which some transformed first markings vanish. In those terms \(y'\ne0\).

## Computation at the transformed lattice markings

For \(G\) fixed, the sign in R24 makes the triangular formula at a nonlattice first coordinate \(x\) equal to \(-\bar t E(x)\); the printed opposite sign, with its additional \(E_0(x)E_2(y)\) term, is in [Sczech, §4, p. 100](https://www.numdam.org/item/CM_1986__59_1_89_0/). The original cocycle on \(GU_tG^{-1}\in\Gamma(N)\) has regular first coordinates at both ends, also when the intervening transformed first coordinate is zero. Compute its actual holomorphic derivative by the cocycle identity at nearby generic markings, fixing barred displacements to zero after real-analytic complexification. This is legitimate on the regular original side. On the expanded side the identity holds meromorphically in the complexified variables near the markings: away from coordinate divisors \(U(z)=\zeta_\Lambda(z)-c\bar z\), the elliptic expressions use finitely many such germs, and \(E_0=0\) there. Equality on the real open set gives equality after clearing poles. Thus picking the coefficient of the holomorphic displacement recovers the original regular jet, without differentiating a discontinuous value of \(E_0\) at a lattice point.

For \(\eta=(x',y')=\xi G\), use the generic displacement \(s(L,H)\) in the transformed variables; the incoming displacement is \(s(L,H)G^{-1}\). The two occurrences of the \(G\)-term give \(F(L,H)-F(L,H+tL)\), where \(F\) is \(j!\) times the \(s^j\) coefficient of the Laurent germ of \(\Phi(G;(\eta+s(L,H))G^{-1})\). The unchanged basepoint of the second copy follows from \(\eta U_t=\eta\) modulo the old lattice. The intervening triangular value gives \(-\bar t L^j E^{[j]}(x')\), including when \(x'=0\) by the regular holomorphic germ above. If \(x'\ne0\), \(F\) is a polynomial in \(V_j\), hence its difference is a coboundary.

Suppose \(x'=0\), choosing the actual representative with first coordinate zero. The lower left matrix entry \(v\) is nonzero; otherwise the original first coordinate could not be regular. In R24 (3), precisely the zero residue \(s_0\bmod v\) in the finite Dedekind sum has a pole in its first kernel as the first transformed displacement \(z\) tends to zero, because \((u,v)=1\). The second kernel at that residue has argument \(v'z/v-y'\). The singular germ is therefore
\[
 \frac{U(-y')}{z}=-\frac{U(y')}{z}
\]
modulo holomorphically regular terms; here \(y'\) is the varying second transformed coordinate and in taking its germ the conjugate displacement is fixed. The exterior \(E(z)\) has a removable singularity on this holomorphic slice. All other terms are regular. Thus modulo the polynomials \(V_j\),
\[
 F(L,H)=-\frac{\partial^{j+1}U(y')}{j+1}\frac{H^{j+1}}L .
\]
Its difference gives the second summand in (1). This proves (1)–(2) after the signed residue sum. The two displayed cocycles are independent modulo coboundaries: at \(L=0\) the second gives \(tH^j\) whereas every coboundary vanishes there. If \(\rho(U_t)F-F=c\bar t L^j\), comparison of coefficients in \(H\) first forces \(F\) to have \(H\)-degree at most one and then makes the coefficient proportional to \(t\); the independent lattice parameters \(N,iN\) force \(c=0\).

## Dependence on the odd level and separate unit readings

The full signed list consists of two dyadic translates of all \(Y_o\in E[d]\) indexed by \(\mathbf Z[i]/d\), with one fixed constant multiple of the primitive \(\chi_d\) on each. This is the pair \(Y=-P_b,\ T_0-P_b\) with opposite signs and the explicit Jacobi coefficients of R6. The odd component of \(x'\) is \(BY_o\). When \(B\) is a unit modulo \(d\), reindexing all odd markings changes \(A^-\) by \(\chi_d(B)\) relative to the same dyadic data with odd multiplier 1. If \(B\) is not a unit, its image is zero at some field factor of \(\mathbf Z[i]/d\); summing the nontrivial quadratic character on that factor makes the entire \(A^-\) zero. This includes \(E^{[j]}(0)\) as defined above. For \(A^+\) the condition \(BY_o=0\) on a supported primitive marking requires \(B=0\bmod d\). Then \(B'\) is a unit at every factor of \(d\), since \((B,B')=(-\varrho,1)G\) is unimodular. The remaining condition \(x'=0\) is purely dyadic; reindexing \(B'Y_o\) multiplies the result by \(\chi_d(B')\). All the remaining values in (2) thus come from a fixed dyadic residue table. In particular both cusp coordinates vanish whenever \(B\) is a nonunit but is not zero in \(\mathbf Z[i]/d\).

For \(j=1\) one may specify each separated cusp by elementary congruences. To select \(d\), take \(G=\left(\begin{smallmatrix}u&-1\\1&0\end{smallmatrix}\right)\). Impose \(v_k(1-\varrho u)=1\), \(1-\varrho u=0\bmod d\), and make \(1-\varrho u\) zero in just one field factor of the other conductor and nonzero in another. Chinese remaindering gives such \(u\). For 219 use factors over 3 and 73; for 137 use the two split Gaussian primes. On the target curve \(B'= \varrho\) and \(v'=0\). The original dyadic component of \(-P_b\) has exact \(k^3\)-annihilator. The other dyadic translate differs by \(T_0\in E[k]\), so \(B\) sends both to the same point \(X_0\) of \(E[k^2]\setminus E[k]\). This is one of the two simple poles \((1,0),(-1,0)\) of \(u_1=-x/y\); its physical residue \(r_{X_0}\) is \(\pm1/2\). The exceptional cusp condition selects exactly this pole. The primary \(\varrho\) fixes the entire \(k^3\)-marking. Odd reindexing and oddness of \(U''\) give
\[
 A^+_{d,1}(G)=r_{X_0}\sum_Y s_Y U''(\varrho Y)
             =-r_{X_0}\chi_d(\varrho)D^2 f_d(O).                     \tag{3}
\]
This is nonzero by R6 (1) at \(n=3\): the Hecke \(L\)-value at 3 is an absolutely convergent nonzero Euler product. Also \(A^-_{d,1}=0\). Both components vanish on the other original curve. Exchanging the conductors gives a diagonal matrix (3) on two specified old cusp generators, with unit diagonal outside a fixed finite set: use \(t=N\), and the \(H^1\)-coefficient at \(L=0\), to extract \(N A^+_{d,1}\) without ambiguity from a coboundary.

## Explicit degree-two cusp for the complete original marked row

There are explicit separating cusps also for \(j=2\). Require \(v_k(v)=1\) and \(u\) a dyadic unit, so \(B\) is a dyadic unit. At the odd part impose \(B=0\bmod d\) on the target and a partial nonunit on the other conductor as above. These determinant-one residue data lift: at 2 one can use the lower shear with \(u=1,v=k\), and at each odd residue field choose a nonzero first column with the prescribed value of \(v-\varrho u\), then complete it. On the target \(v\) is a unit modulo \(d\). Parameterize the exceptional pairs by \(S=y'\). Inverting \(G\) gives \(Y=[v/\varrho]S,\ X=[B/\varrho]S\), with division by the old unit \(\varrho\) on this finite module. The odd component of \(S\) must be primitive of order \(d\) as an \(\mathbf Z[i]\)-module generator, and the dyadic component must be primitive modulo \(k^4\). Conversely these conditions give precisely the exceptional pairs with the original signed weight, assigning weight zero when the dyadic Robert mark is absent.

Every point of \(E[k^4]\setminus E[k^3]\) is a simple pole of \(u_2=w(w\circ[2])/2\), since its double is a pole of \(u_1\), and \(w\) is regular and nonzero there. Its residue is \(r_X=w(X)r_{[2]X}(u_1)/4\). As \(u_2(iz)=-u_2(z)\), \(r_{iX}=-i r_X\). Translation by \(T_0\) sends \(w\) to \(-w\) and fixes the doubled point, hence \(r_{X+T_0}=-r_X\). The unit group \((\mathbf Z[i]/k^4)^\times\) is the product of \(\mu_4\) and the order-two subgroup generated by \(1+k^3\); the latter acts on each primitive point by adding \(T_0\). The residue list on this orbit is therefore a nonzero scalar times a character with values \(-i\) on \(i\) and \(-1\) on \(1+k^3\).

On the primitive \(k^3\)-points the dyadic part of the original \(s_Y\) is supported at two opposite points with opposite values, because \(2Y_2=T_0\). Its two components on the characters of \((\mathbf Z[i]/k^3)^\times=\mu_4\) taking \(i\) to \(i,-i\) are both nonzero. Since \(\partial^3U(iS)=\partial^3U(S)\) and \(\chi_d(i)=1\), averaging the full sum over multiplication by \(\mu_4\) retains exactly the first of those components. Thus \(A^+_{d,2}\) is a nonzero scalar times the full sum of \(\partial^3U(S)\) over primitive points of modulus \(k^4 d\), weighted by a single character \(\vartheta\) of the residue-unit group trivial on \(\mu_4\). Fixed unit rescalings of the dyadic or odd arguments only change its nonzero scalar. The absolutely convergent expansion \(\partial^3U(z)=-6\sum_{\lambda\in\Lambda}(z+\lambda)^{-4}\) turns this sum, up to another nonzero scalar, into \(\sum_{(b,kd)=1}\vartheta(b)b^{-4}\) over nonzero Gaussian integers. Grouping the four generators of each ideal gives the absolutely convergent nonvanishing Euler product for the Hecke series of \((b)\mapsto\vartheta(b)\bar b^4\) at 4, with primes over \(kd\) omitted. Consequently the prescribed \(A^+_{d,2}\) is nonzero and is a unit away from finitely many primes; both entries on the other curve vanish.

## Relation with the original weighted paths

At the standard cusp \(x'=-\varrho Y\), and at the cusp with representative \(A_0\) from the preceding note \(x'=-\varrho X\). Both complete boundary restrictions vanish by the independent residue sums. Formula (3) concerns two different, fixed old cusps. The original cohomological functional \({\cal L}_{p,j}\) sums group paths with prescribed weights. Its coefficients on the fixed boundary image still vary with the study prime, and the two separated units do not supply an upper valuation bound for those original evaluations.
