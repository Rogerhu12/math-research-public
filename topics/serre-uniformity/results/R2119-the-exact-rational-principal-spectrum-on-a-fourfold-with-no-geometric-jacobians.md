# The exact rational principal spectrum on a fourfold with no geometric Jacobians

**Proved.** Let $E/\mathbf Q$ be non-CM and $p>37$ an actual nonsplit normalizer prime with quadratic field $K$. Write $\chi(a)=(a/p)$. There is an unpolarized abelian fourfold $D/\mathbf Q$, isogenous over $\mathbf Q$ to $E^2\times(E^K)^2$, having exactly
$$
                      \frac{p-\chi(-1)+2(1-\chi(2))}{8}              \tag{1}
$$
rational principal polarizations up to rational automorphism. These classes stay distinct over the algebraic closure. **Every one is geometrically indecomposable.** If $E[2](\mathbf Q)=0$, every one is outside the locus of geometric Jacobians of smooth curves. The latter hypothesis holds for all sufficiently large exceptional $p$ by [R2065 (12)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md).

Moreover at every odd prime $q\ne p$ of good reduction of $E$ with Frobenius a three-cycle on its nonzero binary torsion, none of the reduced principally polarized varieties is geometrically a Jacobian of a smooth curve. This last assertion permits decomposable reductions.

The [common Weil restriction construction](R2119-all-principal-polarisations-on-the-original-cartan-graph-quotient-and-its-rational-forms.md) gives geometrically split squares as polarized objects. Here the product before quotienting is the split rational representation with two copies of each quadratic twist. We compute the full rational principal spectrum and use order-four automorphisms and the actual binary torsion to exclude Jacobians.

## 1. Matrix graphs

Let $\eta$ be nonzero of trace zero in the actual nonsplit Cartan algebra on $E[p]$, and set $d=\eta^2\in\mathbf F_p^\times$. Thus $d$ is a nonsquare, $\det\eta=-d$, and $\eta:E[p]\to E^K[p]$ is rational by sign cancellation under the quadratic twist. This is the diagonal-family intertwiner in [the integral classification of surface forms](R2119-one-unpolarized-surface-all-its-principal-polarizations-and-the-rational-isogeny-distances.md).

Put $C=E^2\times(E^K)^2$ with product principal polarization. Take matrices
$$
                     X\in M_2(\mathbf F_p),\qquad X^t X=d^{-1}I .
$$
The graph $H_X$ of $X\eta$ in $C[p]$ is rational of order $p^4$ and maximal isotropic since $I-d X^t X=0$. Write $q_X:C\to D_X=C/H_X$. There is a unique rational principal polarization $\lambda_X$ with pullback $pI_4$ by maximal-isotropic descent. Such matrices exist since $a^2+b^2=d^{-1}$ has $p-\chi(-1)$ solutions by the quadratic character sum (or the norm on the split or nonsplit quadratic algebra). The two coordinates of each solution are nonzero since $d$ is nonsquare. For the first column $(a,b)^t$ there are just two choices $\pm(-b,a)^t$ for the second.

All $D_X$ are rationally isomorphic as unpolarized varieties. Indeed $X'X^{-1}$ is orthogonal of determinant $\pm1$ modulo $p$, hence lifts to $\mathrm{GL}_2(\mathbf Z)$ by elementary generation in determinant one. Apply the lift on the second block. Fix one $D_X$ as $D$.

