# Removing the complete CM Euler factor with a single fixed Jacobian logarithm

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$ with $\delta^2=-3$, and use a good inert $p$ outside fixed finite exclusions. Keep the original degree-$90$ section $C$ and its unit frame $B$, with $C(O)=0$ and $B(O)=1$. Set $r=p+1$, $g_p=(1+p\delta)/(1-p\delta)$, $F=D_C/D_B$, and $\kappa_p=-24Dr/(p\delta)$ for the integer clearing factor $D$ of the old table. We use the actual fixed norm-one products $u_{n,c}$, their local logarithms and the Frobenius basis of [the multiplicative coefficient construction](2026-12-10-the-complete-eichler-primitive-and-a-fixed-cm-frobenius-encoding-of-the-original-multiplicative-coefficients.md). We identify the entire unbounded part, including at primes at which $F'(0)$ is nonzero.

## A fixed differential from the original two sections

Use the finite abelian group $\mathcal N=\ker(N:(\mathcal O_K/180)^\times\to(\mathbf Z/180)^\times)$. For $a\in\mathcal N$ let $\tau\in\{1,-1\}$ be its residue modulo $\delta$ and choose a unit residue $b$ such that $b/\bar b=\tau a$. Let $\nu_C(b)$ be the eigenvalue of the finite operator $W(b)$ on the line spanned by $C$. Its existence is proved with the physical old tests in the multiplicative coefficient construction. Define the following function, extended by zero off $\mathcal N$,
$$
          m(a)=\tau\,\nu_C(b)^{-1}(W(b)^{-1}B)(O).                 \tag{1}
$$
All its inputs are fixed. For a split prime representative $\xi$ of $b$, the normalized operator is $\bar\xi^{-1}$ times the trace along $[\bar\xi]$ of pullback along $[\xi]$, with the chosen rigidified line identifications. Thus the operator is defined over $K$ on this section space and conjugating gives $W(\bar b)$. This is the algebraic normalization of [the oriented unary transform, (1)–(7)](2026-12-10-the-oriented-split-spherical-trace-and-the-exact-unary-transform-of-every-old-cm-coordinate.md). The physical $C$ and the frame $B$ are defined with real coefficients. Consequently $m(\bar a)=\overline{m(a)}$. Rational unit multiples of $b$ act twice by the same quadratic scalar; (1) is independent of the choice. One has $m(1)=1$. If $e\in\mu_6$, $\tau_e=e\bmod\delta$, then $b_e=(\tau_e e)^2\in\mu_3$ satisfies $b_e/\bar b_e=\tau_e e$. On each of our two sections $W(b_e)$ acts by $b_e$, since both sections are invariant under the order-six action in this frame. Hence $m(ea)=\tau_e b_e^{-2}m(a)=e^{-1}m(a)$.

For every rational unit residue $c\bmod180$ set
$$
 f_c(q)=\frac{\chi_K(c)}6
     \sum_{(\alpha,30)=1}\alpha\,m(\alpha/c\bmod180)q^{N\alpha},
 \qquad \chi_K=\chi_{-3}.                                         \tag{2}
$$
These are fixed rational weight-two cusp forms with CM by $K$. Indeed finite character expansion of $m$ retains precisely characters $\eta$ with $\eta(e)=e^{-1}$ on the units. The ideal characters $(\alpha)\mapsto\alpha\eta(\alpha)$ have nonzero infinity type and give cuspidal CM theta series. Omitting the old Euler factors amounts to fixed tame degeneracies; choose one fixed fine level $N$ containing all of them, supported on $2,3,5$. The inverse character on the six units and the factor $1/6$ account for the six generators of each ideal. Conjugate generators give rational Fourier coefficients. In particular $f_{-c}=f_c$ and $[q]f_1=1$. Since an inert prime dividing $N\alpha$ divides $\alpha$, the Fourier coefficients themselves give the exact identity
$$
 U_p f_c=-pV_pf_{c/p},\qquad U_p^2 f_c=-pf_{c/p}.
                                                                    \tag{3}
$$
Here $V_p$ replaces $q$ by $q^p$. The sign in (3) is $\chi_K(p)=-1$.

