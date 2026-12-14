# R4055 — The first power-map trace is a fixed old Cartier pencil and is nonzero for all but square-root many ordinary primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-first-power-map-trace-is-a-fixed-old-cartier-pencil-and-is-nonzero-for-all-but-square-root-many-ordinary-primes.md)。以下保留全部证明正文。

# The first power-map trace is a fixed old Cartier pencil and is nonzero for all but square-root many ordinary primes

Retain $w=y^2/225$, the fixed polynomial $H(w^{-1})$, $F_p=(-1)^{p-2}D^{p-2}x/(p-1)!$, $\alpha=G\omega$, and the Laurent form $A_p(w)d\log w$ from the [two exact power-map traces](../notes/2026-12-14-two-power-map-traces-of-an-integral-laurent-polynomial-recover-the-untranslated-central-digit-in-characteristic-zero.md). Let $V_p$ be its first power-map trace. Label $U$ by the actual position of a primitive pole, with $r_U=\operatorname{Res}_U\alpha$. For each old nonzero torsion point $U$ of order $n>2$ define a fixed algebraic number
$$
 J_U=-\frac1n\sum_{k=1}^{n-2}s(kU,U),\qquad
 s(P,Q)=\frac{y(P)-y(Q)}{x(P)-x(Q)} ,
$$
using the tangent at a double argument. These are the old completed zeta values also appearing in the [fixed old trace functions](../notes/2026-12-13-the-native-quadratic-moment-uses-one-etale-point-three-fixed-old-functions-and-cm-division-polynomials-of-linear-degree.md). Indeed the zeta addition formula is $\zeta(P+Q)-\zeta(P)-\zeta(Q)=s(P,Q)$ in analytic lifts; summing to $(n-1)U$ gives $J_U=\zeta(z_U)-\eta_{nz_U}/n$, with $\eta$ the quasi-period homomorphism.

Fix a finite Galois field containing all these old data and the CM field, and omit its finitely many bad primes. At a good split ordinary $p$ let $\sigma$ be the arithmetic Frobenius of the chosen old place, and let $a_p$ denote the trace of elliptic Frobenius. Choose one $U$ for each primitive quotient mark $w_U=w(U)$. The following determines the entire first output over the residue field:
$$
 \boxed{\displaystyle
 \overline V_p
 =H\,\sum_{w_U}\sigma^{-1}(r_U)
      \left(J_U-a_p\,\sigma^{-1}(J_U)\right)\frac{dw}{w-w_U}
      \pmod p .}                                                        \tag{1}
$$
All old algebraic entries in (1) are reduced at the marked place. Their products are independent of the representative under $\mu_6$, since $r_{\epsilon U}=\epsilon r_U$, $J_{\epsilon U}=\epsilon^{-1}J_U$, and $\sigma$ fixes the CM field. On each fixed Frobenius class with a chosen representative, (1) is a pencil of two fixed rational differentials with scalar $a_p$. In particular at completely old-split places it is $(1-a_p)$ times a single fixed differential modulo $p$.

To verify the calculation in the reduced elliptic function field, Wilson's theorem gives $\overline F_p=D^{p-2}x$. The ordinary Hasse identity is $D^p=\overline a_p D$ for the invariant derivation on this model over $\mathbf F_p$. Thus $D^{p-1}x-a_p x$ is a $p$th power over the algebraic closure. Its only possible pole is $O$, of order at most $p+1$. Its $p$th root has at most a single simple pole, hence is constant on the elliptic curve. The rotation character of $x$ is nontrivial and agrees with that of $D^{p-1}x$, so this constant is zero. We have $D\overline F_p=a_p x$.

On $E\times E$ this implies the addition law
$$
 \overline F_p(P+Q)-\overline F_p(P)-\overline F_p(Q)=s(P,Q)^p-a_ps(P,Q).     \tag{2}
$$
Indeed $D_P s=x(P)-x(P+Q)$ by the elliptic addition formula. The difference of the two sides of (2) has derivative zero in $P$. At $O$ and $-Q$ the possible poles have order strictly less than $p$: the two order-$p$ principal coefficients agree since $F_p$ has leading coefficient $1$ in the invariant tangent and $s(P,Q)$ has simple coefficients $-1,+1$. A $p$th power with poles of order strictly less than $p$ is constant. One can apply this argument over an algebraic closure of the generic $Q$ field. By symmetry the resulting function is constant in both arguments, and simultaneous negation changes its sign. This proves (2) and it also holds at regular double arguments by specialization. Telescope (2) from $U$ to $-U$ to obtain
$$
                         \overline F_p(U)=J_U^p-a_pJ_U .                \tag{3}
$$

The reduction of the characteristic-zero power-map trace is Cartier on the $w$-line for coefficients defined over $\mathbf F_p$, as is seen on Laurent monomials. The original split CM normalization has coefficients over the marked copy of the split CM field, hence over $\mathbf F_p$ on reduction; equivalently a fixed scalar normalizing this rational row can be restored after the calculation. Since $1-(1-H)^p=H^p$ in characteristic $p$ we get $\overline V_p=H\,\mathcal C(\overline{F_p\alpha})$, using descent of the invariant differential to the quotient. Before Cartier the descended simple residues at the primitive quotient marks are $r_U\overline F_p(U)$, since these marks are unramified. Its only other possible pole is at infinity, of order less than $p$ on the quotient by the source pole bound. Cartier makes all poles simple and takes $p$th roots of residues. The residue at infinity is $-g_{p-1}/6$, which reduces to zero by the original integral jet formula. In genus zero the residues determine the resulting logarithmic form. Substituting (3) yields (1). The apparent infinity residue of the sum on its right is automatically zero on reduction, by the same residue calculation.

For all sufficiently large primes some fixed primitive $J_U$ is a unit. To see that at least one is nonzero in characteristic zero, the identity $J_{7U}-7J_U=\zeta(7z_U)-7\zeta(z_U)$ follows by additivity of the quasi-period correction. The right side is a nonconstant elliptic function with poles only at $E[7]$, all simple. It cannot vanish at all primitive conductor-$90$ points, since there are more than $49$ and multiplication by $7$ permutes them. Fix one primitive nonzero value; outside a finite set it remains nonzero.

Let $f$ be an even multiple of the exponent of the fixed old Galois group. If the whole first output vanishes modulo $p$, multiplication by the nonzero rational $H$ in (1) may be canceled. The residue at the above fixed $U$ forces $J_U=a_p\sigma^{-1}J_U$ modulo $p$. Iterating residue Frobenius $f$ times yields $a_p^f\equiv1\bmod p$. The number of split study primes in $[X,2X]$ satisfying this condition is $O_f(\sqrt X)$. Indeed $|a_p|\le2\sqrt{2X}$. For each integer $t$ in this range with $t^f\ne1$ the nonzero integer $t^f-1$ has $O_f(1)$ prime divisors at least $X$. For $t=\pm1$ the CM identity $4p=t^2+3b^2$ gives $O(\sqrt X)$ possibilities. This proves the asserted bound for all old Frobenius classes together. In contrast, the constant term of every one of these genuine first outputs is $-g_{p-1}/6\in p^2\mathcal O_p$. The fixed nonzero pencil (1) identifies a global component that the second power-map trace annihilates modulo $p$; the second trace modulo $p^3$ still requires the constant term itself.
