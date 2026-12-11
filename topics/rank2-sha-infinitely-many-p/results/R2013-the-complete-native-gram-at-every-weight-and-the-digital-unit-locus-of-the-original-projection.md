# R2013 — The complete native Gram at every multiple and the digital unit locus of the original CM projection

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-complete-native-gram-at-every-weight-and-the-digital-unit-locus-of-the-original-projection.md)。以下保留全部证明正文。

# The complete native Gram at every multiple and the digital unit locus of the original CM projection

Fix a sufficiently large inert prime $p$ for $K=\mathbf Q(\sqrt{-3})$, and write $r=p+1$. Let $C,S,\mathcal G_n$ be the two fixed degree-90 sections and the full angular Hermitian norm in [the moving split-sphere identity](../notes/2026-12-11-the-moving-split-sphere-theta-eigenvector-and-the-actual-hurwitz-quotient-for-the-marked-cm-projection.md). Denote the individual trivial-nebentypus marked Fourier coefficient at weight index $n$ by $X_n=[q]P_nH_{1,n}$. In particular
$$
 X_n=\frac{D_*}{\delta}\frac{u_n(C)\overline{u_n(S)}}{\mathcal G_n},
 \qquad
 \mathcal G_n=\sum_{s}\sum_{a+b=n}{n\choose a}
    \partial_1^a\partial_2^b V_s(0)\,
    \partial_1^a\partial_2^b \overline V_s(0).
$$
Here $V_s=\rho(s^{-1})(C\otimes R)$ is the original positive oriented old tensor and $w_s=V_s(0)$. The bar is algebraic conjugation of the coefficients. It is taken before embedding all terms at one place. The finite exclusions include all denominators of the fixed transported tensors, $D_*/\delta$, and the divisors of the fixed positive numbers $\sum_s|w_s|^2$ and $S(0)=2\sum_s|w_s|^2$.

Use the original integral scalar
$$
 B=p[z^r]\,90\log(\sigma(z)/z)\in\mathcal O_p^\times .
$$
For **every** $d\ge0$ the exact Gram normalization satisfies
$$
 \mathcal A_p(d)=\frac{p^d\mathcal G_{dr}}{(dr)!(B\bar B)^d}\in\mathcal O_p,
 \qquad
 \mathcal A_p(d)\equiv
 (-1)^d{(p+1)d+1\choose d}\sum_s|w_s|^2\pmod p.                    \tag{1}
$$
Thus its unit locus is exactly the set of indices at which adding $d$ and $pd+1$ in base $p$ entails no carries. This includes $d=p^j$ for every $j\ge0$, with no upper bound on $j$. The other integral normalizations in the proof give an exact formula for the original coefficient there:
$$
                 v_p(X_{dr})=1+v_p(d)+v_p(N_p(d))\qquad(d>0)        \tag{2}
$$
on that locus. Here $N_p$ is precisely the restricted Newton series of the single original degree-90 section $C$, defined by the exact identity immediately before (4). For the Newton conversion see [R1410, equations (2) to (6)](../results/R1410-the-exact-newton-transform-of-the-original-supersingular-derivative.md), here applied to the unary section of degree 90 in the sigma frame. For the sigma coefficient bound use [R618, equations (1) to (3) and the full coefficient estimate](../results/R618-original-second-gaussian-exact-radius-and-newton-tail.md). Its loss $(2p-1)/(p(p^2-1))$ per degree is smaller than $1/(5(p-1))$ for $p\ge17$. Substituting the common $b=1$ frame and raising the corrected sigma series to degree 90 preserves the bound by convolution. The formal parameter and its quotient by $z$ have loss at most $1/(p^2-1)$ per degree by the formal exponential estimate of R1410. We prove both statements, including the contribution of every nontrivial double Taylor residue.

## The two-variable normalization

Expand each transported section in the actual reduced frames:
$$
 e^{-B(z^r+t^r)/p}V_s(z,t)=\sum_{a,b\ge0}v^s_{ab}z^a t^b .
$$
The one-variable bound from the cited corrected sigma estimate applies to *every* fixed unary section of degree 90, including those with nonzero constant term. Indeed one multiplies the corrected sigma power by the integral local series $(z/t(z))^{90}h(t(z))$ for a fixed section. Its order at zero is irrelevant for this estimate. Expressing the finite tensors in a fixed integral unary product basis, we get
$$
 v_p(v^s_{ab})\ge-\left\lfloor\frac{a+b}{5(p-1)}\right\rfloor .
$$
The same holds for the conjugates, with $\bar B$. For $0\le t_1,t_2<r$ with $t_1+t_2=0$ or $r$ define
$$
 W^s_{t_1,t_2}(k,l)
 = k!l!(p/B)^{k+l}[z^{kr+t_1}t^{lr+t_2}]V_s
 =\sum_{i=0}^k\sum_{j=0}^l (k)_i(l)_j(p/B)^{i+j}
                    v^s_{ir+t_1,jr+t_2}.
$$
Here $(k)_i$ is a falling factorial. The identity is an exact expansion of both removed exponentials. All these quantities are integral. For $i+j=0$ the bound on $v^s$ is at least zero. For $i+j=h\ge1$ the individual summand has valuation at least
$$
 h-\left\lfloor\frac{(h+1)(p+1)}{5(p-1)}\right\rfloor\ge1
$$
for $p\ge17$. Hence $W^s_{0,0}(k,l)\equiv w_s\pmod p$ for all $k,l$. The two bounded sums also define restricted series in $k,l$ if desired. Only their values at nonnegative integers are needed below.

## Full convolution and the first digit

