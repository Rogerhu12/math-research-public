# R3018 — Maximal order of every singly punctured original Stickelberger point and the full seventh moment on all wild layers

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-maximal-order-of-every-singly-punctured-original-stickelberger-point-and-the-full-seventh-moment-on-all-wild-layers.md)。以下保留全部证明正文。

# Maximal order of every singly punctured original Stickelberger point and the full seventh moment on all wild layers

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$. Use the same sufficiently large primes on the strong split ray, the same fixed old rational Shimura map and the same **raw**, unstabilized points $X_b\in A(L_b)$ as in the [original integral Stickelberger numerator](../notes/2026-12-13-one-ordinary-integral-stickelberger-numerator-on-the-fixed-elliptic-curve-and-its-exact-division-depth.md). Thus $N=p^b$ and the projective ratio identifies $\operatorname{Gal}(L_b/K)$ with $U_N=(\mathbf Z/N)^\times$. Write $\sigma_a$ for the corresponding element, $\theta$ for the Teichmüller character at the marked place and $\Gamma_b=1+p\mathbf Z/p^b$. In sums take the least positive representatives.

For every $b\ge1$ and **every** $a_0\in U_N$, the following two ordinary integer combinations have order exactly $p^b$ in $A(L_b)/p^b A(L_b)$:
$$
 Y_{7,b}=\sum_{a\in U_N}a^7\sigma_{a^{-1}}X_b,\qquad
 Y_{1,b}^{(a_0)}=\sum_{a\in U_N,\ a\ne a_0}a\,\sigma_{a^{-1}}X_b .
                                                                    \tag{1}
$$
Both keep that order in $A(K^{\rm ab})/p^b A(K^{\rm ab})$. In the second assertion one can delete simultaneously any nonempty subset of the actual labels $1,\ldots,H$ whenever
$$
               H\le (1/6-\epsilon)\log p,\qquad 0<\epsilon<1/6.       \tag{2}
$$
The threshold for $p$ is independent of the depth and the subset. There is an exact test for which other subsets are already detected by the seventh tame component, given in (5) below.

For a single deletion the integral $\mathbf Z_p[U_N]$-orbit in $A(L_b)\otimes\mathbf Z_p$ agrees with the entire orbit of $X_b$, including its other components. In particular (1) holds when $7\mid p-1$, so that $\theta^7$ has lost a factor seven in its order. The known order of the **complete first** sum is $p^{(b-k_p)_+}$, where $k_p=e_p+\tfrac12\ell\Sha(A/\mathbf Q)[p^\infty]$. The extra direction responsible for (1) cancels exactly in this complete sum.

## The seventh slot of the actual ordinary point

The [seventh angular differential](../notes/2026-12-10-the-seventh-angular-differential-and-the-primitive-seventh-power-heegner-point-of-the-original-curve.md) proves in characteristic zero that the old projected primitive at the marked CM center starts in degree seven with a nonzero algebraic coefficient. That source proves primitivity for the seventh-power point at an **inert** prime. We apply its characteristic-zero calculation to the split source of the [Serre–Tate comparison](../notes/2026-12-10-the-split-serre-tate-logarithm-of-the-tame-heegner-point-and-its-exact-local-index-on-the-original-curve.md). In extracting $\theta^7$ from $X_1$ the old projector is the same one: all values of the old projective character have order dividing six. In the trace over the graph of the old labeling group, replacing its inverse value by its inverse seventh power does not change it. A fixed cleared denominator, the old trace degree, old unit translations and the unramified choices of frame are units for the primes considered here. The seventh coefficient in an algebraic integral local parameter remains a unit away from a fixed finite set.

Here is the local argument, including the terms beyond degree $p$. Put $e=p-1$. At the split center the actual nonaxis graphs in the Serre–Tate parameter are $q=\zeta_p^a$ up to a common unit change in $a$. Over the completed unramified base use the integral linearized parameter
$$
              w(q)=e^{-1}\sum_{u\in\mu_e}u^{-1}(q^u-1).
$$
Its derivative in $q-1$ at the center is one. With $w_0=w(\zeta_p)$, its values on the graph are $[a]w_0$ and $v_p(w_0)=1/e$. The old primitive in this parameter has expansion $G=\sum d_j w^j$. Its terms below seven vanish identically, $d_7$ is a unit and $j d_j$ is integral for every $j$, since the old pullback differential is integral. The tangent comparison here uses the integral source frame of the split Serre–Tate calculation. A further unit change of frame multiplies the leading coefficient by a unit seventh power.

The $\theta^7$ average of the logarithms retains exactly the indices $j=7+he$, $h\ge0$. For $h=1$, $j=p+6$ is prime to $p$. For $h\ge2$, $7+h(p-1)<p^h$ at the primes under consideration, whence $v_p(j)<h$. After removing $w_0^7$ all these later terms have positive valuation. The connected logarithm of $e_{\theta^7}X_1$, after the unit normalizations above, has valuation exactly $7/e$, where $e_{\theta^7}$ is the tame idempotent.

