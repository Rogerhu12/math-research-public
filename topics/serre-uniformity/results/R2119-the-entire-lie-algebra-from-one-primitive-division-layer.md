# All cotangent directions on a single primitive division layer

Let $p>73$ and let $P$ be an actual non-CM rational point of $X=X_{\rm ns}^+(p)$, represented by $E/\mathbf Q$. Write $J=\operatorname{Jac}(X)$. For a prime $r\ge3$ different from $p$, use the targets $P_A$ of cyclic subgroups $A$ of order $r^k$, with transported $p$-marking. Two children are siblings if they have the same order-$r^{k-1}$ parent. Fix any embedding $\overline{\mathbf Q}\hookrightarrow\mathbf C_p$.

**Theorem (proved).** Suppose $k\ge2$ and
$$
                          r^{k-1}>2p(p-1).                           \tag{1}
$$
Then
$$
    \operatorname{span}_{\mathbf C_p}
        \{\log_J[P_A-P_B]:A,B\text{ siblings at depth }k\}
                    =\operatorname{Lie}(J)\otimes\mathbf C_p .       \tag{2}
$$
No auxiliary image hypothesis or Hecke translation is needed for (2). Consequently the integral good Hecke image on the free Hecke span of this layer is the **entire** integral good Hecke algebra of $J$. If the original projective $r$-adic image is full, the rational dimension of the primitive layer is exactly
$$
                              (r^k-r^{k-2})g(X).
$$
Under this same fullness hypothesis, over the field of a single line at depth $n$, the primitive layers from $k_0$ through $n$ alone therefore give rank gain $(n-k_0+1)g(X)$, where $k_0$ is the first depth satisfying (1). For fixed $r$ the threshold is $2\log_r p+O(1)$.

The proof uses both the number of disks and their radii. The derivative of each abelian integral extends to a disk a little larger than the one containing the targets. This avoids a factor $p$ that would result from separately counting the smaller residue disks.

## 1. The curve of two outgoing edges

Use ordered distinct $r$-lines on a curve with the original $p$-marking. Let $Z$ be the compactified normalized modular curve adding also an ordered basis of the two-torsion. The latter is just a Legendre marking. These three levels are coprime, and each subgroup imposes full determinant at its prime, so $Z$ is geometrically connected. More explicitly on the full-level curve the determinant labels the geometric components by the Weil pairing, and the product of the level subgroups acts transitively on those labels. Over the generic $j$-line the degree is
$$
                   D=6r(r+1)\frac{p(p-1)}2 .
$$
Branching is confined to $0,1728,\infty$, so $2g(Z)-2\le D$ by Riemann–Hurwitz.

Let $\alpha,\beta:Z\to X$ take the two marked quotients, transporting the $p$-structure. For every nonzero $\omega\in H^0(X_{\mathbf C_p},\Omega^1)$,
$$
                        \eta=\alpha^*\omega-\beta^*\omega\ne0.         \tag{3}
$$
Indeed let $u,v:Y_r\to X$ be the source and target maps on the curve adding one $r$-line. If the pullbacks agreed, the differential $v^*\omega$ would agree on all sheets of $u$ over the étale locus, hence equal $u^*\omega'$ with $\omega'=u_*v^*\omega/(r+1)$. This follows by tracing on one sheet or by descent, since every ordered pair of distinct sheets is covered. The trace is regular. Pushing by both $u,v$ gives $T_r^2\omega=(r+1)^2\omega$, impossible by the good weight-two Hecke bound $|a_r|\le2\sqrt r$ in characteristic zero.

Suppose a nonzero cotangent vector annihilates all the logarithms in (2), and identify it with $\omega$ by Abel–Jacobi. For every cyclic parent, consider all ordered pairs of distinct allowed forward lines on the parent curve and all six Legendre markings. These give
$$
                6(r+1)r^{k-2}r(r-1)=6r^{k-1}(r^2-1)                \tag{4}
$$
distinct points on $Z$. There are $r$ allowed forward lines, since only the incoming dual line is forbidden. Two different parents cannot have isomorphic targets: composing an isogeny with the dual of the other through such an isomorphism gives an endomorphism of $E$ of degree $r^{2(k-1)}$, necessarily multiplication by $\pm r^{k-1}$, which forces the kernels equal. All the parent curves have only central automorphisms, so the labels are distinct. At each of these points the function
$$
               z\longmapsto \langle\omega,\log_J[\alpha(z)-\beta(z)]\rangle
                                                                    \tag{5}
