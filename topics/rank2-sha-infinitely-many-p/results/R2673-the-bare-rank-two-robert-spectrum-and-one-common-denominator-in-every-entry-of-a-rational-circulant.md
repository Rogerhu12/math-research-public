# R2673 — The bare rank-two Robert spectrum and one common denominator in every entry of a rational circulant

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-bare-rank-two-robert-spectrum-and-one-common-denominator-in-every-entry-of-a-rational-circulant.md)。以下保留全部证明正文。

# The bare rank-two Robert spectrum and one common denominator in every entry of a rational circulant

Use only $A:y^2=x^3+225$. For a sufficiently large split ordinary study prime $p$ let $\alpha,\bar\alpha$ be its Frobenius roots, with $\alpha$ the unit at the chosen marking. At wild order $p^i$ take the identity-labeled native Robert derivatives and their Fourier coefficients $c_\eta$ with smoothing $(11)$ and fixed clearing integer $J$ as in [the original central norm](../notes/2026-12-12-a-nonzero-conductor-p-cubed-central-norm-with-exact-study-valuation-four-times-the-original-ordinary-weierstrass-degree.md). Write $g$ for a compatible angular generator. For each nonidentity character set
$$
 k_\eta=2-\eta(g)-\eta(g)^{-1},\qquad
 Y_\eta=\frac{-J^2c_\eta c_{\eta^{-1}}}{p^{i+1} k_\eta^2},\qquad
 d_0=1,\quad d_b=\alpha^{2b}+\bar\alpha^{2b}\quad (b\ge1).
$$
Here $d_b$ is the ordinary integral Frobenius trace over $\mathbf F_{p^{2b}}$. Put $m=p^n$ and for $j\bmod m$ form
$$
 b_n(j)=\frac1m\sum_{i=1}^n d_{n-i}
              \sum_{\operatorname{ord}(\eta)=p^i}Y_\eta\,\eta(g)^j,\qquad
 B_n=(b_n(j-k))_{j,k\bmod m}.
                                                                    \tag{1}