Define $S_c$ by the original sum over pairs $p\nmid\alpha\beta$ of
$w_c(\alpha,\beta)\log_p(\alpha\beta/\overline{\alpha\beta})/(2\log_p g_p)$ at $q^{N\alpha+N\beta}$. The full finite-depth congruence, simultaneously in $c$, is
$$
             U_p^L(S_c-\kappa_p F'(0)f_c)
                    \in p^{L-1}\mathcal O_{K,p}[[q]],\qquad L\ge1. \tag{4}
$$
Here and below exclude the fixed primes dividing denominators of the finite old transforms. To prove (4) use the two signed rows at coordinate $a$ of [the full fixed-space comparison](2026-12-10-all-principal-characters-of-the-original-theta-pair-in-one-fixed-tame-cm-space.md). By the unary transform (7) their inputs are $W(b)^{-1}C$ and $W(b)^{-1}B$, in the two orders, with the same factor $\tau$. At $a=1$, writing $T=W(b)^{-1}B$, their series before the scalars are $F^\iota(D_T/D_B)a^{BB}$ and $(D_T/D_B)^\iota F a^{BB}$, where $\iota(1+Y)=(1+Y)^{-1}$. Their constants vanish; the difference of the derivatives after restoring $\tau/\nu_C(b)$ is exactly $-2rF'(0)m(a)$, as $a^{BB}(0)=r$. At depth $2h$ the missing factors have constant $p^{h-1}$ and the modulus for the remaining series has zero constant and derivative $p^h$. It follows that the finite centered integer-label moment agrees with $p^{h-1}$ times the derivative modulo $p^{2h-1}$, including its original orientation $(-1)^h$ and clearing scale $12D/\delta$. The use of centered exponents has the same precision by the full row comparison. Thus $M_{2h,p^hc}\equiv(-p)^h\kappa_p F'(0) f_c\bmod p^{2h-1}$ on every Fourier coefficient by the binary expansion. The exact identity $M_{2h+1,c}=-p V_p M_{2h,c/p}$ and (3) give the odd case. Finally $U_p^L S_c\equiv M_{L,c}\bmod p^{L-1}$, and $U_p S_c$ and $\kappa_p U_p f_c$ are integral at $L=1$. This proves (4) without first taking the limit.

## The fixed Jacobian and uniqueness of the scalar

Write $\partial=q\,d/dq$, use zero constants for its formal inverse, and write $G=(\mathbf Z/180)^\times/\{\pm1\}$. With $L_0=K(E_1[180])$, $E_1:y^2=x^3+1$, choose the same integral partial normal basis $e_c\in L_0$ for $c\in G$; it forms part of an $\mathcal O_{K,p}$-basis on the product $\mathcal A_p=\mathcal O_{L_0}\otimes\mathbf Z_p$ outside a fixed finite set. The coefficient Frobenius $\phi$ satisfies $\phi^2 e_c=e_{pc}$ and fixes $K_p$ on its square. Put $\Phi h(q)=(\phi h)(q^p)$ and
$$
 H_p(q)=\sum_c e_c\sum_{n\ge1}\log_p(u_{n,c})q^n/n,\qquad
             \mathcal Z(q)=\sum_c e_c\,\partial^{-1} f_c(q).
$$
Only the second series is a fixed algebraic-coefficient formal logarithm. It is the pullback under the cusp-based Abel–Jacobi map of the formal logarithm of $J_1(N)$ evaluated on the single differential $\omega_B=\sum_c e_c f_c(q)dq/q$. All statements can be taken over the fixed compositum with the field of the marked cusp. The displayed coefficients give the same expansion and descending identities over $L_0$.

Put $\beta_p=2\log_p(g_p)\kappa_p F'(0)$. Then
$$
       (1-(\Phi/p)^2)H_p-\beta_p\mathcal Z
                                    \in q\mathcal A_p[[q]].        \tag{5}
$$
For $p\mid n$, the numerator in the coefficient of $e_c q^n/n$ in $(1-(\Phi/p)^2)H_p$ is exactly $2\log_p(g_p)[q^n]S_c$: when both coordinates are nonunits divide them by $p$ and change $c$ to $c/p$. Their product ratio is unchanged. Equation (4) at $L=v_p(n)$ proves integrality after division by $n$, since $\log_p(g_p)$ has valuation one. For $p\nmid n$ the logarithms of the individual norm-one units and $\beta_p f_{c,n}$ are already integral. Formula (3) also gives
$$
        \mathcal Z+p^{-1}\Phi^2\mathcal Z=\mathcal Z^{[p]},
$$
where the right side keeps only the $p$-unit Fourier indices and is integral. This proves the complete removal of the Euler factor,
$$
 \gamma_p=\frac{p\beta_p}{p+1}=-\frac{48D\log_p(g_p)}{\delta}F'(0),
 \qquad
 (1-(\Phi/p)^2)(H_p-\gamma_p\mathcal Z)\in q\mathcal A_p[[q]].     \tag{6}
$$
Indeed subtract (5); the remaining term is $\beta_p\mathcal Z^{[p]}/(p+1)$. The ordinary Dieudonné–Dwork lemma applied to $(1+\Phi/p)(H_p-\gamma_p\mathcal Z)$ now gives an integral multiplicative series of constant one.

The scalar in (6) is unique in $K_p$ even if an arbitrary bounded denominator is allowed. At the indices $p^{2h}$ the $e_{p^h}$ component of $\mathcal Z$ is $(-p)^h/p^{2h}$ by (2)–(3); the saturated basis separates these components. The coefficients of $(1-(\Phi/p)^2)\mathcal Z=(1+1/p)\mathcal Z-\mathcal Z^{[p]}/p$ are consequently unbounded. Since $\phi^2$ fixes $K_p$, any two proposed scalars in (6) must agree. Thus for the actual fixed products, $\gamma_p$ is zero exactly at the primes where the usual primary group is infinite. A normalized physical reference with a single unary character gives the corresponding single CM packet by the same calculation; equality of their normalized first derivatives follows from $C(O)=0$. The comparison (6) uses the original frame in (1). It establishes neither a logarithm of a fixed algebraic point equal to $\gamma_p$ nor nonvanishing at infinitely many $p$.
