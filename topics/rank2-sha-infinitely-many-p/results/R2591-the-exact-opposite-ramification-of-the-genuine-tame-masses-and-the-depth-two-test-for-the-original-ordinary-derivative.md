# R2591 — The exact opposite ramification of the genuine tame masses and the depth-two test for the original ordinary derivative

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-opposite-ramification-of-the-genuine-tame-masses-and-the-depth-two-test-for-the-original-ordinary-derivative.md)。以下保留全部证明正文。

# The exact opposite ramification of the genuine tame masses and the depth-two test for the original ordinary derivative

Let $E_1:y^2=x^3+1$, $K=\mathbf Q(\sqrt{-3})$, and $C=s_{225}$ be the original physical section normalized by $C(z)=35z^6+O(z^{12})$ in the Néron frame. Fix a sufficiently large split prime $p=\pi a$, $a=\bar\pi$, with $[\pi]$ equal to arithmetic $p$-power Frobenius on the ordinary special fiber at $(\pi)$. In the notation of the [opposite-ray Fourier theorem](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md), a primitive generator $Q_h$ of $E_1[a^h]$ and $e_\pi=\eta_\pi/a$ give the actual cylinder masses
$$
 m_h(j)=\mu_{\pi,C}(j+p^h\mathbf Z_p)=e_\pi^h c_h(j),\qquad
 c_h(j)=C_a([j]Q_h).
$$
The subscript on $C_a$ denotes the algebraic marking from the connected disk at $(a)$, transported to the marked native place at $(\pi)$. Let $\Delta=\mu_{p-1}$ and, for every unit $j$, take the full tame sum
$$
 b_h(j)=\sum_{t\in\Delta}c_h(tj).
$$
Thus $e_\pi^h b_h(j)$ is the genuine tame-trivial mass at the native place. All valuations below at the opposite place $(a)$ have $v_a(p)=1$ and concern $b_h(j)$ with the indicated Euler scalar removed.

Let $U_a(X)$ be the original unit Mellin series at $(a)$ on the trivial tame branch, with $g=1+p$ and exponent $\log\langle x\rangle/\log g$. Its constant term is zero. It has a unit coefficient by the [eventual unit theorem for the actual tame projection](../notes/2026-12-10-every-sufficiently-deep-ordinary-tame-cylinder-of-the-original-section-is-a-unit.md). Write $\lambda=\operatorname{ord}_X(\overline U_a)$ for the least index of a unit coefficient. It is at least one. Conjugation interchanges the two primes for this rationally normalized section. A change of Igusa marking dilates the input of the ordinary measure by a unit, multiplying the tame-trivial Mellin series by $(1+X)^c$ for some $c\in\mathbf Z_p$. Consequently the two primes give the same $\lambda$ and the same unit criterion for the original first derivative.

Put $J(k)=k+\lceil k/(p-1)\rceil$ for $k\ge0$. We prove
$$
 \boxed{\quad v_a(b_h(j))=\frac{J(\lambda)}{p^{h-1}}
             \qquad\text{if }p^{h-1}>J(\lambda).\quad}                 \tag{1}
$$
There is a uniform fixed-depth implication in both directions, with no hypothesis on $\lambda$:
$$
 \boxed{\quad U_\pi'(0)\text{ is a unit}
       \quad\Longleftrightarrow\quad v_a(b_2(j))=2/p.\quad}            \tag{2}
$$
If the first coefficient is a nonunit, including zero, then $v_a(b_2(j))\ge3/p$. These statements hold for every unit $j$. The fixed-depth criterion uses the entire finite unit group and one original mass. Unit derivative implies finiteness of the entire ordinary primary group by the [physical derivative criterion](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md). A nonunit derivative can still be nonzero.

## The digit calculation for an integral measure

Work over the unramified completed integer ring at the connected place in question. Write $T$ for the multiplicative formal parameter. If $A(T)$ is the additive Amice transform of the restriction of a measure to the units, average $A((1+T)^t-1)$ over $t\in\Delta$, with normalization $1/(p-1)$. This is the additive transform of the tame-invariant lift of its Mellin measure on $\langle g\rangle$. If $U(X)=\sum_{i\ge0}u_i X^i$ is the Mellin transform of that measure, then $u_i$ is its integral of $\binom vi$, where $g^v$ is the unit modulo $\Delta$. The coefficient of $T^n$ in the averaged additive transform is the integral of
$$
 f_n(v)=\frac1{p-1}\sum_{t\in\Delta}\binom{t g^v}{n}.
