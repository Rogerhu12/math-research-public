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

---

## 完整补篇：两原Hermite行列式、全型两条升权梯与三次整差

本补篇原稿为 [联合Gaussian证明](../notes/2026-12-08-the-two-physical-hermite-columns-in-a-gaussian-harmonic-theta-form-and-its-integral-cubic-weight-difference.md)，源提交 212220fccd9c0a27033c3f805c0c498736f04438、blob 94f9e4e6c260a8719791d620caebe021af93a1df。根审与两位独审均已逐式通过。下列正文保留全部投影、周期、升权与整除计算；末端横向非零命题仍未证明。

# The two physical Hermite columns in a Gaussian harmonic theta form and its integral cubic weight difference

Let \(E:y^2=x^3+1,\ K=\mathbf Q(\delta),\ \delta=\sqrt{-3},\ \omega=(-1+\delta)/2\). We use the two degree-360 sections \(s_A=-27s_{225}(2z)/64,\ s_B=h_{-200}(\delta z)\) and \(J_i(k)=s_i^{(k)}(0)\) in the Néron variable \(dz=dx/(2y)\). These are the entire actual old rows over all the dyadic, triadic and fifth-place coordinates. Write
\[
                 \Delta(n)=J_A(n)J_B(2n)-J_A(2n)J_B(n).
\]
We construct a Gaussian harmonic theta test for this fixed determinant. Our first construction works for the universal two-column weights \(n=2(p-\epsilon)\), where \(\epsilon=(-3/p)\). On the infinite progression \(p\equiv5\bmod12\) a second construction at \(n=p+1\) is holomorphic and admits three full global divisions by the study prime on its tame modular curve. Its CM value, in the algebraic differential, is a unit times \(\Delta(p+1)/p^3\). Thus a value nonzero modulo \(p^2\) at the marked point suffices for finiteness of a usual primary group on at least one of the two specified curves. All assertions below concern sufficiently large good primes outside the fixed exclusions of the original calibrations.

## The common Hermite chart

Take the complete two scalar-five unary forms \(f_A,f_B\) in the chart of the [real oscillator, (2)–(3)](../notes/2026-12-08-the-gaussian-weight-three-divided-form-for-the-original-supersingular-first-coefficient.md). Explicitly their finite waves are the indicated original Schwartz functions \(a_i(t)\) on rational \(t\), with the additive phase \(\exp(\pi i c t^2)\) included in \(b_i(t)\), and
\[
 f_i(\tau)=\sum_t b_i(t)e^{2\pi i c t^2\tau},\qquad c=15,\quad
 s_i(z)=l_i F_i(\lambda z),\quad
 F_i(X)=e^{-X^2/(8\pi)}\sum_t a_i(t)e^{-\pi(3\sqrt3\cdot5)t^2+\sqrt{3\sqrt3\cdot5}\,tX}.
\]
Both physical arguments are precisely \(c_*\delta z/2\), using the [two positive binary axes](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md); their fixed normalizing constants, including \(-27/64\), are included in the \(l_i\). Put \(y_0=\Im\omega,\ u=2y_0\lambda^2\). For \(D_q=(2\pi i)^{-1}\partial_\tau,\ \partial_k=D_q-k/(4\pi\Im\tau)\), with its successive weights increased by two, the full invariant derivatives satisfy
\[
             J_i(2j)=l_i u^j\partial_{1/2}^{\,j} f_i(\omega).
                                                                    \tag{1}
\]
This follows by expanding the displayed Gaussian: its coefficient of \(D_q^a f_i\) after taking \(2j\) derivatives uses \((2j)!/((2a)!(j-a)!\,4^{j-a})=\binom ja(a+1/2)_{j-a}\). The two forms have zero value at \(\omega\), and their jets in (1) vanish for \(3\nmid j\) by the actual sixth-root symmetry. Here and below a rising factorial is used only in this Gaussian identity.

