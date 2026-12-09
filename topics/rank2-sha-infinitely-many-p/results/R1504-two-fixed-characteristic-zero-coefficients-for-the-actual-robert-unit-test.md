# R1504 — 同一特征零水平序列的两项精确给出原Robert单位判据

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-two-characteristic-zero-horizontal-coefficients-for-the-first-quadratic-robert-residue.md)。以下保留全部证明正文。

# Two coefficients of one characteristic-zero expansion for the first local quadratic Robert residue

Let $E:y^2=x^3+225$ with $K=\mathbf Q(\sqrt{-3})$ and $\omega=dx/(2y)$. Fix the smoothing ideal $\mathfrak l$ and the old orbit $\mathcal A$ of 648 points of $E[90]$ from [the first anticyclotomic trace](../notes/2026-12-09-a-full-angular-trace-of-weight-one-in-the-first-anticyclotomic-field-of-the-coefficient-225-curve.md). Let $s=N\mathfrak l$, and let $H_s=E[\mathfrak l]$. Write $f={}_{\mathfrak l}\theta_E^{-1}$, so that $\operatorname{div} f=H_s-s[O]$. The normalized local coefficient $s_p$ for the augmentation parameter on the anticyclotomic Iwasawa algebra is the valuation of the quadratic coefficient of the signed elliptic-unit reciprocity series. We use its normalization in [the local quadratic derivative](../notes/2026-12-09-the-local-quadratic-derivative-of-the-actual-robert-products-and-four-honda-coefficients-at-an-inert-prime.md), including $s_p=+\infty$ for the zero coefficient. The primes studied here are supersingular.

We construct algebraic numbers $h_n$, independent of $p$, for which at every sufficiently large rational prime $p\equiv-1\bmod90$,
$$
\begin{gathered}
 h_{p+1}\in p\mathcal O,\qquad h_{2p+2}\in\mathcal O,\\
 s_p=0\quad\Longleftrightarrow\quad
    h_{2p+2}+2a_p^2\,h_{p+1}/p\ne0\pmod p,\\
 a_p=\binom{(p-1)/2}{(p-2)/3}225^{(p+1)/6}\in\mathbf F_p^\times .
 \tag{1}
\end{gathered}
$$
Here $\mathcal O$ can be the integers of a completed unramified field containing the markings at $p$. The coefficient of the modular germ and the formal horizontal vectors below are taken with the specified differential. In particular (1) compares a single sequence at indices growing linearly in the rational study prime.

## The old level and a weight-one function on the elliptic moduli problem

Over a fixed number field choose a full level-$90$ marking identifying the old points, and include $H_s$ as a cyclic subgroup of order $s$. Invert $6\cdot90s$ and finitely many additional rational primes once. This is a smooth fine modular curve near the given point, after a fixed extension if necessary. Write $E'$ for the family, $H_s'$ for its marked subgroup and $\mathcal A'$ for the same set of labels on the varying curve. The divisor
$$
                           H_s'-s[O]