On this nontrivial inertia character the reduction of a local point is zero. On the first nonzero graded piece of its formal parameter the inertia character is $\omega^i$ at order $i/e$. Consequently a point in this component can first occur at $i=7$ or at a larger index congruent to seven modulo $e$. Since $7/e>1/e$, the ordinary logarithm is an isometry there. The computed point is primitive in the connected local lattice and hence globally. Passage to the unramified base used to choose the frame cannot turn a divisible point into a primitive one. This proves
$$
                   e_{\theta^7}X_1\ne0\bmod p .                       \tag{3}
$$

## The complete regular orbit in the reduction

There is no $A[p]$ in any $L_b$, by the scalar acting trivially on the projective tower. Thus the restriction of a nonzero point class modulo $p$ from a lower layer stays nonzero: if $pQ=P$ upstairs, every automorphism over the lower field fixes $Q$. Apply this also after the tame projection, which is integral at $p$.

The [direct point trace relation](../notes/2026-12-13-free-integral-orbits-of-direct-heegner-points-and-exact-descent-of-usual-sha-at-half-the-faithful-coefficient-primes-through-every-wild-layer.md) gives the trace from the next layer as $a_p X_j-X_{j-1}$ on a nontrivial tame component. The first axis term is killed there. In the iterated trace to level one the lower-layer term at each subsequent step acquires a factor $p$. It follows that
$$
       e_{\theta^7}\operatorname{Tr}_{b/1}X_b
                 \equiv a_p^{\,b-1}e_{\theta^7}X_1\ne0\bmod p .      \tag{4}
$$
Here $a_p$ is a unit at an ordinary prime. For $z_b=e_{\theta^7}X_b\bmod p$, the map $\mathbf F_p[\Gamma_b]\longrightarrow A(L_b)/p$, $D\mapsto Dz_b$, is injective. Indeed this group algebra is $\mathbf F_p[t]/(t^{p^{b-1}})$, and its one-dimensional minimal ideal is generated by the norm of $\Gamma_b$. The norm survives by (3)–(4). The integral $\mathbf Z_p[\Gamma_b]$-orbit of $e_{\theta^7}X_b$ is therefore a free, saturated sublattice: its reduced basis is independent in the free ambient $\mathbf Z_p$-module and lifts to part of an integral basis. This argument requires no upper bound for the ambient rank on a nonfaithful seventh character.

Projecting $Y_{7,b}$ to this same component modulo $p$ gives $(p-1)\operatorname{Tr}_{b/1} z_b$, interpreting the trace as the group norm acting upstairs. Its nonzero value proves the first assertion in (1), since a primitive vector in a free $\mathbf Z_p$-module has maximal order modulo $p^b$.

## First weights on incomplete sets

For $D\subset U_N$ delete $D$ from the full first sum, retaining the original integer coefficient $a$ everywhere else. Write $\langle a\rangle$ for the principal part of its residue in $U_N$. The $\theta^7$ component of the resulting point modulo $p$ is
$$
               -\sum_{a\in D}\bar a^{-6}\,
                     \sigma_{\langle a\rangle}^{-1}z_b ,
              \qquad \bar a=a\bmod p\in\mathbf F_p^\times .           \tag{5}
$$
Indeed tame action in $\sigma_{a^{-1}}$ contributes $\bar a^{-7}$. For the complete first sum the coefficient on each principal group element is the sum of all inverse sixth powers in $\mathbf F_p^\times$, which is zero when $p-1>6$. Formula (5) follows by subtraction. Regularity of the orbit proves that this component is nonzero precisely when at least one fiber of $a\mapsto\langle a\rangle$ on $D$ has nonzero sum of the displayed coefficients. It generates the full regular reduced orbit of $z_b$ precisely when $\sum_{a\in D}\bar a^{-6}\ne0$, by the augmentation criterion for units in the cyclic $p$-group ring.

Every singleton satisfies the unit condition. For the uniform assertion (2) put $L(H)=\operatorname{lcm}(1,\ldots,H)$. For a nonempty $D\subset[1,H]$ the integer $L(H)^6\sum_{a\in D}a^{-6}$ is positive and less than $2L(H)^6$. Since $\log L(H)=H+o(H)$ by the prime number theorem, the latter bound is less than $p$ uniformly in (2) for all sufficiently large $p$. Reduction therefore gives a nonzero augmentation. All conclusions on orders pass to $K^{\rm ab}$ by the integral injectivity for $A(L_b)/p^b$ proved in the original numerator theorem.

Finally, for the assertion about the entire orbit set $S=\sum_{a\in U_N} a\sigma_{a^{-1}}$ and $u=a_0\sigma_{a_0^{-1}}$. In $(\mathbf Z/p^b)[U_N]$ one has $Su=S$, $S^2=\varphi(N)S$. The first follows by reindexing and the second by summing the first identity over all labels. Both $u$ and $1-\varphi(N)$ are units, the latter also when $b=1$ and $p>2$. Consequently $S-u=-u(1-S)$ is a unit, since $(1-S)^{-1}=1+S/(1-\varphi(N))$. Its lift to the finite free $p$-adically complete integral group ring is a unit as well. Applying it to the raw point proves the full orbit equality. The complete operator $S$ kills the seventh component modulo $p$ at every depth. Thus the positive order for all the punctured first-weight sums leaves the original infinite-prime question open.
