# R1379 — 原惰素分支的对侧周期图与真正带 p 驯字符的低权中央值

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-opposite-period-chart-and-the-tame-central-values-of-the-original-supersingular-branch.md)。以下保留全部证明正文。

# The opposite period chart and the tame central values of the original supersingular CM branch

Let \(C=E_{d_0}:y^2=x^3+d_0\) be either \(D=E_{-648}\) or \(R_0=E_{5625}\), with original finite character \(\epsilon_C\), primitive positive rational conductor generator \(f=72\) or \(90\), and the chosen generator \(\Omega\) of its CM period lattice for \(dx/(2y)\). Write \(\phi((b))=\epsilon_C(b)b\), \(K=\mathbf Q(\sqrt{-3})\), and \(N\) for ideal norm. Let \(p\equiv5\bmod6\) be sufficiently large, \(e=p+1\), and \(\pi^e=p\). Fix the same algebraic and \(p\)-adic embeddings for the periods' algebraic normalizations, all old marks and the Teichmüller character. Put \(\xi_p=\mathrm{Teich}(\widehat{\phi/\bar\phi})\); explicitly, at an ideal \((b)\) prime to \(fp\),
\[
       \xi_p((b))=\epsilon_C(b)^2\operatorname{Teich}(b/\bar b\bmod p).
\]
It is a genuine finite Hecke character: changing the generator by an Eisenstein unit changes neither side. For \(j\ge0,\ e\nmid j+1\) define
\[
 \begin{split}
 \Psi_{C,j,p}&=\phi\,((\bar\phi/\phi)\xi_p)^{j+1}N^j,\\
 H_C^-(j;p)&=6j!\,(2\pi/\sqrt3)^j
       (fp/\Omega)^{2j+1}N(fp)^{-j}L_K(\Psi_{C,j,p},j+1).          \tag{1}
 \end{split}
\]
Here \(N(fp)=(fp)^2\) in the scalar prefactor. The conductor is \(fp\): on old inertia the finite parts of \(\bar\phi/\phi\) and \(\xi_p\) cancel, and at \(p\) the indicated character is a nontrivial character of \(\mathbf F_{p^2}^{\times}/\mathbf F_p^{\times}\). On a good ideal its complete numerator is
\[
 \Psi_{C,j,p}((b))=\epsilon_C(b)\bar b^{\,2j+1}
           \operatorname{Teich}(b/\bar b)^{j+1}.
\]
The embedding at \(p\) is part of this assertion. These are on the negative **principal-unit** branch of the original character: after removal of \(N^j\) its avatar is \(\widehat\phi\,\langle\widehat{\phi/\bar\phi}\rangle^{-(j+1)}\).

Let \(d_p=\operatorname{ord}_{\gamma-1}\mathscr L_D\) in the signed anticyclotomic module. The opposite chart gives the absolute estimates
\[
    v_p H_D^-(j;p)\ \ge\ d_p+v_p(j!)+(j+1)/e-j
                         \qquad(e\nmid j+1).                        \tag{2}
\]
At \(0\le j<p\) the reference has exact valuation
\[
             v_p H_{R_0}^-(j;p)=v_p(j!)+(j+1)/e-j.                  \tag{3}
\]
In particular \(j=0\) uses only weight two and the primitive, varying conductor \(fp\). The reference valuation is \(1/e\), while an infinite usual \(\Sha(D/\mathbf Q)[p^\infty]\) requires valuation at least \(4+1/e\) on \(D\). All valuations have \(v_p(p)=1\).

## Integral action on the whole closed disk

Use the actual fixed marked \(F_C(t)\) and the two Gauss–Manin periods \(A,B\) in [the single signed family](../notes/2026-12-08-the-signed-quotient-at-every-algebraic-weight-on-the-fixed-rank-two-eisenstein-family.md). The Hodge line is \(\omega_t=A(t)\omega_0^h+B(t)\eta_0^h/(6d_0)\) in its horizontal frame. On the scaled closed disk \(t=\pi X\) put
\[
       A_*(X)=A(\pi X),\quad U(X)=B(\pi X)/\pi,\quad Z=U/A_*,\quad v=A_*/U .
\]
The [whole-degree Newton estimates](../notes/2026-12-08-the-absolute-supersingular-reference-period-and-all-the-leading-diagonal-digits.md) put these two functions in the integral restricted power series ring, with
\[
             \overline{A_*}=1+aX^e,\qquad \overline U=X,\quad a\ne0.
\]
The fixed algebraic series \(F_C(\pi X)\) belongs to the same ring. Coefficients may be extended to a finite complete DVR containing \(\pi,\mu_e\), all old coefficients and the residual roots below.

For \(\tau\in\mu_e\) the equation
\[
             U(X')A_*(X)-\tau\,U(X)A_*(X')=0
\]
has a unique solution \(X'=X_\tau(X)\) reducing to \(\tau X\) in the integral restricted ring. At that reduction its derivative in \(X'\) is
\(1+aX^e-eaX^e=1\) in characteristic \(p\). The ring is complete for the coefficient DVR topology; substitution at an integral element and Hensel's iteration therefore work in the entire ring. The group law follows by equality in the fraction field and uniqueness of the indicated Hensel solution. Thus the action extends the rotations of the formal coordinate \(Z\), including across every pole of \(Z\).

