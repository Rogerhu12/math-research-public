# R4003 — Every logarithmic order of the full trivial-tame primitive-shell spectrum survives even after the old depth term is eliminated

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-every-logarithmic-order-of-the-full-trivial-tame-primitive-shell-spectrum-survives-even-after-the-old-depth-term-is-eliminated.md)。以下保留全部证明正文。

# Every logarithmic order of the full trivial-tame primitive-shell spectrum survives even after the old depth term is eliminated

Use the [genuine spectral weights](../notes/2026-12-14-an-exact-universal-spectral-multiplier-on-the-original-amice-measure-for-the-entire-primitive-shell-deformation.md) $W_b$ on the original marked ordinary formal group. Put $m_b=(p-1)p^{b-1}$, $A_b(T)=X_b(P(T))/X_b(U_*)$, and let $z=\Omega\log(1+T)$ be its invariant additive parameter. Write $\Delta=u\,d/du$. For $b\ge2$ put
$$
           V_b(u)=\frac1{(p-1)m_b}\sum_{\delta\in\mu_{p-1}} W_b(\delta u).
$$
This is the actual full tame average. Let $V=\sum_b t_b V_b$ be any nonzero finite combination, with the nonzero $t_b$ in a fixed finite extension of the marked coefficient field fixed by a power of unramified Frobenius (in particular one may use $t_b\in K_\pi$). Write $B$ for its largest depth. At every $u_0\in\mathbf Z_p^\times$ one has
$$
                      (\Delta^j V)(u_0)\ne0\qquad(j\ge0).              \tag{1}
$$
In particular this holds for two depths with $t_bh^{1-b}+t_ch^{1-c}=0$, the coefficients which cancel the [known old contribution before the full tame average](../notes/2026-12-14-a-nonzero-transverse-logarithm-after-actual-study-unit-deletion-through-the-full-native-mellin-line-and-two-independent-shell-depths.md). We do not assert a formula for the integral of the averaged weight by subtracting the unaveraged scalar.

## The true tame average and localization on a small wild disc

In boundary Laurent integrals write $B_u(P)=(1+T)^u$. Its logarithmic differential is $(u/\Omega)dz$. For a formal automorphism $[\delta]$ the coordinate is $T\mapsto(1+T)^\delta-1$. Changing variables in the residue formula for $W_b(\delta u)$ and integrating by parts shows that $V$ is the residue transform of $\frac12 DK(P)\,dz$, where
$$
      K(P)=\sum_b \frac{t_b}{m_b^2(p-1)}
                 \sum_{\delta\in\mu_{p-1}}\log^2 A_b([\delta]P).
                                                                         \tag{2}
$$
The residue transform of $M(P)\,dz$ means $\operatorname{res} M(P)B_u(P)\,dz$. The inversion of $\delta$ in the change of variables permutes the indexing set. Formula (2) uses the whole shell, including the analytic unit by which it differs from the cyclotomic polynomial in $1+T$.

Fix any integer $l\ge B$, a unit $a\bmod p^l$, and the chosen physical character $\chi(S)=\zeta_S^a$ of $E[\pi^l]$, where $P(\zeta_S-1)=S$. Replace $K(P)$ by
$$
                K_\chi(P)=p^{-l}\sum_{S\in E[\pi^l]}\chi(S)K(P+S).
$$
The transform of $\frac12 DK_\chi\,dz$ is exactly $\mathbf1_{a+p^l\mathbf Z_p}(u)V(u)$. For integral $u$ translation of the variable multiplies the boundary transform by $\zeta_S^{-u}$, and the equality extends by continuity. At a sufficiently outer closed annulus inside the disc all functions needed in (2) have boundary logarithms. On sufficiently small residue classes of $u$ the binomial factor $B_u$ is analytic in $u$ on this annulus, by its exponential expansion at a fixed $u_0$. This permits any finite number of derivatives in $u$ there.

## The divisor correlation on the highest primitive layer

In the additive parameter $s=z$ at the origin, the coefficient forms of the logarithmic germ are
$$
                     K_\chi=A(\log s)^2+2H(s)\log s+J(s),
$$
where $H,J$ are analytic on a sufficiently small disc and $A$ is constant. One may continue the outer logarithms as Coleman logarithms of the actual analytic factors on the marked disc. Equivalently factor them on any closed disc of radius strictly between the largest marked radius and one into linear factors at their finitely many zeros and poles and a zero-free analytic unit. The latter has an analytic logarithm after a constant choice. The usual uniqueness of continuation of Coleman logarithms identifies the outer and inner germs; the derivative argument below is independent of additive constants in these logarithms.

For a shell of depth $b$ its signed multiplicity on $E[\pi^l]$ is
$$
                 \nu_b(S)=\mathbf1_{S\text{ of order }\pi^b}
                                -m_b\mathbf1_{S=O}.
$$
The derivative $H'(s)+A/s$ is the meromorphic function
$$
   \frac1{p^l(p-1)}
      \sum_b\frac{t_b}{m_b^2}\sum_{S,\delta}
         \chi(S)\nu_b(S)\,\delta\,
                     (D\log A_b)([\delta](P+S)).                       \tag{3}