$$
vanishes. This is where non-CM is essential.

## 2. The larger analytic disks

The Legendre family is $E_\lambda:y^2=x(x-1)(x-\lambda)$. Above the noncuspidal Legendre line the additional levels on $Z$ are precisely choices of $p$-normalizer orbit and ordered distinct $r$-lines on this family. This description is unchanged under quadratic twist, since the remaining automorphisms preserving the ordered two-torsion are the central signs. It can also be checked after the étale base change identifying an elliptic representative with its Legendre model.

Fix a supersingular reduction $\lambda_0$ and work on its open residue disk. The number of such $\lambda_0$ is $(p-1)/2$, by the simple roots of the Legendre Hasse polynomial. In the formal group of the Legendre family choose an integral coordinate $T$ at the identity and write
$$
         [p](T)=pT+\sum_{j\ge2} c_j T^j,\qquad t=c_p .
$$
Then $t$ is an integral parameter on this disk. Indeed modulo $p$ the coefficient of $T^p$ is the Hasse invariant up to the unit from choice of frame, by factoring through relative Frobenius and Verschiebung. Its zero is simple. The completed ring over the completed maximal unramified base is therefore $W[[t]]$. In this ring $c_j\in pW[[t]]$ for $2\le j<p$, $c_j\in(p,t)$ for $p<j<p^2$, and $c_{p^2}$ is a unit by height two at the supersingular point.

On the open disk
$$
                             v_p(t)>p/(p+1),                         \tag{6}
$$
all $p$-torsion can be marked analytically over $\mathbf C_p$. To see this take $\rho^{p^2-1}=p$ and reduce $[p](\rho U)/(p\rho)$ on $|U|\le1$. Precisely on every closed subdisk concentric inside (6) the terms other than $U$ and $c_{p^2}U^{p^2}$ have positive valuation uniformly, and the reduction is
$$
                                U+\bar c_{p^2}U^{p^2}.
$$
It has $p^2$ distinct roots, an $\mathbf F_p$-space of the form $b\mathbf F_{p^2}$. Analytic Hensel lifting on these closed disks, compatible by uniqueness, supplies all the sections on (6). The reduction $T/\rho$ respects addition since the formal group law has linear terms $T_1+T_2$. Consequently the residual scalar action by $\mathbf F_{p^2}^\times$ specifies a single analytic nonsplit-normalizer orbit on (6). All the $r$-lines are also constant as sections on the original residue disk by prime-to-$p$ étaleness and strict henselianity.

We verify that the points in (4) lie in the chosen normalizer orbit on these disks and in the smaller regions $v_p(t)\ge1$. As in [the original local point argument](R2119-pairing-arbitrary-local-points-on-the-original-normalizer.md), the original curve has potentially good supersingular reduction and obtains good reduction over an extension of the completed unramified base of ramification degree at most twelve. All its prime-to-$p$ kernels and their quotients have good models over the same field. In particular the Legendre parameter of every parent with a two-torsion basis is integral there with $\lambda,1-\lambda$ units. A good Weierstrass model can be put in Legendre form over this field, since the three distinct reduced roots differ by units, whose square roots exist over the strictly henselian base. Thus the $p$-torsion field of the Legendre model has degree prime to $p$ over this field, by the original normalizer image and transport through a prime-to-$p$ isogeny.

If $0<v_p(t)<p/(p+1)$, the Newton polygon of $[p](T)/T$ gives $p^2-p$ roots of valuation $v_p(t)/(p^2-p)$. Indeed the relevant vertices have abscissas $0,p-1,p^2-1$ and heights $1,v_p(t),0$ by the coefficient estimates above. The denominator of this root valuation is divisible by $p$, because the ramification degree is at most twelve and the numerator of $v_p(t)$ in lowest terms is strictly between zero and twelve. This contradicts the prime-to-$p$ degree of the torsion field. Equality with the threshold is also impossible in that value group. Hence $v_p(t)\ge1$, including $t=0$.