Under the identifications by the quotient isogenies, all geometric homomorphisms between these fourfolds are integral matrices $F$ carrying the first graph into the second. Indeed $pF$ is integral since $E$ has no CM and $p$ kills the kernels. Its reduction maps the product $p$-torsion into the target graph. Any column of this reduction with block coordinates $(u,v)\in(\mathbf F_p^2)^2$ would give
$$
                         v_i I=(X'u)_i\eta
$$
on $E[p]$ for each $i$, forcing $u=v=0$. Thus $F$ is integral, and the graph condition and converse follow by descent. All geometric polarized isomorphisms are signed permutations carrying one graph to the other since pullback makes the form $pI_4$. Rational ones are block diagonal, because the cross-block homomorphisms between $E$ and its quadratic twist vanish over $\mathbf Q$.

## 2. Exhaustion and count

Let $\lambda$ be any rational principal polarization of $D_X$. Its pullback is a positive symmetric integral matrix $S$, block diagonal by rationality. As it kills $H_X$, each row is divisible by $p$: a relation $u^t I+v^t X\eta=0$ on the two source coordinates forces $u=v=0$ modulo $p$. The degree formula gives $\det S=p^4$. Thus $S=p\operatorname{diag}(M_1,M_2)$ with the two positive integral binary matrices unimodular. Each is $U_i^t U_i$ for an integral unimodular $U_i$, by reduction of positive binary forms of determinant one. Changing the product coordinates by these two matrices takes the graph to that of $X'=U_2 X U_1^{-1}$ times $\eta$. The pullback form in the new coordinates is $pI_4$, so the graph must be isotropic, precisely $X'^t X'=d^{-1}I$. This proves exhaustion. Equivalence over $\mathbf Q$ is the action of signed permutations on the two blocks, on left and right.

For geometric equivalence, a signed permutation mixing the blocks so that the new first block has one old coordinate of each kind cannot give another graph in our list. Indeed write the old first coordinates as $P_1,P_2$ and the chosen lower coordinate as $\eta(xP_1+yP_2)$, after reordering, with $xy\ne0$. Expressing the omitted $P_2$ in terms of $P_1$ and this lower coordinate gives the nonzero **scalar** coefficient $-x/y$ at $P_1$. Signs do not turn this into a multiple of $\eta$. The only additional possibility is exchange of the two entire blocks, replacing $X$ by $d^{-1}X^{-1}=X^t$. The transpose is already in the same rational orbit: after a sign on the second column the matrix is $\left(\begin{smallmatrix}a&-b\\ b&a\end{smallmatrix}\right)$, whose transpose is obtained by the same coordinate sign change on the left and right.

Consequently the orbits are exactly the solutions $a^2+b^2=d^{-1}$ modulo independent signs and interchange. All have size eight except the four solutions with $a=\pm b$ when $\chi(2)=-1$; these form one orbit of size four. This proves (1).

If a geometric polarized decomposition existed, a proper nonzero factor projector would be a symmetric idempotent integral matrix in the original four coordinates. Such a matrix is diagonal with entries in $\{0,1\}$: its diagonal entries lie between zero and one and equal the sums of squares in their rows. For diagonal zero-one blocks $P,Q$, graph preservation is $QX=XP$. All entries of $X$ are nonzero so every diagonal entry must agree, impossible. This proves geometric indecomposability.

## 3. A binary obstruction to geometric Jacobians

Every class has a representative with $X=\left(\begin{smallmatrix}a&-b\\ b&a\end{smallmatrix}\right)$. Set $R=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$. Since $R$ commutes with $X$, $\operatorname{diag}(R,R)$ gives a rational polarized automorphism $\iota$ with $\iota^2=[-1]$.

We give the geometric argument over any perfect field $k$ of characteristic different from two. If a principally polarized abelian fourfold with such a $k$-automorphism is geometrically the Jacobian of a smooth curve $Y$, then it has nonzero $k$-rational two-torsion. By strong Torelli over $\bar k$ (for example J. S. Milne, [*Jacobian Varieties*, §12](https://www.jmilne.org/math/articles/1986c.pdf)), $\iota$ is induced up to sign by a curve automorphism. Squaring shows that $[-1]$ is induced by a curve automorphism. Hence $Y$ is hyperelliptic, and the square of the curve automorphism is the hyperelliptic involution. Its image on the hyperelliptic line is an involution with exactly two fixed points. Both must be branch points: on a nonbranch fibre of two elements its square would act trivially, whereas the deck involution interchanges that fibre. Thus we have a canonical unordered pair of Weierstrass points for the given $\iota$.

Their difference gives a nonzero class of order two. It is independent of ordering, and the hyperelliptic sign ambiguity acts trivially on it. To check descent even without a chosen model of $Y$ over $k$, transport the construction through any polarized identification over $\bar k$. Between any two such presentations the polarized isomorphism is induced by a curve isomorphism up to sign, and it intertwines the involutions on the hyperelliptic lines. It carries the pair to the pair and the class to the class. Applying this to all conjugate presentations proves Galois invariance, as asserted.

But $q_X$ has odd degree, so $D[2]$ is rationally isomorphic to $E[2]^{\oplus4}$ since twisting by a sign does not change the binary module. This proves the characteristic-zero obstruction. At the indicated $q$, $K$ is unramified by good reduction of $E$ on $p$-torsion; all factors have good reduction, the quotient kernel is étale, and the polarization and automorphism specialize. The three-cycle has no nonzero binary fixed vector, proving the last assertion.
