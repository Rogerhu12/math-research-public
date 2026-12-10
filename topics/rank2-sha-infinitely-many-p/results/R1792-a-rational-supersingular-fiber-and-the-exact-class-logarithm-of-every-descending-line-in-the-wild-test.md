# R1792 — A rational supersingular fiber and the exact class logarithm of every descending line in the wild test

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-a-rational-supersingular-fiber-and-the-exact-class-logarithm-of-every-descending-line-in-the-wild-test.md)。以下保留全部证明正文。

# A rational supersingular fiber and the exact class logarithm of every descending line in the wild test

Take $E=E_{225}$ and the fixed modular parametrization $\phi:X_0(N)\longrightarrow E$, $N=24300$, of [the wild degree-$p$ test](../notes/2026-12-10-a-wild-degree-p-trace-at-moving-discriminant-minus-p-and-the-cubic-local-test-for-the-entire-usual-primary.md). Write $f=\phi^*\omega_E$ for the actual differential. Work at sufficiently large primes
$$
                 p\equiv71\pmod {120},\qquad
          F=\mathbf Q(\sqrt{-p}),\qquad O=\mathcal O_F .
$$
Then $p$ is inert for the CM of $E$, and $2,3,5$ split in $F$. Fix the cyclic Heegner ideal $\mathfrak n$ of norm $N$ and use the marking by its kernel. Put $h=|\operatorname{Pic}(O)|$. We have $h<p$ for large $p$, for instance by the class number formula and $L(1,\chi_{-p})\ll\log p$ from periodicity. The following converts the *quadratic in tame slopes* term of [the three horizontal coefficients](../notes/2026-12-10-the-three-horizontal-coefficients-of-the-ramified-heegner-trace-and-every-mixed-tame-slope.md) entirely to finite-field data. It applies with one or two distinct auxiliary primes $q$, or a squarefree product $r$ as there. Require for each $q\mid r$
$$
     q\nmid pN,\qquad q\equiv1\bmod p,\qquad a_q(E)-2\ne0\bmod p .
$$
Splitting in $F$ follows by reciprocity. We give the formula with ordinary differentials, so the scales of the individual tangent vectors matter.

## The surface and the marking

