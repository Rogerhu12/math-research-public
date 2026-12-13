# R2961 — A non-dihedral torsion companion with prescribed inert coefficients and the original half-length in one fixed mixed kernel

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-non-dihedral-torsion-companion-with-prescribed-inert-coefficients-and-the-original-half-length-in-one-fixed-mixed-kernel.md)。以下保留全部证明正文。

# A non-dihedral torsion companion with prescribed inert coefficients and the original half-length in one fixed mixed kernel

Take the [two-branch algebra](../notes/2026-12-13-the-entire-localized-weight-one-torsion-at-one-auxiliary-prime-has-two-equal-branches-with-a-perfect-cross-pairing.md) for the standard Artin form $g$ of $H=\mathbf Q(\sqrt{-3},\sqrt[3]3)$, using $s=11$. At level $Mq$ write
$$
               g_0=g-V_qg,\qquad x=T_7+1,\qquad u=T_{11}.
$$
Indeed $7$ splits in $K=\mathbf Q(\sqrt{-3})$ and $3$ is not a cube modulo $7$, so $a_7(g)=-1$. Fix any finite set $S$ of inert primes outside $2,3,5,11$. For each sufficiently large $p$ of either type, $a\ge1$, prescribe **arbitrary** $c_l\in\mathbf Z/p^a$ for $l\in S$. On a positive-density set of original regular scalar primes $q\equiv1\bmod p^a$ we have the following statements in the residual Artin localization.

Put $b=v_p(q-1)$ and $R=O/p^b$. There are two weight-one torsion cusp sections $D,Y$ over $R$, with zero coefficients at $1,q$ and
$$
 \begin{array}{c|cc}
       & x & u\\ \hline
 D     &g_0&0\\
 Y     &0&g_0 .
 \end{array}
$$
The first is the [one-sided derivative](../notes/2026-12-13-one-nonliftable-weight-one-class-at-first-power-level-gives-the-original-horizontal-derivative-with-exact-precision.md) normalized by $x$. The second has support only on indices with $\chi_K(m)=-1$ and satisfies $a_l(Y)=c_l\bmod p^a$ for $l\in S$. Its prime coefficients are given below by ideal generators and unit logs in the **fixed** $S_3$ field. It is non-dihedral in the sense that the first-order eigenform $g_0+\varepsilon Y$ is not induced from $K$. Both $U_q$ eigenvalues are one and $U_3$ is zero.

For either sign, the entire kernel of the single fixed operator $x\mp u$ over $R$ is
$$
                       Rg+R V_qg+R(D\pm Y),                             \tag{1}
$$
a direct sum. The defect over the two old copies has exact order $p^b$. The pure kernel of $x$ is the same formula with $Y$ in place of $D\pm Y$. No additional $U$ conditions are imposed in these assertions.

On the mixed kernel use the unique representative modulo the old plane with coefficients at $1,q$ zero. Before the original horizontal $\mu_B$ evaluation, average this section with its Fourier twist by $\chi_K$ (a fixed old operation). The minimum truncated valuation of the resulting reading modulo $p^a$ equals
$$
               \min\{a,\tfrac12\log_p|\Sha(A/\mathbf Q)[p^\infty]|\},
                       \qquad A:y^2=x^3+225,                              \tag{2}
$$
where infinite order is allowed. Thus the inert prime coefficients on arbitrarily long fixed finite lists in the non-dihedral term can be changed independently of this extremum.

## The second eigenform and the prime formula

Write $I$ for the augmentation ideal in the good algebra $T$. First require $x$ to give a unit change on the one-sided derivative, as arranged below. In the two-branch calculation $x,u$ give a basis for $I/I^2$ over $R$. The full algebra includes $U_q$ acting as $1/\sqrt q$ on $I$, and $U_q^2-t(\Phi_q)U_q+1=0$. We have $t(\Phi_q)-2\in I^2$ by determinant one and $\rho(\Phi_q)=1\bmod I$. Consequently on reduction over $R$ one can map $x\mapsto0,\ u\mapsto\varepsilon,\ U_q\mapsto1$ over the augmentation into $R[\varepsilon]/\varepsilon^2$. Indeed the full module is $O+O U_q+I$ and the displayed multiplication relations suffice. The first-coefficient duality gives the normalized eigenform $g_0+\varepsilon Y$, with $Y$ zero at $1,q$. Split prime traces have zero change by the even projection on $I/I^2$. At $11$ the change is one, which excludes induction from $K$.

For a direct formula choose a prime $Q\mid q$ of $H$, an order-$p^b$ residue log there, and use the standard module $V$ inside the traceless adjoint of $\rho_0$ over $O$, with $G=\operatorname{Gal}(H/\mathbf Q)$. Write
$$
 A_d(v)=\sum_{h\in G}\ell_Q(h^{-1}d)\,h v\quad (v\in V\otimes R)
$$
where the action on matrices is conjugation. For each inert $l\ne q$ choose a place $w_l$ of $H$ over $l$, its reflection $t_l\in G$, and $(d_l)=w_l^{h_H}$ for the class number $h_H$. Set
$$
              L_l(v)=\operatorname{tr}\big(A_{d_l}(v)\rho_0(t_l)\big).
$$
Take a generator $v$ of the kernel of the unit condition $A_e(v)=0$ for every $e\in\mathcal O_H^\times$. Then
$$
                                a_l(Y)=L_l(v)/L_{11}(v).                 \tag{3}