$$
Here every formal analytic change of parameter $[\delta]$ preserves the shell, and the factor $\delta$ accounts for its differential.

At any primitive point $R$ of the highest layer $B$, the residue of (3) multiplied by $p^l$ is
$$
 \frac{t_B}{m_B^2}\sum_S\chi(S)\nu_B(S)\nu_B(S+R)
                  =-\frac{t_B}{m_B}(1+\chi(-R))\ne0.                  \tag{4}
$$
The lower layers have no pair of support points differing by $R$. For layer $B$, the two terms with a zero argument give the displayed contribution. In the primitive-primitive part the allowed $S$ are a union of classes modulo $p$ in the cyclic group of order $p^B$. The character is primitive there since $a$ is a unit, and its sum on each such class is zero since $B\ge2$. Finally an odd-order root of unity cannot be $-1$. This identity retains the derivative of every analytic unit present in (2); only its residue is insensitive to the unit.

Consequently $H'$ is not identically zero as an analytic germ. In fact if it were zero then the global meromorphic expression (3) would equal $A/z$ on the formal disc. If $A=0$ this contradicts (4). If $A\ne0$ the right side has poles at every sufficiently deep formal $p$-power torsion point, while the left side has poles only in $E[\pi^l]$. Here the global analytic $z$ vanishes at every such torsion point. The same argument shows $H'$ cannot be any polynomial in $z$: a nonzero $A$ still gives the deeper poles, and for $A=0$ the right side would have no pole at $R$.

In the residue transform the operator $\Delta$ is adjoint to $M\mapsto-D(zM)$ by integration by parts. At every marked torsion point $T$ the global $z$ equals its translated local logarithm $z(P-T)$, with zero constant. In particular at $O$ the logarithmic coefficient of $DK_\chi$ is $2A/s+2H'(s)$. The part $H'$ is analytic and nonzero. On an analytic power $s^j$ the adjoint sends the logarithmic coefficient to $-(j+1)s^j$; the derivative of $\log s$ contributes only to the log-free term. Thus no iterate annihilates the complete logarithmic coefficient. More generally no nonzero polynomial in the adjoint annihilates it, since $H'$ has infinitely many nonzero powers and the eigenvalues $-(j+1)$ are distinct.

A boundary transform zero for every $u\in\mathbf Z_p$ forces every negative Laurent coefficient of its kernel times $dz/dT$ to vanish. Indeed take $u=0,1,\ldots$ and the triangular binomial inversion. The resulting nonnegative Laurent series extends across the whole inner disc, precluding the logarithmic germ just proved. It follows that $V$ on no ball $a+p^l\mathbf Z_p$ agrees with a polynomial in $\log\langle u\rangle$. In fact it satisfies no nontrivial constant-coefficient differential equation in that logarithmic variable on any such ball.

## Frobenius gives individual nonvanishing and the initial surviving order

The ordinary multiplicative period has unramified Frobenius multiplier $h$ or $h^{-1}$, according to the choice of arithmetic generator and direction of the formal isomorphism. This follows from the unit-root étale Tate line of eigenvalue $h$ and its cyclotomic dual connected line. Equivalently $\operatorname{Fr}P(T)=P([h^{\pm1}]T)$. For the shell ratios all old coefficients are fixed by a finite Frobenius power. The positive-integer spectral polynomials have coefficients which are algebraic shell polar coefficients multiplied by $\Omega^{-j}$ on the monomial $u^j$. Their uniform interpolation therefore gives, for a suitable nonzero integer $d$ and sign,
$$
                      \operatorname{Fr}^{\,d}V(u)=V(h^{\pm d}u).
$$
The same holds for every $\Delta^jV$ by local analyticity. If $\Delta^jV(u_0)=0$, the infinitely many points $h^{\pm dn}u_0$ obtained by Frobenius are zeros. They are distinct because $h$ is not torsion and have a subsequence tending to $u_0$. The local analytic identity theorem would force a polynomial in $\log\langle u\rangle$ on a ball about $u_0$, contrary to (3)–(4). This proves (1).

At $u=1$, subtract $V(1)+\Delta V(1)\log\langle u\rangle$. The original trivial-tame measure has zero mass and zero first logarithmic moment, so the subtraction has no effect on its integral. The remaining Taylor expansion at $1$ starts in exactly logarithmic degree two and has nonzero coefficients in every higher degree. For a small parameter $t$, integration of $V(\langle u\rangle^t)$ against the native trivial-tame measure consequently has $t^j$ coefficient exactly
$$
                  \frac{\Delta^j V(1)}{j!}
                        \int_{\mathbf Z_p^\times}\log^j\langle u\rangle
                                                   \,d\mu_G(u).
$$
This reads the precise vanishing order of the original characteristic-zero Mellin germ. The integral of a single centered weight at $t=1$ still involves all its higher angular orders when a single Taylor chart applies, and in general also includes the other local charts. It yields no unconditional upper bound on that native order.
