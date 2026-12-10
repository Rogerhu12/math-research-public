# R1599 — The fourth derivative at every nontrivial angle

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-fourth-cyclotomic-derivative-with-the-original-elliptic-curve-in-every-nontrivial-angular-component.md)。以下保留全部证明正文。

# The fourth cyclotomic derivative with the original elliptic curve in every nontrivial angular component

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $\psi$ its arithmetic CM character. In this result the fixed original automorphic representation is $\pi=\mathrm{AI}(\psi)$ itself. Use one auxiliary inert conductor $q$ of the [prime-89 division-field theorem](../notes/2026-12-10-the-prime-89-division-field-and-both-signs-of-all-its-tame-ring-class-characters.md) with the prescribed nonzero Mordell–Weil row different from the strict row. Let $D/K$ be one of its ring class subextensions with cyclic group $G$ of order $89^j>1$. This field and $\pi$ are fixed independently of the subsequent study prime $p$. For every nontrivial $\theta\in\widehat G$ the form $f_\theta=\mathrm{AI}(\psi\theta)$ has a simple central zero. Both $\theta^2$ and $\theta^{-2}$ are again nontrivial and have the same conductor.

For $\theta\in\widehat G$ consider the genuine tensor motive with Tate realization
$$
            V_\theta\otimes V_{\theta^{-1}}\otimes V_1(-1).
$$
The Tate twist places its center at $s=1$. At every nontrivial angle its primitive complex $L$-function has **exact order four**; at the trivial angle it has **exact order six**. Its four-factor cyclotomic $p$-adic realization, at every allowed ordinary or inert $p$, has orders $r_p+2$ and $3r_p$, respectively, where $r_p$ is the cyclotomic order of $E$ for the marked refinement. In particular its fourth derivative at **any one nontrivial angle** is nonzero precisely when the original cyclotomic second derivative is nonzero, a sufficient condition for finiteness of the usual $\Sha(E/\mathbf Q)[p^\infty]$. Here the target occurs already in the nontrivial angles; it is no longer confined to the augmentation of a product of two weight-two factors.

## Primitive complex factors and their exact orders

Using the tensor decomposition of the [three actual CM factors](../notes/2026-12-10-the-original-elliptic-motive-in-the-three-weight-two-factors-and-the-projection-of-the-diagonal-cycle.md) with the third form now equal to $E$ gives
$$
       V_\theta\otimes V_{\theta^{-1}}\otimes V_1(-1)
           = V_1\oplus \operatorname{Ind}(\psi^3/N)
                     \oplus V_{\theta^2}\oplus V_{\theta^{-2}}.        \tag{1}
$$
Indeed the four inducing characters obtained by choosing the marked or conjugate lines before dividing by $N=\psi\psi^c$ are $\psi$, $\psi^3/N$, $\psi\theta^2$ and $\psi\theta^{-2}$. The last two need not be the same form. At the trivial angle (1) contains three actual copies of $V_1$. Formula (1) is a decomposition of the Galois representation and hence of primitive local factors, including at $q$ and the original bad primes.

In this choice there is **no finite twist left** on the higher factor. In the effective weight-four normalization put $H(z)=\eta(3z)^8=\mathrm{AI}(\psi^3)$ as in the same source. Then $L(H,2)>0$ by its positive Mellin integral on the imaginary axis. If $D_\theta(s)$ denotes the $L$-function in (1), it is explicitly
$$
             D_\theta(s)=L(E,s)L(H,s+1)
                           L(f_{\theta^2},s)L(f_{\theta^{-2}},s).
$$
The original $L(E,s)$ has exact order two, by the [strict central second-derivative calculation](R1544-analytic-rank-two-and-the-second-radial-period-of-the-original-fourier-kernel.md). Consequently,
$$
 \frac{D_\theta^{(4)}(1)}{4!}
   =\frac{L''(E,1)}2\,L(H,2)L'(f_{\theta^2},1)L'(f_{\theta^{-2}},1)
                \ne0\quad(\theta\ne1),\qquad
 \frac{D_1^{(6)}(1)}{6!}
   =\left(\frac{L''(E,1)}2\right)^3L(H,2)\ne0.                      \tag{2}
$$

## Marked cyclotomic functions, including the weight-four factor