If \(k_0=2\pi i/\Omega\) in the real Néron period convention, then \(k_0^2/u\) is a fixed nonzero algebraic number, by the explicit period lattice of the common oscillator. Moreover \(k_0/(l_A l_B)\) is algebraic and nonzero. For clarity, choose the nonzero \(E_{25}\) reference in the same degree-360 chart, with \(s_0(0)=l_0 f_0(\omega)=1\). The fixed weight-one form \(f_0^2\) has algebraic Néron value \(k_0 f_0(\omega)^2\). The actual scalar-five reference and both targets on the common old theta basis give algebraic ratios \(l_i/l_0\). One can also obtain these ratios with any fixed positive nonzero jets: the modular algebraic evaluation of the normalized covariant derivative after tensoring with \(f_0\), (1), and the algebraic \(k_0^2/u\), determine \(l_i/l_0\). Such a jet exists since each displayed nonzero positive-degree section has zero value at the origin but is not identically zero. In particular the factors \(k_0/(l_A l_B)\) and \((k_0^2/u)^j\) are units at the study prime after fixed exclusions, uniformly in \(j\). This makes no assertion of algebraicity for either individual analytic period.

## Exact integral projection in windows longer than the residual torus

Let \(e=p-\epsilon,\ h=e/6\). At \(p\), integral norm-one units of \(K\) reduce onto the group of order \(e\), non-split or split as appropriate. For \(\xi=d+b\omega\in K^1(\mathbf Q)\) integral and invertible above \(p\), put
\[
 \gamma_\xi=\begin{pmatrix}d-b&-b\\ b&d\end{pmatrix}\in{\rm SL}_2(\mathbf Q).
\]
It fixes \(\omega\), with \(j(\gamma_\xi,\omega)=\xi\). Choose a metaplectic lift and multiply the slashed \(g=f_B\) by its own half-weight automorphy factor at this point, thereby obtaining \(g_\xi\). Changing the lift changes both signs and leaves \(g_\xi\) the same. The scalar is a choice of \(\sqrt{\xi}\), algebraic and a unit in an unramified extension at \(p\). For every \(j\),
\[
                \partial_{1/2}^{\,j}g_\xi(\omega)
                   =\xi^{-2j}\partial_{1/2}^{\,j}g(\omega).
\]
This uses a single lift rather than replacing the physical conjugate CM eigenvalue in the differential. The finite unary vector is the actual Weil translate of \(b_B\), with this scalar. Poisson summation and the usual translation and dilation formulas keep the same scalar \(c\) in the quadratic space. At \(p\), \(\gamma_\xi\in{\rm SL}_2(\mathbf Z_p)\) preserves the unramified test up to its Weil unit; the other finite Fourier transforms, rational Haar volumes, roots of unity and local square roots introduce no \(p\)-denominator. Each resulting form has integral Fourier expansions on a common fine level prime to \(p\), over an unramified extension there. The tame levels can vary with the rational matrices. No common level bounded independently of \(p\) is required or asserted.

The following interpolation will be used with \(b=3,6\). For each of the \(h\) elements of the residual group of sixth powers, choose \(b\) rational norm-one lifts \(\xi_a\) such that \(y_a=\xi_a^{-6}\) have that residue and are distinct modulo \(p^2\) within the cluster. Indeed the rational parametrization \((1+t\delta)/(1-t\delta)\) covers the integral residual norm-one torus (in the split case omit its zeros and poles). Multiplication by \((1+p j\delta)/(1-p j\delta)\) changes \(y_a\) to \(y_a(1-12pj\delta)\bmod p^2\), providing the required choices. The point at infinity poses no restriction. Assume \(p>\max(13,b)\).

Let \(L_a(Y)\) be the Lagrange polynomial at these \(bh\) nodes and set
\[
 w_a=\frac1h\sum_{\rho\in\mu_h}L_a(\rho),\qquad g_*=\sum_a w_a g_{\xi_a}.
\]
The full root average kills all powers of \(Y\) not divisible by \(h\) and hence belongs to \(K\) on polynomials over \(K\). In particular \(w_a\in K\). Each denominator of \(L_a\) has valuation \(b-1\). At the Teichmüller root in the cluster of \(a\), the numerator has at least \(b-1\) factors in the maximal ideal; at every other such root it has at least \(b\). These are unramified integral evaluations and \(h\) is a unit. This proves **every \(w_a\) is integral at the chosen study place**, despite the collisions among the rational nodes. Interpolation in characteristic zero gives
\[
       \sum_a w_a y_a^l=\mathbf1_{h\mid l}\qquad(0\le l<bh).       \tag{2}
\]
Thus the native jets of \(g_*\) up to the open top end are those of \(f_B\) when their full Hermite order \(2j\) is divisible by \(e\), and zero otherwise: nonzero input requires \(j=3l\). A top-order term at \(l=bh\) will only occur against \(f_A(\omega)=0\). In the formulas the row \(g_*\) retains all the finite coefficients of the displayed linear combination, not just a single residue class of its Fourier indices.

