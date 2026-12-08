# The same fixed determinants at both reduction types

Use the original degree-360 Hermite rows \(J_A,J_B\) for \(E_{225},E_{-200}\) and the degree-72 row \(J_D\) for \(E_{-648}\), in their physical Néron charts, as in [the supersingular determinant bounds](2026-12-08-joint-determinants-of-the-original-hermite-derivatives-at-two-and-three-supersingular-weights.md). Make the following fixed change on the sequence of even derivatives:
\[
       K_A(n)=J_A(n),\qquad K_B(n)=J_B(n),\qquad
       K_D(n)=5^{n/2}J_D(n).
\]
The third factor is an ordinary integer. No map of elliptic curves of degree five is involved. For **every** positive even \(n\) define one fixed algebraic array and its minors
\[
               U_I(n)=\det(K_i(jn))_{i\in I,\;1\le j\le r},
       \qquad I\subset\{A,B,D\},\quad r=|I|\in\{2,3\}.
\]
Put \(w_2=5,w_3=9\), and \(\varepsilon_p=(\frac{-3}p)\) for \(p>3\). For every sufficiently large rational prime \(p\) where all the curves indexed by \(I\) have infinite **usual** \(p\)-primary Tate–Shafarevich group, one has, simultaneously for all \(h\ge1\),
\[
 \begin{split}
 v_p U_I\big(2(p-\varepsilon_p)h\big)
 &\ge w_r(1+v_p h)\\
 &\quad+\begin{cases}
    \displaystyle\sum_{j=1}^r\left(v_p((2jh)!)
            +v_p\binom{(p+1)2jh}{2jh}\right),&\varepsilon_p=-1,\\
    0,&\varepsilon_p=1 .
  \end{cases}                                                     \tag{1}
 \end{split}
\]
The only exceptions in this statement are the finitely many fixed primes of the models, normalizations, old conductors and applicable ordinary or supersingular comparison theorems and the numerical cutoff \(p\ge17\). There is no condition on a split Frobenius class in the auxiliary old-mark field. We give the ordinary argument independently of any Fourier-transform identity that needs that condition. The factor two in the sampling index protects both the original twelve-divisible weights and the Teichmüller part of the fifth-power correction.

### Supersingular primes

Use \(e=p+1\), \(\beta_{d,p}=d\beta_p\) and the Tate functions (5) of the preceding note. For the degree-360 rows evaluate them at \(2X\). For the degree-72 row replace that series by
\[
                  (5^{p-1})^X\,\mathcal D_{s_D}(2X).
\]
This principal-unit power is defined by its ordinary exponential over \(\mathbf Z_p\). Its coefficient of \(X^\ell\) has valuation at least \(\ell-v_p(\ell!)\ge\min(\ell,5)\) for \(p\ge17\) (including \(\ell=0\)); the coefficients tend to zero. Convolution therefore preserves the bounds \(\min(\ell,5)\) on the Taylor coefficients, since \(\min(a,5)+\min(b,5)\ge\min(a+b,5)\). It also preserves a zero constant and linear term. If the \(D\)-row is present, the equality of its specialization to the same column factor as those of the other rows follows from
\[
       \frac{5^{(p+1)X}}{5^{2X}}=(5^{p-1})^X
                         \qquad(X\in\mathbf Z_{\ge0}).
\]
Indeed at \(n=2(p+1)X\) its fixed normalization is \(5^{n/2}\), whereas the change from \(\beta_{72,p}\) to \(\beta_{360,p}\) costs \(5^{-2X}\). This equality on integral \(X\) suffices; no analytic meaning is assigned to \(5^X\) alone. At the \(j\)-th column \(X=jh\), every row's remaining scalar is
\[
       \frac{p^{2jh}(2jh)!}{(2ejh)!\,\beta_{360,p}^{\,2jh}},
\]
of valuation \(-v_p((2jh)!)-v_p\binom{2ejh}{2jh}\). Now alternate the normalized Taylor rows with exponents \(2,3,\ldots\) as in the preceding note. Their determinant belongs to \(p^{w_r}X^{w_r}\mathcal O\langle X\rangle\); dividing the displayed column factors proves the inert line of (1).

### All ordinary primes and the nonunit part of a moment

