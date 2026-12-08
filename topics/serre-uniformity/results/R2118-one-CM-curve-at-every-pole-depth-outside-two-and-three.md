# R2118 — One CM comparison at every original pole depth for curves semistable outside two and three

Status: proved on the exact family stated below; this is not an absolute Serre-uniformity conclusion.


Let $E/\mathbf Q$ be non-CM, with invariant $J$. Suppose it has a single rational quadratic twist $E_0$ semistable at every prime $q\ge5$. No condition at $2,3$ or bound for the denominator is imposed. Equivalently, for $q\ge5$ the positive valuations of $J$ are divisible by three and the positive valuations of $J-1728$ by two. The sufficiency, including the global twist, follows from the contact computation in the [original level-972 comparison](./R2118-the-original-level-972-comparison-and-its-projective-class-group.md). Necessity follows from the identities $J=c_4^3/\Delta$ and $J-1728=c_6^2/\Delta$ in a good model and from the negative valuation at a multiplicative prime.

For each actual exceptional $p>37$ let $h_p$ be the highest integral nonsplit Cartan normalizer depth and put $m_p=\min_{v_q(J)<0}v_p(-v_q(J))$. If an exceptional prime exists, $J$ is nonintegral, $h_p=m_p$ for every such prime, and there is one rational CM curve $C$ such that
$$
       E_0[M_0]\simeq C[M_0],\qquad
       M_0=\prod_{p>37\ {\rm exceptional}}p^{m_p},                   \tag{1}
$$
as full linear $G_{\mathbf Q}$-modules. Undoing the initial twist makes this a statement for the specified $E$. Up to a quadratic twist supported at $2,3$ and rational isogeny of degree prime to $p>37$, the reference curves comprise the nine Eisenstein curves in the level-972 comparison, the four curves $y^2=x^3+u x$ for $u=-1,-2,3,6$, and
$$                   A_{-2}:\ y^2=x^3-4x^2+2x.                       \tag{2}$$

The actual Cartan field $K$ is the same at all exceptional primes. The following direct test uses only $J$. A pole at $5,7,11$ rules out every exceptional $p>37$. Otherwise form the following three propositions, interpreting reduction of $J$ in the residue field:
$$
  J\bmod 5\ne0,\qquad J\bmod7\ne1728,\qquad
  J\bmod11\notin\{0,1728\}.                                          \tag{3}
$$
**Exactly one** must hold. Its position identifies $K=\mathbf Q(i),\mathbf Q(\sqrt{-3}),\mathbf Q(\sqrt{-2})$, respectively. Of the $385$ triples of finite invariant residues, $8+12+9=29$ satisfy this test. The other $356$ force all residual images to be full at all primes above $37$ on the stated family. This counts residue triples, without a distribution hypothesis on the globally restricted invariants. The theorem includes $y^2=x^3+3b x-2a$ for all coprime integers $a,b$, allowing $2$ or $3$ to divide $a^2+b^3$. The [primitive-short comparison R2107](../results/R2107-one-rational-CM-curve-at-all-primitive-Cartan-depths.md) worked with relatively prime *actual short coefficients* and compared through $h_p$. Here common factors of those coefficients at $2,3$ are allowed, and (1) identifies the depth with the minimum of the pole valuations.

## 1. Choosing and checking the actual CM character

For brevity use $I=\mathbf Q(i)$, $M=\mathbf Q(\sqrt{-3})$ and $H=\mathbf Q(\sqrt{-2})$. A pole $q$ of $E_0$ satisfies $q\ne2,3,p$ and $q=\pm1\bmod p$ by the original Tate criterion. Thus $E_0$ is good at $p$ with supersingular reduction, and has potentially good reduction at $2,3$. Normalizer quotients are imaginary, unramified at $p$, at good primes away from $p$, and at the semistable poles. This leaves $I,M,H$ and $\mathbf Q(\sqrt{-6})$. The last is impossible by [the dyadic ramification theorem R2097](../results/R2097-the-ramified-dyadic-cartan-field-and-the-original-trace-zero-frobenius.md). In field $H$ the same theorem gives cyclic linear inertia of order four at $2$.