## The two real harmonic ladders

For two unary forms of weight \(1/2\) use the normalized holomorphic bracket
\[
 B_j(f,g)=\sum_{v=0}^j(-1)^v\binom{2j}{2v}D_q^v f\,D_q^{\,j-v}g.
\]
It also equals the same expression in covariant derivatives. This is the usual Rankin–Cohen bracket divided by \(\binom{2j}{j}/4^j\). The normalization follows by duplication of the two half-integral binomial coefficients, or directly by inserting (1)'s covariant expansion and cancelling each positive depth. Write \(N=2r\). For each \(0\le b\le r\) put
\(\mathcal B_{N,b}=\partial_{1+N-2b}^{\,b} B_{r-b}(f_A,g_*)\).
It is nearly holomorphic of weight \(1+N\), with holomorphic input the full binary Gaussian harmonic theta of degree \(N-2b\) and weight \(1+N-2b\). In covariant derivatives at the marked point it gives coefficients, at the first-row Hermite order \(k=2j\),
\[
     (-1)^j\binom Nk\,P_b(k),\qquad
 P_b(k)=\binom Nb^{-1}\sum_{t=0}^b(-1)^t
                          \binom kt\binom{N-k}{b-t}.                 \tag{3}
\]
Indeed the covariant derivative of a product obeys the Leibniz rule with its two actual weights. The coefficient is that of the even terms in \((x^2+y^2)^b(y+ix)^{N-2b}=(y+ix)^{N-b}(y-ix)^b\). Expanding the right side and selecting the \(b\) negatively signed positions among \(N\) proves (3), including the sign. In particular the polynomials \(P_0,\ldots,P_3\) have successive degrees \(0,\ldots,3\), leading coefficient \((-2)^b/(N(N-1)\cdots(N-b+1))\), and \(P_b(N-k)=(-1)^bP_b(k)\).

Take \(e=p-\epsilon,\ n=2e,\ N=6e,\ r=3e\), and \(b=6\) in (2). The interior terms left at \(\omega\) have \(k\in\{e,2e,3e,4e,5e\}\); the two endpoints vanish separately by the two zero masses. The polynomial
\[
                   P(k)=\frac{(k/e-1)(k/e-3)(k/e-5)}3
\]
is zero at \(e,3e,5e\) and is \(+1,-1\) at \(2e,4e\). Its expansion in (3)'s basis is \(P=a_1 P_1+a_3 P_3\), since it is antisymmetric about \(N/2\). The coefficients \(a_1,a_3\) are \(p\)-integral: all falling factors of \(N\) of lengths at most three are units for \(p>13\). Both remaining exponents \(j=e,2e\) are even. We obtain the exact equality
\[
       \big(a_1\mathcal B_{6e,1}+a_3\mathcal B_{6e,3}\big)(\omega)
              =\frac{\binom{6e}{2e}}{l_A l_B\,u^{3e}}\,\Delta(2e).
                                                                    \tag{4}
\]
Thus only the first and third genuine covariant raises of the two indicated Gaussian harmonic forms are required. On multiplying both sides by \(k_0^{1+6e}\), the period and differential contribution on the right is a unit. The binomial coefficient is a unit at inert \(p>13\) by Lucas (\(\binom62^2\)); at split \(p>13\) it has valuation exactly one, by subtracting the factorial valuations of \(2p-2,4p-4\) from that of \(6p-6\). In particular the [all-prime joint threshold](../notes/2026-12-08-the-same-fixed-hermite-determinants-at-both-reduction-types.md) translates to valuation at least five at inert \(p\), at least six at split \(p\), for this algebraically normalized value when both usual groups are infinite. The distinction comes from the complete binomial coefficient. This formula does not evaluate the two nearly holomorphic forms by a separate ordinary splitting at a supersingular point.

## Three divisions on the split Gaussian, supersingular Eisenstein progression

