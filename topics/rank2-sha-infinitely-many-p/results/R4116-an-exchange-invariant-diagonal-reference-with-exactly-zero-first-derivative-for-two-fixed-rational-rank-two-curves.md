# R4116 — An exchange-invariant diagonal reference with exactly zero first derivative for two fixed rational rank-two curves

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-an-exchange-invariant-diagonal-reference-with-exactly-zero-first-derivative-for-two-fixed-rational-rank-two-curves.md)。以下保留全部证明正文。

# An exchange-invariant diagonal reference with exactly zero first derivative for two fixed rational rank-two curves

Let $K=\mathbf Q(\sqrt{-3})$, $A=\psi_{37}$ and $A'=\psi_{81289}$, in the same CM type for $E_d:y^2=x^3+d$. Write $r=\chi_{13}\circ N_{K/\mathbf Q}$. Then $A'=Ar$ and the quartic anticyclotomic ring class character $\kappa$ of conductor $13$ has $\kappa^2=r$. The two curves have independent rational point pairs $(-1,6),(3,8)$ and $(-30,233),(-4,285)$ respectively, and have sign $+1$. See [the fixed quartic contraction and point comparison](../notes/2026-12-10-the-quartic-artin-contraction-and-the-fixed-chow-heegner-points-of-the-thirteen-test-triple.md) and [the signed Selmer orders](../notes/2026-12-10-the-signed-selmer-orders-of-the-two-curves-in-the-full-thirteen-translation-test.md).

There are three fixed genuine CM triples with one weight-two form and the same two fixed global constituents $X,Y$. Two of the triples have $A,A'$ as their respective varying fourth constituents. In the remaining triple the third and fourth constituents coincide and have nonzero centre. On a positive-density set of ordinary study primes its genuine regulator $L_0(T)$ on the crossed slice satisfies
$$
           L_0(0)\ne0,\qquad L_0(T)=L_0((1+T)^{-1}-1),\qquad L_0'(0)=0.       \tag{1}
$$
This symmetry holds before any division by a varying reference unit. In particular the normalized sum of the three unmodified regulator derivatives, with any chosen constant coefficients, receives its entire first-order contribution from the two target rows. We give the old conductor choice, since using a two-sided highly ramified character in all three modular forms would injure the common-level hypothesis.

## A one-sided old conductor

Choose a sufficiently large fixed prime $\ell\equiv7\pmod {12}$ away from the old levels, and a prime $\mathfrak l$ of $K$ above it. Take a character of $\mathbf F_\ell^\times$ of exact order $m=(\ell-1)/6$, which is odd. Its kernel is exactly the image of $\mu_6$. Since $K$ has class number one, evaluation on a principal generator at $\mathfrak l$ defines a ray class character $\alpha$ of conductor $\mathfrak l$. Set $\epsilon=\alpha/\alpha^c$. This is an anticyclotomic character of conductor $(\ell)$ and, on the projective residue group of order $\ell-1$, both $\epsilon$ and $\epsilon^2$ have kernel of size six. Thus the three fixed characters
$$
                  U=A\epsilon,\qquad C_1=A\epsilon^2,\qquad C_2=A'\epsilon^2
$$
have nonzero central values by [bounded-index tame nonvanishing](../notes/2026-12-11-uniform-minimal-analytic-rank-on-every-bounded-index-tame-orbit-at-all-prime-power-conductors.md). Their signs are positive. At the new split prime the two reciprocal tame local factors have product with sign $\epsilon(-1)=1$, and the unramified unitary CM factors at the two places are reciprocal. At conjugate old split places the two unramified twist values cancel because the conductor exponents agree. At an inert place the unramified anticyclotomic character is trivial on the rational uniformizer. At the ramified quadratic place its unramified value has order at most two, whereas the twisting character has odd order. This also checks the corresponding sign statements for an odd-order split ring class tower.

Choose a different fixed split prime $s$ outside all these levels, and a nontrivial fixed anticyclotomic character $\theta$ of $s$-power order, ramified only at $s$, such that
$$
                        X=A\epsilon^2\theta^2,\qquad Y=A\theta^{-2}
$$
have nonzero central values. The ordinary one-variable split-conductor nonvanishing argument in [Castella, Proposition 6.1.1](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf) gives both at once by choosing sufficiently high order. The weight-two inducing character and the three pairs of weight-one inducing characters are
$$
 F=A(\alpha^c)^{-2},\qquad
 \begin{array}{c|cc}
 i&g_i&h_i\\\hline
 0&\alpha\theta&\alpha\theta\\
 1&\alpha^2\theta&\theta\\
 2&\alpha^2\kappa\theta&\kappa^{-1}\theta .
 \end{array}                                                               \tag{2}
$$
The finite inducing characters in a pair need not separately be anticyclotomic. On rational ideles $\alpha$ and $\alpha^c$ agree, and $\kappa,\theta$ are trivial there. Thus the product of the three modular nebentypes is one. Direct multiplication, with conjugation on the indicated actual input, gives
$$
 \begin{array}{c|cccc}
 &Fg_i h_i&Fg_i^ch_i^c&Fg_i h_i^c&Fg_i^ch_i\\\hline
 0&X&Y&U&U\\
 1&X&Y&C_1&A\\
 2&X&Y&C_2&A'.
 \end{array}                                                               \tag{3}