All three fields have class number one. Take the CM reference $y^2=x^3-x$ for $I$, $y^2=x^3+1$ for $M$, and (2) for $H$. The last has CM of discriminant $-8$ and conductor $256$. [R1766, §1](../results/R1766-seven-class-number-one-fields-effective-integral-j-exclusion-and-marked-depth.md). By the actual orientation of [R21, Theorem B](../results/R21-twelfth-power-signature-and-cm-twists.md) the original Cartan character $\lambda$ satisfies
$$
 \nu=\lambda/\psi,\qquad \nu^{12}=1,\qquad \nu^c=\nu^{-1},
$$
for one choice of the indicated CM character $\psi$. Both underlying induced representations have determinant the cyclotomic character. Consequently $\nu$ on ideles of $K$ is trivial on $\mathbf A_{\mathbf Q}^{\times}$, including each local rational multiplicative group, by transfer. The comparison is unramified outside $2,3$. At $p$ the two good supersingular representations have the same two fundamental inertia characters; the choice in R21 is the one giving equality since their ratio has order $p+1>12$. At an original multiplicative prime the residual Tate inertia is trivial. The reference has good reduction at all $q\ge5$ away from $p$.

**Gaussian field.** No $q\ge5$ has positive $v_q(J)$ prime to three. Thus [R1332, §§1–2](../results/R1332-original-Gaussian-cubic-difference-removal-and-variable-sign-witness.md) gives $\nu^4=1$. This is the established conductor-nine comparison at five; it applies to arbitrary rational $J$.

**Eisenstein field.** Write $\nu_4$ for the $2$-primary part of $\nu$. Suppose it has order four, so $\theta=\nu_4^2$ is nontrivial. Local units of the ramified $M_3$ have no cyclic quotient of order four: the residue units have order two and principal units are pro-three. Thus $\theta$ is unramified away from $2$. It is invariant under complex conjugation and extends to a rational quadratic character by specifying its value on actual complex conjugation. At primes away from $2,3$ this extension is unramified; at $3$ its possible inertia sign is killed by the unique choice between the extension and its product with $\chi_M$. Hence $\theta$ is the restriction to $M$ of one of $\chi_{-4},\chi_8,\chi_{-8}$, where the subscripts are fundamental discriminants. No nontrivial unramified rational quadratic character exists.

Now $\nu_4$ is trivial on $\mathbf Q_2^\times$. Evaluating its square on $\sqrt{-3}\in M_2$ gives one, because $(\sqrt{-3})^2=-3$ is rational. For a restricted rational character this value is its value on the norm $3$ in $\mathbf Q_2^\times$. The first two possible quadratic characters take value minus one at $3$ and the third takes value plus one. Therefore $\theta=\chi_{-8}|_{G_M}$. Seven splits in $M$ and $\chi_{-8}(7)=-1$. The residual multiplier at either prime over $7$ has its $2$-part a primitive fourth root, and its $3$-part is an actual Eisenstein unit. The Frobenius of the reference times that unit is an algebraic integer $z$ of norm $7$; write $z-\bar z=b\sqrt{-3}$. Then $b$ is one of $\pm1,\pm2,\pm3$. Indeed $4\cdot7=(z+\bar z)^2+3b^2$ and $b=0$ is impossible. Seven is good for $E_0$. Since the two Frobenius multipliers are a primitive fourth root and its inverse times conjugate cubic units, the integer trace $t=a_7(E_0)$ satisfies
$$                         t^2\equiv 3b^2\pmod p.$$
Here $|t|\le5$, so the difference is a nonzero integer of absolute value at most $27$. This rules out the order-four character at every $p>37$. We have shown $\nu^6=1$ without assuming the original dyadic projective inertia in advance.

**Field of discriminant $-8$.** Inertia over $\mathbf Q_2$ has order four and meets the Cartan in a group of order two, since $K$ is ramified at two. The CM reference character over $H$ has its finite inertia values away from $p$ in the global CM units $\{\pm1\}$ (type $(1,0)$ and class number one). At $3$ the field $H$ splits; the local units of $\mathbf Q_3$ have no cyclic quotient of order four. It follows that the square of the $2$-primary part of $\nu$ is unramified everywhere and hence trivial.