Let \(p\) be any sufficiently large split prime. Fix one of the two ordinary embeddings. All sections here are formalized on the same curve \(E_1\) using \(dz=dx/(2y)\). Over the integers of the completed maximal unramified extension choose one isomorphism \(\widehat{\mathbf G}_m\to\widehat E_1\), taking the Néron Lie coordinate to \(z=\Omega_*\log(1+T)\), where \(\Omega_*\) is a unit. Each \(s_i\) gives a bounded integral Amice measure \(\mu_i\) on \(\mathbf Z_p\) in this single frame. For completeness, on \(E_1\) the ordinary normalized odd integral sigma series satisfies \(-D^2\log\sigma_p=x+c\). The order-three automorphism and uniqueness in Mazur–Stein–Tate force \(c=0\); oddness and its leading coefficient then identify the Lie expansion with the fixed \(\sigma(z)\). For every indicated degree the section \(\sigma^d x^{d/2}\) is an integral unit in \(t=-x/y\): use the integral series \(\sigma_p(t)/t\) with unit constant and \(t^2x(t)\) with unit constant. The remaining factor \(s_i/(\sigma^d x^{d/2})\) is the fixed elliptic function integral and regular at \(O\) outside the fixed exclusions. This gives all three integral Amice series on composition with the formal-group isomorphism. This part uses only ordinary good reduction; the congruence \(\pi,\bar\pi\equiv1\) modulo the old level in the separate opposite-cell identity was required for its specific finite Fourier identification. [Mazur–Stein–Tate, Theorem 1.3](https://ems.press/content/book-chapter-files/27479), [the ordinary measure construction, (1)](2026-12-08-the-two-ordinary-theta-measures-and-the-bounded-height-cells-in-the-opposite-cm-ray.md).

For every positive integer \(n\) we then have
\[
       \int_{\mathbf Z_p} x^n\,d\mu_i(x)=\Omega_*^n J_i(n),\qquad
       \int_{p\mathbf Z_p}x^n\,d\mu_i(x)\in p^n\mathcal O .        \tag{2}
\]
The second assertion uses boundedness of the actual measure, since \(x^n/p^n\) is integral and continuous on \(p\mathbf Z_p\). It permits the entire nonunit part to be retained as a quantified error at every positive weight. No evaluation of its individual old translates is being extended to a new ray.

Use the ordinary Katz bound in the same primitive central normalization. For any of these three curves at its split good prime, a whole infinite usual primary gives Selmer corank at least four. The augmentation order of its \(\mathfrak q\)-Katz series on the anticyclotomic line is at least this corank. The reasons for this ordinary input are the CM main conjecture for the \(\mathfrak q\) branch, the usual Selmer restriction to \(K\) identified with one of the conjugate summands, and injectivity of restriction on its tame nontrivial \((p-1)\)-inertia to the pro-\(p\) anticyclotomic extension. These checks apply to each fixed sextic twist after the fixed bad exclusions; its old Hecke character has exponent dividing six. The Katz measure in the primitive ordinary differential frame is integral before restriction. At \(n=(p-1)b>0\) its anticyclotomic parameter has valuation \(1+v_p b\), and each of the two omitted ordinary Euler arguments has valuation \(n>0\). The factors one minus these arguments are units. Thus for the bad row
\[
                     v_p H_i((p-1)b)\ge4(1+v_p b).                  \tag{3}
\]
No condition at the constant Euler factor of a rank-zero reference is needed. [Integral primitive interpolation and augmentation bound, (4)–(5)](2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md), [ordinary test on the two scalar-five axes](2026-12-08-both-rank-two-measures-at-the-same-primitive-label-and-the-exact-norm-of-their-elliptic-unit.md).

Take \(b=2p^a\). The weight satisfies \(12\mid n\) throughout. The fixed algebraic calibration \(H_i(n)=A_i B_i^nJ_i(n)^2\) with \(A_i,B_i\) units outside fixed primes holds for the two scalar-five rows and for the degree-72 row in this weight class, as proved in the preceding note. Consequently (3) implies
\[
                  v_p J_i(2(p-1)p^a)\ge2(1+a).                     \tag{4}
\]
All three rows in (4) use the full Hermite derivative, including its original factorial. There is no division by a varying reference moment.

Now define
\[
   M_i(X)=\int_{\mathbf Z_p^\times}
        \exp\!\big(X\log(x^{2(p-1)})\big)\,d\mu_i(x)
           \quad\in\mathcal O\langle X\rangle .
\]
The logarithm here belongs to \(p\mathbf Z_p\); the coefficient at \(X^\ell\) is integral of valuation \(\ge\ell-v_p(\ell!)\ge\min(\ell,5)\) for \(p\ge17\). This bound tends to infinity with \(\ell\) in its first form, proving the uniform convergence needed for termwise integration. Applying (2) and (4) along \(X=p^a\) gives \(v_p M_i(p^a)\ge2(1+a)\) for a bad row: the omitted term has valuation at least \(2(p-1)p^a\ge2(1+a)\). First let \(a\to\infty\) to get \(M_i(0)=0\). Then divide by \(p^a\) and take the same limit, getting \(M_i'(0)=0\). These implications apply at every split prime under consideration, even when an opposite-cell formula has not identified the mass of the zero residue class there.

Retain \(M_A,M_B\) and multiply \(M_D\) by the integral exponential \((5^{p-1})^X\). The constant and linear vanishings and the stated Taylor bounds are preserved. For integers \(X=jh>0\) these functions now specialize to
\[
             \Omega_*^{\,2(p-1)jh}K_i(2(p-1)jh)
                        \pmod {p^{\,2(p-1)jh}\mathcal O},
\]
using the full nonunit error of (2). All entries are integral, so the determinants of the integral rows and of these full scaled derivatives agree modulo \(p^{2(p-1)h}\). The bound \(2(p-1)h\ge w_r(1+v_p h)\) holds for \(p\ge17\): \(p^a\ge a+1\) and \(h\ge p^{v_p h}\). Alternating the Taylor expansions, with the same distinct exponents as in the inert proof, gives (1) after removing the common unit in each column. This completes the all-prime comparison. A proof that one of these fixed determinants actually falls below its bound at infinitely many study primes is still needed for an infinite-prime finiteness conclusion.
