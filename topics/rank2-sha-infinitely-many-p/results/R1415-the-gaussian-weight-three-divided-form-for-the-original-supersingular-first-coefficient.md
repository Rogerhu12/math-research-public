# R1415 — 原首系数的Gaussian整差、真实参考单位与超奇异CM取值

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-gaussian-weight-three-divided-form-for-the-original-supersingular-first-coefficient.md)。以下保留全部证明正文。

# An integral Gaussian weight-three divided form for the original supersingular first coefficient

Write \(K=\mathbf Q(\delta)\), \(\delta=i\sqrt3\), \(\omega=(-1+\delta)/2\). Fix a sufficiently large \(p\equiv5\bmod12\), set \(r=(p+1)/2\) and fix a place above \(p\) throughout. This prime is inert in \(K\) and split in the *other* field \(L=\mathbf Q(i)\). Use one of the following physical pairs of scalar \(\alpha\):
\[
 (C,R,\alpha)=(E_{225},E_{5625},5),\quad
 (E_{-200},E_{25},5),\quad(E_{-648},E_{81},1),\qquad
 E_b:\ y^2=x^3+b .
\]
The sections \(s_C,s_R\) are the respective complete old Yang rows on \(E_1\), of common degree 360 or 72 within each pair. Scale \(s_R(0)=1\); the fixed target scale may be any of the previously calibrated ones. Put \(J_i(n)=s_i^{(n)}(0)\) in the chart \(dz=dx/(2y)\). We construct two integral holomorphic modular forms of weight \(p+2\), denoted \(K_{C,p},K_{R,p}\), at a level prime to \(p\) which is allowed to grow with \(p\). Both are differences of Gaussian harmonic theta forms of weights \(p+2,3\), using a Hasse lift between those weights and one division by \(p\). Their ratio, evaluated at the actual marked CM point \(\tau_0=\omega\), satisfies
\[
 v_p\!\left(\frac{K_{C,p}(\tau_0)}{K_{R,p}(\tau_0)}\right)
       = v_p(J_C(p+1))-1.                                           \tag{1}
\]
The denominator evaluated in the smooth Néron differential frame is a unit. Its adjustment uses a choice within the rational CM stabilizer; it gives no freedom to change the original numerator. In particular a nonzero value of the reduced numerator at this marked supersingular point certifies that the usual \(\Sha(C/\mathbf Q)[p^\infty]\) is finite. We also give the full Gaussian ordinary weight tangent entering the reduction. Its canonical holomorphic extension in this calculation includes an Eisenstein correction.

### The real oscillator and the CM frame

Take the complete rational-adelic coefficient function \(a_i(t)\) obtained by restricting the original finite Schwartz product to \(\mathbf Q\). It is supported on \(M^{-1}\mathbf Z\), periodic modulo \(B\mathbf Z\) there for fixed \(M,B\), and algebraic valued. The finite coordinates are exactly those of the [two scalar-one waves](../notes/2026-12-08-two-fixed-unary-theta-sections-and-an-algebraic-recurrence-for-the-rational-square-root.md), the [scalar-five wave of \(E_{-200}\)](../notes/2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md) and the [scalar-five high three-adic wave of \(E_{225}\)](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md). No primitive old coset is removed. The Yang function and its unary weight-\(1/2\) form are
\[
 \begin{split}
 F_i(X)&=e^{-X^2/(8\pi)}\sum_t a_i(t)e^{-\pi s^2t^2+stX},
       \quad s^2=3\sqrt3\alpha,\quad y_0=\operatorname{Im}\omega=\sqrt3/2,\\
 f_i(\tau)&=\sum_t b_i(t)e^{2\pi i c t^2\tau},
       \quad c=s^2/(2y_0)=3\alpha,\quad b_i(t)=a_i(t)e^{\pi i c t^2}.
 \end{split}                                                        \tag{2}
\]
The additive phase is a finite periodic Schwartz factor on the rational support. It cancels the real part of \(\omega\); in particular \(f_i(\omega)=F_i(0)\). Passing to a fine metaplectic level fixes all characters. The old scalar factors used to return to the Néron variable satisfy
\[
 s_i(z)=l_i F_i(\lambda z),\qquad l_C/l_R\in\overline{\mathbf Q}^{\times}
\]
with the same \(\lambda\) within each pair. This is the actual common analytic chart on the two old vectors, including its pullback by the CM homothety, with \(l_i\) the old normalization. The common algebraic theta-group basis on the marked model gives the stated relative algebraicity; the individual CM period is retained. In particular, if \(\Lambda=\Omega\mathcal O_K\) is the Néron lattice, \(\lambda/(2\pi i/\Omega)\) is a fixed nonzero algebraic number. Indeed the two periods of the analytic \(X\)-lattice in (2) are \(2\pi sB,2\pi i M/s\), and \(\lambda\Omega\) is a rational linear combination of them. This argument includes the fixed algebraic homotheties in the physical degrees 360 and 72.