Write
\[
 \mathcal I_C(X)=e^{-1}\sum_{\tau\in\mu_e}
                   A_*(X_\tau(X))F_C(\pi X_\tau(X)).
\]
On the formal disk at zero this is \(\sum_{k\ge0}Q_{C,k}Z^{ek}\) with the actual normalized coefficients of the Newton computation. For \(D\), \(Q_{D,0}=0\), and each \(Q_{D,k}\) is divisible by \(p^{d_p}\). Indeed the signed quotient gives this when the reference is nonzero, and its common regulator makes the numerator zero if the reference vanishes. Each reference \(Q_{R_0,k}\) is integral. The composition at \(X=0\) is integral since \(A_*(0)=1\). Consequently \(\mathcal I_D\) belongs to \(p^{d_p}\mathcal O\langle X\rangle\): the coefficients of this restricted series are exactly those of its formal series at zero. This argument uses a single integral global series; continuation of a congruence between unrelated local expressions would not suffice.

There are exactly \(e\) simple roots \(R\) of \(A_*\) on the closed disk, one lifting each root of \(1+aX^e\). Hensel gives these lifts, and the restricted Weierstrass degree of \(A_*\) is \(e\). Write \(R_\tau=X_\tau(R)\); their residues are \(\tau\bar R\). At each root the reciprocal coordinate \(v\) has unit derivative. Let \(I_R(v)\) be its local inverse. One has \(X_\tau(I_R(v))=I_{R_\tau}(v/\tau)\), as an identity of integral series. As \(A_*=vU\) in this chart, the actual opposite coefficient is
\[
 [v^{j+1}]\mathcal I_C(I_R(v))
     =e^{-1}\sum_\tau\tau^{-j-1}[u^j]\,
                        U(I_{R_\tau}(u))F_C(\pi I_{R_\tau}(u)).      \tag{4}
\]
Its valuation is at least \(d_p\) for \(C=D\). For the reference, \(F_C(0)=H_C(0)\) is a unit. In the residue field \(v=1/X+aX^p\), so
\(I_R(v)=\bar R/(1+\bar R v)\pmod{v^p}\): \(X^p-\bar R^p\) starts in degree \(p\). Thus for \(0\le j<p\) all summands in (4) reduce to the same nonzero number \(H_{R_0}(0)(-1)^j\bar R^{j+1}\). In contrast, the fixed initial term of \(F_D\), of degree three, would transform with the extra \(\tau^3\) and would cancel. The exponent in (4) includes the \(1\) supplied by the Hodge factor.

## Genuine quotient isogenies and the two horizontal frames

