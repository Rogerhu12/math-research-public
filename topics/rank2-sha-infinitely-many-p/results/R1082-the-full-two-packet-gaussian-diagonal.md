# The complete diagonal intersection of the two ramified packets

Let $p$ be on the original large-prime ray $p\equiv67\bmod168$, $(137/p)=1$. In the division algebra $B=B_{p,\infty}$ take the Eichler order $R$ of level $32$. At the common discriminant parameter $D=-5p$, label the two actual Sirolli–Tornaría packets by $l=137$ and $l=1$. Put $R_x=B\cap x^{-1}\widehat R x$ and $t_x=[R_x^\times:\{\pm1\}]$. A marking in the first packet is the trace-zero $Y=2y-\operatorname{tr}(y)$ associated to $y\in R_x/\mathbf Z$ with $Y^2=-685p$. The second has $(Y')^2=-5p$. Write their full weights $w_{137,x}(Y)$ and $w_{1,x}(Y')$ for the corresponding weights of $y,y'$. They include the two type-II functions at $2$, the type-I function of the signed packet at $137$, and its idele norm character $\chi^{137}(\operatorname{nrd}x)$. Both discriminants are fundamental and $1\bmod8$.

Define the integer-mass contraction of the *whole* packets by
$$
 \mathcal I_p=\sum_{[x]\in\mathrm{Cl}(R)}\frac1{t_x}
 \sum_{\substack{Y^2=-685p,\;(Y')^2=-5p\\
               (1+Y)/2,\,(1+Y')/2\in R_x}}
  w_{137,x}(Y)w_{1,x}(Y')\frac{\operatorname{Trd}(YY')}{p}.
 \tag{1}
$$
Then $|\mathcal I_p|=3136$. Changing the overall sign of a marked local test only changes the common sign. In particular (1) is a $p$-unit throughout the indicated large-prime ray.

### The two rational orbits

At $p$, both $Y$ and $Y'$ have division valuation $1/2$. Their product lies in $pR_{x,p}$, so $Z=YY'/p$ is globally in $R_x$ and has norm $3425=685\cdot5$. Write $\operatorname{Trd}Z=2j$. At $2$ use a basis presenting $R_{x,2}$ as the Eichler order upper triangular modulo $32$. The matrices of the two markings have the shapes
$$
 Y=\begin{pmatrix}a&2b\\64c&-a\end{pmatrix},
 \qquad
 Y'=\begin{pmatrix}a'&2b'\\64c'&-a'\end{pmatrix}.
$$
Consequently $a^2\equiv-685p$, $(a')^2\equiv-5p\bmod128$, and $pj\equiv aa'\bmod64$. In particular $j$ is integral and
$$
                         j^2\equiv3425\equiv97\bmod128.
$$
Positive definiteness gives $|j|<5\sqrt{137}<59$. Equality in Cauchy–Schwarz is already impossible since $137$ is not a rational square. The odd square roots of $97$ modulo $128$ are $\pm15,\pm49$, so these are the only possible integers $j$. If $|j|=15$, then $3425-j^2=2\cdot40^2$, which puts $\mathbf Q(\sqrt{-2})$ in $B$. This field splits at $p\equiv3\bmod8$ and cannot embed. If $|j|=49$, then $3425-j^2=32^2$, giving $Z=j+32i$ after choosing one of the two Gaussian embeddings. Thus every marked intersection has an actual Gaussian quadratic order of conductor dividing $32$ in $R_x$.

**已证明（2026-11-30）。** 原两 ramified CM 完整包在整个 adjoint Brandt 模中的有号对角配对绝对值恰为 3136；这是全质量、全标记计算，尚未施加原 $h_1$ 投影。

Continue [the same division-algebra packets](R1082-the-original-division-packet-and-the-ramified-cm-second-error.md). Source checkpoint: b9789788f6a70519e572bfc0917eab64106b746d326b45ecf1aae645cbbbdcfb. Both orientations at the division prime and every oriented length-five segment at 2 are counted explicitly below.

For either sign of $j$ there is one $B^\times$-conjugacy class of rational pairs. The relations on $Y,Y'$ and $YY'+Y'Y=2pj$ present a nondegenerate four-dimensional central simple algebra. Any two identifications of it with $B$ are conjugate. Existence can also be seen directly in the model $B=\mathbf Q(i)\oplus\mathbf Q(i)J$ with $J^2=-p$ and $Jz=\bar zJ$. It is division at $p$ and $\infty$, split at other odd places, and hence split at $2$ by reciprocity. Take any Gaussian integer $\beta$ of norm $5$, set $Y'=\beta J$, $Z=49+32i$, $Y=-ZY'/5$. Then $YY'/p=Z$ and $Y^2=-685p$. The orbit for negative $j$ is obtained by $Y\mapsto-Y$. At every odd split place the order argument below supplies an integral marked representative. This includes the place $5$ regardless of the integral presentation first chosen.

### The full number of marked positions

The rational stabilizer of either pair is the center, since the two elements span $B$ as an algebra. Hence the weighted sum for one orbit unfolds to the product of the local marked placements modulo local scalars, each counted once. In detail, orbit–stabilizer cancels the $t_x$ when counting the conjugates of an integral pair in $R_x$, since the pointwise stabilizer in $R_x^\times$ is exactly $\{\pm1\}$. The resulting set of integral adelic placements is taken modulo $\mathbf Q^\times$ and $\widehat R^\times$. For $\mathbf Q$ every finite scalar idele is rational times an integral scalar unit, so local scalar quotients give this same count. Formula (4.13) for $w_{l,x}$ is invariant under this unfolding. The local type-I conjugation factor at $137$ is paired with its norm factor.

At an odd $\ell\ne p$, the order spanned over $\mathbf Z_\ell$ by $1,Y,Y',YY'$ is maximal. Its reduced discriminant is a unit: up to powers of $2$ the deciding determinant is
$$
       \operatorname{Trd}(YY')^2-4\operatorname{nrd}(Y)\operatorname{nrd}(Y')
                              =-4096p^2.
$$
The generators are integral since their traces, norms and anticommutator are integral, and the displayed basis spans an order. Thus in the split tree there is exactly one lattice vertex admitting both, including at $5$ and $137$. In that unique order $Y$ reduces to a nonzero nilpotent at $137$, since $v_{137}(\operatorname{nrd}Y)=1$. Its type-I weight is one of $\pm1$. The weights at the remaining odd split primes are units as well. There is no division by a class number and no omitted choice of a line at $137$.

At $p$ the unique maximal division order contains the ramified markings under every conjugation. The local set is
$$
               B_p^\times/\bigl(\mathbf Q_p^\times R_p^\times\bigr)
$$
of order two by valuation. The weighted terms agree because there is no type-II weight at $p$, and $\chi^{137}(p)=1$. This retains both local division orientations.

At $2$ put $Y=\mathrm{diag}(a,-a)$ in a rational eigenbasis, $a^2=-685p$, and write
$$
         Y'=\begin{pmatrix}b&u\\ v&-b\end{pmatrix},
 \qquad b=pj/a,\qquad uv=-p\cdot1024/685.
$$
The numbers $a,b$ are odd $2$-adic units, $uv\ne0$, and $v_2(u)+v_2(v)=10$. Since $\mathbf Z_2[(1+Y)/2]\cong\mathbf Z_2\times\mathbf Z_2$ is maximal split, its invariant lattice vertices are precisely
$$
       \Lambda_i=\mathbf Z_2 e_1+2^i\mathbf Z_2 e_2,\qquad i\in\mathbf Z.
$$
On $\Lambda_i$ the other integral generator $(1+Y')/2$ is integral exactly when
$$
                      1-v_2(u)\ \le i\le\ v_2(v)-1 .
$$
Thus the two apartments intersect in a finite segment of length eight edges. An ordered cyclic $32$-isogeny marking is an oriented segment of length five whose two endpoints are integral. There are four placements in each of the two directions. Interior vertices introduce no choices.

For the two true type-II weights, choose the local reference given by the class of $\mathrm{diag}(1,0)$. The defining weight (4.5) reads $\chi_{-4}$ of the diagonal difference of the integral $y$ in the basis oriented by the length-five segment. These two differences are $a,b$ along each forward segment and $-a,-b$ along a reverse segment. Their product is $\chi_{-4}(ab)=\chi_{-4}(pj)$ at all eight placements. The factors $\chi^{137}(\operatorname{nrd}x_2)$ are trivial, since $137$ is a square in $\mathbf Q_2$. Changing the local reference multiplies the two designated weights by fixed signs. These assertions use the full local functions of [Sirolli–Tornaría, (4.5), (4.8), (4.9), (4.13)](https://arxiv.org/pdf/2107.04483).

For $j=49$ there are therefore exactly $2\cdot8=16$ placements of one common total sign. Its trace contribution per placement in (1) is $98$. On replacing $Y$ by $-Y$ the type-II factor at $2$ and the trace both change sign. The type-I factor at $137$ stays fixed since $(-1/137)=1$, and the idele norm and the common $D$ do not change. The two rational orbits accordingly give equal contributions. This proves $|\mathcal I_p|=2\cdot16\cdot98$.

### The projection still required

If $V_l(x)=\sum_Y w_{l,x}(Y)\,Y$, this result evaluates the mass pairing $\langle V_{137},V_1\rangle/p$ on the whole adjoint-valued Brandt module. Both vectors consist of the actual two CM packets used in the ratio for $u_1$. Their contraction after projection to the physical characteristic-zero line of $h_1$, or to its integral residual block at the required precision, has not been evaluated by (1). The unprojected $p$-unit can have contributions from other systems.
