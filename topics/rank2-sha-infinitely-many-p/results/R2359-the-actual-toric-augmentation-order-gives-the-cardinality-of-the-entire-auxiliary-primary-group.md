# R2359 — The actual toric augmentation order gives the cardinality of the entire auxiliary primary group

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-actual-toric-augmentation-order-gives-the-cardinality-of-the-entire-auxiliary-primary-group.md)。以下保留全部证明正文。

# The actual toric augmentation order gives the cardinality of the entire auxiliary primary group

Let $E=E_{225}:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$. Use the pairs of primes $r,p$ and the auxiliary abelian variety $B/\mathbf Q$ of dimension $r-1$ from [the finite polarization kernel](../notes/2026-12-12-the-full-original-prime-selmer-group-as-the-polarization-kernel-on-a-finite-usual-tate-shafarevich-group-at-density-one-primes.md). In particular $r\sim R$, $p\sim R^A$ with fixed $32/17<A<2$, $6r\mid p-1$, and all nontrivial order-$r$ angular twists have nonzero individual central values. The construction applies at relative density one in $r$, with $\gg R^{A-1}/\log R$ choices of $p$ for each retained $r$ there.

**Theorem.** A fixed integer-valued definite quaternionic eigenfunction for $E$ gives a polynomial
$$
     A_{p,r}(X)=\sum_{i=0}^{r-1}a_i X^i,\qquad
     |a_i|\ll_E p/r,\qquad A_{p,r}(1)=0 .