Use \(D=(2\pi i)^{-1}\partial_\tau\), \(\partial_k=D-k/(4\pi\operatorname{Im}\tau)\), and the iterates increasing \(k\) by two at each step. The coefficient identity for the Gaussian in (2) is
\[
 F_i^{(2j)}(0)=(2y_0)^j\partial_{1/2}^{\,j}f_i(\omega).
                                                                        \tag{3}
\]
In fact the coefficient of \(D^a f_i\) in the right side is
\((2y_0)^j\binom ja(a+1/2)_{j-a}(-1/(4\pi y_0))^{j-a}\).
Here \(\binom ja(a+1/2)_{j-a}=(2j)!/((2a)!(j-a)!\,4^{j-a})\); substitution gives exactly the \(t^{2a}\) term in the \(2j\)-th Hermite polynomial. This keeps the complete nearly holomorphic correction at the CM point.

For the two scalar-five rows the [six-divisible primitive comparison](../notes/2026-12-08-the-same-scalar-five-theta-rows-in-all-angular-weights-divisible-by-six.md) gives \(J_R(p+1)\) a unit, \(J_C(p+1)\in p\mathcal O\), and a whole infinite primary forces \(v_p J_C(p+1)\ge2\). The same statements apply to the displayed scalar-one pair on the present congruence class as well. To check the weight \(n\equiv6\bmod12\) explicitly, its splitting is \(\chi=\phi_{81}N^{-1/2}\) and the other row is the norm twist by \(\chi_{-8}\). The extra character \((\chi|_{\ker N})^n\) for \(6\mid n\) is trivial on every nonsplit local torus (its elements are units and the finite unit values are in \(\mu_6\)). At the ramified uniformizer \(\delta\), \(\delta/\bar\delta=-1\), hence there is no altered choice of line; equivalently \(\chi_3(\delta)^{2n}=1\). The split unramified vector keeps its primitive Euler factor and the parity at infinity is unchanged. The fixed real old norms and Betti scale are thus the calibrated ones. In this pair both conductors have support \(2,3\), and the local CM isomorphism uses a square root of \(-2\) in the unramified quadratic \(K_p\). The original relative Tsuji exponential, signed basis and smoothing cancel in the ratio exactly as in [the same-character signed comparison](../notes/2026-12-08-the-signed-quotient-at-every-algebraic-weight-on-the-fixed-rank-two-eisenstein-family.md); \(p+1\) kills the tame angular part and the principal anticyclotomic parameter has valuation one. The rank-zero central value is a unit outside the fixed exclusions. The [degree-72 derivative formula (7)](../notes/2026-12-08-two-integral-polynomials-for-the-complete-old-theta-row-and-its-first-physical-carry.md) gives the reference unit and numerator multiple of \(p\) also in this class. These statements concern the original usual primary groups.

### Rational CM rotations and an exact interpolation

