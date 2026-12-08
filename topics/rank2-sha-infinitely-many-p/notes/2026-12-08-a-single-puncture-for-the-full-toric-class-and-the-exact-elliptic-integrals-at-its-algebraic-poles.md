# A single puncture for the full toric class and the exact elliptic integrals at its algebraic poles

This is a supplement to [the fixed Hodge class of the split toric derivative](2026-12-08-the-fixed-hodge-class-of-the-split-heegner-derivative-and-its-integral-recovery-at-every-depth.md). Keep its notations, split primes, fixed coefficient place, two weight-two forms \(W,J=P(U^2-1)W\), and fixed modular map \(b:X\longrightarrow C:y^2=x^3+d,\ d=-200\). We may use the trivial-diamond modular curve and choose \(b\) to factor through \(X_0(N)\). Via the tame fine cover take \(b^*\omega=c_b f_C\,dq/q\), \(\omega=dx/(2y)\). Put \(D_b=\deg(b)/c_b\) in this convention; when using the fine cover take its degree as well. We exclude the fixed bad primes. Write \(a=(\alpha^2-1)cB_=(0)R'(0)\) as in the Hodge comparison.

For each study prime let \(\pi\in\mathcal O_K\) be the actual reduction Frobenius of \(C/\mathbf F_p\), lifted to this curve by CM. Its action on \(\omega\) is the nonunit \(\beta\). Put
\[
 \lambda=\pi^2-1,\qquad B=[\lambda]\circ b,\qquad X_C=x^3.
\]
The adjoint eigenvalue is \(\bar\lambda=\alpha^2-1\). The endomorphism \([\lambda]\) is finite étale on the good integral elliptic model: its degree \(M=N\lambda=\#C(\mathbf F_{p^2})=(p+1)^2-a_p(C)^2\) is prime to \(p\). Its special-fiber geometric kernel is precisely \(C(\mathbf F_{p^2})\). By [the fixed-center first-digit construction](2026-12-08-one-fixed-cm-center-and-a-linear-number-of-input-coefficients-for-the-physical-split-first-digit.md), every supersingular image under the fixed \(X_0(N)\)-map \(b\) lies in that group. Consequently all supersingular points of the source map to \(O\) under \(B\) on the special fiber.

## The actual trace to a once-punctured curve

For \(L=W\) or \(J\), use the proper finite map \(B\) to take the trace of the overconvergent differential \(L\,dq/q\) to the ordinary-affine lift of \(C^\circ=C-\{O\}\). More precisely first restrict to the complement of \(B^{-1}(O)\) on the special fiber. This complement is contained in the source ordinary locus. The inverse images of a cofinal system of strict neighborhoods of the target tube eventually lie in any given open strict neighborhood of the source ordinary tube. This follows from finiteness, or by a local parameter at each point above \(O\): on an annulus about its tube the valuation of a target parameter increases with positive local degree when going inward, after shrinking the excess radius. Enlarging the deleted source set by ordinary points causes no new input poles. Trace of differentials is the finite dualizing trace; in particular it introduces no poles at smooth branch points. Fixed tame-level factors in the fine model are unchanged. The resulting differential is defined on an actual strict neighborhood.

Use the idempotent \(\Pi=\frac16\sum_{u\in\mu_6} u^{-1}[u]^*\), where \([u]^*\omega=u\omega\). There is a one-variable overconvergent function \(F_{L,p}\) with
\[
          \Pi B_*(L\,dq/q)=F_{L,p}(X_C)\,\omega .
\]
Indeed the smooth affine coordinate ring of \(C^\circ\) is finite over the polynomial \(X_C\)-line. Its invariants under \(\mu_6\) are exactly the polynomials in \(X_C\), by reduction to the monomials \(x^j\) and \(x^jy\). The same holds with weak completions: it follows from this finite free module presentation and the idempotent of order 6. The original input is integral on the ordinary formal tube at the chosen place. To see this, it is bounded on the ordinary affinoid since it is overconvergent there, and its expansion at the cusp is integral. Clear a scalar denominator; reduction and the \(q\)-expansion at that cusp on the geometrically irreducible ordinary special fiber eliminate every vertical denominator. The same reasoning after division by \(p^s\) compares integral expansions modulo \(p^s\). Equivalently one uses the \(q\)-expansion principle on sections of the ordinary formal model, with the canonical Hodge trivialization in the expansion. Integral trace on dualizing sheaves and the unit denominator 6 give \(F_{L,p}\in\mathcal O\langle X_C\rangle\), as well as overconvergence over the fraction field.

Rigid cohomology of the target with one puncture equals proper \(H^1(C)\), by the residue sequence. Its \(u\)-character for \([u]^*\) is the holomorphic line \([\omega]\), since the other CM character is \(u^{-1}\). The finite trace commutes in cohomology with Frobenius \(F\), hence with \({\rm Ver}=p F^{-1}\), after restricting both source and target to the stated complements. This is functoriality of the trace of a map of good reductions; it can also be verified away from the finite branch set by finite étale trace, then by injectivity upon deleting additional geometric points. The Frobenius is the one induced by absolute special-fiber Frobenius over \(\mathbf F_p\), extended coefficient-linearly, so restriction from the original modular \(U\) gives exactly \({\rm Ver}\). These maps need only commute on cohomology.

For \(L=W\) write the trace class as \(h_W[\omega]\). Applying \(U^2-1\) before the trace gives \((\alpha^2-1)h_W[\omega]\). On the modular side \((U^2-1)W\) already has zero annular residues and lies in proper cohomology. Its complete ordinary \(C\)-projection is \((\alpha^2-1)a f_\alpha\). Trace by \(b\) kills all non-\(C\) proper systems, and after \(\Pi\) kills the remaining opposite CM line. Here the complete ordinary old row, not merely its first coefficient, was proved in the Hodge comparison. Now \(b_*[f_C]=D_b[\omega]\), \([f_\alpha]=(1-\beta/\alpha)[f_C]\), and \([\lambda]_*\omega=\bar\lambda\,\omega\), since pullback acts by \(\lambda\) and the degree is \(\lambda\bar\lambda\). This gives
\[
 \begin{split}
   [F_{W,p}(X_C)\omega]&=h_W[\omega],
       & h_W&=(\alpha^2-1)(1-\beta/\alpha)D_b\,a,\\
   [F_{J,p}(X_C)\omega]&=h_J[\omega],
       & h_J&=(\alpha^2-1)h_W.                                   \tag{1}
 \end{split}
\]
For the second identity insert \(P\) on the proper modular class, where it is the identity on the entire surviving packet. No assertion about \(P\) on nonproper residue classes is needed. The compression map has degree \(M\deg b\), which grows with \(p\); all its residue-tube contributions are included.

## The rational functional and finite inputs at every precision

Define the rational functional on polynomials by
\[
       \mathcal L(X_C^j)=(-d)^j\frac{(1/3)_j}{(5/6)_j}.
\]
On \(C^\circ\) one has
\[
 d(x^{3j+1}y)=\big((6j+5)X_C^{j+1}+(6j+2)d X_C^j\big)\omega.
\]
Hence \([P(X_C)\omega]=\mathcal L(P)[\omega]\) for every polynomial. Every displayed moment is \(p\)-integral: in each block of length \(p^h\), the first numerator and denominator indices in the products \(6j+2\) and \(6j+5\) divisible by \(p^h\) are \((p^h-1)/3\) and \(5(p^h-1)/6\), respectively, since \(p\equiv1\bmod6\). Thus in every initial segment the numerator count is at least the denominator count for every \(h\). The functional extends with norm one to the Gauss-unit Tate algebra. For an overconvergent series its value is also the de Rham class scalar: the reduction of each monomial by the displayed differential equation yields a polynomial primitive of norm at most polynomial in the index. Explicitly a coefficient is a factor \(1/(6i+5)\) times a product of successive ratios \((6t+2)/(6t+5)\) and powers of the unit \(d\); the count discrepancy on any interval is at most one per power \(p^h\), with no terms above \(\log_p(6j+5)\). Exponential decay of an overconvergent input absorbs these losses, giving an overconvergent primitive after subtracting the scalar. In particular
\[
                         \mathcal L(F_{L,p})=h_L.                   \tag{2}
\]

Fix \(r\ge1\), \(m=p^{r-1}\). The Hodge comparison supplied a true tame integral weight \(2+(p-1)m\) lift \(\widetilde L_r\) of the \(q\)-expansion of \(L\) modulo \(p^r\); for \(J\) the extra Hecke actions at this weight preserve that precision. Normalize \(E_{p-1}\) to have constant term 1. The algebraic differential \(\nu_r=\mathrm{KS}(\widetilde L_r/E_{p-1}^m)\) represents \(L\,dq/q\) modulo \(p^r\) on the entire ordinary formal tube. Indeed the denominator is invertible there and its expansion is \(1\bmod p^r\); apply the integral \(q\)-expansion argument above. The zeros \(Q_i\) of \(E_{p-1}\) are the distinct unramified Hensel lifts of its simple supersingular reductions, on the fixed smooth fine curve. There are \(d_N(p-1)\) of them, \(d_N\) the fixed Hodge degree. These lifts, for a fixed \(p\), are the **same at every \(r\)**.

Let \(\Pi B_*\nu_r=F_{L,p,r}(X_C)\omega\), a rational differential. Away from the formal disk of \(O\) it is integral and congruent to the actual trace modulo \(p^r\), by finite dualizing trace on the model. All poles are among the six translates of \(V_i=B(Q_i)\) and have order at most \(m\). At an originally regular branch, trace remains regular, and in characteristic zero an input pole of order \(\le m\) gives a target pole of order at most \(m\) by the local trace formula. Each \(V_i\) reduces to \(O\), over an unramified extension. If \(V_i\ne O\) put \(z_i=x(V_i)^{-3}\); the formal parameter \(s=-x/y\) has \(v_p(s(V_i))\ge1\), so \(v_p(z_i)\ge6\). Combine equal nonzero \(z_i\). The finite poles on the \(X_C\)-line are \(1/z_i\); the rational denominator with constant term 1 is \(D_r(X_C)=\prod_i(1-z_i X_C)^{e_i}\) with \(e_i\le m\). The pole at infinity contributes at most \(m\) to the possible excess of numerator over denominator degree, including the case of some \(V_i=O\). Thus
\[
 F_{L,p,r}=B_r/D_r,\quad
 \deg B_r\le \big(d_N(p-1)+1\big)m,\qquad
 v_p([X_C^j]D_r^{-1})\ge6j.                                      \tag{3}
\]
The boundedness of \(F_{L,p,r}\) on the affine integral tube and the integrality of \(D_r\) give integral numerator coefficients. Therefore, modulo \(p^r\), \(F_{L,p}\) is given by a polynomial of degree at most \((d_N(p-1)+1)m+\lfloor(r-1)/6\rfloor\). Equations (2)–(3) compute its entire scalar to that precision, with no further denominator in the moments. The high-weight theta used for \(\widetilde L_r\) is fixed by \(O_N(p^r)\) initial original norm coefficients, via the degree of the cuspidal Hodge bundle on the fixed tame curve (at all precisions by successive integral reduction). Division by \(X_{(p-1)m}\) in forming the lift requires the higher precision in the Hodge comparison. Operations on the finite spaces, including \(T_p\) and the growing-degree map \(B\), need not take linear time. The exact trace \(F_{L,p}\) is overconvergent; (3) asserts rationality for its genuine finite approximants.

## The elliptic logarithmic part of the same poles

The fixed functional permits an exact characteristic-zero separation of the elliptic integrals of these poles. Let
\[
 G(z)=\sum_{j\ge0}\frac{(1/3)_j}{(5/6)_j}z^j,\qquad
 Z(V)=\frac{y(V)}{x(V)}G(-d/x(V)^3).
\]
The recurrence gives \((1-z)zG'-(1/6+z/3)G=-1/6\). Substituting \(z=-d/x^3\) and using \(y^2=x^3+d\) gives
\[
                         dZ=x\,\omega .
\]
In the formal disk of \(O\) its prescribed primitive has Laurent expansion \(-1/s+O(s^5)\) with zero constant. This is a genuine convergent elliptic integral of the second kind on the indicated punctured disk. The sign follows also from \(y/x=-1/s\).

Write \(F_{L,p,r}\) in partial fractions over the splitting field of the fixed poles at this \(p\). Its polynomial part has rational-functional value in its algebraic coefficient field. For a term \((1-vX_C)^{-k}\), \(v\ne0\), one has
\[
 \mathcal L((1-vX_C)^{-k})=
  \frac{1}{(k-1)!}\left(\frac d{dv}\right)^{k-1}
          \{v^{k-1}G(-dv)\}.
\]
The substitution \(v=x(V)^{-3}\) writes \(G(-dv)=(x(V)/y(V))Z(V)\). Every term in which at least one derivative lands on \(Z\) is algebraic at the marked point by \(dZ=x\omega\). The coefficient of its undifferentiated value is exactly \(-6\) times the residue at \(V\) of \((1-vX_C)^{-k}\omega\). Indeed in the local parameter \(z'=x^{-3}\) the differential is \(\omega=-(x/y)\,dz'/(6z')\); taking the residue at \(z'=v\) gives the claimed derivative of \((z')^{k-1}x/y\). Each nonzero \(v\) corresponds to a free six-point orbit in the punctured formal disk. The residue and \(Z\) transform under mutually inverse characters, so summing all six points replaces the factor 6. We obtain an exact identity
\[
        \mathcal L(F_{L,p,r})=
          A_{L,p,r}-\sum_{V\ne O}
             {\rm res}_{V}\big(F_{L,p,r}\omega\big)\, Z(V),         \tag{4}
\]
where \(A_{L,p,r}\) is algebraic and computable by the given rational operations and polynomial moments. The target poles are from one finite set for all \(r\) at this study prime. If a pole is \(O\) itself its polynomial part is included in \(A_{L,p,r}\).

For \(L=J\) the residue of the **actual** source at every supersingular annulus is exactly zero in characteristic zero. Each \(\nu_r\) has at most the single pole \(Q_i\) in the corresponding source disk. Its individual residue belongs to \(p^r\mathcal O\): expand on the punctured ordinary side of that formal disk; congruent sections on the ordinary formal model give congruent Laurent residues, and the annular residue of \(\nu_r\) is the residue at its one algebraic pole, in the same orientation. One can see boundedness of residue directly in the \(p\)-adic completion of the punctured local Laurent ring, extracting the \(t^{-1}dt\) coefficient; equivalently apply this extraction on each mod-\(p^r\) ordinary overlap and pass to the limit. Branch traces sum these residues, so the same divisibility holds for the residues in (4). At this fixed \(p\) all the finitely many \(Z(V)\) appearing for \(V\ne O\) have finite absolute value. Consequently the entire displayed elliptic-integral sum tends to zero when \(r\to\infty\), and \(h_J=\lim_r A_{J,p,r}\). For \(W\) in place of \(J\), the same proof identifies the limiting residues with the transported *actual* annular residues of \(W\), without claiming they vanish or are algebraic.

Thus the individually identified algebraic pole integrals in the proper normalized calculation do not furnish a surviving elliptic logarithm for an analytic-subgroup-theorem argument. The remaining algebraic finite-precision values have a well-defined \(p\)-adic limit, whose nonvanishing at infinitely many study primes is still open.
