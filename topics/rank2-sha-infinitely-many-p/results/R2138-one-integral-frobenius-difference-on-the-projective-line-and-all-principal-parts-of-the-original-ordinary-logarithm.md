# R2138 — One integral Frobenius difference on the projective line and all principal parts of the original ordinary logarithm

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-integral-frobenius-difference-on-the-projective-line-and-all-principal-parts-of-the-original-ordinary-logarithm.md)。以下保留全部证明正文。

# One integral Frobenius difference on the projective line and all principal parts of the original ordinary logarithm

Use the strong split ray, actual physical measure $\nu$ of $C=s_{225}$ on $\mathbf Z_p^\times$, period $\Omega$, unit root $\alpha$ of $E_1$, constants $e,q$, and fixed series $F$ of [the connection constant](../notes/2026-12-11-the-original-ordinary-logarithm-as-a-connection-constant-of-one-fixed-series-and-its-transcendental-boundary.md). Thus $q=\pi/\bar\pi$, $e=\eta_C/\bar\pi$, $F(Y)=-\sum_{n\ge1}u_n(C)Y^n/n$ and $\phi\Omega=\alpha^{-1}\Omega$. Write $W$ for the integral completed maximal unramified ring. Use homogeneous coordinates $(Y:Z)$, affine coordinate $y=Y/Z$, and put
$$
 D(Y,Z)=Y^{p-1}-\alpha^{-1}Z^{p-1}.
$$
Let $\mathcal U$ be the standard integral good-reduction affinoid above $\mathbf P^1_{\mathbf F_p}\setminus\{\bar D=0\}$: for coordinates normalized to $\max(|Y|_p,|Z|_p)=1$, it is given by $|D(Y,Z)|_p=1$. It contains both $0$ and $\infty$. The following is a **single-valued integral rigid function on this entire affinoid**:
$$
 \begin{split}
 \Psi_p(Y:Z)
 &=\frac1p\int_{\mathbf Z_p^\times}
     \log_p\!\left(\frac{(Z-tY)^p}{Z^p-\alpha tY^p}\right)d\nu(x),
                  \qquad t=x/\Omega,\\
 \Psi_p(\infty)&=\frac{\log_p(1+p)}p A_p,\qquad \Psi_p(0)=0 .
 \end{split}                                                         \tag{1}
$$
The ratio is homogeneous of degree zero. It lies in $1+p\mathcal O^\circ(\mathcal U_W)$ for every $x$, by $\bar t^p=\bar\alpha\bar t$: homogeneous reduction of the denominator is $(Z-\bar tY)^p$ and its zero is among $\bar D=0$. Equivalently its quotient into a sufficiently high power of $D$ is integral, as shown explicitly below. The restricted logarithm series divided by $p$ converges there in the integral Banach algebra, uniformly in $x$. The continuous integrands can therefore be integrated against the bounded integral measure, including at $Z=0$. This construction uses no choice of Coleman constants. At infinity the ratio is $t^{p-1}/\alpha$, since $p$ is odd. The mass of $\nu$ is zero, and $\int\log_p x\,d\nu=\log_p(1+p)A_p/(p-1)$. This gives (1). In particular $\Psi_p(\infty)$ has the exact valuation of $A_p$, including infinity. It detects finiteness of the entire usual $p$-primary group of $E_{225}/\mathbf Q$ by [the ordinary equivalence](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md).

In the coordinate at zero the same function has the exact expansion
$$
 \Psi_p(y)=F(y)-eF(qy)-
       \frac{F(\alpha y^p)-eF(q\alpha y^p)}p .                       \tag{2}
$$
Indeed the expression is $V_p(y)-p^{-1}V_p(\alpha y^p)$ in the notation of the connection constant, by the ordinary logarithm product law and by (4) there. Frobenius on coefficients fixes (1). In the measure integral it sends $\nu$ to $[\alpha^{-1}]_*\nu$ and $1/\Omega$ to $\alpha/\Omega$, which cancel by changing variables. Equivalently (2) has coefficients in $\mathbf Q_p$ for the fixed split frames. Thus (1) is defined over $\mathbf Q_p$ with integral reduction.

