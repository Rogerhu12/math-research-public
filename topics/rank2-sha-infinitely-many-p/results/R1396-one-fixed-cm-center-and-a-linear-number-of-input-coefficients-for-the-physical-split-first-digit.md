# R1396 — 原分裂首位的一个固定 CM 中心与线性数量的独立输入系数

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-one-fixed-cm-center-and-a-linear-number-of-input-coefficients-for-the-physical-split-first-digit.md)。以下保留全部证明正文。

# One fixed CM center and a linear number of input coefficients for the physical split first digit

Use the same split primes, original coefficient place, curve \(C:y^2=x^3+d,\ d=-200\), and \(D:y^2=x^3-648\) as in [the three-shell comparison](../notes/2026-12-08-three-finite-quaternion-norm-shells-for-the-first-digit-and-the-full-split-derivative.md). In particular \(p\equiv1\bmod24\), the fixed old data split, the unit root is \(\alpha\), and \(H=\alpha\bmod p\) satisfies \(H(H^2-1)\ne0\). All statements below concern sufficiently large such primes. The coordinate of the original split toric period is \(X_n=(1+p)^n-1\) and its derivative is \(R'(0)\).

We read the actual first digit of \(u_* R'(0)\) in (2) of that comparison from a **single center on \(C\)**. It suffices to know \(O_N(p)\) coefficients of the original weight-\(p+1\) integral theta, with its whole old matrix coefficient and no cutoff at \(p\), where \(N\) is the fixed tame level. The geometric formula also requires only \(O_N(p)\) Taylor inputs on a fixed finite set of local disks. Its kernel and all the operations on these inputs are given below. This is a bound on independent inputs, not on the time needed to compute a \(p\)-Hecke correspondence or to do polynomial arithmetic. Nonvanishing of the resulting scalar at infinitely many primes remains open.

## The integral input and its fixed elliptic quotient

Write \(F_\theta=\Theta_{\times,p-1}\) for the cross theta in (3) of [the complete ordinary modular-form construction](../notes/2026-12-08-the-original-split-toric-derivative-on-one-weight-two-overconvergent-modular-form.md), before ordinary projection. Its positive coefficient of \(q^a\), for \((a,30)=1\), is \((5/6)\sum_{{\rm Nrd}(z)=4a}c_\times(z)\bar b^{p-1}\) in the original quaternion notation. Keep the full fixed old level and project its total diamond character to the trivial one if working at fine level. Use the two disjoint tame polynomials \(P_1,P_2\) of the three-shell proof. Put
\[
 \widetilde W=\frac{P_1(T;p+1)(T_p^2-1) F_\theta}{X_{p-1}},\qquad
 \nu=\mathrm{KS}(\overline{\widetilde W}/A),                        \tag{1}
\]
where \(A\) is the mod-\(p\) Hasse invariant and \(\mathrm{KS}\) is the weight-two Kodaira–Spencer identification. The numerator is divisible by \(p\) on the full smooth tame model. That assertion uses the vanishing of the **whole** cutoff base form after \(P_1(U^2-1)\), the unit-coordinate supercongruence, and \(T_p=U+p^p V_p\langle p\rangle\) at weight \(p+1\), as proved in (5) of the three-shell note. Thus \(\nu\) is regular at the cusps, with at most simple poles at the supersingular points, and
\[
            u_* R'(0)\bmod p=[q]\,P_2(\mathcal U^2-1)\nu.          \tag{2}
\]
The coefficient-linear Cartier operator is \(\mathcal U=\sigma_* C_{\rm abs}\). The expression to which \(P_2\) is applied in (2) is proper holomorphic. A cusp \(q\)-expansion of a differential here and below uses \(dq/q\).

Fix the elliptic quotient realizing the first-coefficient functional in (2). For clarity one may work on \(X=X_1(N)\) and pull all forms back from their trivial-diamond subspace on \(X_0(N)\). Let \(b_j:X\to C\) be the fixed maps from the degeneracies of the rational newform of \(C\), followed, if necessary, by a fixed rational isogeny to this model. Use a fixed cusp as origin on the Jacobian. The \(b_j^*\omega\), \(\omega=dx/(2y)\), span the full \(C\) old space over \(\mathbf Q\). The Gram matrix of compositions \(b_i b_j^\vee\) consists of rational integers, because \({\rm End}_{\mathbf Q}(C)=\mathbf Z\), and is invertible on an independent basis by positivity of the polarizations. Trace \(b_{i,*}\) on holomorphic differentials is adjoint to pullback. It kills the other cuspidal good-Hecke systems, by Hecke equivariance on the simple isogeny constituents. Consequently there is a fixed nonconstant map \(b:X\to C\) and a fixed nonzero rational \(k_b\) with
\[
                  b_*\eta=k_b\, [q]P_2\eta\;\omega
\]
on trivial-diamond **holomorphic** differentials. More explicitly, solve the invertible rational Gram system for this functional, clear denominators, and sum the corresponding maps in the elliptic-curve group law. Their actions on holomorphic differentials are linear in the induced homomorphisms of Jacobians. For the meromorphic transfer below use the single finite map so obtained; it is not necessary to assert that traces of meromorphic differentials are additive in such group sums. The map can be taken over \(\mathbf Q\) and to factor through \(X_0(N)\), since the functional is on its differential space. Invert the fixed bad primes of the model, maps and Gram, including those dividing \(k_b\), their separable degrees and, if necessary, the fine-cover degree. These are finite exclusions. The displayed identity then holds on the corresponding proper special-fiber subspace by lifting the holomorphic differentials on the smooth proper curve.

Let \(\tau=b_*\nu\). Trace on rational differentials for a finite separable map commutes with Cartier: it follows locally from the residue characterization of Cartier, the residue–trace formula, and multiplication by pullbacks of \(p\)-th powers. Equivalently one may apply separable field trace to a separating-coordinate formula for Cartier. The fixed map is defined over \(\mathbf F_p\), so coefficient Frobenius commutes with it as well. Trace takes a differential with at most simple poles to one with at most simple poles at the images, adding the residues with their residue-field traces; it has no new pole at a branch point where the input was regular. This follows from dualizing trace or the local residue–trace formula, testing against functions vanishing at the image. In particular
\[
               (\mathcal U^2-1)\tau=k_b u_*R'(0)\,\omega
                        \quad\hbox{in characteristic }p.          \tag{3}
\]
Its possible input poles belong to \(C(\mathbf F_{p^2})\). Indeed supersingular point markings on \(X_1(N)\) move under square Frobenius by the scalar \([-p]\), and on \(X_0(N)\) the cyclic subgroup marking is unchanged. Apply the \(\mathbf F_p\)-rational map from \(X_0(N)\). External old coefficients are extended linearly throughout.

## Removing every unknown logarithmic constant

Write \(q_*=p^2\) and \(M=\#C(\mathbf F_{q_*})=(p+1)^2-a_p(C)^2\); \(M\bmod p=1-H^2\) is nonzero. For each \(V=(x_V,y_V)\in C(\mathbf F_{q_*})-\{O\}\) put
\[
             g_V(P)=\frac{y(P)+y_V}{x(P)-x_V},\qquad
             G=D_0^{p-2}x,\quad D_0x=2y,\ D_0y=3x^2.
\]
Here \(D_0\) is the invariant derivation dual to \(\omega\), not the name of an auxiliary curve. Then \(g_V\omega\) has simple poles of residues \(+1,-1\) at \(V,O\) respectively. At \(-V\ne V\) the quotient is regular by cancellation. At a two-torsion point use a uniformizer in which \(x-x_V\) begins in degree two: \(g_V\,dx/(2y)=dx/(2(x-x_V))\) there, so its residue is again \(+1\). At \(O\) the constant Laurent coefficient of \(g_V\) is zero in \(s=-x/y\). The origin \(V=O\) is never included in this construction.

Choose a Miller function \(m_V\) with divisor \(M[V]-M[O]\). It exists since \(M V=O\), and its logarithmic derivative is defined over \(\mathbf F_{q_*}\); normalization of \(m_V\) by a nonzero scalar has no effect. One may normalize a leading coefficient at \(O\) to descend the function itself. The differential \(M^{-1}d\log m_V\) has the same two residues and only those possible simple poles. Thus for a unique \(a_V\in\mathbf F_{q_*}\),
\[
                  M^{-1}d\log m_V=(g_V-a_V)\omega.                \tag{4}
\]
We compute the scalar, including its sign:
\[
             a_V^p-H a_V=G(V),\qquad
             a_V=\frac{G(V)^p+H G(V)}{1-H^2}.                    \tag{5}
\]

Here \(D_0^p=H D_0\). For a direct normalization check, this \(p\)-th iterate is a translation-invariant derivation, hence a scalar multiple of \(D_0\). In a local uniformizer normalized by \(\omega\) at \(O\), changing the parameter integrally in degrees \(2,\ldots,p-1\) gives \(\omega=(1+h t^{p-1}+O(t^p))dt\). This is obtained by integrating the terms in the original \(\omega\) up to degree \(p-2\). Then \(D_0^p(t)(0)=-h(p-1)!=h\). Cartier gives \(h^{1/p}=(C_{\rm abs}\omega/\omega)(O)\). For the stated Weierstrass equation the latter is \(H\): write \(2y^p\omega=(x^3+d)^{(p-1)/2}dx\). Its only potentially retained monomial is \(x^{p-1}dx\), and that coefficient is congruent to \(a_p(C)\) by counting the points of \(C\) with the quadratic character. Thus \(h=H\in\mathbf F_p\).

For a logarithmic derivative \(u=D_0f/f\) one has \(u^p=Hu-D_0^{p-1}u\). Indeed \(D_0+u=f^{-1}D_0 f\) as an operator, while the characteristic-\(p\) Leibniz identity gives \((D_0+u)^p=D_0^p+D_0^{p-1}u+u^p\) with scalar multiplications on the last two terms. Scaling \(u\) by an element of \(\mathbf F_p\) preserves this equation. Apply it to (4). The result is
\[
       a_V^p-Ha_V=g_V^p-Hg_V+D_0^{p-1}g_V.
\]
By the addition law \(D_0g_V(P)=x(P)-x(P-V)\) as rational functions (differentiate the displayed quotient and use \(y^2=x^3+d\)). Therefore the last term is \(G(P)-G(P-V)\). Both \(g_V\) and \(g_V^p\) have zero constant term at \(O\), and \(G(P)\) has zero constant term by oddness in the odd parameter \(s\). Finally \(-G(-V)=G(V)\). Taking the constant coefficient proves the first equality of (5), also for two-torsion \(V\). Raising to \(p\), eliminating \(a_V^p\) and using \(a_V^{q_*}=a_V\) gives the second.

In general write a differential on \(C\) with these possible simple poles as \((c_0+\sum_{V\ne O}r_V g_V)\omega\), where \(r_V\) is its residue at \(V\) and \(c_0\) the regular constant coefficient of its quotient by \(\omega\) at \(O\). This follows by subtracting the prescribed poles; the residue theorem handles \(O\), and holomorphic differentials are multiples of \(\omega\). The coefficient-linear operator \(\mathcal U^2\) fixes \(d\log m_V\) because absolute Cartier fixes logarithmic differentials and \(\sigma^2m_V/m_V\) is constant. This holds after multiplying by any external scalar using coefficient-linearity. Also \(\mathcal U^2\omega=H^2\omega\). It follows from (4)–(5), and then from the global residue theorem for \((G^p+HG)\tau\), that the scalar on the right side of (3) is
\[
 (H^2-1)c_0-\sum_{V\ne O}r_V(G(V)^p+HG(V))
       =(H^2-1)c_0+
                     {\rm Res}_O((G^p+HG)\tau).                  \tag{6}
\]
All poles of \(G\) lie at \(O\). The residue at \(O\) in (6) includes the full product there, even if \(\tau\) initially has a simple pole there. This pays for all residues at the moving supersingular images without choosing lifts or unknown Coleman constants.

## The kernel and the input bound on the rational quotient

The fixed CM action is defined over \(\mathbf F_p\) at our primes. For a sixth root of unity \(u\), use \([u](x,y)=(u^{-2}x,u^{-3}y)\), so \([u]^*\omega=u\omega\). Replace \(\tau\) by \(\tau_1=6^{-1}\sum_{u\in\mu_6} u^{-1}[u]^*\tau\). This leaves (3) unchanged because the output is a scalar multiple of \(\omega\), and the action commutes with the two Cartier operations. The possible poles of \(\tau_1\) are still simple and rational over \(\mathbf F_{q_*}\) geometrically (the coefficients may be externally extended). At a point with a nontrivial stabilizer, including \(O\), the residue is zero since pullback preserves the residue and the character \(u\mapsto u\) is faithful. Thus there is no pole at a ramification point of the quotient. Writing
\[
           t=-d/x^3,\qquad \tau_1=F(t)\omega,
\]
gives a rational function on the quotient \(C/\mu_6\simeq\mathbf P^1\), regular at \(t=0\) and \(t=\infty\). Indeed the fixed function field is generated by \(x^3\), and the quotient has ramification index six at \(O\) over \(t=0\). In particular \(c_0=F(0)\).

To compute the kernel put \(l=(p-1)/6\). One has \(D_0 G=Hx\). In fact \(D_0(D_0^{p-1}x-Hx)=0\), so this function is a \(p\)-th power over a perfect field. Its sole pole has order at most \(p+1\), since \(D_0\) increases a pole order by at most one. Its \(p\)-th root could therefore have at most one simple pole on an elliptic curve; it is constant. The two terms transform with the same nontrivial \(x\)-character of \(\mu_6\), whence the constant is zero. Now
\[
 G=\frac{H}{4d}\,x^2y\,P(1/t),\qquad
 P(Z)=\sum_{a=0}^{l-1}\frac{(7/6)_a}{(5/3)_a} Z^a.              \tag{7}
\]
Indeed \(D_0(x^j y)=(2j+3)x^{j+2}+2jd x^{j-1}\); the recurrence for \(j=2+3a\) determines (7), the last unwanted term has factor \(6l+1=p\), and the denominators \(6a+10\) for transitions up to the last coefficient are nonzero modulo \(p\). The derivative of the difference with \(G\) is zero, its pole order is at most \(p\), and oddness again rules out a constant. This proves (7) with the given Néron differential.

An optional single-variable coefficient form of (6), useful for fixing its degree and its scalar, is
\[
 k_bu_*R'(0)\equiv (H^2-1)F(0)+\frac H4 [t^{-1}]\,F(t)
  \left\{d^l t^{-4l-2}(1-t^{-1})^{3l}P(t^{-1})^p+
                  H t^{-2}P(t^{-1})\right\}\pmod p .             \tag{8}
\]
For example \(x^2dx=d\,dt/(3t^2)\); the form \(G\omega\) becomes
\(H P(t^{-1})dt/(24t^2)\).
For \(G^p\) there is the further factor \(x^{2(p-1)}y^{p-1}=d^{7l}t^{-4l}(1-t^{-1})^{3l}\) in the coefficient, and \(d^{7l}=d^l\) over \(\mathbf F_p\). Pulling a rational quotient differential back to \(O\) multiplies its residue at \(0\) by 6. These facts give (8). The highest apparent Taylor coefficient of \(F\) is \([t^{(p^2-1)/6}]F\); it must not simply be discarded.

Let \(d_N\) be the fixed degree of the Hodge line bundle on the fine modular curve. The divisor of \(A\) has degree \(d_N(p-1)\). Taking \(b_*\) cannot give more distinct possible poles than this. Taking all six CM translates can increase their number by a factor at most six, and the surviving quotient poles occur in free orbits of size six. Each is simple on the quotient. Thus writing \(F=B_1/B_2\) in relatively prime polynomials with \(B_2(0)=1\) gives
\[
              \deg B_1,\deg B_2\le L_N=d_N(p-1).                  \tag{9}
\]
Regularity at infinity is used for \(\deg B_1\). Equality of the Taylor coefficients of two such rational functions through degree \(2L_N\) forces equality: their cross difference of degree at most \(2L_N\) then has a zero of order \(>2L_N\). Solve the linear equations for the coefficients of numerator and denominator, cancel common factors if necessary, and expand the result to evaluate (8). This recovers the high apparent coefficients from only \(2L_N+1\) genuine inputs; it does not assert that \(F(t)\) is independent of \(p\).

All these Taylor inputs can be obtained from fixed centers. Expand \(\nu\) in the finitely many disks above \(b^{-1}(O)\), take local dualizing traces, and then the six CM translates at \(O\). This is a fixed finite scheme over characteristic zero. Exclude its finitely many bad reduction primes, including collisions of distinct geometric centers and primes dividing the ramification indices. On a branch of ramification \(e\) over the target parameter \(s\) one can use the local form \(s=z^e\) after an étale scalar extension and a formal parameter change with unit linear coefficient. Trace of \(z^j dz\) retains exactly \(j\equiv-1\bmod e\), giving an \(s^{(j+1)/e-1}ds\) term. The possible initial term is \(j=-1\). Since \(t\) begins in degree 6 in \(s\), \(O(e(12L_N+6))\) local input coefficients per fixed disk suffice. If a fixed center is supersingular at this prime, dividing by the simple Hasse zero amounts to shifting a local Laurent expansion by one degree; if ordinary the denominator is a unit. Thus no assumption on the reduction type at these fixed centers enters this calculation.

For an independent specification of the necessary data, \(F_\theta\) itself needs only its first \(O_N(p)\) complete norm sums to be uniquely determined as a tame global section. Indeed a nonzero section of the line of weight \(p+1\) has at most \((p+1)d_N\) zeros on the fixed connected fine curve. Two integral such cusp forms whose first \(1+\lceil(p+1)d_N\rceil\) coefficients agree at a cusp agree identically over the coefficient field. The same argument modulo \(p\), followed by dividing the difference by \(p\), proves uniqueness modulo \(p^2\). All terms in these input sums have \({\rm Nrd}(z)=O_N(p)\). They recover the element of the known space of sections by linear algebra in any tame basis; over the integral model this uses the saturated \(q\)-expansion lattice. Equivalently work exactly in characteristic zero and reduce only after acting by the geometrically defined tame \(T_p\) correspondence and \(P_1\). The arithmetic operators preserve the integral lattice, so input modulo \(p^2\) suffices in (1). These Hecke actions, the Hasse section, \(b\), the fixed fine model, and their coordinate expansions are specified geometric operations. They need no extra CM period or separately supplied value at a moving supersingular point. Computing a Hecke matrix on the full space can of course cost more than the input bound in (9).

In particular all the compensating residues in (6) and the full physical implication (2) are retained in (8). The formula reduces the data needed to test a prime. It does not yet give a lower bound on the frequency of a nonzero result.
