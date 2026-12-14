# R3842 — One divided classical CM theta value on fixed elliptic curves tests the original Fermat digit at every large inert prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-divided-classical-cm-theta-value-on-fixed-elliptic-curves-tests-the-original-fermat-digit-at-every-large-inert-prime.md)。以下保留全部证明正文。

# One divided classical CM theta value on fixed elliptic curves tests the original Fermat digit at every large inert prime

*Intermediate result. All curves, points, markings and characteristic-zero differential frames in the final test may be fixed before the study prime is chosen.*

Let $K=\mathbf Q(\sqrt{-3})$, $\mathfrak o=\mathbf Z[\omega]$, and $q=19$ or $37$. Use the cubic ring class character $\nu=\nu_q$ of conductor $q$ for which the fixed Fermat twist has rank two. Write $w=\theta_K(\nu)$, $N=3q^2$, and let $p$ be any sufficiently large inert prime. Choose the old marking and its reduction at the study place as in the [divided toric period](../notes/2026-12-14-the-first-coordinate-of-the-crystalline-fermat-gram-vector-detects-the-inverse-rubin-value-by-a-divided-cm-period.md). There is a number field $F$, a finite list of framed and level-marked CM elliptic curves $(E_i,\alpha_i,\eta_i)$ over $F$, and coefficients $c_i\in F$, all independent of $p$, with the following property. Set $s=p+1$ and form the two normalized theta newforms of weight $s+1=p+2$
$$
 g_+(z)=\sum_{(\mathfrak a,q)=1}\nu(\mathfrak a)\,a^s Q^{N\mathfrak a},
 \qquad
 g_-(z)=\sum_{(\mathfrak a,q)=1}\nu(\mathfrak a)\,\bar a^s Q^{N\mathfrak a}.
                                                                         \tag{1}
$$
In these sums $\mathfrak a=(a)$ ranges over nonzero integral ideals. Since $6\mid s$, there is no choice of generator. Both theta rows are on the same fixed tame curve of level $N$ and nebentypus $\epsilon_K$. Use their algebraic weight-$p+2$ evaluations in the indicated frames and put
$$
              J_{q,p}=\sum_i c_i (g_+-g_-)(E_i,\alpha_i,\eta_i)\in F .
                                                                         \tag{2}
$$
At the place $\mathfrak p\mid p$ specified by the old marking the extension is unramified, after excluding finitely many primes. With $v_{\mathfrak p}(p)=1$ one always has $v_{\mathfrak p}(J_{q,p})\ge1$. Moreover
$$
 v_{\mathfrak p}(J_{q,p})=1
    \quad\Longleftrightarrow\quad
 v_p\bigl(R_q(\rho^{-1})\bigr)=2 .
                                                                         \tag{3}
$$
Here $R_q(\rho^{-1})$ is the original inverse specialization in the divided toric period formula. Either condition implies finiteness of the entire usual $p$-primary Tate–Shafarevich group of the fixed curve. No reduction of (2) at some other conjugate is being substituted for the marked one. The expression involves a single division by $p$, and requires no assumption on the two ordinary Artin refinements.

The construction uses the weight-$p+2$ angular divided theta already appearing, with one-sided weights, in the [level-$27$ calculation](../notes/2026-12-14-one-integral-angular-cm-difference-at-level-twenty-seven-reads-the-signed-original-rubin-derivative-on-a-single-classical-cm-line.md). That calculation forms a second product and projects at weight $p+3$. Here the full old ring character acts at both primes over $q$. The new identification is with the *individual* saturated transfer on the supersingular curve in weight one and its opposite fixed CM evaluation. The earlier [rational extreme period](../notes/2026-12-14-a-single-extreme-toric-period-gives-the-rational-square-class-of-each-fermat-central-value-and-the-marked-inert-first-digit.md) uses a definite algebra ramified at $3,\infty$. The points in (2) instead lie on the fixed split modular curve and the two forms have all their Fourier coefficients given by (1).

## The actual divided theta and its Hecke direction

