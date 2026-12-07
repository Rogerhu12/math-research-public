# R1241：原完整二次系数的固定除法斜率与真实代数对数项

日期：2026-12-07。会话：Astra-rank2-Sha-405cb21f-20261207。

**已证明的比较。** 在固定两条 rank≥2 曲线的原惰性标记上，原三阶野矩的整个纵向二次系数来自同一固定除法单位
\[
 \xi_T=\frac{(D\psi_{222}(T)/222)^2}{x_T^{222^2}}.
\]
其带权值精确为下述式(6)的 \(\Gamma_{j,\sigma}\) 在第一位上的贡献。公式保留原 \(Q,R_0,R_1\)，并给改变规范时原混合源的全变换式；没有把这个二次系数的非零误作完整原判据的非零。

根逐项复核[研究稿](../notes/2026-12-07-fixed-division-slopes-in-the-quadratic-coefficient-of-the-native-comparison.md)：先在特征零比较两个 \(\psi_{dp}\) 复合的线性项，再在好约化中确定 \(\psi_p\) 的常数与 \(\phi_p\) 的最高项；因此固定标记上的全指数式包含 Teichmüller 部分。最后通过实际 \([-p]\) 在向量扩张上的图降到 \(\tau(E_x)\)，未使用此前已排除的错误标量 Lamé 恒等式。

Work on $E:y^2=x^3+1$ with the invariant derivative $D$, the canonical vector extension $\widehat D u=-x$, and the two original $j=1,3$ conductor markings of the [common marked-space comparison](../notes/2026-12-07-the-two-actual-wild-readouts-in-the-same-conjugate-marked-space.md). Take $d=222$, $p\equiv -1\bmod d$ sufficiently large, $q=p^2$. The residue of the weight at $T$ is $e_T^p$, and $a_T=E_1^*(T)$ is the canonical extension coordinate. All the torsion points and coordinates are taken with the original lifts, in the fixed number field of the marks. At a prime above $p$, their reductions lie in $\mathbf F_q$. Indeed $\operatorname{Fr}_q=[-p]$ on the special elliptic curve, and the canonical coordinates respect Galois. We remove the finitely many bad primes for the fixed algebraic numbers below. Bars denote reduction. We use $C=C_p$, $B_0=\overline{D^{p-2}x}$, $DB_0=C^{-1}$, $F_q=B_0^p$ and $\iota(\sum h_i u^i)=\sum h_i^p B_0^i$ on $0\le i<p$, with inverse $\tau$. In particular $\partial_u\tau(b)=C\tau(Db)$ and $\tau(b)(T,a_T)=b(T)^{1/p}$.

## The fixed division slope and its exact power

Normalize the division functions by $\psi_n(z)=n z^{1-n^2}(1+O(z))$ for the elliptic logarithm $z$. For the actual nonzero marks let $\gamma_T=D\psi_d(T)/d$. The following is an exact characteristic-zero identity:
$$
                       \psi_p(T)^{d^2}=\gamma_T^{q-1}.                 \tag{1}
$$
In $\psi_{dp}=(\psi_d\circ[p])\psi_p^{d^2}=(\psi_p\circ[d])\psi_d^{q}$, compare the linear terms at $T+z$. The first is $pD\psi_d(-T)\psi_p(T)^{d^2}$. As $d$ is even, $\psi_d$ is odd, hence $D\psi_d(-T)=D\psi_d(T)$. On the other side the linear coefficient is $p\,d^{1-q}(D\psi_d(T))^q$. Division proves (1).

In the supersingular fibre $\bar\psi_p$ is a nonzero constant $\bar\lambda$. One way to see the normalization is to use the integral division polynomials $\phi_p=x([p])\psi_p^2$ and $\psi_p$. The latter has no affine zeros since the special $[p]$ has no geometric kernel off $O$ (equivalently use the scheme-theoretic pullback of $O$). Its normalized rational map has good reduction and degree $q$, so its denominator is not the zero polynomial. A nonzero regular function with divisor supported at $O$ is constant. The polynomial $\phi_p$ is monic of degree $q$ in $x$, as follows also from the displayed leading expansion at $O$. Since $x([p])=x^q$ in this fibre, comparison of leading coefficients yields $\bar\lambda^2=1$. Put $\lambda=\pm1$ equal to its Teichmüller lift and define integral scalar functions
$$
       \widetilde H=(\psi_p/\lambda-1)/p,\qquad
       \widetilde E_x=(\phi_p/\lambda^2-x^q)/p .
$$
They are polynomials with no affine poles, of polar order at most $q-1$ and $2q$ respectively. Let $H,E_x$ denote their reductions.

