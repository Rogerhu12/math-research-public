# R3999 — An exact universal spectral multiplier on the original Amice measure for the entire primitive-shell deformation

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-an-exact-universal-spectral-multiplier-on-the-original-amice-measure-for-the-entire-primitive-shell-deformation.md)。以下保留全部证明正文。

# An exact universal spectral multiplier on the original Amice measure for the entire primitive-shell deformation

Retain the physically marked ordinary formal-group isomorphism $P(T)$ on $E:y^2=x^3+225$, with $z(P(T))=\Omega\log(1+T)$. Here $\Omega$ is a unit. Take $b\ge2$, the actual primitive-shell function $X_b$ with pole order $m=(p-1)p^{b-1}$ at the origin, and the fixed reference $U_*=(0,15)$. The [unit-deleted deformation](../notes/2026-12-14-a-nonzero-transverse-logarithm-after-actual-study-unit-deletion-through-the-full-native-mellin-line-and-two-independent-shell-depths.md) is
$$
 H_b(k,P)=\sum_U a_U\frac{D\log X_b(P+U)}m
              \left(\frac{X_b(P+U)}{X_b(U_*)}\right)^k ,
$$
where $G(P)=\sum_U a_U E_1^*(P+U)$ is the genuine untranslated source. Write $\mu_B$ for the additive Amice measure at $O$ of a good bounded formal source $B$. We compute a multiplier on its spectral variable $u\in\mathbf Z_p$ before integrating against any angular character.

Put $A_b(T)=X_b(P(T))/X_b(U_*)$. Its annular boundary values are one modulo $p$ in the $p$-adically completed integral Laurent ring. This is because $f_b$ and $f_{b-1}$ have nonzero constant reduction on the good affine curve $E\setminus O$, and $X_b=f_b/f_{b-1}$. In the punctured formal disc the only zeros are the primitive $p^b$-th cyclotomic points in the physical coordinate, and the only pole is at $T=0$. Define
$$
 Q_b(k,u)=-\frac{u}{m}\operatorname{res}
             \frac{A_b(T)^k-1}{k}\,(1+T)^{u-1}dT.                       \tag{1}
$$
At $k=0$ the quotient denotes $\log A_b$. The residue is the $T^{-1}$ Laurent coefficient on the outer boundary. The map $k\mapsto (A_b^k-1)/k$ is analytic for $k\in\mathbf Z_p$ in the bounded Laurent norm. For any fixed bounded Laurent element in the completion the negative coefficients tend to zero; pairing with $(1+T)^{u-1}$ gives a uniformly convergent binomial expansion on $\mathbf Z_p$. Thus (1) is analytic in $k$ with values in continuous functions of $u$. In fact its $k$ derivative at zero is locally analytic in $u$. To see this choose one closed annulus strictly inside the unit disc and outside the primitive torsion radius, sufficiently near the outer boundary that the required logarithm is analytic there. If $u-u_0$ is sufficiently small the factor $\exp((u-u_0)\log(1+T))$ converges in its annulus norm, with termwise derivatives. This gives the claimed local analyticity before any functional calculus on the spectrum.

For the entire deformation there is an equality of bounded measures
$$
                        d\mu_{H_b(k)}(u)=Q_b(k,u)\,d\mu_G(u).           \tag{2}
$$
For a positive integer $k$, write the polar part of $A_b(z)^k$ at $O$ as $\sum_{j=1}^{mk}c_{j,k}z^{-j}$. Only positive multiples of six occur, since the shell is six-unit invariant. The elliptic function $A_b^k$ is a constant plus $\sum_j c_{j,k}D^{j-2}x/(j-1)!$ by matching its sole pole. Differentiate and apply the true old translation row, using $DE_1^*=-x$ in the holomorphic derivative. The result is
$$
                  H_b(k,P)=-\sum_{j=1}^{mk}
                           \frac{c_{j,k}D^jG(P)}{km(j-1)!},
$$
with the sum restricted to nonzero polar coefficients. Under the marked Amice transform $D$ multiplies the measure by $u/\Omega$. Hence the multiplier is the corresponding polynomial in $u/\Omega$. Its coefficient sum is precisely (1), by expanding $\exp(uz/\Omega)$ and using $dz=\Omega\,dT/(1+T)$. The constant $1$ subtracted in (1) has zero residue. This proves the measure identity at the positive integers. Both sides vary continuously in $k$ in bounded measure norm, so (2) follows everywhere.

Integrating by parts at $k=0$ gives
$$
          Q_b(0,u)=\frac1m\operatorname{res}
                    (1+T)^u d\log A_b(T)
                  =-1+\frac1m\sum_{\zeta\ {\rm primitive}\ p^b}\zeta^u.
                                                                         \tag{3}
$$
For integer $u$ this is the residue sum at the divisor of $A_b$, and continuity gives all $u\in\mathbf Z_p$. The value is zero at $u=0$ and $-1$ on $\mathbf Z_p^\times$. The complete unit branch in (2) at $k=0$ is the negative of the native one. The first transverse derivative is the explicit weight
$$
 W_b(u)=-\frac{u}{2m}\operatorname{res}
                    (\log A_b(T))^2(1+T)^{u-1}dT .                      \tag{4}
$$
The cited nonvanishing result is consequently an assertion about the scalar $\int_{\mathbf Z_p^\times}W_b(u)\,d\mu_G(u)$ for this same unmodified measure.

For comparison, the cyclotomic factor $C_b(T)=\Phi_{p^b}(1+T)/T^m$ has the same divisor on this disc. The quotient $A_b/C_b$ extends across all these points as an analytic unit. Formula (4) involves $(\log C_b+\log(A_b/C_b))^2$ on the boundary, with both its mixed and its analytic-unit terms. Equality of the divisors alone does not identify this weight with a purely multiplicative-group kernel.