$$

Write $n=pk+j_0$ with $0\le j_0<p$, and let $s_p(k)$ be the sum of the base-$p$ digits of $k$. Modulo $p$, $f_n$ is a finite combination of the functions $\binom vi$ with $i\le k$. Its coefficient at $i=k$ is
$$
 A_{k,j_0}=\frac1{p-1}\sum_{t_0\in\mathbf F_p^\times}
                         \binom{t_0}{j_0} t_0^{s_p(k)}.                \tag{3}
$$
Here $t_0$ is represented by its digit $1,\ldots,p-1$. To verify this, write $v=\sum v_i p^i$ and $x=tg^v=\sum x_i p^i$. Then $x_0=t_0$, and
$$
 x_{i+1}=t_0v_i+F_{i,t}(v_0,\ldots,v_{i-1})\pmod p.
$$
Indeed $g^{p^i}\equiv1+p^{i+1}\bmod p^{i+2}$, and larger input digits have no effect at this precision. By Lucas's theorem the remaining binomial factors are $\prod_i\binom{x_{i+1}}{k_i}$ for the digits $k_i$ of $k$. Order the binomial digit monomials $\prod_i\binom{v_i}{d_i}$ by the integer $\sum_i d_i p^i$. In the highest variable the degree is at most $k_i$ and its top binomial coefficient is $t_0^{k_i}$ independent of all lower variables. Terms of lower degree in this variable may use every lower digit and still have smaller index. Repeating on the top terms proves triangularity and (3), including carries in all the functions $F_{i,t}$.

Suppose the first unit Mellin coefficient is $u_l$. For $k<l$ every resulting additive coefficient vanishes in the residue field. At $k=l$ its value is $\bar u_l A_{l,j_0}$. The first $j_0$ giving a nonzero (3) is the representative $r$ of $-l\bmod p-1$ in $[0,p-2]$. Indeed $s_p(l)\equiv l\bmod p-1$, and $\binom{t_0}{j_0}$ has degree $j_0$ and leading coefficient $1/j_0!$. The power sums on $\mathbf F_p^\times$ vanish until a multiple of $p-1$ is reached. At $j_0=r$ the average is $1/r!$, including $r=0$. We have proved the exact degree
$$
 \operatorname{ord}_T\overline{A_{\rm av}}=pl+r=(p-1)J(l).            \tag{4}
$$
The calculation applies to an arbitrary bounded measure with nonzero reduced unit Mellin series and includes arbitrarily large $l$.

## From the unit restriction to one physical mass

Linearize the finite group in the connected multiplicative coordinate by
$$
 w(T)=\frac1{p-1}\sum_{t\in\Delta}t^{-1}((1+T)^t-1).
$$
This is an integral parameter with derivative one. It satisfies $w([t]T)=t\,w(T)$, where $[t]T=(1+T)^t-1$, so the invariant series form the power series ring in $Y=w^{p-1}$. Formula (4) gives the first reduced exponent $J(\lambda)$ in $Y$ for the averaged unit restriction.

Let $B(Y)$ be the same average for the **whole** ordinary Amice transform of $C$ at $(a)$. Its constant term is $C(0)=0$. The [ordinary connected Euler formula](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md) identifies the contribution from nonunits with a unit scalar times $B(Y([d]T))$, where $d$ is the ratio of the connected generator at $(a)$ to its conjugate and $v_a(d)=1$. In characteristic $p$, $[d]T$ has order $p$ with nonzero leading coefficient. Thus the induced substitution on $Y$ has order $p$. If $\overline B$ were zero the unit restriction would also reduce to zero. Otherwise, since $B(0)=0$, subtracting this substituted series preserves the first nonzero reduced degree of $B$. We obtain
$$
                    \operatorname{ord}_Y\overline B=J(\lambda).      \tag{5}
$$