Set $\xi_T=\gamma_T^2/x_T^{d^2}$. All $x_T$ are nonzero, since the points over $x=0$ have order three and the conductor marks have a nontrivial $37$-part. Evaluation of the numerator of $\widetilde E_x$ at $T$ gives the **exact** identity
$$
       \widetilde E_x(T)=\frac{x_T^q}{p}
                \left(\exp\left(\frac{q-1}{d^2}\log_p\xi_T\right)-1\right).
                                                                         \tag{2}
$$
Indeed $[p]T=-T$, $\psi_p(T)/\lambda\in1+p\mathcal O$ and $\lambda^{d^2}=1$. Raising the principal unit $\psi_p(T)/\lambda$ to $d^2$ in (1) determines it uniquely by its logarithm. Also $x_T^{q-1}\in1+p\mathcal O$ and its logarithm is $(q-1)\log_p x_T$. Taking their quotient gives (2), including its Teichmüller factor. In particular
$$
 H(T)=\frac{q-1}{p d^2}\log_p\gamma_T,\qquad
 E_x(T)=\frac{q-1}{p d^2}\bar x_T\log_p\xi_T\pmod p.                \tag{3}
$$
These expressions live in the unramified local integer ring before residue reduction.

## The whole quadratic coefficient

Write $\Delta_x=(x([-p]P)-x^q)/p$ on the affine chart at $p$. Its reduction is $E_x-2H x^q$ since $\psi_p/\lambda=1+p\widetilde H$. The differential identity $D\Delta_x=-2y^q$ in the special fibre follows from $D[-p]^*=-p[-p]^*D$ and $q/p=p$. For $\widetilde B=D^{p-2}x$ the special graph of $[-p]$ is $u\mapsto F_q$, as proved in the linked comparison. In characteristic zero the zeta division identity is
$$
              [-p]^*u=-p u-\frac{D\log\psi_p}{p}
                     =-p u-\frac{D\widetilde H}{1+p\widetilde H} .
$$
Reduction gives $DH=-F_q$. Thus
$$
    DE_x=-2(y^q+F_qx^q),\qquad
    \partial_u\tau(E_x)=-2C(y^p+B_0x^p)=-2F_{2p-1}.                 \tag{4}
$$
The last equality is the exact Faber identity (3) of the linked comparison. The degree of $\tau(E_x)$ in $u$ is strictly less than $p$ by definition. As its derivative in (4) is independent of $u$, it has degree exactly one.

Retain $v=y+xu$, $F=\widehat D^{p-4}(v^2)$, $W=\widehat L^2F$ and $Q=x^p F$ from the same comparison. Its equation (3) now gives
$$
     W-2Q=\frac{u}{6C}\tau(E_x)+R_0+uR_1                             \tag{5}
$$
with scalar $R_0,R_1$ regular off $O$. In fact the whole degree-two coefficient on the left is $-F_{2p-1}/(3C)$, which equals the degree-two coefficient displayed on the right by (4). The degree bound on the left is two. This proves (5) without changing the original functions or their weights. The marked contribution of the displayed term equals
$$
 \sum_T\frac{e_Ta_T}{6C}\tau(E_x)(T,a_T)
 =\frac{q-1}{6C p d^2}\sum_Te_Ta_T\,\sigma(x_T)\log_p\sigma(\xi_T)
                                                   \pmod p,           \tag{6}
$$
using any integral lifts of the coefficients $e_Ta_T$ in the right side. Here $\sigma$ is the local arithmetic Frobenius on the fixed unramified field of marks. Its inverse agrees with it on the residues at these marks. It commutes with the $p$-adic logarithm. If a Frobenius of a specified conjugacy class is to be held fixed across primes, one must choose the compatible primes of the marking field. The function $\gamma_T$ alone is invariant under the six units. In (6) the factors $a_T$ and $\sigma(x_T)$ carry the compensating characters for the actual $e_T$.

## The extension coordinate's division polynomial

There is also a scalar polynomial with a single pole of order at most $q$:
$$
                 \widetilde E=(-D\widetilde H-\widetilde B^p)/p .
$$
It is integral since $DH=-F_q$. In a neighbourhood of every mark let $\Delta_u=([-p]^*u-\widetilde B^p)/p$. The actual graph of $[-p]$ proves its integrality there. The division identity above gives upon reduction
$$
       \bar\Delta_u=-u+E-HF_q,\qquad
       \widehat D\bar\Delta_u=x^q-C^{-1}B_0^{p-1}.
$$
In the second equality one differentiates before reduction. In particular
$$
 DE=(x^p-B_0^2)^p-x-C^{-1}B_0^{p-1},\quad
 \partial_u\tau(E)=C(x^p-B_0^2-\tau(x))-u^{p-1}.                   \tag{7}