Finally on the residual root line the local inertia action is scalar multiplication by the reduction of $\sigma(\rho)/\rho$, by the formula $T/\rho$ and trivial residue action. The scalar subgroup so obtained has index at most twelve in $\mathbf F_{p^2}^\times$ by tame ramification. Its projective order is at least $(p+1)/12>2$. The transported normalizer contains it. Since every element of a nonsplit normalizer outside the Cartan is projectively an involution, and a regular nonsplit element has that Cartan as its centralizer, the transported marking must be the one selected on (6).

We have proved that all points in (4) lie on at most
$$
                                \tfrac{p-1}{2}r(r+1)                 \tag{7}
$$
closed unit disks in the coordinate $u=t/p$, each inside the corresponding open disk $|u|<p^{1/(p+1)}$ in $Z^{\rm an}_{\mathbf C_p}$. The larger disks are pairwise disjoint, by the distinct Legendre residue parameters or distinct $r$-markings and the analytic trivialization. No assumption that the first reductions of $u$ form a small subset is needed.

## 3. Counting abelian logarithm zeros

On each larger disk, (5) agrees with an analytic primitive of $\eta$ up to an additive constant. This holds for abelian integration on arbitrary analytic open disks, including on curves of bad reduction: see E. Katz, J. Rabinoff and D. Zureick-Brown, [*Uniform bounds for the number of rational points on curves of small Mordell–Weil rank*](https://arxiv.org/pdf/1504.00694), (2016), Definition 3.1(1) and Lemma 3.23. Apply their statement on $Z$ with the morphism $z\mapsto[\alpha(z)-\beta(z)]$, which up to translation factors through its Jacobian. Pullback of the invariant differential is (3).

For one such open disk let $N$ be the number of geometric zeros of $\eta$ there with multiplicity. Write $F(u)=\sum_{i\ge0} b_i u^i$ for (5) on that disk. This is nonconstant by (3). Let $n$ be the largest index attaining the maximum $|b_i|$ on the closed unit disk. There are at most $n$ zeros there, by the nonarchimedean zero count for convergent power series. If $n>N+1$, at radius $p^h$ with $0<h<1/(p+1)$ rational, the greatest dominant index of $F'$ is at most $N$ by the same zero count with equality over $\mathbf C_p$. Comparing the term in degree $n-1$ with such a dominant term gives
$$
                       h(n-1-N)\le v_p(n)\le\log_p n.
$$
Indeed for $i\ge1$ we have $|i b_i|\le |b_n|$, whereas $|n b_n|=p^{-v_p(n)}|b_n|$. Letting $h$ approach the radius exponent from below gives
$$
                            n\le 2(N+1)+4p .
$$
More precisely if $n\ge2(N+1)$ one has $n/(2(p+1))\le\log_p n$, which fails for $n\ge4p$, $p>73$. Thus in all cases $n\le 2N+4p$.

Since the larger disks are disjoint and $\eta$ is a nonzero holomorphic differential, $\sum N\le2g(Z)-2\le D$. Summing the preceding bound over (7), the number of zeros among (4) is at most
$$
                     2D+4p\tfrac{p-1}2 r(r+1)
                              =8p(p-1)r(r+1).
$$
But $6r^{k-1}(r^2-1)>8p(p-1)r(r+1)$ by (1) and $r\ge3$. This contradiction proves (2).

## 4. Full support

Any integral Hecke polynomial annihilating the primitive layer modulo torsion acts by zero on all these logarithms, hence by (2) on the entire Lie algebra. In characteristic zero the differential representation of abelian-variety endomorphisms is faithful, so the operator vanishes on $J$. This proves equality of the two integral Hecke images. The good Hecke algebra of $J$ has rank $g(X)$ since its systems occur with multiplicity one, by [the normalizer local calculation and the conductor-$p^2$ decomposition](R2119-every-odd-prime-power-principal-system-in-each-deep-primitive-layer.md). The asserted dimension and the gain over a single-line field now follow from the absolute irreducibility and line-stabilizer calculation of [the entire component algebra theorem](R2119-realizing-the-entire-component-hecke-algebra-in-every-deep-division-layer.md), whose characteristic-zero permutation calculation holds for $r=3$ as well.