## All terms at the individual reduced poles

For $a\in\mathbf F_p^\times$ let $J_a=a+p\mathbf Z_p$ and define in the algebraic residue field
$$
 t_a=a/\bar\Omega,\qquad c_a=\overline{\nu(J_a)},\qquad
 b_a=\overline{\int_{J_a}\frac{\alpha t-t^p}{p}\,d\nu(x)},\qquad
                 \mathcal L(z)=\sum_{l=1}^{p-1} z^l/l .
$$
The quotient inside $b_a$ is integral for all the labels. On the entire reduced affine open one has
$$
              \bar\Psi_p(y)=
        \sum_{a\in\mathbf F_p^\times}
         \frac{-c_a\,\mathcal L(t_a y)+b_a y^p}{(1-t_a y)^p}.
                                                                       \tag{3}
$$
Indeed put $P=(Z-tY)^p$, $Q=Z^p-\alpha tY^p$. Reduction of $p^{-1}\log(P/Q)$ equals $(P-Q)/(pQ)$ modulo $p$, as $p$ is odd. In affine coordinates the terms of degrees $1,\ldots,p-1$ in $(P-Q)/p$ have coefficients $(-1)^l\binom p l t^l/p\equiv-t^l/l$. The last coefficient is $(\alpha t-t^p)/p$. Reduction of $Q$ depends only on $a$. This proves (3).

More explicitly the principal part at $t_a y=1$, in the coordinate $z=t_a y-1$, is
$$
 -\frac{b_a}{t_a^p}\,z^{-p}
       + c_a\sum_{l=1}^{p-1}\frac{(-1)^l}{l}\,z^{l-p},
 \qquad
                  \bar\Psi_p(\infty)=-\sum_a b_a/t_a^p.             \tag{4}
$$
For $\mathcal L(1+z)$ the constant term vanishes by pairing inverse residues $l,p-l$. The coefficient of $z^l$, $l\ge1$, is $\sum_{i=l}^{p-1}\binom{i}{l}/i=\binom{p-1}{l}/l=(-1)^l/l$ in the residue field. Since $(1-t_a y)^p=-z^p$, this gives the whole formula, including the sign of the coefficient at $z^{1-p}$. All the displayed lower polar coefficients are nonzero whenever $c_a\ne0$. In particular they are nonzero at **every** reduced pole whenever $\operatorname{ord}_p(a_p(E_1))>90$, which holds outside $O(\sqrt X)$ primes on the ray in $[X,2X]$ by the preceding result. The value at infinity is the sum of the top polar coefficients in this particular normalized local coordinate; the lower coefficients provide no additional term.

One can check the scale against the first fixed coefficient required for this precision. With $m_{p-1}=\int x^{p-1}d\nu$, summing the $p$th-pole terms gives
$$
       \bar\Psi_p(\infty)=
            \overline{\frac{m_{p-1}}{p\alpha\Omega^{p-1}}}
                =\bar\alpha^{-1}\,\overline{u_{p-1}(C)/p}.           \tag{5}
$$
In fact for $x\in J_a$ one can replace $t_a^p$ in the denominator after reduction by $\alpha t$; this yields $(t^{p-1}/\alpha-1)/p$ before integration and reduction. The constant term then disappears by zero mass. The numerator $m_{p-1}$ is divisible by $p$ because $x^{p-1}\equiv1$, and the Euler moment $(1-eq^{p-1})\Omega^{p-1}u_{p-1}$ proves (5).

## Simultaneous reconstruction at arbitrary precision