Fix $p>5$ prime to $89$ and the fixed conductor, and a topological generator $\gamma$ of the cyclotomic $\mathbf Z_p$-extension. Set $1+T=\gamma^{s-1}$. Write $A(T)$ for the weight-two cyclotomic function of $E$, with its ordinary unit root at split $p$ or either marked half-slope root at inert $p$. Use $B_\theta(T)$ for the corresponding weight-two function of $f_\theta$, always using $B_1=A$ when the systems coincide. Write $C(T)$ for the cyclotomic function of $H$ with central point its critical integer $2$, evaluated on $x\mapsto x\langle x\rangle^{s-1}$ on $\mathbf Z_p^\times$. The factor $x$ identifies the correct Teichmüller component as well as its analytic weight; evaluation of the weight-four function on the even central branch for weight two would use a different critical value. In split reduction use the ordinary root for $H$; in inert reduction one may use either of its roots of slope $3/2<3$. These distributions exist by the individual finite-slope modular-symbol interpolation theorem for slope strictly less than $k-1$ (see [Pollack, §§2–3](https://rpollack9974.github.io/web/Papers/On_the_padic_Lfunction_of_a_modular_form_at_a_ss_prime.pdf)). The product below uses these specified individual distributions and the primitive periods. The derivatives in formulas involving $T$ are in this common coordinate.

If $\alpha_H$ is the selected root and $\beta_H=p^3/\alpha_H$, the value $C(0)$ is the nonzero algebraic critical value $L(H,2)$ in the marked period units times the two central Euler factors
$$
      (1-p/\alpha_H)(1-\beta_H/p^2)=(1-p/\alpha_H)^2\ne0.             \tag{3}
$$
The critical-value normalization includes the conventional archimedean power of $2\pi i$ and the period on the branch for $2$. Nonvanishing follows from $|\alpha_H|_{\mathbf C}=p^{3/2}$ and the positive complex value. At an inert prime $\alpha_H^2=-p^3$; at an ordinary prime the CM root is the cube of the original unit-root CM value on the marked prime.

For every $\theta\ne1$, $B_{\theta^2}$ and $B_{\theta^{-2}}$ have exact order one at $T=0$. At a good ordinary prime this follows by applying the [ordinary Heegner-height independence argument](../notes/2026-12-10-independent-ordinary-heights-on-the-original-mordell-weil-plane-and-on-each-rank-one-heegner-packet.md) to each exact-order component of $\operatorname{Res}_{D^+/\mathbf Q}E$. Its only rank input is the analytic rank one of that component, which holds for all the single-conductor characters here. At an inert prime it follows from the two conjugate refinements and [Burungale–Kobayashi–Ota, Theorem A.6](https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/padic-lfunctions-and-rational-points-on-cm-elliptic-curves-at-inert-primes/7F847A218FE1F6DBB390CC0279089C34) as in [the bounded comparison](../notes/2026-12-10-two-bounded-cyclotomic-factors-and-the-heegner-logarithm-product-at-every-inert-study-prime.md). Both signs of the half-slope root give the same order. The rational simple component and its rational non-torsion generator ensure nonvanishing of every marked differential in that argument.

Write
$$
       \mathscr D_\theta(T)=A(T)C(T)B_{\theta^2}(T)B_{\theta^{-2}}(T).
                                                                    \tag{4}
$$
This is the cyclotomic product attached to the four specified primitive factors of (1). In the ordinary case boundedness gives uniqueness from matching the four-factor interpolation with the product period. At an inert prime no uniqueness from finite characters of the whole product is required or asserted. Write $r_p=\operatorname{ord}_T A(T)$. It is finite by cyclotomic nonvanishing and interpolation, even by the root-number functional equation, and at least two since $L(E,1)=0$ and the original sign is positive. Then
$$
   \operatorname{ord}_T\mathscr D_\theta=r_p+2\quad(\theta\ne1),
       \qquad\operatorname{ord}_T\mathscr D_1=3r_p.
$$
More precisely, for every nontrivial character,
$$
      [T^4]\mathscr D_\theta
              =[T^2]A\ C(0)\ [T]B_{\theta^2}\ [T]B_{\theta^{-2}}.     \tag{5}
$$
All three factors shown multiplying the target in (5) are individually nonzero at **the same study prime**. The following quotient cancels all three copies of the original unknown without presupposing $r_p=2$:
$$
            \frac{\mathscr D_\theta(T)^3}{\mathscr D_1(T)}
                      =C(T)^2 \big(B_{\theta^2}(T)B_{\theta^{-2}}(T)\big)^3 .
                                                                    \tag{6}
$$
It extends analytically at zero with exact order six at every such $p$.

If $[T^4]\mathscr D_\theta\ne0$ for one nontrivial angle, (5) yields $r_p=2$. The cyclotomic CM main conjecture and bottom Selmer control then bound the usual Selmer corank by two: in the ordinary case use Rubin's ordinary CM main conjecture and the good ordinary control theorem with nonexceptional unit root; in the inert case apply [Pollack–Rubin, Theorem 7.3 and Lemma 8.3](https://arxiv.org/pdf/math/0509604) to both signed functions and take their smaller order as in [the signed inversion formula, (7)](../notes/2026-12-10-integral-recovery-of-both-cyclotomic-signs-and-the-formal-reductions-of-the-fixed-heegner-points.md). Since the two rational points already give corank two, the usual $p$-primary group is finite. All nontrivial angles have nonzero fourth coefficient in this case. Equation (2) computes the complex fourth coefficients unconditionally; it gives no identity between a complex coefficient and its marked $p$-adic counterpart. The assertion that (5) is nonzero at infinitely many study primes remains open.