The ideals in (1) have algebraic Hecke characters with infinity powers $s,0$ or $0,s$. Interchanging conjugate ideals realizes the latter by a holomorphic theta series with the opposite cubic label. At a rational prime dividing $q$ both characters are primitive on both split factors. The finite angular character $a\mapsto a^s$ is unramified, and its central restriction is the algebraic norm power; hence induction gives tame level $|D_K|q^2$ and finite central character $\epsilon_K$. The coefficient sums are integral and rational: conjugation both conjugates the finite cubic value and interchanges the two ideal generators in each one of the two sums. For every $a\in\mathfrak o$, $a^{p+1}$ and $\bar a^{p+1}$ reduce to $Na$ since $p$ is inert. Thus
$$
    G_1=(g_+-g_-)/p\in S_{p+2}(N,\epsilon_K;\mathbf Z_{(p)}),
        \qquad \bar g_+=\bar g_-=\Theta w=:G_0 .                         \tag{4}
$$
The identity holds at all Fourier indices, including $3,q,p$ and the multiples of $p$. It follows termwise in (1). Integrality on the good integral modular curve follows from the integral $Q$-expansion principle, after going to the fixed fine prime-to-$p$ level if necessary. Equivalently at an auxiliary component one takes the compatible old diamond trivialization. The numerator in fact has every rational Fourier coefficient divisible by $p$ in $\mathbf Z$.

At a good split prime $\ell=\lambda\bar\lambda$ the difference of the two eigenvalues in (1), divided by $p$ and reduced, is
$$
 d_\ell=(\nu((\lambda))-\nu((\lambda))^{-1})
                    \overline{(\lambda^{p+1}-\bar\lambda^{p+1})/p}.
                                                                         \tag{5}
$$
At each good inert prime it is zero. Write $\Lambda_\ell=\ell a_\ell(w)$ for the common residual eigenvalue. The eigenform identities before reduction give
$$
                (T_\ell-\Lambda_\ell)\bar G_1=d_\ell G_0.                 \tag{6}
$$
In particular the entire two-dimensional module generated by $G_0,\bar G_1$ is already in the native Artin primary, without projection of $\bar G_1$. For sufficiently large $p$ a split $\ell$ with $d_\ell\ne0$ exists by the split ray argument: choose nontrivial cubic old value and prescribe separately a norm-one first principal unit with nonzero logarithm in $(\mathfrak o/p^2)^\times$. A degree-one prime ideal in the resulting ray class exists. The residue class is independent of choices of unit generators since $\mu_6^{p+1}=1$. At a split $\ell$ formula (5) also reads $(p+1)\ell(\nu-\nu^{-1})\,\overline{p^{-1}\log\langle\lambda/\bar\lambda\rangle}$, using the logarithm on principal units. Thus its normalization relative to the true divided transfer is a single nonzero scalar, independent of $\ell$. The common degree multiplier $\ell$ appearing when using the bare weight-one sums is included on both sides.

## Comparison on the true supersingular Hodge line

Let $Y$ be the reduced supersingular divisor at the fixed tame level, $A$ the Hasse invariant and $B=\operatorname{KS}^{-1}(dA)|_Y$. This is a nowhere vanishing weight-$p+1$ section. Use the same KS sign in all expressions. Put $Z_j=G_j|_Y/B$, with reduction understood when $j=1$. The weight-one Serre derivative formula gives $Z_0=\pm w|_Y$. It is nonzero. For a good $\ell$ let $\mathcal T_\ell$ denote the weight-one bare sum, i.e. $\ell$ times the weight-one Katz operator. On pullback-normalized frames, $B$ at the target of an $\ell$-isogeny is $\ell$ times $B$ at its source. Consequently restriction followed by $B^{-1}$ carries the normalized weight-$p+2$ operator to $\mathcal T_\ell$. In particular (6) holds with $\mathcal T_\ell,Z_1,Z_0$. We have obtained an individual geometric supersingular generalized vector, and the split prime in (5) shows that it is outside the fixed line.