Put \(g=f_R,\ f=f_C\). For \(\xi=d+b\omega\in K^1\) define
\[
 \gamma_\xi=\begin{pmatrix}d-b&-b\\b&d\end{pmatrix}\in{\rm SL}_2(\mathbf Q).
\]
It fixes \(\omega\) and \(b\omega+d=\xi\). Choose any metaplectic lift and take its **square** \(\tilde\gamma_\xi^2\); this is independent of the sign of the first lift and its square-root automorphy factor at \(\omega\) equals \(\xi\). Put \(g_\xi=\xi(g|_{1/2}\tilde\gamma_\xi^2)\). The covariant transformation of the Maass–Shimura operator gives for every \(j\ge0\)
\[
      \partial_{1/2}^{\,j}g_\xi(\omega)=x_\xi^j\,
                  \partial_{1/2}^{\,j}g(\omega),\qquad x_\xi=\xi^{-4}.
\]
These are actual unary modular forms with the same quadratic form \(ct^2\). They correspond to the finite Weil translates of \(b_R\) under the rational metaplectic transformation, multiplied by the common scalar in the chosen slash. One can see this from the translation, dilation and Fourier-transform formulas for the unary theta series (Poisson summation for the last generator). Outside primes in the original level or the two denominators of the matrix and its inverse the unramified lattice vector is preserved. At a prime where a transform is needed it is a finite Fourier sum with additive roots of unity, rational Haar volumes, and square roots of local modulus factors. In particular for \(\gamma_\xi\in {\rm SL}_2(\mathbf Z_p)\) the original unramified vector at \(p\) is retained up to its Weil unit; at every other prime these operations cost no \(p\)-denominator. The transformed vectors remain supported on rational lattices with denominators prime to \(p\), with \(p\)-integral coefficients after the fixed old exclusions. Their levels and coefficients can be simultaneously put on a prime-to-\(p\) fine level and an unramified coefficient extension at \(p\). Enlarging the auxiliary tame level with \(p\) is allowed here.

Choose \(\xi\) lifting norm-one residues using \((1+t\delta)/(1-t\delta)\), with \(t\) in \(\mathbf P^1(\mathbf F_p)\) lifted rationally (the value at infinity is \(-1\)). These representatives are all \(p\)-integral units on the lattice. As \(p\equiv5\bmod12\), \(e=p+1=2r\) with \(r\) odd, and the residues of \(\xi^{-4}\) give all \(r\)-th roots of unity. Choose \(\xi_1,\ldots,\xi_r\) accordingly so \(x_i=\xi_i^{-4}\) have distinct residues. Set
\[
 w_i=\prod_{h\ne i}\frac{-x_h}{x_i-x_h},\qquad
 g_*=\sum_iw_i g_{\xi_i},\qquad M=\prod_i x_i .
\]
All \(w_i\) are \(p\)-integral. Interpolation of the monomials at zero gives
\(\sum_i w_i x_i^j=\mathbf1_{j=0}\) for \(0\le j<r\), and \(\sum_i w_i x_i^r=M\) since \(r\) is odd. These are characteristic-zero identities. The product of all elements in the odd-order residual group is one. We choose \(v_p(M-1)=1\): multiply one \(\xi_i\) by \((1+pk\delta)/(1-pk\delta)\) with \(k\in\mathbf Z\). Modulo \(p^2\) this multiplies \(M\) by \(1-8pk\delta\), and at most one \(k\bmod p\) is excluded. No interpolation node changes its residue. Thus \(g_*(\omega)=g(\omega)\), every strictly intermediate covariant derivative is exactly zero, and the \(r\)-th derivative is \(M\partial^r g(\omega)\). The interpolation modifies only the reference used in the bracket; it does not alter the input \(f\).

### The integral holomorphic divided form