In the connected chart at $(a)$ the point $[j]Q_h$ corresponds to a primitive $p^h$-th root minus one. Its $Y$-value has valuation $1/p^{h-1}$. The exact opposite-ray formula gives $b_h(j)=(p-1) B(Y([j]Q_h))$, including its physical marking in every summand. Coefficients of lower degrees than $J(\lambda)$ belong to the maximal ideal of the unramified ring. When $J(\lambda)<p^{h-1}$ the first unit coefficient strictly dominates all the other terms. This proves (1). If $\lambda=1$, then $J(\lambda)=2$. If $\lambda\ge2$, then $J(\lambda)\ge3$ and the terms of degrees one and two in $B$ have coefficients divisible by $p$, while the constant is exactly zero. Evaluation at $h=2$ proves the remaining bound and (2). In particular the opposite valuation of these genuinely projected masses gives the whole residual Weierstrass degree through the strictly increasing function $J$, even when the first coefficient has positive valuation.

## Frobenius and the six-factor product before the tame sum

The index in the Frobenius relation has a specified lift. At the native place $(\pi)$, arithmetic Frobenius acts on the opposite Tate module by the scalar $u\in\mathbf Z_p^\times$ corresponding to $\pi$ in the completion at $(a)$. Its reductions give the action at all $h$. It is the unit root of $X^2-a_p X+p$, where $a_p=\pi+a$. In particular $u\equiv a_p\bmod p$ and $u=a_p-p/u$ as a $p$-adic identity. By the division-function equivariance of the algebraic sigma marking and the rational normalization of $C$,
$$
 \mathrm{Fr}_\pi(c_h(j))=c_h(uj),\qquad
 \overline{c_h(j)}^{\,p}=\overline{c_h(uj)}.
$$
For $m_h(j)$ the exact scalar is $\mathrm{Fr}_\pi(e_\pi^h)/e_\pi^h$ in this identity. The normalized tame sums satisfy $\mathrm{Fr}_\pi b_h(j)=b_h(\langle u\rangle j)$. Replacing $u$ by the integer $a_p$ beyond the first layer can change these identities.

There is also an exact nonlinear constraint on the same algebraic inputs. The [six sigma factorization](../notes/2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md) is $C=k_0\prod_{\alpha\in I}\sigma(\alpha z)$ with its constant in the present normalization, where
$$
 I=(3\sqrt{-3},\,2\sqrt{-3},\,2\sqrt{-3},\,5,\,2+3\omega,\,2+3\bar\omega),
 \qquad \omega=(-1+\sqrt{-3})/2.
$$
For nonzero labels $j,b\bmod p^h$, put $P=[j]Q_h$, $H=[b]Q_h$. Apply the Weierstrass sigma addition formula to all six factors in the connected chart at $(a)$. The identity of meromorphic formal germs extends to the whole connected disk by the bounded sigma frame and the algebraic addition law. It gives
$$
 \frac{c_h(j+b)c_h(j-b)}{c_h(j)^2 c_h(b)^2}
      = k_0^{-2}\prod_{\alpha\in I}
                    \bigl(x([\alpha]H)-x([\alpha]P)\bigr).            \tag{6}
$$
At $P=\pm H$ both sides vanish, since $C(0)=0$. Each nonzero $c_h(j)$ is a native unit for every sufficiently large $p$: its point has nonzero étale $p$-power order in reduction and the divisor of $C$ is supported on torsion of orders dividing a fixed integer prime to $p$. The integral model norm of the opposite-ray theorem therefore gives a unit. For fixed $H\ne O$ the right side is a nonconstant rational function of $P$ with pole degree at most $180$. Each factor has pole degree $2N(\alpha)$, and their pole orders add at $O$, as none of the constants $x([\alpha]H)$ is infinite. Consequently even after reduction any prescribed residue for the unnormalized second ratio $c_h(j+b)c_h(j-b)/c_h(j)^2$ occurs at most $180$ times among the nonzero labels. This uses the genuine scalar factors, including the repetition of $2\sqrt{-3}$.

The nonlinear identity applies before summing the tame orbit. The digit calculation is what survives the entire tame sum in (1) and (2). Determining that the opposite valuation in (2) equals $2/p$ for infinitely many different ordinary primes, or otherwise proving the characteristic-zero first derivative nonzero at infinitely many primes, remains open.