$$
Let $t=v_p(U_p'(0))$, including $+\infty$, for the original physical trivial-tame unary series in the angular generator coordinate.

**Theorem.** The matrices $B_n$ are rational symmetric circulants with row sums zero. All entries have the same image in $\mathbf Q/\mathbf Z$. Every single entry has exact reduced denominator
$$
                        \boxed{p^{(n-4t)_+}}.                        \tag{2}
$$
Write $I_m\subset\mathbf Z^m$ for the lattice of coordinate sum zero. Then
$$
 B_n I_m\subset I_m,\qquad
 \{v\in\mathbf Z^m:B_nv\in\mathbf Z^m\}
       =\{v:\ \textstyle\sum v_j\equiv0\bmod p^{(n-4t)_+}\}.          \tag{3}
$$
The formulas hold unchanged on replacing every $d_b$, $b\ge1$, by $d_b+p^{b+1}$. This changes the matrix by an integral matrix and makes it positive semidefinite. The resulting rank is $p^n-1$ when the first pure wild orbit is nonzero and $p^n-p$ otherwise.

Thus nonintegrality of **any** entry at some depth is equivalent to finiteness of the entire usual $p$-primary of $A/\mathbf Q$. This uses a single fixed curve, with no rank-zero denominator, no choice of lifts of $p$-adic weights, and the same ordinary Frobenius sequence at every depth. On the integral side it asks whether an operator preserving the augmentation lattice preserves the whole permutation lattice as well.

## Integral primitive eigenvalues

Exactly as for [the cubed-conductor autocorrelation](../notes/2026-12-12-the-totally-positive-cyclotomic-integer-of-the-cubed-conductor-and-three-integral-correlation-moments-deciding-first-wild-nonvanishing.md), the product in $Y_\eta$ cancels the two Galois translations. The resulting number belongs to $K(\mu_{p^i})$, $K=\mathbf Q(\sqrt{-3})$, and is fixed by cyclotomic inversion over $K$. It is real in the stated period frame since the two primitive central values are nonnegative and the fixed Robert scalar is purely imaginary. Thus it is in the real cyclotomic subfield, and is nonnegative in every embedding. The sign and Galois argument there applies verbatim at $p^{i+1}$ since the same smoothing and the same mark $\Omega/(90p^{i+1})$ are used. For $i\ge2$ every value is positive by [the primitive tower nonvanishing](../notes/2026-12-12-integral-mordell-weil-stabilization-at-the-first-ordinary-anticyclotomic-layer-and-a-gap-for-every-exterior-selmer-corank.md).

Off $p$, integrality follows from the clearing integer and the fact that $k_\eta$ has only prime divisors over $p$. At $p$ the native central norm formula gives, on each nonzero orbit,
$$
                   v_p(Y_\eta)=\frac{4\lambda_p-4}{\varphi(p^i)}
                                      \ge0 ,
$$
where $\lambda_p\ge1$ is the residual unary degree. Thus $Y_\eta$ is an algebraic integer. Moreover
$$
             S_i(j)=\sum_{\operatorname{ord}(\eta)=p^i}
                               Y_\eta\eta(g)^j\in p^{i-1}\mathbf Z.  \tag{4}
$$
Indeed this is the full cyclotomic trace of an integral element, and every trace of a power of $\zeta_{p^i}$ is divisible by $p^{i-1}$ by the Ramanujan sum. In particular (1) has denominators only at $p$. Inversion gives symmetry and the missing constant character gives row sums zero.

## A single congruence for all the entries

With $T=\eta(g)-1$ put $K(T)=2-(1+T)-(1+T)^{-1}=-T^2/(1+T)$. In the ramified product calculation of [the mixed integral traces](../notes/2026-12-12-denominator-free-positive-integer-traces-of-the-mixed-robert-product-recover-the-original-ordinary-central-derivative.md), formula (4), use $A$ for **both** factors. Each primitive Euler factor is absent. The two inverse local Gauss sums multiply to $p^{i+1}$ and the unramified prefactors on the two sides are now identical. The combined factor after dividing by $p^{i+1}$ is therefore $(p/\psi_A(\mathfrak p))^{2(i+1)}=\alpha^{2(i+1)}$. All other weight and smoothing constants are fixed units, using the same markings and allowing simultaneous angular inversion. Hence
$$
 Y_\eta=\alpha^{2(i+1)} H(\eta(g)-1),\qquad
 H(T)=u(T)\frac{\mathcal K_A(T)\mathcal K_A((1+T)^{-1}-1)}{K(T)^2}
                                                                    \tag{5}
$$
with a unit $u$ and the ordinary integral Katz measure $\mathcal K_A$. The [convolution square](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md) and zero unary mass show that $H$ is bounded integral and $v_p(H(0))=4t$, with vanishing allowed. The possible common inversion in (5) can be absorbed into $H$.

At the selected embedding $\bar\alpha$ has valuation one. For $b=n-i>0$ equation (4) gives
$$
    v_p\big((d_b-\alpha^{2b}) S_i(j)\big)
                   \ge 2b+i-1\ge n.
$$
At $b=0$ the difference is zero by the definition of $d_0$. Thus finite Fourier orthogonality applied to (5) yields
$$
 \begin{aligned}
   p^n b_n(j)
        &\equiv \alpha^{2(n+1)}
                   \sum_{\eta\ne1,\ \eta^{p^n}=1}
                             H(\eta(g)-1)\eta(g)^j\\
        &\equiv -\alpha^{2(n+1)}H(0)\pmod {p^n}.                    \tag{6}
 \end{aligned}
$$
The complete sum including the identity is $p^n$ times one integral measure coefficient. This proves (2), and the difference of any two entries is integral because all their denominators were powers of $p$. For integral $v$ every coordinate of $B_nv$ consequently has class in $\mathbf Q/\mathbf Z$ equal to the common entry class times $\sum v_j$. Row and column sums zero give (3).

For the positive modification the change in an entry is
$$
          \sum_{i=1}^{n-1} S_i(j)/p^{i-1}\in\mathbf Z .
$$
Every new coefficient for $b>0$ is positive by $|d_b|\le2p^b$. Diagonalizing the circulant shows its nonconstant eigenvalues are the modified weights times $Y_\eta$. This proves the rank claim by the nonvanishing and first-orbit alternatives. Finally the [ordinary derivative theorem](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md) identifies $t<\infty$ with usual finiteness. The open question here is whether for infinitely many different split $p$ one of these rational matrices fails to preserve the whole integral lattice.