$$
At $\ell$ the rational newform of $F$ has conductor exponent one, since only $\bar{\mathfrak l}$ occurs in its inducing conductor and $m>1$ is odd. At $13,s$ that newform is unramified. At the remaining old primes unramified weight-one inducing characters have rational level exponent zero, except for the single quadratic discriminant factor at $3$. Hence the gcd of the three tame levels is squarefree in every row, including the repeated form in row zero. All four characters in each row are individually self-dual with the prescribed rational restriction and positive sign.

Take ordinary study primes splitting in the fixed old data and the conjugate fields of $\alpha,\kappa$, with $\theta(\mathfrak p)\ne1$. The cyclic extension of $K$ cut out by $\theta$ is disjoint from the old splitting base: after removing the inertia at $s$ any quotient is everywhere unramified and the class number is one. Making the old field Galois over $\mathbf Q$ preserves unramifiedness at $s$ if $s$ was chosen outside its ramification. Chebotarev gives positive density. The weight-one roots for every form in (2) are distinct at these primes, since their ratio is $\theta(\mathfrak p)^2$ and has odd order prime to $p$. The weight-two ordinary roots have different slopes. After the fixed exclusions and the density-zero ordinary trace exclusions in [the primitive crossed comparison](../notes/2026-12-14-integral-local-reciprocity-and-a-primitive-rank-zero-diagonal-class-in-the-fixed-original-crossed-family.md), the reference central class is primitive on the integral $Y$ line, by that comparison applied to the fixed rank-zero quartet $(X,Y,U,U)$. The integral argument for the fixed nonrational weight-two CM quotient is given in [the common reference construction](../notes/2026-12-14-two-fixed-rational-rank-two-curves-share-one-primitive-diagonal-reference-and-one-good-hecke-operator-measures-both-original-first-derivatives.md). Only its nonzero centre over the coefficient field is needed below.

## The first derivative of the genuine regulator

Put $1+S_1=(1+p)(1+T)$ and $1+S_2=(1+p)(1+T)^{-1}$, so that $W_1=0,W_2=T$, and write $\iota T=(1+T)^{-1}-1$. Let $K_D(T)$ denote the anticyclotomic Katz function in Castella's primitive normalization for the character $D$. Proposition 3.3.1 and Theorem 5.1.1 of [Castella](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf) give the actual unsquared regulators $L_i(T)$ of the three diagonal classes. For row zero,
$$
           L_0(T)^2=w_0 K_X(0)K_Y(0)K_U(\iota T)K_U(T),\qquad w_0\ne0.      \tag{4}
$$
The factor $w_0$ is a constant in the coefficient field. The Katz interpolation factors at zero are nonzero, since the good Frobenius roots have complex absolute value $\sqrt p$. The right side is invariant under $\iota$. In the power-series domain either $L_0(\iota T)=L_0(T)$ or $L_0(\iota T)=-L_0(T)$. Evaluating at the nonzero centre gives the positive sign. Since $\iota'(0)=-1$, (1) follows.

For $i=1,2$, with $(A_1,A_2)=(A,A')$, the corresponding square is
$$
         L_i(T)^2=w_i K_X(0)K_Y(0)K_{C_i}(\iota T)K_{A_i}(T).
$$
Both $L_i(0)$ vanish. Indeed analytic rank zero on either target would force Mordell--Weil rank zero by the classical CM rank-zero theorem. Thus $L_i'(0)\ne0$ implies that the zero of $K_{A_i}$ has order exactly two. The ordinary CM main conjecture and ground-field Selmer control bound the dimension of the entire rational usual Selmer group by that order, as in [the common reference comparison](../notes/2026-12-14-two-fixed-rational-rank-two-curves-share-one-primitive-diagonal-reference-and-one-good-hecke-operator-measures-both-original-first-derivatives.md). Its two rational point directions then exhaust it, and cofiniteness of the usual primary group gives finiteness. For these two fixed curves, any genuinely nonzero linear combination of their unmodified regulator first derivatives on infinitely many retained primes suffices for the stated finite-family criterion.

For any fixed algebraic $d_0,d_1,d_2$ with $d_0\ne0$, the actual sum of the three regulators has nonzero centre $d_0L_0(0)$ and derivative exactly $d_1 L_1'(0)+d_2 L_2'(0)$. This last identity concerns the common variable and the scalar reciprocity-law images. On the global constant $Y$ line a local regulator may itself vary with $T$. If $L_0(T)=e_0(T)\Delta_0(T)$ in a fixed frame, (1) gives $\Delta'_0(0)=-e'_0(0)\Delta_0(0)/e_0(0)$; it gives zero for the derivative of the raw class only with an additional assertion on $e'_0(0)$. For a target the central class is zero, so its raw derivative and regulator derivative differ by a nonzero scalar. Exchanging the two input families sends $T$ to $\iota T$. An anti-invariant Hecke insertion into the symmetric reference is odd under that exchange and may have nonzero linear coefficient. Symmetry of (4) alone imposes no vanishing on that new coefficient or nonvanishing on either target derivative.
