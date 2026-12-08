# R1389 — 整个普通 Katz 商是原四元周期的平方乘群样单位

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-entire-ordinary-katz-quotient-as-the-square-of-the-original-quaternionic-period.md)。以下保留全部证明正文。

# The entire ordinary Katz quotient is a group-like unit times the square of the original quaternionic period

Let $K=\mathbf Q(\sqrt{-3})$. Write $E_a:y^2=x^3+a$, $D=E_{-648}$, $R_0=E_{5625}$, $D'=E_{-200}$, $R=E_{-45000}$ and $D_0=E_{81}$. Use the split primes, coefficient embedding, old tests and simultaneous ordinary quaternionic normalization of [the order comparison](../notes/2026-12-08-the-order-of-the-split-usual-selmer-test-as-twice-one-weight-derivative-order.md). In particular $p\equiv1\bmod24$ splits completely in the fixed old character fields, in the $D'[2]$ field and in the fields of the indicated fourth roots. All assertions allow the exclusion of finitely many further primes. Write $A_{C,p}(T)$ for the actual bounded Katz functions of $C=D,R_0$ on the connected anticyclotomic group, with compatible Néron periods as specified below. The rank-zero denominator is an integral unit. Let $\mathcal R_p(X)$ be the [integral quotient of the original two ordinary quaternionic periods](../notes/2026-12-08-an-integral-ordinary-family-for-the-two-original-split-toric-periods.md).

Set $g=1+p$, choose the anticyclotomic generator $\gamma$, and put
$$
 u=(\widehat{\phi_C}/\widehat{\bar\phi}_C)^{p-1}(\gamma),\qquad
 b=\frac{\log_p u}{(p-1)\log_p g}\in\mathbf Z_p^\times,\qquad
 a=\frac{2\log_p\langle4/5\rangle}{\log_p g}\in\mathbf Z_p .
$$
The two choices of $C$ give the same $u$, because their character quotient is a finite old character of order dividing six. With $T(X)=(1+X)^b-1$, there is an algebraic $p$-unit $C_p$ with the following identity of bounded **integral** power series:
$$
 \boxed{\displaystyle
 \frac{A_{D,p}(T(X))}{A_{R_0,p}(T(X))}
       =C_p(1+X)^a\,\mathcal R_p(X)^2 .}                             \tag{1}
$$
This can be read in the integers of the completed unramified coefficient field after adjoining the fixed old constants, or in $\mathbf C_p[[X]]$ with bounded integral coefficients. The right hand side descends to a finite coefficient extension for each $p$. Formula (1) determines the full divisor, including the multiplicities away from the augmentation, and all finite-character specializations of the normalized Katz quotient.

## The exact scalar on the quaternionic side

Put $m=(p-1)/2$ and $n=mp^r$, $r\ge0$. Then $n\equiv m\bmod 2(p-1)$, so $12\mid n$, and $X_n=g^n-1$, $T(X_n)=u^{n/(p-1)}-1$. Set $\chi=\chi_{p^*}\circ N$ with $p^*=p$ on this ray, and abbreviate
$$
 L_{C,n}^{\rm hi}=L_K(\phi_C^{\,2n+1}\chi,n+1).
$$
Let $W>0$ be the ratio of the fixed normalized old Waldspurger tests in the order numerator $\xi$ over denominator $\lambda$, including the ratio of the squared vector norms if the local integrals use unit vectors. Let $c_{\rm old}$ be the nonzero old normalizer phase in (3) of [the normalizer calculation](../notes/2026-12-08-the-normalizer-phase-of-the-two-original-split-toric-periods-and-the-ordinary-reference.md). With precisely the same normalization of the forms and Haar measures, the finite arithmetic periods satisfy
$$
 c_{\rm old}\,\mathcal R_p(X_n)^2
 =\mathcal R_p(X_n)\overline{\mathcal R_p(X_n)}
 =W\,\frac{L(R,1)}{L(D_0,1)}
           \frac{L_{D,n}^{\rm hi}}{L_{R_0,n}^{\rm hi}} .              \tag{2}
$$
The middle expression means the product of the algebraic arithmetic value and its complex conjugate, transported together to the chosen $p$-adic place.