If the cubic part is nontrivial, it is supported at $3$: the unit group at the ramified $2$-adic place has no quotient of order three. At each of the two places over $3$ all units in $1+9\mathbf Z_3$ are cubes. Since $H$ has class number one, anticyclotomicity identifies the cubic ray quotient with a quotient of $(\mathbf Z/9)^\times/\{\pm1\}$ via the ratio of the two residues. A nontrivial cubic character must be faithful on this group of order three. At $11$, a generator $3+\sqrt{-2}$ has residues $3+4$ and $3-4$ modulo nine. Their ratio is $2\bmod9$, nontrivial modulo $\{\pm1\}$. Thus the Frobenius multiplier has a primitive cubic part. The two norm-eleven CM generators are $\pm(3\pm\sqrt{-2})$. Taking the trace after the primitive cubic multiplier gives
$$                    (a_{11}(E_0)\pm3)^2\equiv6\pmod p.$$
Since $|a_{11}|\le6$, the possible absolute differences $|k^2-6|$ for $0\le k\le9$ are $6,5,2,3,10,19,30,43,58,75$. The only possible prime divisor above $37$ is $43$, and $43$ splits in $H$. This contradicts the required inertness. Therefore $\nu^2=1$.

## 2. Rational twists and separating the three fields

In the three cases the remaining character takes values in the group of geometric automorphisms $\mu_w$ of the chosen CM curve, for $w=4,6,2$. Identifying the residual roots with their unique roots of unity of the same order, this character extends as a Kummer cocycle over $\mathbf Q$ by setting its value to one on complex conjugation: the action on both the residual character and $\mu_w$ is inversion. The class gives a rational twist of the reference; use the inverse Kummer class if required by the convention for the twisting isomorphism. The resulting representation and $E_0[p]$ are induced by the same character over $K$ and are absolutely irreducible. Thus they are linearly isomorphic over $\mathbf F_p$. At every $q\ge5$ the twist class is unramified there and $q\nmid w$, so its rational parameter has valuation divisible by $w$. One may take $\pm2^b3^c$ with $0\le b,c<w$.

Up to rational quadratic twist, the $M$ references are the nine in the [level-972 table](./R2118-the-original-level-972-comparison-and-its-projective-class-group.md) because their constants run over all $2$- and $3$-supported rational classes modulo cubes. For $I$, quadratic twisting multiplies the linear coefficient by a rational square. The sign is immaterial to the *projective list*: $y^2=x^3+u x$ and $y^2=x^3-4u x$ are rationally two-isogenous. This leaves $u=-1,-2,3,6$. For $H$ all twists are already quadratic.

For a split good prime $q$, a CM Frobenius is ordinary and has nonzero trace. Any group of automorphism twists above preserves this for the same $q$. At an inert good prime its trace is zero. At $5,7,11$ the Hasse interval allows comparison over the integers. Exactly one of the three primes splits in each of the three fields: it is $5$ for $I$, $7$ for $M$, and $11$ for $H$. Thus the three ordinary/supersingular answers determine one field for all exceptional primes. For the direct $J$ test (3), in characteristic $q$ the Hasse invariant of $y^2=x^3+A x+B$ is the coefficient of $x^{q-1}$ in $(x^3+A x+B)^{(q-1)/2}$. For $q=5,7,11$ these coefficients are $2A$, $3B$, $20AB$, respectively. Their zero sets give exactly the complements of the three displayed conditions.

In the field selected, a single rational isogeny class of the actual twist is fixed by the traces of $E_0$. For $I$ use the two ordinary primes $5,13$ and for $M$ use $7,13$. The kernels on $2,3$-supported twist parameters modulo $w$th powers are $\{1,-4\}$ and $\{1,-27\}$, as proved by the two residue computations of [R2107, §3](../results/R2107-one-rational-CM-curve-at-all-primitive-Cartan-depths.md). Those kernels are rational $2$- and $3$-isogenies. Equality modulo $p$ is equality of integer traces by $4\sqrt{13}<p$. For $H$ use $11,17$. The model (2) has traces $6,-6$, respectively; this also follows by direct point counts. The four quadratic twist classes modulo $\chi_H$ are represented by $1,-1,3,-3$. The values of $\chi_{-4}$ and $\chi_{12}$ at $11,17$ respectively give $(-1,+1)$ and $(+1,-1)$, which separate these classes. The self-twist by $\chi_H$ preserves the normalized CM eigensystem. This fixes a common $C$ as a full linear residual system for all exceptional primes at once.