$$
Choose a generator for the cyclic angular quotient of order $r$. Then
$$
 w_{p,r}=\operatorname{ord}_{X=1}\big(A_{p,r}(X)\bmod r\big)
       =v_{1-\zeta_r}(A_{p,r}(\zeta_r))
       = v_r\bigl(\#\Sha(B/\mathbf Q)\bigr).
 \tag{1}
$$
Uniformly on the indicated pairs,
$$
     \dim_{\mathbf F_r}\operatorname{Sel}_r(E/\mathbf Q)
                 \ \le\ w_{p,r}\ \le\ r-2-(1-o(1))\sqrt r .
 \tag{2}
$$
The valuation $w_{p,r}$ is an even integer. The whole auxiliary $\Sha(B/\mathbf Q)[r^\infty]$ is killed by $r$ and has $\mathbf F_r$-dimension $w_{p,r}$. In particular, if for even one admissible auxiliary $p$ the actual sum $\sum_i\binom i2 a_i$ is nonzero modulo $r$, then $\Sha(E/\mathbf Q)[r^\infty]=0$. All sufficiently large excluded constants below depend only on the fixed original curve. The estimates do not assert this nonvanishing at infinitely many $r$.

## An integral period on one definite Shimura set

Use the automorphic representation of the rational weight-two newform of $E$. For an order-$r$ angular character $\chi$ at $p$, the Rankin central value factors as
$$
     L(E/K,\chi,1)=L_K(\phi_E\chi,1)L_K(\bar\phi_E\chi,1).
$$
Both factors are nonzero on the primitive orbit by the large-order theorem, using conjugation of ideals for the second. At the old nonsplit places $2,3,5$ the local character of odd order is trivial: it is unramified, trivial on rational local scalars, and the valuation quotient there has order at most two. At good nonsplit places the unramified local character is likewise trivial or of order two, hence trivial. At split places the torus is split and the quaternion algebra is split. Consequently the quaternion algebra singled out by the local toric distinction theorem is fixed across these pairs. It embeds $K$ and is definite, since at infinity the test character is trivial and the weight-two discrete series transfers to the trivial representation modulo center on the definite side. Existence of the global distinguished transfer follows from the nonzero Rankin values. Use [Cai, Shu and Tian, the explicit Waldspurger formula and its local factors](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf) and the [definite CM period calculation, §§3.2–3.3](https://arxiv.org/html/2408.13932v3).

Choose a spherical vector away from the fixed old places, and at the old places choose vectors fixed by the local compact torus modulo center, with nonzero toric functional. Such a vector is obtained by averaging a vector with nonzero local toric functional. A fixed sufficiently small compact open level realizes these choices on a finite definite double coset set. One can take the resulting global eigenfunction $f$ rational and scale it to be integer valued. Indeed the fixed Hecke eigenspace at this level is defined by the rational Hecke eigenvalues away from the fixed level; multiplicity one identifies its complexification with the level-invariant subspace of the transfer. The old torus invariance is a set of rational linear conditions, computed by finite averages after intersecting levels. The fixed local toric functional on this subspace is nonzero, so some vector in a rational basis has nonzero image. At good places away from $p$ the spherical functional is nonzero. These choices include functions on deeper fixed old level when the original newvector alone is unsuitable.

At $p$ use the split diagonal embedding and translate the spherical vector by the upper unipotent with entry $1/p$. The compact unit stabilizer on the torus has unit ratio congruent to one modulo $p$. The integral toric values are therefore sums of $f$ on conductor-$p$ ring classes. The class group has order $(p-1)/3$: $K$ has class number one and the unit index from conductor one to $p$ is three. The map to our order-$r$ quotient is onto. Define $a_i$ to be the sum of $f$ over the fiber of label $i$ in this class group, with this translated argument. At old places the entire local torus modulo center fixes the chosen vector, and at other good places spherical level contains the standard toric units. Thus the class sum is well defined; extra stabilizers simply repeat a value. Each fiber has exactly $(p-1)/(3r)$ elements, proving the coefficient bound. Evaluation at any order-$r$ character is its actual unaveraged toric sum. At the trivial character the global period vanishes, since $L(E/K,1)=0$ and the toric period vanishes identically at this value by Waldspurger. Hence $A_{p,r}(1)=0$.

We record the normalization at $p$ because a factor $p-1$ would change the answer at $r$. With $d^\times y$ giving units mass one, the toric Whittaker functional on the translated spherical vector is the integral of $W(\operatorname{diag}(y,1))\psi(y/p)\chi(y)$, up to an orientation. Negative valuation shells vanish for the spherical newvector, positive valuation shells cancel by the nontrivial tame character, and the zero shell contributes a Gauss sum divided by $p-1$, of absolute square $p/(p-1)^2$. The spherical Kirillov norm is $L(1,\pi_p,\mathrm{Ad})L(1,1)/L(2,1)$, exactly the factor in the normalized split toric matrix coefficient for a ramified character. Thus the normalized local factor is $p/(p-1)^2$. This is also the conductor-one specialization of the split local integral in the cited definite formula, §3.3. The global probability-normalized period is the class sum divided by $(p-1)/3$. Its squared denominator cancels the $(p-1)^2$ in the local integral. Away from $p$ the good normalized factors equal one, the old factors are fixed, and so are the archimedean factors. It follows that for a fixed positive constant $c$,
$$
        \frac{L(E/K,\chi,1)}{\Omega(E/K)}
                       =\frac{c}{p}|A_{p,r}(\chi)|^2
 \tag{3}
$$
for every character on the primitive orbit, with $\Omega(E/K)$ the usual BSD period. Fixed Haar constants are included in $c$. In particular $c$ is a nonzero algebraic number: evaluate once at an admissible primitive character and apply algebraicity of the two type-one critical finite twists divided by their CM periods. The product of the two base periods is the complex Néron volume up to a fixed algebraic factor. This proves $c$ is a unit at all places over all sufficiently large $r$. The use of the local integral above applies to primitive tame characters, without requiring their order to be a power of the conductor prime.

## BSD over the CM field with the actual period lattice

Over $K$, $B$ is the augmentation lattice in the cyclic permutation twist of $E^r$. Let $s$ be the generator of the degree-$r$ field. The action of $\mathcal O_K$ and $s$ gives $\mathcal O_K[\zeta_r]=\mathcal O_{K(\zeta_r)}$ on $B_K$; the equality uses the coprime discriminants. In fact this is the full endomorphism order over $K$. Over the splitting field the endomorphism algebra is $M_{r-1}(K)$, and the centralizer of the augmentation representation of $s$ is $K(\zeta_r)$ since $\Phi_r$ is irreducible over $K$. Thus [Burungale–Flach, Theorem 1.2 and Corollary 6](https://arxiv.org/pdf/2206.09874) apply to the original integral model up to its Néron data: its analytic rank is zero and its CM action is by the maximal order.

Let $n=r-1$. Then $\Omega(B/K)/\Omega(E/K)^n$ is an $r$-unit rational number. To see this, use the basis $e_i-e_r$ of the augmentation lattice. Over the splitting field the resulting isomorphism is with $E^n$, including its integral homology. The exterior product of the $n$ differentials descends to $K$: the determinant of an $r$-cycle on the augmentation lattice is $+1$. In this top form the complex volume is the product volume, with the base-field discriminant normalization occurring to the same power $n$. At the places above $r$ the splitting extension is unramified, the original elliptic differential can be chosen minimal, and Néron models commute with unramified base change. Thus the descended determinant generates the determinant of the Néron differentials there. All other finite differential indices contribute rational factors prime to $r$. This calculation uses the augmentation lattice itself; the Gram determinant of its induced polarization is not a differential index.

Both global torsion factors in the BSD formula are prime to $r$ by the torsion calculation for $B$ and $B^\vee$ in the finite-kernel theorem. All Tamagawa factors are also $r$-units. Away from $p$, $B$ becomes the product $E^n$ over an unramified extension, so the geometric component-group primes lie in the fixed bad set of $E$. At each place above $p$ the geometric $r$-primary component group is the torsion of $H^1(I,T_r B)$, by the prime-to-residue-characteristic component formula. Write $J$ for the cyclic augmentation lattice. The splitting extension has tame inertia $\langle s\rangle$ of order $r$, and $T_r E$ is unramified. Inflation–restriction computes the torsion from
$$
 H^1(\langle s\rangle,T_r E\otimes J)
           = (T_r E\otimes J)/(s-1)(T_r E\otimes J)
           \simeq E[r].
$$
The remaining inertia acts trivially on the lattice and its continuous first cohomology is torsion-free. Frobenius acts on this quotient by the ordinary action on $E[r]$: it acts trivially on the cyclic inertia quotient and on $J/(s-1)J$. Its fixed space is zero by the nonanomalous calculation $r\nmid\#E(\mathbf F_p)$ in the finite-kernel theorem. This proves the local assertion at the new bad places.

Over $K$ the Hasse–Weil value is the product of the $r-1$ Rankin values in (3), with no trivial-character factor. Taking the product gives the square of the absolute cyclotomic norm of $A_{p,r}(\zeta_r)$, times $r$-units after division by the period. BSD gives
$$
 v_r\#\Sha(B/K)=2v_r\left|N_{\mathbf Q(\zeta_r)/\mathbf Q}
                                          A_{p,r}(\zeta_r)\right|.
$$
Finally the two eigenspaces for $K/\mathbf Q$ at the odd prime $r$ give the groups for $B$ and its quadratic twist by $-3$. These are isogenous by the componentwise CM map $\sqrt{-3}$, of degree a power of three. Their $r$-primary groups have equal sizes. Since $r$ is totally ramified with residue degree one in the cyclotomic field, this proves the second equality in (1).

## Reduction, the full group and the original Selmer test

For large $r$ each $|a_i|<r/2$ and $A_{p,r}(\zeta_r)\ne0$. The $a_i$ cannot all coincide modulo $r$, since then they would coincide as integers and have sum zero. Thus the reduction is not a multiple of $\Phi_r(X)\equiv(X-1)^{r-1}$. Its augmentation order $w$ is at most $r-2$. In the binomial expansion at $1$, all lower coefficients are divisible by $r$, of cyclotomic valuation $r-1$, so substitution $X=\zeta_r$ gives precisely $w$. This proves the first equality in (1).

Let $P(x)$ be the unique polynomial over $\mathbf F_r$ of degree at most $r-1$ interpolating $P(i)=a_i\bmod r$. It is nonconstant. Orthogonality of power sums gives $\deg P=r-1-w$. Indeed the moments with test $\binom ij$ span the same initial filtration as tests $i^j$, and their first nonzero sum occurs at $j=r-1-\deg P$. All additive phases $\exp(2\pi i P(i)/r)$ have real part at least $1-O_E((p/r^2)^2)$. The Weil bound $(\deg P-1)\sqrt r$ for their complete sum proves the second inequality of (2). Its first inequality follows from the exact polarization kernel.

The real subfield $H=K(\zeta_r)^+$ acts on $B/\mathbf Q$ by its full integer ring, since complex conjugation acts on both factors in $\mathcal O_K[\zeta_r]$ by inversion on roots of unity. The prime $r$ is totally ramified of degree $r-1$ in $H$, for inertia on $\zeta_r$ maps isomorphically to the Galois group of the real subfield in this compositum. Consequently a finite $\mathcal O_{H,r}$-module of cardinality $r^w$ with $w<r-1$ is killed by $r$. This gives the asserted elementary primary group.

To check the parity, the map $s-s^{-1}:B^\vee_K\to B_K$ is an isomorphism: on the permutation lattice $s-1$ takes the quotient by the diagonal isomorphically onto the augmentation lattice, and $1+s^{-1}$ is a cyclotomic unit on that lattice. Multiplying $s-s^{-1}$ by $\sqrt{-3}$ makes it invariant under complex conjugation, giving a symmetric isogeny $B^\vee\to B$ over $\mathbf Q$ of degree a power of three. Symmetry follows since transposition in the product polarization interchanges $s$ and $s^{-1}$ and the CM dual interchanges $\sqrt{-3}$ and $-\sqrt{-3}$. The finite $r$-primary group therefore carries a perfect alternating pairing by Cassels–Tate duality, with the symmetry giving alternation at odd $r$. Its cardinality is a square, so $w$ is even.

Finally $w\ge2$ because the original rank is at least two. The coefficient of $(X-1)^2$ in the genuine class-sum polynomial is $\sum_i\binom i2a_i$. If this is nonzero modulo $r$, then $w=2$, and (2) forces the usual Selmer group to consist of the rational point classes. The original curve then has zero entire usual $r$-primary Tate–Shafarevich group.