For unary forms \(a,b\) of weight \(1/2\) define \(B_j(a,b)\) to be their order-\(j\) Rankin–Cohen bracket divided by \(\binom{j-1/2}{j}\), with the sign of its \(aD^jb\) term positive. In particular \(B_1=aDb-bDa\). The explicit expression is
\[
 B_j(a,b)=\sum_{k=0}^j(-1)^k\binom{2j}{2k}D^ka\,D^{j-k}b
          =\sum_{k=0}^j(-1)^k\binom{2j}{2k}
                         \partial_{1/2}^{\,k}a\,\partial_{1/2}^{\,j-k}b . \tag{4}
\]
Indeed the two half-integral binomial coefficients in the bracket divided by its endpoint are \(\binom{2j}{2k}\) by the factorial identity. The combination of covariant derivatives cancels all nonholomorphic terms: inserting the expansion preceding (3) gives the binomial alternating sums \((1-1)^h\) in each positive depth \(h\). This proves its modular transformation and the equality in (4), also with the metaplectic slashes. On the common tame level it is holomorphic of integral weight \(1+2j\). In the unnormalized order-\(r\) bracket both endpoint coefficients have valuation one and all the interior coefficients have valuation two. Each divided interior coefficient in (4) still has valuation one. The exact interpolation is essential where another division by \(p\) is taken. [Rankin–Cohen operators and their modular transformations](https://archive.mpim-bonn.mpg.de/id/eprint/3803/1/preprint_1994_13.pdf).

Let \(A=E_{p-1}\) be the constant-term-one Eisenstein series, an integral lift of the Hasse invariant with \(A(q)\equiv1\bmod p\). Define, for \(a=f\) or \(g\),
\[
                  K_{a,p}=\frac{B_r(a,g_*)-\chi A\,B_1(a,g_*)}{p},
                  \qquad \chi=\left(\frac cp\right).                  \tag{5}
\]
Both terms have weight \(p+2\). The quotient is an integral holomorphic form on a common fine tame level. To check integrality globally, write \(a=\sum_m b(m)q^{cm^2},\ g_*=\sum_t b_*(t)q^{ct^2}\) using the true transformed functions. In \(B_j\) each pair is multiplied by
\[
     \frac{c^j}{2}\left((t+im)^{2j}+(t-im)^{2j}\right).
\]
This is an exact binary harmonic theta expansion in the Gaussian field \(\mathbf Q(i)\). At the chosen prime both Gaussian coordinates are in \(\mathbf Z_p\); each satisfies \(z^{p+1}\equiv z^2\bmod p\), and \(c^{r-1}\equiv\chi\bmod p\). Thus the full \(q\)-expansion of the numerator in (5) vanishes modulo \(p\). The expansion has integral coefficients, including the fractions in its cusp width, which is prime to \(p\). On a geometrically connected component of the fine tame model, the integral \(q\)-expansion principle gives the asserted form; alternatively the same computation after every common rational cusp slash gives an integral expansion at every component, because the unary transforms continue to use the same form \(ct^2\). A geometrically integral smooth modular-curve fiber has no vertical divisor invisible at a cusp on its component. The argument does not divide the Hasse invariant at its zeros.

The level-one \(A\) vanishes exactly at \(\omega\) as a value in characteristic zero, since \(p-1\equiv4\bmod6\) and the CM unit \(\mu_6\) acts on the Hodge fiber. We only mean that its value there is zero, with no assertion that this is its only zero. In the differential frame from (2), use (4) with the actual \(g_*\); the interior terms at \(\omega\) vanish. With \(r\) odd, \(f(\omega)=0\), this gives
\[
 \begin{split}
 K_{f,p}(\omega)&=-g(\omega)\partial_{1/2}^{\,r} f(\omega)/p,\\
 K_{g,p}(\omega)&=(M-1)g(\omega)\partial_{1/2}^{\,r}g(\omega)/p.      \tag{6}
 \end{split}
\]
In particular for nonzero reference jet their exact ratio is
\(-l_R J_C(p+1)/(l_C(M-1)J_R(p+1))\). This proves (1). More explicitly, let \(k_0=2\pi i/\Omega\) with the fixed CM basis for \(\tau_0\); a fixed unit or fixed algebraic isogeny factor from a different lattice basis can be kept throughout. Multiplying the analytic weight-\(p+2\) values by \(k_0^{p+2}\) evaluates their algebraic forms on \(E_1,dx/(2y)\). The number \(k_0 g(\omega)^2\) is algebraic and fixed nonzero: \(g^2\) is the fixed weight-one modular form on the fine marked CM curve. As \(l_Rg(\omega)=1\), the second expression in (6) in that frame equals
\[
 \frac{M-1}{p}\,(k_0 g(\omega)^2)
             \left(\frac{k_0^2}{2y_0\lambda^2}\right)^r J_R(p+1).
\]
Each factor is a unit for the allowed primes. This separately proves the integral reference assertion, retaining the one absolute CM scale used in the ratio.

### The precise ordinary Gaussian tangent on \(q\)-expansions

Fix \(i\in\mathbf Z_p\) above the chosen Gaussian embedding. Define a bounded family of \(q\)-expansions by
\[
 \mathcal H_a(X;q)=\frac c2\sum_{m,t} b(m)b_*(t)
  \sum_{\substack{z=t+im,\ t-im\\z\in\mathbf Z_p^\times}}
       z^2(1+X)^{\log_p(z)/\log_p(1+p)}q^{c(m^2+t^2)}.              \tag{7}
\]
The inner sum counts the two orientations with multiplicity. Every coefficient is a finite sum and a bounded integral power series, using the \(p\)-integral Schwartz values. At \(X=(1+p)^h-1,\ h\in(p-1)\mathbf Z_{\ge0}\), the summand is \(z^{2+h}\). This is the ordinary, one-prime-stabilized Gaussian CM theta interpolation in weight \(3+h\); the two orientations retain their corresponding Gaussian unit at \(p\). In the ideal-theoretic description, partition the rational Gaussian lattice into its finitely many tame nonunit strata and ray-unit cosets after clearing a prime-to-\(p\) denominator. The finite eigencharacter expansion on these cosets gives Gaussian Hecke theta series and their tame translates; this statement can be made in characteristic zero without dividing by the order of a tame group \(p\)-integrally. The direct Schwartz sum (7) is the integral construction. At the prime \(p\), writing \((p)=\mathfrak p\bar{\mathfrak p}\), the first orientation excludes \(\mathfrak p\) from its ideal and allows \(\bar{\mathfrak p}\), and the second does the conjugate. The allowed generator of the other prime has nonzero unit image in the evaluation embedding, so the retained local root is ordinary. This is one-prime stabilization: some Fourier exponents are still divisible by \(p\). It is the usual split-CM theta construction by varying the principal-unit power of the one-prime Hecke character, here applied to each explicit old Schwartz vector; compare [Darmon–Lauder–Rotger, the split CM theta interpolation](https://web.mat.upc.edu/victor.rotger/docs/DLR4.pdf).

Set \(X_1=(1+p)^{p-1}-1\), \(a_{c,p}=(c^{r-1}-\chi)/p\), and \(E^\circ_p=(E_{p-1}(q)-1)/p\), the last as a \(q\)-series. Then (5) has the complete reduction
\[
 K_{a,p}(q)\equiv
     a_{c,p} B_1(a,g_*)+
       \chi\frac{X_1}{p}\,\mathcal H_a'(0;q)
        -\chi E^\circ_p(q) B_1(a,g_*)\pmod p.                       \tag{8}
\]
Indeed \(B_r=c^{r-1}\mathcal H_a(X_1;q)\) modulo \(p^{p+1}\), since the omitted terms have \(v_p(z^{p+1})\ge p+1\); similarly \(B_1=\mathcal H_a(0;q)\) modulo \(p^2\) because \(v_p(z^2)\ge2\). The error in the first Taylor expansion after taking the linear term is in \(X_1^2\), and \(X_1/p\equiv-1\bmod p\). These bounds justify (8) after the division by \(p\), including every omitted nonunit orientation. In particular the nonconstant term of the genuine ordinary tangent has the weights \(z^2\log_p z/\log_p(1+p)\) on the two unit orientations. The Eisenstein correction is part of the global divided form. Individual ordinary \(p\)-adic families are defined on the ordinary locus, whereas the marked original \(K\)-CM point is supersingular. Formulae (5) and (6) supply an integral holomorphic extension for the combination (8). They do not infer that the three summands on the right can be specialized separately there, or that the varying tame level and tangent are a fixed finite Frobenius representation. Proving a nonzero reduction at that point for infinitely many \(p\equiv5\bmod12\) on a fixed row remains open.