## 3. Every pole depth, including the Gaussian and discriminant $-8$ systems

Fix an exceptional $p$ and one representative $A$ of its projective CM class in the list. By the preceding section we may twist $E_0$ quadratically at $2,3$ to match $A[p]$, using only rational isogenies of degree prime to $p$. The twisted curve $E_1$ is still semistable outside $2,3$ and good at $p$. Away from $p$ and the poles the conductor of $E_1$ equals its residual conductor and equals that of $A$: the finite inertia is prime to $p$ and its conductor is unchanged on reduction. The poles are residual-unramified, and $A$ has good reduction there. The minimal flat $R=\mathbf T$ therefore has its characteristic-zero systems at the exact level $N(A)$, on undoing the conductor-minimizing Dirichlet twist as in [the original integral level-lowering theorem](../results/R2118-one-lower-elliptic-curve-for-the-original-finite-representations.md). Every $E_1[p^n]$ with $n\le m_p$ satisfies the minimal local conditions.

For the nine $M$ models and the Gaussian model $u=3$ the rank-one assertion $R=\mathcal O$ is proved in the original level-972 comparison (the latter uses the full level-288 spectrum). At $u=-1$ the exact level is $32$ and the newspace has dimension one. At $u=-2,6$ the levels are $256,2304$ respectively. The $2$-adic valuation of the displayed short discriminant for these two curves is $9$: $a_6=0$ and $v_2(b_8)=2$ in the integral model at its singular point $(0,0)$ give type III and conductor exponent eight by Tate's algorithm and Ogg's formula. For $u=6$ at three the same type has discriminant valuation three and conductor exponent two. Model (2) has exact level $256$ by R1766. The following are fixed characteristic-zero certificates, with no run over exceptional primes.

* Level $256$ has four rational systems with $(a_3,a_5)$ equal to $(-2,0),(0,-4),(0,4),(2,0)$, and one quadratic system with $a_5=0$, $a_3^2=8$. The last equality follows as well from the displayed $a_9=5$ and the Hecke recursion. The curve with $u=-2$ has $(0,-4)$, and (2) has $(2,0)$, by point count. Each is isolated modulo every $p>37$ in this entire spectrum. [Newspace 256.2.a, decomposition](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/256/2/a/).
* At level $2304$ the target $u=6$ has $(a_5,a_7,a_{11},a_{13},a_{17},a_{19})=(2,0,0,4,8,0)$. The exact newspace has $16$ rational, $9$ quadratic, and $1$ quartic orbit. Among the rational orbits with $a_5=2$ the labels are l,m,n,o; l and o have $a_7=\mp2$, m has $a_{13}=-4$, and n is the target. The other rational orbits already differ at $5$. For the nine quadratic orbits q,r,s,t,u,v,w,x,y the successive separating prime and rational coefficient are $(7,-2),(11,-4),(19,-4),(5,0),(19,4),(19,-8),(19,8),(11,4),(7,2)$. Each entry applies to both embeddings. The quartic orbit z has CM by $\mathbf Q(\sqrt{-6})$, so $a_{17}=0$ since $17$ is inert in that field. Thus n is the only possible embedded system at every $p>37$. [Newspace 2304.2.a, all 26 rows](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/2304/2/a/).

Here is a reproducible characteristic-zero check of both isolation statements with PARI/GP. A nonzero gcd only constrains a possible common congruence; the trace comparisons above also make explicit why none admits $p>37$. A zero gcd must give the rational target itself, as checked through the actual Sturm bound.
   