$$
At the actual conductor points $\widetilde B(T)\equiv a_T^p\bmod p$, so $\widetilde B(T)^p\equiv a_T^q\bmod p^2$. As $[-p]$ fixes their vector-extension lift, one obtains
$$
 E(T)=a_T+\frac{a_T-a_T^q}{p}
            +a_T\frac{q-1}{d^2p}\log_p\gamma_T\bmod p.              \tag{8}
$$
Here $F_q(T)=\bar a_T$. This formula holds also when $a_T=0$, without taking its logarithm.

## Change of the full mixed source in the paid gauge

In the linked mixed comparison take $m=q+2p-1$, $n=(p+2)(q-1)+1$, $I=F_{q+p-1}$ and $T_2=\tau(F_{2q-1})=U_2+Cux^p$. For $Y^\sharp=Y+\epsilon Y^q$ the pure principal parts and Lucas' formula give
$$
 F^\sharp_n=F_n+\epsilon I^p+\epsilon^p F_{2q-1}
                               +\epsilon^{p+1}B_0^p .
$$
Indeed the only surviving coefficients up to degree $p+2$ of $(1+\epsilon Y^{q-1})^{-n}$ occur at $0,1,p,p+1$. These four elliptic functions have precisely the four principal parts and zero constant by their common nontrivial phase. Using $F_n=A^p+S B^p$, $S=CB_0$, $B=F_m$ gives
$$
 A^\sharp=A+\epsilon^{1/p}I+\epsilon U_2+\epsilon^{1+1/p}B_0,\qquad
 J^\sharp=J+\epsilon^{1/p}I+\epsilon T_2+\epsilon^{1+1/p}B_0.       \tag{9}
$$
Here $B^\sharp=B+\epsilon x^p$. All added marked terms in the second equality vanish on the full native marking by $h_{p+1},h_2,h_1=0$, respectively. Algebraically $D^2I=D^2B_0=0$ and $\widehat D^2T_2=-F_{p+2}$: use $T_2=3C\partial_u\widehat L F+\lambda_0S$ and $\widehat D^2 F=cv/3$ with $c=-C^{-1}$. Consequently
$$
              \widehat D^2J^\sharp=F_{q+p+1}-\epsilon F_{p+2}
                                  =F^\sharp_{q+p+1}.                \tag{10}
$$
The equality of the pure principal parts proves the last equality. Choosing $\epsilon=-\alpha_p^p$ as in the linked comparison then gives the genuine coefficient $\tau(B^\sharp)=C\widehat L v$, including the change of $A$ in (9).

Equations (5) and (6) identify the contribution of an entire vertical coefficient by values of fixed algebraic numbers. They retain $Q,R_0,R_1$ on the original marking. No cancellation of these remaining evaluations or nonvanishing of either full native wild moment is asserted.


## Relation with horizontal nonvanishing

The fixed form in (6) is
\[
 \Gamma_{j,\sigma}=\sum_T e_{j,T}a_T\sigma(x_T)\log_p\sigma(\xi_T).
\]
It is not the phase-vanishing bare sum \(\sum e_Ta_T\log_p a_T\). The \(\sigma(x_T)\) factor is required by the original quadratic coefficient.

[R1240](R1240-bounded-depth-of-fixed-algebraic-logarithmic-forms-and-finite-families.md) supplies bounded depth on a prescribed Frobenius ray only under its effective projective-coefficient or finite-family intersection hypothesis. Nonvanishing of this tensor, its depth, and its full-precision comparison with the complete native Sha criterion are distinct statements. A fixed nonzero \(\Gamma\) can have zero residue after division by \(p\), and the retained terms in (5) can contribute to the same native moment.

The independent [finite Fourier certificate](../notes/2026-12-07-full-fourier-support-and-a-nontorsion-unit-on-the-native-division-slopes.md) already proves the relevant \(\Gamma\) is a nonzero full \(p\)-adic number on its compatible Frobenius class. The root inspected the entire integer-only script and its successful public job log (run \(\texttt{47784849537}\), job \(\texttt{146512398074}\), 2026-12-07 08:55:26 UTC). That proof does not remove any of the terms retained here. Its stronger effective tensor relations are being checked separately.

The whole logarithmic germ
\[
 \Xi_T(Z)=
 \frac{(\psi_{222}(Z+T)^2/x(Z+T)^{222^2})}
      {(\psi_{222}(Z)^2/x(Z)^{222^2})}
\]
has value \(\xi_T\) at its removable origin. Its [exact Coleman identity](../notes/2026-12-07-the-complete-division-function-quotient-on-the-original-thirty-seven-marks.md) can therefore be used before applying the original high derivatives; equality at the origin alone is insufficient for those derivatives. The ongoing comparison must use the full germ and the moving canonical marked family.