Set
$$
 L_{p,t}(k)=\frac{(kr+t)!}{p^k(k!)^2},
 \qquad L_p(k)=L_{p,0}(k).
$$
These are integers localized at $p$. Indeed
$$
 L_p(k)={rk\choose k}\frac{(pk)!}{p^kk!}
       \equiv(-1)^k{rk\choose k}\pmod p
$$
by removing the multiples of $p$ and applying Wilson in each complete block. The additional $t$ factorial factors are integral. Now put $a=kr+t_1,\ b=lr+t_2$ in the Gram sum. The equality $a+b=dr$ gives $k+l=d$ if both residues vanish, and $k+l=d-1$ if $t_1+t_2=r$. In the latter case write $t_1=t,\ t_2=r-t,\ 1\le t<r$. After canceling derivatives and the binomial coefficient, the complete finite identity is
$$
\begin{split}
 \mathcal A_p(d)
 &=\sum_s\sum_{k+l=d} L_p(k)L_p(l)
                    W^s_{0,0}(k,l)\,\overline W^s_{0,0}(k,l)\\
 &\quad +\frac{p}{B\bar B}
       \sum_s\sum_{t=1}^{r-1}\sum_{k+l=d-1}
        L_{p,t}(k)L_{p,r-t}(l)
        W^s_{t,r-t}(k,l)\,\overline W^s_{t,r-t}(k,l).
\end{split}                                                         \tag{3}
$$
For example the factorial weight before normalization is $(dr)!a!b!$, multiplying the two ordinary Taylor coefficients. The residual power of $p$ is $p^{d-k-l}$ and the residual power of $B\bar B$ is $(B\bar B)^{k+l-d}$. These powers account for the entire second line. This proves integrality to arbitrary depth, without discarding a large factorial in a nonunit branch.

Modulo $p$ only the first line survives. Over the integers let $T(z)$ be the solution at zero of $T=1+zT^{p+1}$. Lagrange inversion, or logarithmic differentiation of this equation, gives
$$
 \sum_{k\ge0}{(p+1)k\choose k}z^k
     =T+pzT'=\frac{T}{p+1-pT}.
$$
Consequently the reduction of the series on the left is $T$. Another application of Lagrange inversion gives
$$
 [z^d]T^2=\frac{2}{pd+2}{(p+1)d+1\choose d}
          \equiv{(p+1)d+1\choose d}\pmod p .
$$
This includes $d=0$. Applied to the first convolution in (3) it proves (1). Lucas's theorem gives the stated exact criterion for a unit.

## The actual numerator and the deep sequence

For a unary section $F$ put
$$
 M_F(d)=d!(p/B)^d\,\frac{u_{dr}(F)}{(dr)!}.
$$
The one-variable version of the bounded Newton expansion shows $M_F(d)\equiv F(0)\pmod p$ for every $d$. For the actual $C(0)=0$ it gives the stronger *exact* identity
$$
           M_C(d)=(p/B)d\,N_p(d),\qquad d\ge1.
$$
In the conjugate factor use $\bar B$. Substitution in the original projection yields
$$
 X_{dr}=\frac{D_*}{\delta}
            \frac{L_p(d)M_C(d)\,\overline M_S(d)}{\mathcal A_p(d)}.             \tag{4}
$$
At a digit index admitted by (1) one has $L_p(d)\in\mathcal O_p^\times$ too: $pd+1$ has the digits of $pd$ with the bottom zero changed to one, so absence of carries in $d+(pd+1)$ implies it in $d+pd$. Also $\overline M_S(d)$ is a unit by $S(0)\ne0\bmod p$. This proves (2). The fixed ordinary-19 argument in [the two curvature formulas](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md) proves that $u_n(C)\ne0$ at all positive sixfold weights. In particular (4) is a genuinely nonzero characteristic-zero coefficient at every native multiple, even when (1) has a carry: $M_S(d)$ remains a unit and $\mathcal G_{dr}$ is a positive Hermitian sum with the nonzero original jet at the identity in it.

The same computation transports the *value* of the divided first digit over the entire digital locus. Write $G_0=\sum_s|w_s|^2$. Since
$
 {rd+1\choose d}=\frac{rd+1}{pd+1}{rd\choose d},
$
the quotient $L_p(d)/\mathcal A_p(d)$ at a no-carry index reduces to $1/((d+1)G_0)$. The unary Newton function has constant reduction, since its terms after the first are all divisible by $p$. Thus the exact identity (4) shows that the two displayed fractions below are integral there and
$
             \frac{d+1}{pd}\, X_{dr}\equiv\frac{2}{p}\,X_r\pmod p.              \tag{5}
$
In particular comparison does not divide by a potentially zero first digit. Equation (5) pays all the carry factorials in the true full projection and remains valid for arbitrarily large $v_p(d)$.

If $d=p^j$ then $d+pd+1$ has no carry for $p>3$, including $j=0$. Thus if $e=\operatorname{ord}_{X=0}N_p(X)$, for all sufficiently large $j$ one has
$$
 v_p(X_{(p+1)p^j})=(e+1)j+1+
 v_p\!\left(\left.X^{-e}N_p(X)\right|_{X=0}\right).
$$
The constant and the threshold can depend on $p$; no interchange of limits in $p,j$ occurs. The series is nonzero by its exact positive moments and the result at 19. The established signed slope criterion for the spherical section identifies $e=0$ with finiteness of the original usual primary group. Thus the slope of these *individual classical projection coefficients*, with the actual four-variable denominator included, equals one exactly in that case. Determining $e=0$ for infinitely many primes still requires information at the varying study places.