~~~gp
isolate(N,E,Q) = {
  my(S=mfinit([N,2],0),F=mfeigenbasis(S),b=mfsturm(S),nz=0);
  for(i=1,#F,
    my(c=mfcoefs(F[i],b),h=mfparams(F[i])[4],g=0);
    for(j=1,#Q,
      my(q=Q[j],z=c[q+1]-ellap(E,q));
      g=gcd(g,abs(polresultant(h,lift(z),'y)))
    );
    if(g, if(g>1, if(vecmax(factor(g)[,1])>37,error("large congruence"))),
      if(poldegree(h)!=1 || Vec(c)[2..b+1]!=ellan(E,b),error("target"));
      nz++
    )
  );
  if(nz!=1,error("wrong number of targets"))
};
~~~

Use levels and models $(256,[0,0,0,-2,0])$, $(256,[0,-4,0,2,0])$, and $(2304,[0,0,0,6,0])$ with GP's elliptic-model input passed to ellinit. Take $Q=[3,5]$ at 256 and $[5,7,11,13,17,19]$ at 2304.

We now have exactly one embedded rational system in every relevant minimal localized Hecke algebra. It is reduced and faithful over $\mathcal O$ and contains its scalar subring; the coefficient of every generator belongs to $\mathcal O$. Hence $R=\mathcal O$. Equality of the traces at the actual point $E_1[p^n]$ and residual absolute irreducibility give $E_1[p^n]\simeq A[p^n]$. Undo the twists and use the common representative of §2. CM gives $h_p\ge m_p$; the true local Tate obstruction gives $h_p\le m_p$. An empty pole set would contradict the open image theorem as $n$ increases. This proves (1). The original Tate splitting sign $\epsilon_q$ on $E_0$ then gives $M_0^2\mid q+1-\epsilon_q a_q(C)$ at every pole splitting in the common $K$, and $M_0\mid q+1$ at every inert pole.

Finally, for every one of the fourteen projective reference models and for each $p>37$ inert in its CM field, the anti-Cartan plane $V$ has zero multiplicity in $\operatorname{Cl}(\mathbf Q(\mathbf P A[p]))/p$ and in its $p$-torsion. Apply the full minimal tangent argument of the [level-972 class-group theorem](./R2118-the-original-level-972-comparison-and-its-projective-class-group.md), using the last two fixed spectra for the additional fields. The class-field problem for prescribed shallow-pole maps in this component has the single ordinary-unit condition and a unique extension. These conclusions allow arbitrary pole depth, size and number, while the positive contact divisibilities in the opening paragraph remain assumptions.

## 4. Square and cube denominators

In this section, “square” and “cube” refer to the positive reduced denominator of $J$. They include all its prime factors and multiplicities. Suppose there is an exceptional $p>37$ and use the **same** $C$ as in (1). Then
$$
\begin{array}{c|c|c}
\operatorname{den}(J)&K&\text{simultaneous linear comparison}\\ \hline
\text{square}&M&E_0[2M_0]\simeq C[2M_0]\\
\text{cube}&I&E_0[3M_0]\simeq C[3M_0].
\end{array}                                                           \tag{4}
$$
In the first row the common two-division field is nonabelian and its quadratic subfield is $M$. In the second row the images acting on the four three-isogeny kernels are conjugate in $\operatorname{PGL}_2(\mathbf F_3)$, with the two possible quartic point fields given below. In particular every non-CM input in the opening family with **sixth-power denominator** is surjective at every $p>37$. This conclusion permits arbitrary support and size of that denominator and arbitrary behavior at $2,3$.

Here are the finite verifications. The complete field counts are stated in Jones–Roberts, *Sextic number fields with discriminant $(-1)^j2^a3^b$*, §1.2 (1999, p. 143), and in *A database of number fields*, §4 (2014, pp. 599–600); the two cumulative polynomial files include fields omitting one of the two ramified primes. There are $8+1$ cubic fields with Galois group $S_3,C_3$ and $22+1+28+4+7=62$ transitive quartic fields. Use the primes in increasing order
$$                   5,\ 7,\ 11,\ 13,\ 17,\ 19,\ 23,\ 29,\ 31,\ 37.   $$
A bit is one when the displayed polynomial has no root in the indicated residue field. Good reduction of both elliptic curves at all these primes follows from the Tate criterion, since all the primes are less than $p-1$. For each such prime, the congruence modulo $p$ gives an exact integer trace equality by the Hasse bound $4\sqrt{37}<37$. [Jones–Roberts, doi:10.1112/S1461157014000424](https://doi.org/10.1112/S1461157014000424); [original cubic polynomials](https://hobbes.la.asu.edu/Number_Fields/low-cum/low2-3c.gp); [original quartic polynomials](https://hobbes.la.asu.edu/Number_Fields/quartic-cum/quart2-3c.gp).

If the denominator is square, $E_0[2]$ is unramified away from $2,3$: at a pole $q\ge5$ the semistable Tate inertia on the two-torsion is zero because the pole order is even. The actual curve has no rational cyclic two-isogeny by Lemos's theorem, so its three nonzero two-torsion points form a transitive orbit. The possible cubic point fields and their ten bits are as follows.

| Cubic polynomial | Bits |
|---|---|
| $x^3+3x-2$ | 1110000010 |
| $x^3-2$ | 0101010001 |
| $x^3-3$ | 0101010011 |
| $x^3-12$ | 0100000011 |
| $x^3-6$ | 0001010010 |
| $x^3-3x-10$ | 0010110000 |
| $x^3-3x-4$ | 1001100101 |
| $x^3-3x+1$ | 1111001110 |
| $x^3-9x-6$ | 1000011100 |

For cubics these bits distinguish the $3$-cycle and are precisely the parity of the true Frobenius trace. The two possible fields $I,H$ have references with a rational two-torsion point, including every rational quadratic twist. The model (2) and all four Gaussian representatives exhibit the point $(0,0)$. A rational two-isogeny has a rational dual kernel as well. All their trace parities vanish, whereas every row has a one. Hence $K=M$. If $C[2]$ were reducible the same argument would apply. Otherwise its cubic point field has a row, and the exact traces force the same bits as for $E_0$. All nine vectors are distinct. An isomorphism between these cubic fields gives a Galois-equivariant bijection between the three nonzero vectors, hence an isomorphism of the actual two-dimensional modules since $\operatorname{GL}_2(\mathbf F_2)=S_3$. The cubic fields of the Mordell references have quadratic resolvent $M$, as seen from $x^3=-b$. This proves the first line of (4).

For a cube denominator the same Tate calculation gives an unramified three-torsion representation away from $2,3$. The action on its four lines must be transitive: an orbit of size one is a rational isogeny, and an orbit of size two puts the image in a split Cartan normalizer. Either would imply surjectivity at the given $p$ by the two theorems of Lemos. The stabilizer of a selected line gives the quartic point field; the sign on the four lines is the determinant in $\mathbf F_3^\times$, so the field discriminant has square class $-3$. In the Jones–Roberts list of 62 exactly eight polynomials have this discriminant class. For these eight, direct calculation gives:

| Quartic polynomial | Bits |
|---|---|
| $x^4+2x^3+2x+1$ | 1101110110 |
| $x^4-3$ | 1100110111 |
| $x^4+2x^3+6x+3$ | 1110101001 |
| $x^4+4x-6$ | 1010101010 |
| $x^4+2x^3-3x^2+2x+7$ | 1000101000 |
| $x^4-2x^3-4x+2$ | 1010000100 |
| $x^4-6x^2-4x+15$ | 0011011100 |
| $x^4-6x^2-4x+6$ | 0010101100 |

The source polynomials used in both tables have polynomial discriminant supported at $2,3$ in the selected rows; alternatively primality of the polynomial discriminant at each bit can be checked directly. This ensures the factorization type reads the actual unramified permutation. The calculation is reproducible with the two raw vectors above in PARI/GP, filtering by degree and, for the quartics, by $\operatorname{core}(\operatorname{poldisc}(f))=-3$. Each retained bit tests whether $\operatorname{polrootsmod}(f,q)$ is empty. [Lemos, rational cyclic isogenies, Theorem 1.1](https://arxiv.org/abs/1702.01985); [Lemos, split Cartan normalizers, Theorem 1.4](https://arxiv.org/abs/1808.03110).

For every quartic row there is a one at $5$ or $11$. Both primes have determinant $-1$ on three-torsion. For this determinant, the absence of a rational eigenline is equivalent to trace nonzero in $\mathbf F_3$, by the quadratic discriminant. A Mordell reference over $M$ has trace zero at both. For the CM field $H$ the prime three splits, so the full three-torsion of its reference is contained in a split Cartan normalizer at three. Any element of that normalizer with determinant $-1$ has a rational eigenline: an antidiagonal element then has off-diagonal product $1$ and two eigenvalues $\pm1$. Thus neither $M$ nor $H$ can occur in the cube case.

For $K=I$ the three-division polynomial of $y^2=x^3+ux$ is
$$                        3x^4+6ux^2-u^2.$$
The no-root vectors are $1101110110$ for $u=-1,3$ and $1100110111$ for $u=-2,6$. Quadratic twisting and rational two-isogenies do not change the projective three-torsion. At a given determinant, an eigenline over $\mathbf F_3$ is equivalent to the discriminant of the characteristic polynomial being zero or a square. Consequently the exact trace equalities identify the row of $E_0$ uniquely with that of $C$: the first two rows are the only possibilities. This gives an actual conjugacy on the projective three-torsion, since $\operatorname{PGL}_2(\mathbf F_3)=S_4$. Lift the conjugating matrix. The resulting two **linear** representations differ by a quadratic character $\chi$, unramified outside $2,3$ because both linear representations are unramified at every other finite prime. For every quartic or quadratic twist of the Gaussian reference unramified at $5,17$, the trace is nonzero modulo three at both primes: the coordinate pairs of a norm-five generator are $1,2$ up to signs and interchange, and those for norm seventeen are $1,4$. The exact traces force $\chi(5)=\chi(17)=1$. On the square classes $2,3$ the corresponding signs are $(-1,-1)$ and $(+1,-1)$, while $-1$ is a square at both. Thus $\chi$ is trivial or the Gaussian quadratic character. The latter is a genuine linear self-twist of $C[3]$ via the induced CM representation (three is inert in $I$). This proves the second line of (4). The direct products with $M_0$ now follow by the Chinese remainder theorem and undoing the common initial twist preserves both linear identifications.


## 5. Provenance, verification, and the remaining quantifiers

The source argument is [the complete note at immutable commit 73a186bf556217682c3c3f888e13f1ac50008d1e](https://github.com/Rogerhu12/math-research-public/blob/73a186bf556217682c3c3f888e13f1ac50008d1e/topics/serre-uniformity/notes/2026-12-08-one-cm-comparison-at-every-pole-depth-for-curves-semistable-away-from-six.md), blob `b0df600db5d833fb6ee8f0d750734473894d915d`. The main session read the complete argument and checked the fixed characteristic-zero spectra at levels 256 and 2304 against all five and all twenty-six LMFDB orbits, respectively. The modular-form table comparison uses every embedding of each coefficient field; a small rational coefficient different from the target separates every embedding at once, and the one quadratic norm at level 256 has no prime factor above 37. The newspace dimensions are 6 and 38. The displayed GP routine is a reproducibility certificate, not a claim of a fresh PARI execution in the unavailable terminal.

For the degree-three and degree-four field step, the main session checked the completeness statement in the primary census and independently evaluated all nine cubic rows and all sixty-two quartic polynomials by exact integer arithmetic. In the latter list it computed the polynomial discriminants, retained exactly the eight of square class $-3$, and checked the ten no-root bits and separability at every test prime. Thus the field step uses a complete bounded-degree classification with actual unramified Frobenius elements, not a search among a preferred subset of fields. The [1999 authors' manuscript, §1.2](https://static1.squarespace.com/static/577da80de3df288b496f8cf7/t/57846a099f74567650e1a99d/1468295690020/sextics23.pdf) gives the precise counts $8+1$ and $22+1+28+4+7$. The 2014 source is cited to §4 rather than to the unrelated Table C.

The common CM curve in (1) is chosen from the true low-prime traces of the specified $E_0$. It is independent of both the exceptional prime and its depth. The deformation argument identifies the original $E_0[p^n]$ for every $n\le m_p$, rather than merely constructing one CM lift of its residual representation. The quadratic twist is common and is undone on both sides. The split-pole divisibility uses the sign of the actual Tate quotient. The square- and cube-denominator arguments start from the actual two- or three-torsion field and use exact trace measurements already supplied by the original exceptional $p$.

The family restriction is exactly that one quadratic twist is semistable outside two and three, equivalently the two positive-contact divisibilities stated at the start. The theorem does not impose an artificial bound on the number, sizes, or orders of the poles. It also does not remove the positive-contact restriction for all rational $J$, or exclude an exceptional prime on every nonsixth-power denominator in this family. Those unresolved original inputs remain in `open.md` and `GAPS.md`.