Use the fine marking of the actual old \(f\)-torsion and any additional fixed fine level required to eliminate automorphisms. On the predecessor, the center is the canonical CM curve with marks the inverse images under **special relative Frobenius** of the prescribed old marks on the target. Lift them uniquely at their prime-to-\(p\) level. The target special curve is the same rational equation. The height-two special group has a unique subgroup of rank \(p\), and the quotient is relative Frobenius with the specified target marking. The quotient map on each of the \(e\) characteristic-zero kernel lines has this reduction. The period-map isogeny criterion and crystalline horizontal trivialization apply on the open deformation disks, as in [the full first-shell proof, (3)](R1308-the-algebraic-hecke-boundary-of-the-complete-first-shell-integral.md) and [Gross–Hopkins, Theorem 1 and its proof](https://arxiv.org/pdf/math/9401220). In particular one uses the linear action on horizontal sections of the Dieudonné crystal as well as the induced map of projective lines. On elliptic de Rham cohomology this is contravariant pullback.

More explicitly, take the same CM eigenframes \(\omega,\eta=x\omega\) at the two canonical centers, and extend them horizontally. The special Frobenius interchanges the two embeddings, and its pullback on these spaces has the shape
\[
             \omega_T^h\longmapsto\alpha\eta_S^h,\qquad
             \eta_T^h\longmapsto\beta\omega_S^h,\qquad
             -\alpha\beta=p.
\]
It preserves the symplectic pairing up to \(p\); the frames have the same fixed pairing. It is integral in the good integral frames for all sufficiently large \(p\). Its reduction kills the Hodge line by crystalline Frobenius on differentials, whence \(v_p\alpha=1,\ v_p\beta=0\). These constants are common to all the kernels: the integral homomorphism of crystals is induced by the *same special isogeny*, and evaluation in the horizontal trivializations gives its constant matrix on each lifted correspondence. Equivalently this follows by functoriality of the universal extension in the cited crystalline construction. This observation fixes the linear scalar left undetermined by a projective period coordinate alone.

At the source center, the target Hodge line must therefore have \(A(t)=0\). Conversely each of the \(e\) roots already constructed lifts that degree-\(p\) special isogeny by the isogeny criterion. Its generic kernel is a line in \(C[p]\). A given line has just one marked quotient with the given identification of its reduction, by quotient universality and the marked deformation functor. This accounts for every line. Near each such point write \(s_S=B(t_S)/(6d_0A(t_S))\) on the source. Pulling back the two coefficients of the target differential then gives exactly
\[
 \mu=\beta\pi/(6d_0),\qquad
 s_S=(\alpha/\mu)v,\qquad
 \phi_H^*(\omega_T/U)=\mu\,\omega_S/A(t_S),\qquad v_p\mu=1/e.       \tag{5}
\]
The \(t_S\) in (5) varies through a neighborhood of the canonical predecessor. In particular (5) is an identity of germs with the same predecessor variable for all the kernel lines. If \(F_H(s_S)\) is the reduced-zeta old row at the quotient evaluated using the differential pulling back to \(\omega_S/A(t_S)\), its weight one gives \(U F_C=\mu^{-1}F_H(s_S)\) in that germ.

Identify the lines in \(C[p]\) on the predecessor with \(\mathbf F_{p^2}^\times/\mathbf F_p^\times\) via the fixed complex lattice \(\Omega\mathcal O_K\). Choose \(R\) corresponding to the line of \(1\). Multiplication by a prime-to-\(fp\) lift \(b\) of a nonzero residual element carries \(H\) to \(bH\). Such lifts can also be chosen \(1\) modulo the old level. On the target quotient the induced prime-to-\(p\) isogeny reduces to \([\bar b]\), since relative Frobenius conjugates the CM action. If \(m_H\omega_S=\phi_H^*\omega_T\) at the source center, the isogeny square gives \(m_{bH}/m_H\equiv\bar b/b\bmod\mathfrak m\): the upper differential multiplier is \(b\), the lower one reduces to \(\bar b\). By (5), \(m_H=\mu U(R_H)\), and \(U(R_H)\equiv R_H\). Hence the exact parameter \(\tau\in\mu_e\) taking the line of \(1\) to the line of \(b\) is \(\operatorname{Teich}(\bar b/b)\). This argument fixes the orientation without choosing an eigencharacter at one end independently of the other.

## The complete primitive lattice sum

Because Frobenius is conjugate-linear on the old \(\mathcal O_K/f\)-module, its inverse on the marked points is indexed by \(b\mapsto h\bar b\) for a common \(h\in(\mathcal O_K/f)^\times\). Thus the old marks on the predecessor are \((\Omega/f)h\bar b\), still with the original target coefficients \(\epsilon_C(b)^{-1}\). The two curves here are rational, so \(\epsilon_C(\bar b)=\epsilon_C(b)^{-1}\). At the complex center the quotient with differential pulling back to \(\omega_S\) has lattice \(\Lambda_H=\Omega(\mathcal O_K+\widetilde H/p)\), where \(\widetilde H\) denotes the inverse image of its residual line. Under the source horizontal deformation every element \(z\) of the marked lattice changes to \(z-s_S\bar z/A_0\), with \(A_0=\sqrt3|\Omega|^2/(2\pi)\) the **source** area. Indeed both the predecessor lattice and the chosen \(p\)-torsion section have constant Betti coordinates in this deformation. This complex calculation computes the same Taylor coefficients as (5): the fixed fiber, the two algebraic horizontal initial frames and the finite marked isogenies are algebraic, and the convergent characteristic-zero formulas give their formal germs. As in the proof of the signed family, regularize by the norm to a complex parameter first, differentiate, and continue to zero. The nonzero angular weight \(2j+1\) has zero Poisson residue there.

In the weighted sum (4), write each marked lattice element as \(z=(\Omega/(fp))b'\). Then \(b'\equiv ph\bar b\bmod f\). Since \(f\) is rational, if \(p\nmid b'\) its class modulo \(p\) specifies exactly the line \(H\) of \(b'\). If \(p\mid b'\) every line occurs and its contribution is zero because the character of the \(e\) lines is nontrivial. On the surviving elements the complete old weight is
\(\epsilon_C(p\bar h)\epsilon_C(b')\), and the opposite coefficient contributes \(\operatorname{Teich}(b'/\bar b')^{j+1}\). Under multiplication by a global unit the product with \(\bar b'^{\,j}/b'^{\,j+1}\) is invariant. Thus the complete sum over nonzero coprime elements is six times the ideal \(L\)-value of (1), without any additive Gauss transformation or imprimitive \(p\)-Euler term. Homothety of \(z\) and the factor \(A_0^{-j}\) give exactly the scalar normalization in (1). The precise comparison, with this choice of starting line, is
\[
 [v^{j+1}]\mathcal I_C(I_R(v))=
  \frac{\epsilon_C(p\bar h)}{e\,\mu\,j!}
       (\alpha/\mu)^j H_C^-(j;p).                                   \tag{6}
\]
Using another starting line multiplies the coefficient by a Teichmüller unit. Equations (2) and (3) follow from (4)–(6). In particular both refer to a chosen prime above \(p\) in the coefficient field. Coefficient conjugation over \(K\) may change the exponent of the tame character while leaving the complex infinity type fixed; the proof does not extend the same divisibility to all such primes. Whether the rank-two valuation is below \(4+1/e\) at infinitely many distinct \(p\) is open.