Let $\mathcal S$ be the set of $\mathbf F_p$-isomorphism classes of supersingular elliptic curves $V/\mathbf F_p$ with full rational $2$-torsion. Write $\pi$ for their Frobenius. Use the orientation $\sqrt{-p}\mapsto\pi$. Take the old point $x_V=(V,V[\mathfrak n])$. For $p>3$ the Frobenius trace is zero, so $\pi^2=-p$. The endomorphism algebra over $\mathbf F_p$ is $F$, and its integral order contains $(1+\pi)/2$ precisely when $V[2]$ is rational, by factoring $1+\pi$ through multiplication by two. Hence the indicated order is $O$. By [Waterhouse, Theorem 4.5](https://www.numdam.org/article/ASENS_1969_4_2_4_521_0.pdf#page=22) these are a torsor for $\operatorname{Pic}(O)$, with integral ideals acting by quotient by their kernels. In particular the two rational twists need not be identified. Prime-to-$p$ torsion at each split auxiliary prime is free of rank one over $O/q$, as follows from the two distinct Frobenius eigenvalues. The old marking uses the actual ideal, including at two.

Here is the identification with the original reduction. Reducing a maximal-order CM curve at the ramified prime gives an oriented supersingular curve on which $\sqrt{-p}$ acts by an inseparable endomorphism of degree $p$. Its square is $[-p]$. This endomorphism gives an $\mathbf F_p$ descent with Frobenius that endomorphism. Indeed factor it as relative Frobenius followed by an isomorphism from the Frobenius twist. This descent is effective over a finite field: take a finite field of definition of the curve and isomorphism and iterate over its degree. The resulting automorphism has finite order, so after enlarging the field the cocycle condition holds. Endomorphisms from $O$ commute with this Frobenius. Full rational $2$-torsion follows from the factorization above. Prime-to-$p$ CM isogenies between these reductions respect descent since they intertwine the two chosen endomorphisms. Thus reduction is equivariant for the ideal action, and is bijective between the two torsors. The same argument carries the old level. Changing the old indexing by the horizontal prime over $p$ does not change the maximal-order class, since this prime is principal.

Define $\mathcal S_r$ to consist of $V\in\mathcal S$ with, for each $q\mid r$, a geometric line $C_q\subset V[q]$ different from the two Frobenius eigenlines. Take isomorphisms over $\mathbf F_p$. The automorphisms $\{\pm1\}$ do not identify distinct line choices. For $C=\sum C_q$ use the quotient with the transported old marking. There are exactly $h\prod_{q\mid r}(q-1)$ choices. They form a torsor for $\operatorname{Pic}(O_r)$, $O_r=\mathbf Z+rO$. Indeed ideals prime to $pNr$ act by isogeny on the source and transport of the lines. Above each maximal-order class the kernel of extension of ideals is
$$
                \prod_{q\mid r}(O/q)^\times/\mathbf F_q^\times .
$$
Here and below the quotient is taken in each factor. The formula follows from the order class sequence, with the global units already scalar. It also follows directly by representing a principal extended ideal by a generator prime to $r$ locally, modulo scalar units there. Its action in the fiber is multiplication by the generator: the identification of the quotient by its kernel with the original curve makes the isogeny multiplication by that generator. Each split torus acts simply transitively on its noneigenlines. This proves the assertion, and the same construction before reduction is the usual conductor-$r$ descent by cyclic isogenies. Since the lines have prime-to-$p$ order, reduction respects all the transports. The torsor includes the source and the lines even when several targets are geometrically isomorphic.

## A coordinate with no independent origins at the different vertices

For each $q$ choose an ordering of its two eigenvalues, and a nonzero additive logarithm $\ell_q:\mathbf F_q^\times\to\mathbf F_p$. On the kernel factor use the homomorphism $t\mapsto\ell_q(t_+/t_-)$. It extends uniquely to an additive homomorphism on the entire class group, zero on the other kernel factors, since $p\nmid h$. Use one common base object $(V_0,C^0)$ to read this homomorphism as a coordinate $u_q$ on the torsor.

There is an explicit formula. Take an integral ideal $\mathfrak a$ prime to $pNr$ carrying $V_0$ to $V$ and let $\mathfrak a^h=(\alpha)$. Pull $C_q$ back on $q$-torsion by that isogeny. Write this line as $t C_q^0$ for $t\in(O/q)^\times$ modulo scalars. Then
$$
                  u_q(V,C)=\ell_q(t_+/t_-)
                         +h^{-1}\ell_q(\alpha_+/\alpha_-).           \tag{1}
$$
In fact the $h$-th power of the transporting class acts on the original fiber by $\alpha$, giving the second term. The correction from the pulled-back line gives the first. This proves independence of the isogeny, including the sign of its terminal identification. It shows why using only the projective logarithm in a separately chosen basis at each $V$ can change the result. The use of inverse Artin action reverses the corresponding homomorphism, which can equally be absorbed in the choice of $\ell_q$.

## A canonical tangent and the whole mixed test

At $x_V$ take the unique tangent $\xi_V$ on the old modular curve with
$$
                          dA(\xi_V)=\omega_V^{p-1},
$$
where $A$ is Hasse and $\omega_V$ is **any** nonzero $\mathbf F_p$ invariant differential of $V$. The equation is independent of the choice, and $dA$ along the zero divisor is intrinsic and nonvanishing. There are no elliptic stabilizers beyond the ineffective sign at this level ($4,9\mid N$). For a prime-to-$p$ subgroup $C$ the deformation of the marked curve carries a unique deformation of $C$. Let $\partial_C$ be the differential of the resulting quotient map on this branch of the Hecke correspondence, and put
$$
              g_r(V,C)=f_{(V/C,\,\text{transported level})}
                                              (\partial_C\xi_V).
                                                                    \tag{2}
$$
These are ordinary evaluations in the residue field. For the empty product write $g_1(V)=f_{x_V}(\xi_V)$. The branch is étale in both directions. Conjugation by Frobenius acts on each noneigenline by the ratio $-1$ in the two eigenspaces. Thus $g_r\in\mathbf F_{p^2}$ and Frobenius preserves every $u_q$, so all the sums below are in $\mathbf F_p$.

Under a horizontal isogeny defined over $\mathbf F_p$ between the old sources, the normalized tangent at the source goes to the normalized tangent at the target. Indeed Hasse is functorial for the differential identification of a prime-to-$p$ isogeny, and the two rational differential choices differ under pullback by a scalar whose $(p-1)$st power is one. This applies also to the old sources of the transports on $\mathcal S_r$. The quotient squares with the lines commute, so the tangents $\partial_C\xi_V$ form a transported family on the whole torsor.

In the horizontal coefficient calculation choose any splitting of the wild direction. The prime-to-$prN$ transports representing its kernel reduce on the horizontal centers to the isogenies just used, with their quotient squares. On the old sources these transports commute with $\sqrt{-p}$, hence are rational over $\mathbf F_p$ in the indicated descents. The first coefficient $H_{1,h'}$ there is evaluation of $f$ on the transported coordinate tangent at the center labelled by $h'\in\operatorname{Pic}(O_r)$. The two families of tangents differ at the initial object by a nonzero scalar and therefore by the **same** scalar everywhere. The horizontal shift by the prime above $p$ on the conductor-$r$ classes has order dividing two, so has zero additive logarithm. An initial translation of labels only changes each coordinate by a global constant. The zero and first moments $\sum H_1$ and $\sum s H_1$ vanish by the first two coefficients of the mixed calculation, independently of the third. Consequently
$$
 \boxed{\quad
       \dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)\ge3
         \quad\Longrightarrow\quad
       \sum_{(V,C)\in\mathcal S_r} u_q(V,C)u_{q'}(V,C)\,g_r(V,C)=0
              \qquad(q,q'\mid r).
       \quad}                                                       \tag{3}
$$
This includes $q=q'$. Indeed apply the quadratic coefficient in the tame directions of the cited calculation, or polarize its diagonal coefficient in odd characteristic. A nonzero sum proves the vanishing of the full usual primary by the known rank two and the Kummer exact sequence. The zero and first moments make the sum independent of the base object in (1). No local coordinate of a wildly ramified CM lift is needed in (1)–(3). Nonvanishing for infinitely many study primes is still required.