Suppose now \(p\equiv5\bmod12\), put \(e=p+1,\ n=e,\ N=3e,\ r=3e/2\), and use \(b=3\) in (2). The only possible nonzero interior terms in \(B_r(f_A,g_*)(\omega)\) have \(k=e,2e\). Their signs are respectively \(-1,+1\). Consequently
\[
               B_r(f_A,g_*)(\omega)=
                -\frac{\binom{3e}{e}}{l_A l_B\,u^{3e/2}}\Delta(e).
                                                                    \tag{5}
\]
Here \(\binom{3e}{e}\equiv9\bmod p\). The otherwise possible terms whose binomial coefficients only vanish to a single power of \(p\) have been removed exactly by (2). In this progression the same projection can also use squared lifts with factors \(\xi^{-4j}\): since \(e\equiv6\bmod12\), their sixth Hermite angular images again give the full group of order \(h\).

Let \(A=E_{p-1}\), with constant term one, and \(\alpha=c^{(p-1)/2}\). For \(j=0,1,2,3\) let \(H_j=B_{(6+j(p-1))/2}(f_A,g_*)\), so the same transformed Schwartz function occurs in every term. On the same prime-to-\(p\) fine level form the holomorphic weight \(3e+1\) form
\[
             \mathcal K=
           \frac{H_3-3\alpha A H_2+3\alpha^2 A^2 H_1-\alpha^3 A^3 H_0}{p^3}.
                                                                    \tag{6}
\]
It is integral on the full tame model. Indeed for a pair of rational frequencies \(v,t\), write \(z=t+iv,t-iv\) in the two Gaussian orientations, \(i\in\mathbf Z_p\) since \(p\equiv1\bmod4\). Before division the complete Fourier expression is
\[
  \frac{c^3\alpha^3}{2}
       \sum_{v,t} b_A(v)b_*(t)q^{c(v^2+t^2)}
                 \sum_{z=t\pm iv} z^6\big(z^{p-1}-A(q)\big)^3 .    \tag{7}
\]
At a unit orientation, \(z^{p-1}\equiv1\equiv A(q)\pmod p\). At a nonunit orientation \(z^6\) is in \(p^6\). Every frequency is integral at \(p\) and only finitely many contribute below any fixed Fourier bound. Both \(i\)-orientations are counted even where their residues coincide. Thus (7) is divisible by \(p^3\) coefficientwise. The expansion principle at a cusp on the smooth geometrically integral fine-level component containing our marking proves global integrality: the original numerator is holomorphic and each division by \(p\) introduces only a possible vertical divisor on this component, detected by its expansion. Equivalently one can repeat the same calculation on the other tame components with their slashed finite unary vectors. No value of \(A^{-1}\) is used at the supersingular points.

At \(\omega\) the characteristic-zero value \(A(\omega)\) vanishes, by the *level-one* weight \(p-1\not\equiv0\bmod6\) and the order-six stabilizer. Evaluating the whole form (6) therefore gives (5) divided by \(p^3\), in the algebraic Néron frame a study unit times \(\Delta(e)/p^3\). This is the primitive two-row lower normalization, not a first coefficient of either separate curve. For example (7) modulo the next two powers after division uses the entire \(q\)-series
\[
 \frac{c^3\alpha^3}{2}\sum_{v,t} b_A(v)b_*(t)q^{c(v^2+t^2)}
         \sum_{\substack{z=t\pm iv\\z\in\mathbf Z_p^\times}}
               z^6\left(\frac{z^{p-1}-1}{p}
                        -\frac{E_{p-1}(q)-1}{p}\right)^3
                      \pmod {p^2}.                                  \tag{8}
\]
All nonunit orientations omitted here have valuation at least three *after* division. The Eisenstein terms in the cube and the full finite transformed weights are part of the integral holomorphic extension of this Gaussian weight expression. The ordinary Gaussian logarithm at a unit, including its second digit if (8) is used modulo \(p^2\), can equivalently be used via \(z^{p-1}=\exp((p-1)\log_p z)\). The original CM curve has supersingular reduction at this prime. It is the whole holomorphic form (6) whose value there has just been identified. Nonvanishing as a Fourier expansion or at an ordinary Gaussian eigenline is insufficient to decide that marked value. An upper bound below two for its valuation at infinitely many such marked study primes, or the corresponding bound in (4), remains open.