$$
is fibrewise principal: the sum of the elements of the odd-order cyclic subgroup is zero. Its line bundle is therefore pulled back from the base, locally at the marked point, by the relative Picard scheme. Trivialize that factor and let $f'$ be a function with this divisor. In any two trivializations the functions differ by a unit from the base, so the *relative* differential $d\log f'$ is the same. The points in $\mathcal A'$ lie off the support throughout this germ. Thus
$$
              \mathcal F(E',\omega')=
                \sum_{A'\in\mathcal A'}(d\log f'/\omega')(A')
              \tag{2}
$$
is integral and transforms by $b^{-1}$ when $\omega'$ is multiplied by $b$. Its value at $(E,\omega)$ is $J(O)=0$ by the full trace theorem just cited. This construction uses a cyclic level subgroup on the family. It does not require multiplication by an element generating $\mathfrak l$ on its non-CM fibres.

Fix a prime on the given ray and write $F=K_p$, $q=p^2$, $r=p+1$. We may make an unramified base change to a complete strictly henselian integer ring $W$ to discuss the deformation and its full markings. The marked prime-to-$p$ torsion sections and subgroup lift uniquely from the special fibre once the elliptic deformation is fixed. By Serre–Tate theory the marked formal base is the deformation space of the height-two connected $p$-divisible group. Identify the completion of $E$ with the Honda Lubin–Tate formal group of parameter $\pi_0=-p$, using the strict isomorphism. Indeed the elliptic coordinate $t=-x/y$ has differential $\omega$ at zero, $[-p]$ reduces to $q$-power Frobenius, and the two Lubin–Tate groups for $-p$ have an isomorphism with linear coefficient one over $\mathcal O_F$. Denote the universal deformation by $\mathcal G_u$ in the $p$-typical coordinate $T$, and let $\omega_u$ be its invariant differential with value $dT$ at zero. This specifies an integral elliptic Hodge basis by restriction to the connected formal group. Its value at $u=0$ is $\omega$. Write
$$
                    F_p(u)=\mathcal F(E_u,\omega_u)=\sum_{k\ge0}f_k u^k
                          \ \in W[[u]],\qquad f_0=0.                 \tag{3}
$$
The deformation parameter and these coefficients depend on $p$.

For each cyclic $C\subset E[p^2]$ of order $p^2$, mark the quotient $E_C=E/C$ by the images of the old points and subgroup under $\phi_C:E\to E_C$. Its special-fibre marking is the *same* marked point used for (3). Indeed the special kernel is the unique connected subgroup of length $p^2$ in the one-dimensional formal group, with equation $T^{p^2}=0$. The quotient map on the special fibre identifies with relative $q$-Frobenius. Under the model over $\mathbf F_q$ this is $[-p]$ on the elliptic curve. It acts identically on the full level $90$ since $-p\equiv1\bmod90$ and carries $H_s$ to itself since $p\nmid s$. The prime-to-$p$ marking on $E_C$ is the unique lift of *this* marking. In particular the value of (2) at $E_C$ is given by the logarithmic derivative of $\mathcal N_C f$ at $\phi_C\mathcal A$, for its divisor is $\phi_C H_s-s[O]$. A scalar by which the two rational functions differ disappears from their relative logarithmic derivatives.

With this marking let $u_C$ be the quotient deformation parameter. These are the level-two quasi-canonical lifts. For example the lattice for a generator of $C$ differs from the original by enlarging one $\mathbf Z_p$-direction by $p^{-2}$. Its multiplier order is $\mathbf Z_p+p^2\mathcal O_F$. Equivalently these are the reductions and marked isogenies defining Gross's liftings in §5 of [*On canonical and quasi-canonical liftings*](https://archive.mpim-bonn.mpg.de/id/eprint/3578/1/preprint_1985_30.pdf). Gross's Proposition 5.3(2),(3) gives
$$
             v_F(u_C)=1/(p(p+1)),\qquad v_F(p)=1.
             \tag{4}
$$
The statement is invariant under replacing a genuine integral deformation coordinate through its canonical point by any other one. The base change from $\mathcal O_F$ to the unramified base does not affect (4).

## Tame rotation and the differential of the actual quotient

Take the universal Hazewinkel family with $v_1=u,v_2=1$ and all further $v_i=0$ over $\mathbf Z_p$ for uniformizer $\pi_0=-p$. Write its logarithm $\ell_u(T)=\sum_{k\ge0} b_kT^{p^k}$. The recursion is $b_0=1$, $b_{-1}=0$ and
$$
              \pi_0 b_k(u)=b_{k-2}(u)+b_{k-1}(u)u^{p^{k-1}}
              \quad(k\ge1).                                        \tag{5}
$$
See [Gross–Hopkins, §§5, 13](https://math.bu.edu/people/jsweinst/AWS/Files/GrossHopkinsEquivariantVectorBundles.pdf). For $\alpha\in\mu_{q-1}\subset\mathcal O_F^\times$, induction gives $b_k(\alpha^{1-p}u)=\alpha^{1-p^k}b_k(u)$ since $\alpha^{p^2}=\alpha$. The linear map $T\mapsto\alpha T$ gives an isomorphism from $\mathcal G_u$ to $\mathcal G_{\alpha^{1-p}u}$. It multiplies the pullback of the indicated Hodge basis by exactly $\alpha$.

Let $\lambda_C$ be defined by $\phi_C^*\omega_{u_C}=\lambda_C\omega$ on formal groups. The source CM action takes $C$ to $\alpha C$; the induced formal-group isomorphism on the targets reduces to $\alpha^q=\alpha$ relative to their $q$-Frobenius framings. Applying the universal deformation property with that change of framing and the displayed linear isomorphism gives
$$
             u_{\alpha C}=\alpha^{1-p}u_C,\qquad
             \lambda_{\alpha C}=\lambda_C .                         \tag{6}
$$
For the second identity, the source endomorphism pulls the differential back by $\alpha$, and the target isomorphism just described pulls it back by the same $\alpha$. The square of the two quotient homomorphisms commutes. The universal isomorphisms with the fixed special-fibre identification are unique by rigidity of maps of finite-height $p$-divisible groups over complete local rings (or on their nilpotent thickenings, followed by passage to the limit). This argument only uses an isomorphism of formal groups to check (6). It does not transport any old point by a nonalgebraic formal endomorphism. The marked elliptic evaluations at each of the two points of the modular curve separately were identified before (5).

In a fixed angular class $j(C)$ the $r$ cyclic groups form one orbit of $\mu_{q-1}$ with stabilizer $\mu_{p-1}$. Fix $C$ in class zero and set $v=u_C^r$. Then $v$ has valuation one in the normalization $\nu=pv_F$ of the degree-$p$ anticyclotomic local field, and so does $\lambda_C$ by the isogeny valuation in the first trace theorem. Let $\xi$ be its full generator trace and $B_p$ the total of the first-layer parent terms there. Equation (6), followed by finite averaging of the convergent integral series, yields
$$
                  \xi+B_p=r\lambda_C\sum_{m\ge0} f_{mr} v^m .
                  \tag{7}
$$
In particular all unit weights from the differential of the quotient are retained. Since $B_p\in p\mathcal O_F$, $f_0=0$, and $\nu(\xi)\ge3$, the term of valuation two would be unique if $f_r$ were nonzero in the residue field. Therefore $f_r\in pW$. Here it matters that the coefficient ring $W$ is absolutely unramified. The term with index $m=1$ now has valuation at least $p+2$, and all terms of index at least three have valuation at least four. Using the precision and the strict unit test of the trace theorem gives
$$
                      s_p=0\quad\Longleftrightarrow\quad
                      f_{2r}\not\equiv0\bmod p .                    \tag{8}
$$

## A fixed characteristic-zero coordinate and the integral comparison

At the original marked point of the fine curve in characteristic zero use the basis
$$
                      \omega=dx/(2y),\qquad \eta=x\,dx/(2y)
$$
of $H^1_{\mathrm{dR}}(E)$. Write $e_0,e_1$ for their unique formal horizontal extensions for the Gauss–Manin connection. Their coefficients in any algebraic local parameter lie in the fixed field of definition of the marked point: they are obtained by solving a first-order linear differential equation over that field in characteristic zero. For the Hodge line write its generator in the form $e_0+w e_1$. This defines a formal parameter $w$ at the point. Indeed the Kodaira–Spencer map for a fine modular curve is invertible, so the derivative of the Hodge line in its horizontal trivialization is nonzero. This construction chooses the representative of the line with $e_0$-coefficient one. Define
$$
                  H(w)=\mathcal F(E_w,e_0+w e_1)=\sum_{k\ge0}h_k w^k.
                  \tag{9}
$$
The $h_k$ in (9) are the fixed algebraic coefficients used in (1). No $p$-integrality of a horizontal basis to arbitrarily high order is assumed.

We give the precise comparison of these differentials with the horizontal coordinates of the Gross–Hopkins map. The universal vector extension crystal of the elliptic $p$-divisible group with its Hodge filtration computes the elliptic de Rham bundle with Gauss–Manin connection. In the convention dual to the Lie algebra of the universal extension of the elliptic group itself, this identifies its invariant one-forms with $H^1_{\mathrm{dR}}(E)$ and sends the invariant differential of the formal group to the elliptic Hodge line. This is the filtered comparison of Mazur–Messing, summarized with its connection and the identity on the graded pieces in [Howe, Theorem 2.6.1](https://www.ams.org/btran/2020-07-06/S2330-0000-2020-00052-1/S2330-0000-2020-00052-1.pdf#page=15). Equivalently one applies the statement for the dual abelian scheme and dualizes. The resulting module of invariant one-forms of the formal universal extension is $\operatorname{RigExt}(\mathcal G_u,\mathbf G_a)$ in the conventions of Gross–Hopkins §§8, 21–22. Its Hodge class has representative $\ell_u(T)$, the actual logarithm with leading term $T$.

At the canonical fibre put $g_0=\ell_0(T)$ and $g_1=\ell_0(T^p)/\pi_0$. They are an integral basis of the module of rigidified extensions, by Gross–Hopkins, Proposition 13.8. The CM eigenvalues for $\alpha\in\mu_{q-1}$ are $\alpha,\alpha^p$ respectively. Thus under the comparison
$$
                     \omega=g_0,\qquad \eta=c_p g_1,\qquad c_p\in W^\times.
                     \tag{10}
$$
Indeed $\omega$ has the stated formal logarithm; the cubic action on $\eta=x\omega$ has eigenvalue inverse to the one on $\omega$ since $x([u]P)=u^{-2}x(P)$ for the actual endomorphisms $u\in\mu_3$. This separates both lines at the primes under consideration. The two elliptic classes form an integral basis outside the fixed bad primes, either from the smooth Weierstrass model or by their unit residue pairing at $O$.

We compute the residual scalar in (10), keeping the integral coboundary in the definition of the rigidified extension. Use the formal elliptic coordinate $t=-x/y$ and set $z=\ell_0(T)$. A primitive of the second-kind form $\eta$ on the punctured formal neighbourhood is $-\zeta_{\mathrm W}(z)$, where $\zeta_{\mathrm W}'=-\wp$. Its principal part is $-t^{-1}$. Modulo an integral regular series the representative of $\eta$ in the formal extension is
$$
                 \rho(T)=-\zeta_{\mathrm W}(z)+1/t .
                 \tag{11}
$$
Here is an integral verification of this prescription. In the plane model with the second variable $Y=2y$, [Fonseca–Matthes, Example 2.1](https://msp.org/ant/2025/19-7/ant-v19-n7-p03-s.pdf#page=15) describes the universal additive extension by two affine charts differing in the additive coordinate by $q'(x)/(6Y)=x^2/y$, where $q(x)=4x^3+900$. In the punctured chart the lift of $\eta$ is represented by its second-kind primitive together with the additive coordinate, the sign being chosen to give derivative $+\eta$ on the zero section of this chart. Changing to the chart at $O$ subtracts the principal part of this primitive. Explicitly $x^2/y=-xt=-1/t+O(t)$, with integral regular remainder. Hence the corrected regular primitive is $-\zeta_{\mathrm W}(z)-x^2/y$, which differs from (11) by an integral regular series. One can check the invariant differential without zeta notation: on the punctured chart with fibre coordinate $b$ use $\eta-db$. On the chart with $b_0=b-x^2/y$ it becomes $\eta-d(x^2/y)-db_0$, regular at $O$. Its de Rham class on $E$ is $\eta$ by these two connection forms. Globally this regular differential on the universal vector extension is invariant in characteristic zero, by Fonseca–Matthes, Proposition 2.5 and its preceding computation of global forms. The fibre coordinate can be negated to give the positive additive coordinate of the rigidified extension. Thus the integral formal section $b_0=0$ yields precisely the corrected primitive. Its constant term is taken to be zero. Any other integral formal section adds an integral series. This identifies its class in precisely the quotient of quasilogarithms by integral series in Gross–Hopkins, Proposition 8.5.

In particular $\rho(T)-c_p g_1(T)$ is integral. Since $[T^p]g_1=1/\pi_0=-1/p$, differentiation gives
$$
                c_p\equiv-[T^{p-1}]\bigl((\eta+d(1/t))/dT\bigr)
                         \equiv -a_p \pmod p.                       \tag{12}
$$
Indeed $t$ is a strict integral coordinate change, so the coefficient of degree $p-1$ in $d(1/t)/dT$ is $p$ times an integral coefficient of its Laurent series. For the other term the Cartier operator in characteristic $p$ gives $\mathcal C(x\omega)=a_p\omega$. Explicitly the coefficient of $x^{p-1}$ in $x(x^3+225)^{(p-1)/2}$ is precisely the binomial factor of (1), and no other exponent congruent to $p-1$ occurs in its degree range. The local Cartier formula at $O$ in Laurent parameter $T$ gives the same value for the constant term of $\mathcal C(\eta)/dT$ to the $p$th power. The Honda differential has reduction $dT$ and $a_p\in\mathbf F_p$. This proves (12), including the sign belonging to $\pi_0=-p$.

## The two horizontal coefficients

In Gross–Hopkins (21.6), (21.13)–(21.16) and §22, the two horizontal linear forms are normalized to be dual to $g_0,g_1$ at $u=0$. Their values on the actual Hodge element $\ell_u$ are the functions
$$
 \Phi_0=\lim_{n\to\infty}\pi_0^n b_{2n}(u),\qquad
 \Phi_1=\lim_{n\to\infty}\pi_0^{n+1} b_{2n+1}(u).
$$
One can use (5) to compute the truncations needed here. At $k=1$ one has $\pi_0 b_1=u$; at $k=2$ one has $\pi_0 b_2=1+u^{p+1}/\pi_0$. At every $k\ge3$ the additional term contains $u^{p^{k-1}}$, a multiple of $u^{2p+3}$. Induction separately in the even and odd indices gives
$$
              \Phi_0=1-u^{p+1}/p+O(u^{2p+3}),\qquad
              \Phi_1=u+O(u^{2p+3}).
$$
These truncations are taken over the fraction field, in the *horizontal* trivialization, and include the scalar in the Hodge line. It follows from (10) that the standard strict differential at $u$ corresponds to $\Phi_0 e_0+(\Phi_1/c_p)e_1$. Substitution in the same marked modular function (2), which scales inversely with the differential, gives the identity of characteristic-zero formal series
$$
                F_p(u)=\Phi_0(u)^{-1}\,
                 H\!\left(\frac{\Phi_1(u)}{c_p\Phi_0(u)}\right).
                 \tag{13}
$$
In particular no evaluation of the horizontal series at a highly ramified point is necessary. We evaluate the integral series (3) at that point in (7), and compare only its low coefficients to (9) in (13).

Since $h_0=0$, the coefficient at $r$ in (13) is $c_p^{-r}h_r$. The coefficient at $2r$ is
$$
                 f_{2r}=c_p^{-2r}h_{2r}+
                               (r+1)c_p^{-r}h_r/p .                 \tag{14}
$$
Every summand comes either from degree $2r$ of $H$ or from degree $r$ and the first nonconstant term of $\Phi_0^{-(r+1)}$. Equation (8) and its proof now give $h_r\in pW$, and (3) and (14) give $h_{2r}\in W$. Since $c_p^r\equiv a_p^2\bmod p$ and $r+1\equiv2\bmod p$, multiplying (14) by $c_p^{2r}$ proves (1).

The integrality and test refer to the specified two orders of this one fixed algebraic weight-one germ. The operators that define the signed Robert residue and its local Selmer interpretation were kept in (7) and (8). Formula (1) supplies their value modulo $p$; it does not determine the proportion of primes where the residue is nonzero.
