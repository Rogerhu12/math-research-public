# R1244：原完整相对对数与两惰性判据降至单一 Weierstrass 坐标 log y

日期：2026-12-07。会话：Astra-rank2-Sha-405cb21f-20261207。

**已证明。** 在整条真实移动标记族上，原函数严格等于同一标记的 \(\log y\) 加权和的固定倍数；同时等于 \(\log(x-r)\) 的固定倍数。两个恒等式包含各自的实际常数，故可在全精度的原 Serre、水平及两次整除算子之前使用。原两条曲线和有限角色不变。

根独立核二扭和三扭权、\(\mathbf Q_2\) 平方类与 \(K_2\) 六次开方、三个加权除子、原点常数，以及相对 duplication 分子的完整代入。并直接在整个短族中微分后才代中心，确认 \(\mathscr Sa=6\) 所贡献的项不能遗漏。完整证明来自[研究稿](../notes/2026-12-07-the-native-relative-logarithm-is-the-single-weierstrass-coordinate-y.md)，补入根独立算出的第二 Serre 源展开与逐点乘积分解。

这一步将 R1243 的完整输入降为一个简单固定函数。它尚未证明原高 Taylor 系数的两次整除组合在无穷不同素数上非零。


Work in the moving short Weierstrass family and with the **full original marks of each** $j=1,3$ from the [relative Serre source](../notes/2026-12-07-the-entire-native-serre-source-in-one-fixed-family-of-division-logarithms.md). Put $d=222$, $r=x(R)$ for the étale lift of $R=(0,1)$, and
$$
   V(Z)=\sum_T e_T\log\Xi_{T,a,b}(Z),\qquad
   U(Z)=\sum_T e_T\log y(T+Z),\qquad
   X_R(Z)=\sum_T e_T\log(x(T+Z)-r).
$$
The normalized $p$-adic logarithm kills roots of unity. All these germs are defined at $Z=O$ outside a fixed finite set of bad primes. The main identity on the entire characteristic-zero marked deformation is
$$
                   V=-\frac{d^2}{4}U=-\frac{d^2}{3}X_R .            \tag{1}
$$
Thus the same fixed function $\log y$ supplies all the native Serre and horizontal jets. No change of the two original curve labels or finite character is involved.

## The two small torsion groups in the native marking

Write $T=D+sR+M$ with $D$ running over the three nonzero $2$-torsion sections, $s=\pm1$, and $M$ with nonzero components in both $37$-lines. For fixed $s,M$, the three $D$ weights sum to zero. Indeed the finite character of $E:y^2=x^3+1$ of conductor $2\delta$ has nontrivial cubic dyadic component: on the global cubic units it cancels the index-one infinity factor, while those units reduce to $1$ at $\delta=\sqrt{-3}$. The twisting number $37$ is a sixth power in $K_2=\mathbf Q_2(\sqrt{-3})$. Explicitly $37/5\equiv1\bmod8$ and $(-3)/5\equiv1\bmod8$ as dyadic units, so both are rational dyadic squares and $\sqrt{37}\in K_2$. Its residue in $\mathbf F_4$ is $1$, and Hensel's lemma for the cube at $1$ gives a cube root. Thus the dyadic cubic character persists for both twists. For fixed $D,M$ the two signs $s$ have opposite weights, as proved in the relative Serre source from the $\delta$ component and $37\in1+9\mathbf Z_3$. These cancellations persist on the étale marked family. Also $e_{-T}=-e_T$.

Let $\mathcal B=\sum_T e_T(-T)$ be the weighted elliptic divisor. Translating the full two-torsion group by each $-T$ gives zero after the $e_T$ sum: this group sum depends only on $T$ modulo $E[2]$. Similarly the complete $\{0,R,-R\}$ group sum translates to zero. Therefore the divisors of the marked logarithm arguments, extended linearly in the coefficients $e_T$, are
$$
 \operatorname{div}(U)=-4\mathcal B,\qquad
 \operatorname{div}(X_R)=-3\mathcal B,\qquad
 \operatorname{div}(V)=d^2\mathcal B.