For every $h\ge1$ the entire reduction of (1) modulo $p^h$ has a presentation
$$
       \Psi_p(Y:Z)\equiv
       \frac{N_{p,h}(Y,Z)}{D(Y,Z)^{2ph}}\pmod {p^h},
              \qquad \deg N_{p,h}=2ph(p-1)                           \tag{6}
$$
where the numerator is a homogeneous form of the indicated degree (possibly zero modulo the precision). It is computable by multiplying (2) by $D(y,1)^{2ph}$ and retaining exactly the coefficients through $y^{2ph(p-1)}$ before homogenizing. Thus $O(p^2h)$ of the fixed characteristic-zero coefficients give all the values on the affinoid to this precision simultaneously, including the top homogeneous coefficient $N_{p,h}(1,0)$ for the original scalar. There are no Igusa periods in that Taylor input.

To prove the bound, with $P,Q$ as above set $C_t=(P-Q)/p$. On each residue class of $x$ choose one integral homogeneous lift $A$ of $\bar D^p/\bar Q$, which is a polynomial by the distinct roots of $\bar D$. This is possible on the unramified coefficient ring and it is constant on that residue class. Write $D^p=Q A+p B_t$ with integral homogeneous $B_t$, continuously depending on $x$. Hence in the affine coordinate ring localized at $D$,
$$
             Q^{-1}=(A/D^p)(1-pB_t/D^p)^{-1}
$$
in the graded sense, or after trivializing the relevant line bundles on either affine coordinate chart. Expand
$$
 p^{-1}\log(P/Q)=\sum_{m\ge1}(-1)^{m-1}\frac{p^{m-1}}{m}
                                            \frac{C_t^m}{Q^m}.
$$
After substituting the previous identity, the term of binomial index $j\ge0$ has denominator $D^{p(m+j)}$, homogeneous degree zero overall, and coefficient divisible by $p^{m+j-1-v_p(m)}$. Terms with $m+j\ge 2h$ vanish modulo $p^h$ for $p\ge5$. For example use $v_p(m)\le (m-1)/(p-1)$ and integrality of the valuation, including the endpoint $h=1$. The remaining finite sum can use the common denominator of (6), and its numerator can be integrated coefficient by coefficient on each of the finitely many classes. This proves the existence of (6). Since $D(0,1)$ is a unit, the finite Taylor recovery described there is unique and returns coefficients over the original split ring. In particular a possible cancellation at infinity can be tested without assigning any separate constants to the rational residue disks.

## Frobenius on the second physical logarithmic moment

There is an independent algebraicity formulation using the same physical measure. Put $H_i=\int\log_p(x)^i\,d\nu(x)$, and use $B=\log_p\Omega\in W[1/p]$ with the usual unit logarithm. Then
$$
 H_0=0,\qquad H_1=\frac{\log_p(1+p)}{p-1}A_p\in\mathbf Q_p,\qquad
 H_2=2BH_1+b_{2,p},\quad b_{2,p}\in\mathbf Q_p.                     \tag{7}
$$
In fact $b_{i,p}=\int(\log_p x-B)^i\,d\nu(x)$ is fixed by $\phi$ for each $i$. Use $\phi\nu=[\alpha^{-1}]_*\nu$ and $\phi B=B-\log_p\alpha$; changing variables cancels the two translations. The fixed field of $\phi$ in the completion of the maximal unramified extension is $\mathbf Q_p$, as is also immediate by lifting the Frobenius-fixed residue digits successively. This proves (7). Since $\alpha$ is a local unit and not a root of unity, $\log_p\alpha\ne0$. No positive power of $\phi$ fixes $B$; the finite unramified field argument in the connection constant shows that $B$ is transcendental over $\mathbf Q_p$. Consequently $H_2$ lies in $\mathbf Q_p$ when the usual primary is infinite, and is transcendental over $\mathbf Q_p$ precisely when the usual primary is finite.

Formulas (3)–(4) identify which polar coefficients control (1). They do not prove that their sum or its higher-precision analogues are nonzero for infinitely many distinct primes.