For the primitive positive-Lie CM transfers $v_1,v_2$ of the [weight-one transfer comparison](../notes/2026-12-14-the-fixed-cuspidal-weight-one-artin-vector-lies-in-the-reductions-of-the-two-actual-cm-transfers-with-a-nonzero-ordinary-quotient.md), the [unconditional socle theorem](../notes/2026-12-14-an-unconditional-socle-and-a-cyclic-positive-color-rankin-numerator-on-every-native-steinberg-block-at-all-large-inert-primes.md) gives $\bar v_2$ a unit multiple of $w|_Y$ and a basis $v_2,v'=(v_1-u v_2)/p$ of the integral saturation after unit normalization. Their divided trace, for the normalized weight-one Galois system, is a nonzero constant multiple of
$$
  (\nu((\lambda))-\nu((\lambda))^{-1})\,
                    \overline{p^{-1}\log\langle D((\lambda))/\bar D((\lambda))\rangle}
$$
at split primes and zero at inert primes. Here is the comparison before reduction. Put $z=\nu((\lambda))$, $u_\lambda=D((\lambda))/[D((\lambda))]=\lambda/[\lambda]$ and $u_{\bar\lambda}=\bar\lambda/[\bar\lambda]$, using the fixed unramified Teichmüller lift. The sixth-root factor of $D$ cancels in these principal units. The arithmetic eigenvalue of the true transfer labeled $c$ is $A_c=z^c u_\lambda+z^{-c}u_{\bar\lambda}$, for $c=1,2$. In the bare forward sum one divides by its central character $\epsilon_K(\ell)\omega^{-1}(\ell)$, so on this split prime the two eigenvalues are $[\ell]A_1,[\ell]A_2$. This is the central-double-coset convention in the [absolute reference cell](../notes/2026-12-14-an-absolute-unit-in-the-original-six-period-matrix-from-the-supersingular-residue-pairing-and-two-genuine-weight-one-eisenstein-sections.md), in its paragraph on the normalized and bare forward operators. Their divided difference is
$
 [\ell](z-z^{-1})(u_\lambda-u_{\bar\lambda})/p.
$
Since $[\lambda]^{p+1}=[\bar\lambda]^{p+1}=[\ell]$, the undiminished numerator in the classical formula (5) divided by $p$ is $[\ell](z-z^{-1})(u_\lambda^{p+1}-u_{\bar\lambda}^{p+1})/p$. The geometric sum of $p+1$ principal-unit factors comparing the two differences reduces to $p+1=1$ in $k$. This gives equality of the two raw divided eigenvalue differences modulo $p$, also when the difference vanishes. At inert primes both are zero. The unit in the comparison of vectors below is only the common choice of their socle normalization. There are $\kappa_p\in\bar k^\times$ and $\beta_p\in\bar k$ such that
$$
                    Z_1=\kappa_p\bar v'+\beta_p w|_Y .                   \tag{7}
$$
Indeed choose $\kappa_p$ to match the divided traces using $Z_0$ and $\bar v_2$ as the socle vectors. Then the difference is killed by $\mathcal T_\ell-\ell a_\ell(w)$ for every good $\ell$. Both vectors lie in the actual Artin primary, and its entire good socle is precisely $kw|_Y$. This last assertion is essential when the two transfers do not fill the whole Hodge block.