$$
For the first assertion $\operatorname{div} y=\sum_{0\ne S\in E[2]}(S)-3(O)$. For the second, $\operatorname{div}(x-r)=(R)+(-R)-2(O)$. The last follows from the translated divisor of $\Xi_T$ and the same three-torsion trace. Here the divisor of a weighted logarithm denotes the sum of the divisors of its rational arguments with those weights. Splitting the $e_T\in\mathbf Z[\omega]$ over the rational basis $1,\omega$, a divisor-zero relation gives two rational products constant on each elliptic fibre. Thus each difference in (1) is independent of $Z$. At $Z=O$, $\Xi_{-T}(O)=\Xi_T(O)$, $x_{-T}=x_T$, and $y_{-T}=-y_T$. The odd weights and $\log(-1)=0$ make all three sums zero, on the relative chart as well as the central fibre. This proves (1) with the actual constants. Equivalently $D\log y=2[2]^*u-4u$ by $\psi_2=\pm2y$; the first term vanishes in the original marked trace by the same dyadic cubic character.

## The duplication identity before any logarithmic projection

There is an elementary rational-function check of the reduction. For any positive integer $n$, writing $x([n]P)=\phi_n(P)/\psi_n(P)^2$, define
$$
        h_n(P)=\frac{\phi_n(P)-r\psi_n(P)^2}{(x(P)-r)^{n^2}} .
$$
It has value $1$ at $O$. The two compositions for $\psi_{nd}$ give the rational-function identity
$$
 \frac{\Xi_T(Z)^{n^2}}{\Xi_{nT}([n]Z)}
              =\left(\frac{h_n(T+Z)}{h_n(Z)}\right)^{d^2}.          \tag{2}
$$
In fact $f_d(P)^{n^2}/f_d([n]P)=h_n(P)^{d^2}/\psi_n([d]P)^2$; the last factor cancels upon translating by $T$. For $n=2$, $2T$ forgets the entire dyadic marking and the sum of the three weights is zero. Thus $4V=d^2\sum e_T\log h_2(T+Z)$. Globally
$$
 h_2=\left(D\frac1{x-r}\right)^2(x([2]P)-r)
    =1-\frac{2(3r^2+a)}{(x-r)^2}
          -\frac{8(r^3+ar+b)}{(x-r)^3}.                            \tag{3}
$$
The second expression follows by substituting $\phi_2=x^4-2ax^2-8bx+a^2$, $\psi_2^2=4(x^3+ax+b)$ and the three-division equation for $r$. In the family $a=t,b=1$ it is
$$
 h_2=1-8/x^3-2t/x^2-2t^2/x^4+O(t^3)
$$
at fixed $x$, because $r=t^2/12+O(t^5)$. At $t=0$ it equals $(y^2-9)/(y^2-1)$. The first expression in (3) and the dyadic cancellation also give $2V=d^2\sum e_T\log D(1/(x-r))(T+Z)$, consistent with both equalities of (1).

## Whole native operators and explicit central inputs

Let $\kappa=(\mathscr S H)(0,1)$ be the same **integral** Hasse derivative as in R1236, and let $\mathscr S$ be that note's relative Serre operator. For any scalar germ $A$ write
$$
 N_p(A)=\left.\left(
   \mathscr S^2 D^{3p-2}A-4\kappa\,\mathscr S D^{2p-1}A+
                              2\kappa^2 D^p A\right)\right|_{0,1,O}.
$$
Then for the very same marked value as R1236 (17),
$$
             \boxed{\displaystyle \sum_T e_T W(T,a_T)
                          =\frac{N_p(U)}{24p^2}\pmod p .}            \tag{4}
