# R4079 — One fixed logarithmic germ on the primitive fiber removes the upper two thirds of every old pole without changing the original residue

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-fixed-logarithmic-germ-on-the-primitive-fiber-removes-the-upper-two-thirds-of-every-old-pole-without-changing-the-original-residue.md)。以下保留全部证明正文。

# One fixed logarithmic germ on the primitive fiber removes the upper two thirds of every old pole without changing the original residue

Use the notation of the [single divided-curvature residue](../notes/2026-12-14-one-residue-of-the-divided-p-curvature-on-the-original-rational-function-and-an-explicit-polynomial-primitive-gives-the-native-ordinary-digit.md). Beyond the finitely many old primes, all the original residues have the form $r_U=t_U/90$ with $t_U\in\mu_6$. Put $d_p=90^{p-1}$ and
$$
              S_p=\frac{cD^{p-1}G-hG+d_pG^p}{p}.
$$
This is integral away from the primitive polar divisor: the preceding global homotopy gives $cD^{p-1}G-hG+\Phi^*G\equiv0\bmod p$, while $d_pG^p\equiv\Phi^*G\bmod p$. At every primitive simple pole the two possible order-$p$ principal coefficients are $-r_U$ and $d_pr_U^p=r_U$, so they cancel already in characteristic zero. The differential identity
$$
          (\delta_pG)\omega=dS_p-d_pG^{p-1}dG
$$
has the following consequence at the actual marked origin. The last term has vanishing order at least $6p-1$ at $O$ and the original polynomial $A_p$ has pole order $2p-2$. Thus it contributes zero to the marked residue, even though it accounts for the entire nonzero Cartier image of the divided curvature. In particular the native digit is $\operatorname{Res}_O A_p\,d\overline S_p$, with the same scalar normalization as in the cited formula.

There is a **fixed** system of polynomials determining the successive high principal parts of $\overline S_p$. Let $w=y^2/225$, $X=1/G$, and write $d$ for the number of distinct primitive quotient marks $w_i$. The meromorphic function $G$ on the $w$-line has just these simple poles and tends to zero at $\infty$. Thus the fiber $X=0$ has $d$ distinct unramified branches $w_i(X)$, each determined by the fixed rational equation $XG(w)=1$. At a representative old point $U_i$ of the corresponding rotation orbit take the invariant elliptic logarithmic coordinate $z_i=0$ centered there, with $dz_i=\omega$. Then
$$
                G=r_i/z_i+O(1),\qquad z_i(X)=r_iX+O(X^2).
$$
Define $P_j(w)$ by $\deg P_j<d$ and the simultaneous interpolation
$$
         \sum_{j\ge1}P_j(w_i(X))X^j
                 =\log\!\left(\frac{z_i(X)}{r_iX}\right)
                      \quad(1\le i\le d).                               \tag{1}
$$
At each order the coefficient matrix for the new polynomial is the same Vandermonde matrix on the fixed distinct $w_i(0)$. Hence (1) defines a unique characteristic-zero sequence. Replacing $U_i$ by a rotation multiplies $z_i,r_i$ by the same scalar. The construction consequently descends to the fixed field of the original labeled source. At a sufficiently large ordinary $p$, each $P_j$ for $1\le j\le p-2$ is integral at the study place: the branch series are integral by the unramified inverse function theorem, integration of the integral invariant differential costs only the degree, and the logarithm through these orders uses only integers less than $p$. The term $z_i(X)/(r_iX)$ through order $j$ uses the integral of degree $j+1\le p-1$. The finitely many denominators of the Vandermonde inverse are fixed.

In the integral branch expansions one has
$$
 X^p S_p(w_i(X))\equiv
             \sum_{j=1}^{p-2}P_j(w_i(X))X^j
                   \pmod{p,X^{p-1}}.                                    \tag{2}
$$
In fact the entire principal part of $cD^{p-1}G$ *in the logarithmic coordinate* is $-r_i/z_i^p$: differentiating the regular part in characteristic zero yields only regular terms. The $-hG$ term first enters $X^p S_p$ at degree $p-1$. Thus through degree $p-2$ the characteristic-zero coefficients on the left of (2) are those of
$$
       d_p\,\frac{1-(z_i(X)/(r_iX))^{-p}}p .
$$
The constant is zero. Through the indicated degree the logarithm and its needed exponential coefficients are integral; expansion of the negative power, or the exponential of $-p\log(z_i/(r_iX))$, gives precisely the logarithm modulo $p$ because $d_p\equiv1$. This proves (2). For instance the coefficient of $X$ is the fixed constant term in the Laurent expansion of $G$ in $z_i$ at $U_i$.

Set $J=(p-1)/3$, let $k$ be the positive vanishing order of $G$ at infinity in $1/w$, and put
$$
  s=\left\lfloor\frac{J+d-1}{k}\right\rfloor,\qquad
  S_p^{\rm low}=\overline S_p-
             \sum_{1\le j<p-s}\overline P_j(w)\,\overline G^{\,p-j}.
$$
Take $p$ sufficiently large that $1\le s<p-1$. Formula (2) shows that $S_p^{\rm low}$ has pole order at most $s$ at every primitive mark. There are no new poles. In fact a subtracted term with exponent $n=p-j$ has vanishing order at infinity at least $kn-(d-1)>J$. Its differential therefore pairs trivially with $A_p$ at $O$, since $A_p$ has degree $J$ in $w$. It follows that the true scalar is still exactly
$$
          h^2 e^2 M_2/p^2
                   \equiv\operatorname{Res}_O A_p\,d S_p^{\rm low}
                                                       \pmod p .
$$
The upper bound on each remaining old pole is $(p-1)/(3k)+O_G(1)$. All removed terms are specified by the fixed branches in (1), and their invisibility holds separately at the actual origin. The low part remains dependent on the study prime and its original residue has not been shown nonzero.