To recall the factors in this precise equality, in unitary normalization take
$\Phi=\phi_{D'}$, $\sigma=\operatorname{Teich}(\widehat\Phi/\widehat{\bar\Phi})^{-m/2}$, $\Pi_n=\operatorname{AI}(\Phi_u^{n+1}\sigma)$ and $\Omega_{\xi,n}=\Phi_u^n\sigma\xi^{-1}$, $\Omega_{\lambda,n}=\Phi_u^n\sigma\lambda$. The product of $\sigma$ with itself in the high component gives $\chi$ and the low component cancels $\sigma$. The two fixed low values are $L(R,1)$ and $L(D_0,1)$ in that order. At infinity the norm, extremal contraction, conductor-independent gamma factors and adjoint terms cancel for the two periods on this same representation at this same $n$. At $p$ the two local toric characters agree, on the uniformizer as well as on the units, and use the same test. The local normalized factor consequently cancels. At the good spherical places the normalized factors are one. At $2,3,5$ the local representations, test vectors and toric characters are fixed: the extra unramified phases at the inert uniformizers are one, as is $(-1)^{n/2}$ at the ramified uniformizer at three. Thus $W$ is independent of $n$ and $p$. These are the primitive complex factors of [the one-representation Waldspurger comparison](../notes/2026-12-08-the-weighted-ordinary-isogeny-trace-and-one-quadratic-central-value-at-both-types-of-prime.md). No absolute period for a Jacquet–Langlands eigenvector has been introduced.

For a nonzero special value of the ratio, complex conjugation followed by the rational $j$ in the quaternion algebra gives the first equality of (2); if the numerator is zero it holds as well. The old scalar uses each full test against its own functional. The two functionals at $p$ and at infinity can be identified for the comparison because the two toric characters coincide at those places. Define
$$
       K_{\rm old}=\frac{c_{\rm old}}{W}\frac{L(D_0,1)}{L(R,1)}.      \tag{3}
$$
This nonzero scalar is algebraic. One can see this without choosing individual transcendental normalizations in (3). For one allowed $p$ and one $n$ with nonzero numerator, (2) identifies it with $(L_{D,n}^{\rm hi}/L_{R_0,n}^{\rm hi})/\mathcal R_p(X_n)^2$. The arithmetic period ratio is algebraic. The quotient of the two actual complex high values is algebraic too: in the formula for $H_{C^{(p)}}(n)$ the factorials, powers of $2\pi/\sqrt3$ and of $\sqrt p$ cancel, and the remaining period ratio is that of two fixed algebraically isomorphic CM curves. Each marked $H$ is algebraic by the theta calculation on its primitive conductor. The rank-zero reference is nonzero throughout; for the numerator such an $n$ exists since the rank-two Katz function is nonzero by ordinary control and its nonzero analytic germ cannot vanish on all $T(X_n)$ accumulating at zero. Thus (3) works for all the allowed $p$ in the fixed simultaneous old normalization; it is a unit away from finitely many rational primes. This argument also permits fixed algebraic changes of either old vector.

## The CM frames and both local Gauss sums

Write $\Lambda_C=\Omega_C\mathcal O_K$ for the period lattice in $dx/(2y)$, and $f_D=72$, $f_{R_0}=90$ for the primitive rational conductor generators. In [Bannai–Kobayashi, Definitions 3.8–3.9, Proposition 3.10 and Theorem 3.11](https://arxiv.org/pdf/math/0610163), the marked period denoted by $\Omega$ for this curve is $\Omega_C/f_C$. We distinguish this from the generator of the full lattice throughout.

Choose an algebraic sixth root $w$ of $d_D/d_{R_0}$ so that the isomorphism $(x,y)\mapsto(w^2x,w^3y)$ sends $R_0$ to $D$ and $\Omega_D=w^{-1}\Omega_{R_0}$. Such a choice exists because the pullback of $dx/(2y)$ is $w^{-1}dx/(2y)$; therefore $w^{-1}\Lambda_{R_0}=\Lambda_D$ and the two chosen generators differ only by a unit of $\mathcal O_K$. Absorb that unit in $w$. In particular for the positive short model $R_0$ one takes the actual CM generator (the positive real period divided by $\sqrt{-3}$, up to a sixth root of unity). Using the positive real period in both places would not in general give the marked generator. At all the allowed $p$ the isomorphism and its inverse are integral and CM-linear after an unramified extension. Transport the ordinary multiplicative formal-group frame along it; with the BK convention $z=\Omega_{C,p}\log(1+S)$ this gives
$$
             \Omega_{D,p}=\iota_p(w^{-1})\Omega_{R_0,p}.               \tag{4}
$$
Consequently the ratio of $\Omega_{C,p}/\Omega_C$ in the two interpolation formulas cancels exactly in the algebraic comparison, in every tensor power. This uses the algebraic homothety in both realizations. It makes no identification of a single complex period with a $p$-adic period.

In the Katz character $\psi_{C,n}=\phi_C(\phi_C/\bar\phi_C)^n\operatorname{Teich}(\widehat\phi_C/\widehat{\bar\phi}_C)^{-n}$, the two finite $p$-components are quadratic of conductor one. Their product is $\chi$. Both Euler factors are absent. On comparing the two curves the ratio of the $\psi_{C,n}$ is the finite old character $\eta=\phi_D/\phi_{R_0}=\xi^{-1}\lambda^{-1}$. Indeed its additional $\eta^{2n}$ from the positive powers cancels its inverse in the Teichmüller correction. On the given split ray $\eta(\mathfrak q)=1$. In particular the two CM Frobenius generators $\phi_D(\mathfrak q)$ and $\phi_{R_0}(\mathfrak q)$ agree, with $\mathfrak q$ fixed in the same coefficient embedding.

Let $\chi_1$ denote the quadratic character on $\mathbf F_p^\times$, and $\widetilde\chi_1=\chi_1\circ N$. The local correction in BK is $(\psi_{C,n}\widetilde\chi_1^{-1})(\mathfrak q)/p$ times the finite Gauss sum. Its first part is identical for the two curves: after de-ramification their character quotient is $\eta$, unramified at $\mathfrak q$ with value one. For completeness choose a common primitive $\zeta_p$ and write the two additive characters of the BK Fourier sums as $v\mapsto\zeta_p^{t_Cv}$, where $t_C\in\mathbf F_p^\times$ is determined by the fixed local additive generator. These $t_C$ are independent of $n$ on the whole tower. Both sums use the very same quadratic $\chi_1$ and
$$
 \frac{\sum_v\chi_1(v)\zeta_p^{t_Dv}}
      {\sum_v\chi_1(v)\zeta_p^{t_{R_0}v}}
        =\chi_1(t_{R_0}/t_D)=:\epsilon_p\in\{1,-1\}.               \tag{5}
$$
Here the sums run over $\mathbf F_p^\times$. In a common additive-generator convention $t_D=t_{R_0}$, the quotient is exactly one. Formula (5) covers the convention in which separate BK frames have already been chosen; it neither adjusts (4) nor discards a possible sign in the original values. The identification of these sums with the ordinary finite Fourier sums is the formula preceding BK Proposition 3.10. Each complete local correction has valuation $n+1/2$, so canceling merely those valuations in place of (5) would not suffice.

The primitive interpolation formula, with its period explicitly in the denominator, is
$$
 A_{C,p}(T(X_n))=\Omega_{C,p}^{\,2n+1}\,\tau_{C,n}\,
        n!(2\pi/\sqrt3)^n(f_C/\Omega_C)^{2n+1} L_{C,n}^{\rm hi}.
$$
As usual, transcendental factors on the displayed right side are first combined in the algebraic special-value normalization before applying $\iota_p$. Conjugating ideals identifies the factor for $\psi_{C,n}^{-1}$ with the displayed complex central value; the quadratic character is unchanged. Dividing these two identities in that algebraic convention and using (2)–(5) yields
$$
 \frac{A_{D,p}(T(X_n))}{A_{R_0,p}(T(X_n))}
     =\iota_p(K_{\rm old})\epsilon_p
             (4/5)^{2n+1}\mathcal R_p(X_n)^2 .                       \tag{6}
$$
In particular it is the primitive marked-conductor ratio $72/90$, not the ratio of two old test-vector translates. All stabilization, ordinary-root and infinity factors in the two normalized period evaluations had already been paid on the quaternionic side of (2).

## Interpolation as an identity in the Iwasawa algebra

Put $q_0=4/5$. For every indicated $n$ one has $2n=(p-1)p^r$. Therefore the full Teichmüller factor of $q_0^{2n}$ is $\omega(q_0)^{2n}=1$, while the residual factor of $q_0$ itself is retained. In fact
$$
         q_0^{2n+1}=q_0(1+X_n)^a,\qquad
         C_p=\iota_p(K_{\rm old})\epsilon_p q_0.                    \tag{7}
$$
The exponent $a$ is in $\mathbf Z_p$ since $v_p(\log_p\langle q_0\rangle)\ge1$ and $v_p(\log_p g)=1$. Similarly $v_p(\log_p u)=1$ makes $b$ an element of $\mathbf Z_p^\times$. Hence the source and target changes of coordinate and the group-like unit in (1) are full bounded integral binomial series. They are not defined by taking an arbitrary period to a variable exponent. The quotient on the left of (1) is bounded since $A_{R_0,p}(0)$ is a unit, as shown in the [split usual-Selmer bound](../notes/2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md). The quotient on the right was constructed on the full integral disk in the cited integral family calculation. The points $X_n$ are distinct and $v_p(X_n)=r+1$; (6)–(7) and the identity theorem now prove (1) as a formal series. Any additive phase left in $C_p$ has valuation zero. Changing the chosen original anticyclotomic generator changes both $u$ and the coordinate $T$ accordingly.

In the integral coefficient Iwasawa algebra, the principal ideal of the actual bounded Katz series for $D$ is the square of $(\mathcal R_p((1+T)^{1/b}-1))$. Its $\mu$-invariant and its distinguished-polynomial degree both double, and the multiplicity doubles at every zero in the open disk. The ordinary main-conjecture comparison used in the split usual-Selmer bound therefore gives the same square for the characteristic ideal of the usual anticyclotomic Selmer module after coefficient extension and inversion of $p$. The latter statement only needs the Katz normalization up to a nonzero scalar and a group-like unit. For each finite-order connected anticyclotomic character with $\chi(\gamma)=\zeta$, evaluation at $X=\zeta^{1/b}-1$ in (1) gives the exact Katz quotient there, with the group-like factor $\zeta^{a/b}$ and constant $C_p$. These are evaluations of the same integral Hida quotient, including outside the small disk occupied by the classical sequence used in the proof. At the augmentation (1) recovers the previously proved equality of orders and the usual finiteness criterion $\mathcal R_p'(0)\ne0$. The square factorization alone imposes no upper bound on that order at infinitely many primes.