Now apply the same fixed old matrix unit and the same negative toric functional $P_-$ to (7). On the fixed vector its value is zero: already $P_-(v_2)=0$ in characteristic zero, and $\bar v_2$ is a nonzero multiple of the fixed vector. The period calculation (6) in the divided toric period theorem gives
$$
       v_p(P_-(v'))=\tfrac12 v_p\bigl(R_q(\rho^{-1})\bigr)-1 .            \tag{8}
$$
The unconditional socle theorem supplies precisely the required saturation and the positive denominator at all the primes under consideration. Thus $P_-(Z_1)\ne0$ is equivalent to the right side of (3). In particular (7) needs neither a choice of a complement to other generalized vectors nor a formula for the unit $\kappa_p$. The first divided coefficient in (5) is an actual unit at the split ray used to compare the vectors. Neither $\kappa_p$ nor a higher power of $p$ enters (2).

## Fixed characteristic-zero points and differential normalization

Here is a choice of the data in (2). Start from the CM curve $E_0$ with endomorphism ring $\mathfrak o$, the standard old CM base marking, and a nonzero algebraic invariant differential $\alpha_0$. Go to one fixed full old marking cover if needed. At $3$ use the lattice $\mathfrak o_{K_3}$ term of the normalized $27$-to-$3$ trace, with the same closed-prime line as in (8). At $q$ keep the specified open torus character line, with the same ordering on the Hodge argument as in $P_-(v')$. Choose once a nonzero finite compact matrix unit from the minimal line to this line, taking the transpose on the Hodge argument when the source projector was transposed. For example the minimal conductor-two vector at $q$ first goes by the fixed midpoint lattice change to the split-diagonal invariant line in the finite principal type. The distinct cubic inducing characters make that line one-dimensional on the open orbit. The fixed finite group algebra then carries it to the negative test line. The matrix units and their inverses on these rank-one lines have denominators supported on a fixed finite set. The analogous move at $3$ uses the rank-one old matrix projector in the finite type $\operatorname{Ind}(1,\epsilon_3)$. These operations are in geometric weight one on $Z_j$, so no new weight-dependent finite group projector is being chosen.

Expand that operator followed by the actual old torus sum. In the class-number-one field $K$ the finite torus representatives may be taken to be units. Their weights are $s_-^{-1}$ in the ordered Hodge functional of the divided period theorem, where $s_-(a)=D((a))\nu^{-1}((a))/a$. On the local unit groups this is fixed old data. In the section “The two toric tests on one input” of the divided period calculation, its two paragraphs beginning “For signs” and “Write $P_h(v_c)$” identify the smooth component of $\Omega_-=\tau\nu^{-1}$ on $\mathfrak o_{K_p}^\times$ as the inverse tautological Teichmüller character. The positive Lie line transforms by the tautological character. Their product on these units is identically one. Hence the frame at $p$ can be fixed to the one from $\alpha_0$, and integrating this constant does not produce a varying list of marked points. The same paragraph identifies the remaining integral with the finite sum of old unit translates, since $K$ has class number one. This passage is made for the integral transfers and then reduced, as in (8). The old averaging factors are fixed; including the Haar average at $p$ changes the common measure by at most a $p$-unit, which does not affect a unit test. The resulting weight-one functional, up to a single common unit, has the form
$$
                     h\longmapsto\sum_i b_i\,h(E_i,\alpha_i,\eta_i) .   \tag{9}
$$
Here the $b_i$ are the coefficients of that finite operator and torus average. Each summand is represented by changing a fixed old marking and applying a fixed prime-to-$p$ isogeny or quasi-isogeny $\phi_i:E_0\to E_i$. Take $\phi_i^*\alpha_i=\alpha_0$. All these modular points, differentials, isogenies, finite character values and operator coefficients are defined over a single number field $F$. For example one may adjoin all the old torsion required by the finite list of kernels and markings and the finite character values to a field of definition of the initial framed CM curve. Exclude the finitely many bad places, denominators, zero reductions of the chosen differentials, and ramified rational primes of $F$. The remaining reductions reproduce (9) at the study place, with the old component, matrices and torus weights intact. This construction fixes the terms even if several of their reductions coincide at a particular prime.

If $d_i$ is the positive rational degree of this transport (one for a change of marking), the KS transport formula gives
$$
                    B(E_i,\alpha_i)=d_i B(E_0,\alpha_0)\quad\text{in }k
                                                                         \tag{10}
$$
after reduction and any required residue-field extension. For an inverse transport the reciprocal degree appears. Indeed the Hasse scalars agree on the prime-to-$p$ isogeny deformation chart in pullback frames, while KS for the square of the differential changes by the degree. Central multiplication by an old rational integer $b$ is consistent with this rule because $b^{p+1}\equiv b^2\bmod p$. Formula (10) is an identity on the supersingular fiber. It requires no characteristic-zero lift of the Hasse derivative.

Set $c_i=b_i/d_i$ in (2). By the integral modular interpretation in (4), division of the characteristic-zero evaluations by $p$ gives precisely the reductions of $G_1$. Equations (9) and (10) now identify $P_-(Z_1)$ with a common unit times
$$
        B(E_0,\alpha_0)^{-1}\,\overline{J_{q,p}/p}.
$$
The inverse exists because the Hasse divisor is simple. This proves (3) in the fixed characteristic-zero differential frames. The number of terms, field, level and old correspondences in (2) are bounded independently of $p$; the two modular forms still have weight $p+2$. A cross-prime upper bound of one on the marked valuation for infinitely many $p$ remains open.