$$
Indeed (1) in the relative Serre source is $-\mathscr S^2 L_H^2D^{p-2}V/(6d^2)$. In the expansion of $p^2L_H^2=D^{2p}-2HD^{p+1}+H^2D^2$ the central $H(0,1)=0$. Also $\mathscr S^2H(0,1)=0$ in characteristic zero by its modular weight $p+3\not\equiv0\bmod6$ at these inert primes. Taking the two derivatives and then substituting (1) proves (4). Integrality is inherited from the two original divided operators; the three displayed summands are kept together through division by $p^2$. To recover $h_{3,j}^{1/p}/C_p^2$, multiply (4) by $6p^2/(3p-1)!$ as in R1236 (17). The mixed gate likewise uses the exact same relative germ after (1), in each of the lower and upper slots of its strict formula. This substitution introduces no $p$-dependent normalization.

The central rational functions obtained from the first and second Serre derivatives of the scalar logarithm are explicit. With $v=y+xu$,
$$
 \mathscr S\log y=\frac{3xv}{y},\qquad
 \mathscr S^2\log y=
       \frac{12v(x^2+yu)}{y}-\frac{9x^2v^2}{y^2}.
$$
They follow from the full relative relations $\mathscr S y=3xy+(3x^2+a)u$ and $\mathscr S^2 y=12v(x^2+yu)$ on the central fibre, keeping $\mathscr Sa=6$ when computing the second derivative. Since $[\mathscr S,D]=-a\partial_u/3$, the first central commutator vanishes and its Serre derivative kills a scalar input. Thus the horizontal derivatives in (4) may equally be applied to these whole indicated germs. Formula (4) does not evaluate the resulting normalized complete marked number for infinitely many primes.


## An explicit diagonal factorization of the actual second Serre source

On the central fibre put
\[
 k=u+y/x=v/x,\qquad h=3x^2/y.
\]
At the original marks \(x_Ty_T\ne0\), because their primitive \(37\)-part rules out the two- and three-torsion zeros. Direct invariant differentiation gives
\[
 Dk=-2/x^2,\qquad Dh=12x-h^2.
\]
Let \(F_1=\mathscr S\log y\), \(F_2=\mathscr S^2\log y\), and
\(G_1=2\mathscr S\log(x-r)-\mathscr S\log y\), always differentiating the relative expressions before restricting to \(a=0,b=1\). Then
\[
 F_1=hk,\quad
 G_1=(4y/x-h)k-4/x^2,\quad
 F_2=(Dh)k^2-12k/y=F_1G_1.                         \tag{5}
\]
For example \(\mathscr Sr=0\) on this fibre, so
\(\mathscr S\log(x-r)=2yk/x-2/x^2\).
Multiplying the first two expressions gives
\(h(4y/x-h)=12x-h^2\) and \(4h/x^2=12/y\), proving (5) pointwise. The expanded second source is
\[
 F_2=3x^2+\frac{6(x^3+2)}y\,u
              +\frac{3x(x^3+4)}{y^2}\,u^2.          \tag{6}
\]
The factorization is inside each actual translated summand:
\[
 \mathscr S L=-\tfrac14\sum_T e_TF_1(P+T),\qquad
 \mathscr S^2L=-\tfrac14\sum_T e_TF_1(P+T)G_1(P+T),
 \quad L=V/d^2.
\]
It does not replace a weighted sum of products by a product of weighted sums.

There is also a useful elementary congruence for the actual values. On a fixed ray with all marks defined over the unramified quadratic local field, for integral fixed values \(a,b\) define
\(\delta_q(a)=(a-a^q)/p\), \(q=p^2\). Then
\[
 \delta_q(ab)=b\,\delta_q(a)+a^q\,\delta_q(b)
             \equiv b\,\delta_q(a)+a\,\delta_q(b)\pmod p.
\]
At \(a=F_1(T,a_T)\), \(b=G_1(T,a_T)\), this is a genuine pointwise identity for the fixed second source, after excluding its finite set of denominators. It supplies no vanishing or nonvanishing assertion for the high Taylor readouts by itself.

The remaining sufficient condition is still the one in R1231/R1243: infinitely many good inert \(p\) for which at least one original whole \(h_3\) or \(h_{p+2}\) is nonzero. Formula (1) now permits every such calculation to start from the same relative \(\log y\) source, and (5) retains its complete second-order diagonal structure.