$$
The unit condition is a single primitive linear condition by the averaging calculation of [the one-operator theorem](../notes/2026-12-13-one-fixed-good-hecke-kernel-on-the-whole-localized-artin-space-and-its-exact-integral-defect-over-the-two-old-copies.md), valid over $R$ since $6$ is invertible. The denominator is a unit by the second independent constraint there. To verify (3), restrict the actual first-order representation to $G_H$. It gives an additive equivariant homomorphism with values in $V\otimes R$, since the dual-number direction is odd under the quadratic twist. Its inertia vector at $Q$ is a multiple of $v$. It is unramified over $3$ and $p$ by the same local and doubling arguments as in that theorem. Reciprocity at $w_l$ gives the value at the square of rational Frobenius as the sum (up to the common sign and division by $h_H$). Taking the trace against $\rho_0(t_l)$ gives twice the first trace change. Normalizing at $11$ proves (3).

At $l=p$ the trace of unramified Frobenius is also the weight-one operator $T_p$: in the high-weight ordinary argument choose cyclotomic value one on that Frobenius. Its trace is the unit root plus $\chi_K(p)$ times its inverse, reducing to $U+\chi_K(p)U^{-1}$ on the doubled space, where $U$ is the high-weight good operator. The displayed doubling matrix in [the trace construction](../notes/2026-12-13-killing-the-inert-hecke-operators-leaves-exactly-one-cyclic-torsion-summand-of-order-the-full-p-part-of-q-minus-one.md) makes this precisely the diagonal weight-one $T_p$. Thus the same trace computation works at $p$. Good Hecke recursion, $U_3=0$ and $U_q=1$ now give the asserted support: a nonzero differentiated coefficient requires odd total inert exponent, since the trace at each inert prime has zero constant and that at each split prime has zero derivative. They also recover all coefficients from (3).

## Choosing the mixed kernel and its coefficients

For the primes in the two-branch calculation we have $u^2=x^2 h$ with $h$ a unit of the even algebra. We can arrange $h-1$ a unit in addition to all previous choices. For clarity take $h$ from the trace of the inertia quadratic, so its residue is the negative ratio of the two half traces of the squares of the residual inertia matrices in coordinates $x,u$ (coefficient of $x^2$ divided by coefficient of $u^2$). The first matrix is a fixed nonzero sign vector divided by the one-sided derivative coefficient at $7$, with the inertia log normalized to one. This follows either from the inducing angular character in that derivative, or from the sign ray sequence on $K$. The second is determined by the unit constraint and (3) at $11$ with the same inertia log. They are both invertible by the choice in the two-branch theorem.

Keep the unit and $11$ data fixed. The residue log of $\pi_7/\bar\pi_7$ for the marked generator of the prime over $7$ can be varied freely by inertia over $7$ in the Kummer extension. The valuation of the ratio there is one, the field $H$ and the cyclotomic field are unramified there, and the control for the original first matrix is unramified there as well. The other unit and $11$ data are unchanged. The one-sided derivative coefficient at $7$ is this log times the nonzero cubic root difference. Thus we can take it nonzero and exclude the at most two nonzero choices giving $h=1$ modulo the maximal ideal.

For each $l\in S$ the conjugates of $d_l$ have valuation $h_H$ at the respective primes over $l$ and zero elsewhere. Up to units there is one for each of three such primes. In the compositum with $H(\mu_{p^a})$ their order-$p^a$ log changes can be prescribed separately by inertia at these primes, leaving all the control above unchanged. The unit logs themselves can be kept unchanged modulo $p^a$ by adjoining roots of a unit basis at that precision. Only their already prescribed reductions modulo $p$ are required to be primitive. The changes of the three prime logs give a surjection on the standard functional, by projection of the permutation module onto its standard copy as in the one-operator proof. In (3) the evaluation on the primitive $v$ with the invariant line tested by $\rho_0(t_l)$ is therefore surjective: the projection of the marked basis vector to the standard copy is a primitive invariant vector, and that trace is a unit on a generator of the invariant line. Thus each ratio in (3) can be prescribed modulo $p^a$. These adjustments are independent for distinct $l$. Equivalently choose a lift of the previous Frobenius to the composite first and then adjust the new logs by these inertia elements. Chebotarev gives positive density. No assertion is made about simultaneously imposing prescriptions at unboundedly many primes for one fixed $q$.

Modulo $x\mp u$, the unit condition on $h-1$ gives $x^2=u^2=xu=0$. Conversely the augmentation and a single arbitrary first-order reading on the indicated line factor through this quotient by the free description of $I/I^2$. In the full algebra the two free old coordinates remain unchanged since $(x\mp u)U_q=(x\mp u)/\sqrt q$. This proves (1) by (4) of the two-branch calculation and duality. Modulo $x$ alone the same argument uses only that $h$ is a unit. In particular the nonzero inert coefficient of $Y$ does not come from either characteristic-zero old copy.

Finally the Fourier twist by $\chi_K$ is effected by a fixed sum of translations by thirds and the fixed Gauss denominator, integral outside $3$, on a fixed finer old cover. Its average with the identity kills $Y$ and preserves $D$: the latter has only ideal-norm indices prime to $3$, and $q$ is split. Both old coordinate functionals used for subtraction vanish on $D\pm Y$. Thus the evaluation is exactly the normalized derivative reading. The prime choices above preserve the original matrix prescription attaining the half-length, which proves (2). The independent inert coefficients provide no lower bound on the surviving split-supported evaluation itself.
