# R1569 — Old torsion traces and full Frobenius germs of the native theta section

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-two-torsion-trace-of-the-native-degree-ninety-section-and-its-full-frobenius-germs.md)。以下保留全部证明正文。

# The two-torsion trace of the native degree-ninety section and its full Frobenius germs

On $E_1:y^2=x^3+1$ use $dz=dx/(2y)$, $x=\wp(z)$, $y=\wp'(z)/2$, $\sigma'(0)=1$, $\delta^2=-3$ and $\omega=(-1+\delta)/2$. Write $\gamma=2+3\omega$. The physical section for the arithmetic curve $E_{225}$ is
$$
 U(z)=\sigma(z)^{90}P_{225}(x(z)^3)
     =D\prod_{a\in\mathcal I}\sigma(az),\qquad
 \mathcal I=(3\delta,2\delta,2\delta,5,\gamma,\bar\gamma),
                 \qquad D=-1/(36\delta).                            \tag{1}
$$
The division divisor and $P_{225}$ are those of [the fixed original polynomial, (2)](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md). Both expressions have the same automorphy factors and divisor; their leading coefficients agree since $D\prod a=35$. We study the three actual nonzero two-torsion marks which occur in the ordinary residue, retaining the distinguished origin separately. Every formula for the individual Frobenius constants below uses the generator $\pi$ inducing $p$-power Frobenius on this oscillator curve at a good split prime $p=6k+1$; $\pi\bar\pi=p$.

## The fixed rational functions at the three marks

For $e^3=-1$, let $T_e=(e,0)$. Define the rigidified translated section in the original degree-ninety chart by
$$
 U_e(z)=\sigma(z)^{90}(x(z)-e)^{45}
        P_{225}\left(\left(e+\frac{3e^2}{x(z)-e}\right)^3\right).    \tag{2}
$$
There is no pole from $x=e$ in the factor multiplying $\sigma^{90}$: $P_{225}$ has degree fourteen and the apparent denominator has degree at most 42. The elliptic addition formula gives the displayed Möbius argument. If $b$ is a half-period for $T_e$, put $\sigma_e(v)=e^{-\zeta(b)v}\sigma(b+v)/\sigma(b)$. The sigma addition formula and $2\zeta(b)=\eta(2b)$ give $\sigma_e(v)^2=\sigma(v)^2(\wp(v)-e)$. Consequently (2) is exactly $e^{-90\zeta(b)z}U(b+z)/\sigma(b)^{90}$. It is independent of the lift.

At $e=-1$ the expansion starts with
$$
               U_{-1}(z)=3^{20}z^2\big(1-315z^4+O(z^6)\big).
                                                                    \tag{3}
$$
In fact $x(b+z)=(2-x)/(x+1)$. Its cube is $-1+9/(x+1)+O(x^{-2})$ at the origin. From the factors of $P_{225}$ one obtains $P_{225}'(-1)=3^{18}$: the nonvanishing factors at this root are $-1,81,3,-81,729,27$. This gives the leading coefficient $3^{20}$. For the next two terms use (1). The two factors with $a=2\delta$ contribute $\sigma(az)/(az)$ to the normalized germ, each with first correction of order six. The four other factors, after centering at the marks, contribute $\sigma_{e_a}(az)$ with $e_a=x(aT_{-1})$. This follows directly from the sigma translation law; its linear exponential factors cancel after the rigidification in (2), or by evenness of both sides and their value one after normalization. The four marks for $a=3\delta,5,\gamma,\bar\gamma$ are $T_{-1}, T_{-1}, [\omega]T_{-1},[\bar\omega]T_{-1}$. For $\log\sigma_{e_a}(az)$ the quadratic and quartic coefficients are $-a^2e_a/2$ and $-a^4 e_a^2/4$, since $\zeta'=-\wp$ and $\wp''=6\wp^2$. The four numbers $a^2e_a$ are $27,-25,h,\bar h$ with $h=-\omega\gamma^2$, $h+\bar h=-2$ and $h\bar h=49$. Their sum is zero. Their squared sum is $729+625+4-98=1260$. This proves (3).

## The entire sixfold angular component

There is an equality of full characteristic-zero sections
$$
          \sum_{e^3=-1}U_e(z)=-3^{23}U(z).
                                                                    \tag{4}
$$
Here is a derivation which also distinguishes the other two angular components of an individual $U_e$. Rotate the four nonzero two-adic slots of (1) to the ordered quartet
$$
 \mathbf b=(3\delta,5,\bar\omega\gamma,\omega\bar\gamma)
           =(3+6\omega,5,1-2\omega,3+2\omega).
$$
Their product of sigmas is unchanged because $\sigma(\omega v)=\omega\sigma(v)$. Every $b_i$ is one modulo $2\mathcal O_K$. The orthogonal Hadamard matrix with rows $(++++),(++--),(+-+-),(+--+)$ divided by two sends this quartet to
$$
             (6+3\omega,\ 2+3\omega,\ -2+\omega,\ 5\omega).
$$
These are $-\omega(3\delta),\gamma,\omega^2\bar\gamma,\omega 5$ in that order. Hence the odd sigma product on this transformed quartet is $-\omega$ times the original product.

The four-variable Riemann theta identity expresses the odd product on the transformed arguments as a sum of four equal-character products on the original arguments. The odd coefficient has absolute value $1/2$. One can see the exact factor in the Fourier series: write the four summation indices as $m\in\mathbf Z^4+(\tfrac12,\ldots,\tfrac12)$. After applying this Hadamard matrix they are either all integral or all half-integral, in either case with odd total sum. The original sign is positive on the integral part and negative on the half-integral part. Within each part the odd-sum cutoff contributes the factor $1/2$, and the quadratic form is preserved. In passing from theta functions to sigmas all four products have the same Gaussian factor by orthogonality. The three even products are constant multiples of $\prod_i\sigma_e(b_i z)$ for the three values of $e$. See also [the Riemann identity with characteristics](https://dlmf.nist.gov/21.6.E4). Only the nonzero coefficient of the resulting odd section is needed here: $|-\omega|=1$ whereas the odd coefficient on the other side has absolute value $1/2$.

Multiplying by the two original $\sigma(2\delta z)$ factors gives a nonzero multiple of $U$ in the span of the three $U_e$. Indeed $\sigma(2\delta z)^2\prod_i\sigma_e(b_i z)$ has the translated divisor of $U$ at $T_e$: the two even slots are unchanged, and each $b_iT_e=T_e$. It also has the same automorphy factors as (2). The possible extra character of each co-sigma relative to sigma is a two-torsion character of the period lattice. Pullback by $b_i\equiv1\bmod 2$ preserves it and the four copies cancel. Thus equality of divisors identifies each product up to a constant, with no residual linear exponential. The rotation $z\mapsto\omega z$ fixes $U$ and cyclically permutes all three $U_e$ without factors, by (2) and $3\mid45$. Averaging the span identity therefore gives a nonzero scalar multiple of $\sum_e U_e$ equal to $U$. By (3) the coefficient of $z^6$ in that sum is $-3\cdot315\cdot3^{20}$; the original coefficient is $35$. This proves (4). In particular, with the rigidifications of (2),
$$
         [z^{6j}]U_e=-3^{22}[z^{6j}]U \qquad(j\ge0,\ e^3=-1).       \tag{5}
$$
This includes all positive Hermite weights after applying their ordinary factorials. It holds before interpolating them at a study prime.

## The leading terms of every canonical Frobenius power

For $n\ge1$ write $q=p^n$, $\lambda=\pi^n$, and let
$$
        R_n(z)=U(\lambda z)/U(z)^q
                =D^{1-q}\prod_{a\in\mathcal I}\psi_\lambda(az),\quad
        \psi_\lambda(v)=\sigma(\lambda v)/\sigma(v)^q.
$$
This is a rational function on $E_1$. Suppose that $T$ is a fixed old torsion point, $[\pi]T=T$, and write $m_T=\#\{a\in\mathcal I:aT=O\}$, with multiplicities. Denote the Laurent leading coefficient in the additive parameter $u$ around $T$ by $\lambda^{m_T}c_{n,T}$. Then
$$
 c_{n,T}=\left(D\prod_{aT=O}a\right)^{1-q}
                     \prod_{aT\ne O}\psi_\lambda(aT).               \tag{6}
$$
The Laurent degree is $(1-q)m_T$. Formula (6) follows by using the leading coefficient $\lambda$ of each division function at zero. For a fixed positive integer $b>1$ congruent to one modulo the order of $T$, define $c_{b,T}$ by the same formula with $(q,\lambda)$ replaced by $(b^2,b)$. Commutation of the normalized $\psi_\lambda,\psi_b$ as division functions gives
$$
                         c_{n,T}^{\,b^2-1}=c_{b,T}^{\,q-1}.          \tag{7}
$$
For each nonzero $aT$ this uses $[b](aT)=[\lambda](aT)=aT$, so that $\psi_\lambda(aT)^{b^2-1}=\psi_b(aT)^{q-1}$. No division value in this equality vanishes. In particular (7) is at all precisions and simultaneously at all the selected marks. A fixed ray fixing $E[630]$ suffices for all marks of (1), including those of order seven.

The origin and $T_{-1}$ require no extra ray. The latter is rational of order two, so $[\pi]T_{-1}=T_{-1}$. The constants relevant to these two marks are
$$
             c_{n,O}=35^{\,1-q},\qquad
             c_{n,T_{-1}}^8=3^{20(q-1)} .                           \tag{8}
$$
For the second take $b=3$ in (7). Here $D(2\delta)^2=1/(3\delta)$, and the four nonzero evaluations of $\psi_3=3x(x^3+4)$ on two-torsion give product $9^4$; the two extra cubic phases cancel. Thus $c_{3,T_{-1}}=(3\delta)^8 9^4=3^{20}$. With $\log_p(p)=0$, (8) gives the complete logarithms of both leading scalars, involving only $\log_p35$ and $\log_p3$ after removing the indicated $\lambda^{m_T}$.

For clarity, the Frobenius primitive of the fixed coordinate unit $x$ in the [canonical-coordinate calculation](../notes/2026-12-10-both-coordinates-of-the-canonical-cm-frobenius-and-the-native-ordinary-residue.md) has the same feature. With its $t=x^{-3}$ and $\xi=-y/x$,
$$
 R=(t^{-k}Q+\kappa)/H
       =\frac1{2p}\log\frac{x^p}{x\circ[\pi]}\pmod\pi,\qquad
 dR=(\xi^p/H-\xi)\,dz .
$$
The logarithm here only uses the first principal-unit term at the generic point. At any fixed old $T$ of good reduction at which $x(T)$ is a unit and $[\pi]T=T$, the specialization of this rational function is thus $(x(T)^{p-1}-1)/(2p)\bmod\pi$. At $T_{-1}$ it is zero. The reciprocal numerator of that calculation gives $N_\pi(-1)=-q_p(3)/4$: here $x([\pi]T_{-1})=-1$, $\psi_\pi(T_{-1})^8=(-9)^{p-1}$ and its square is one modulo $\pi$.

## The part left after these logarithms

Put $G(u)=U_{-1}(u)/(3^{20}u^2)$. In characteristic zero the entire normalized Laurent germ at $T=T_{-1}$ is
$$
 \frac{u^{2(q-1)}R_n(T+u)}{\lambda^2c_{n,T}}
                =\frac{G(\lambda u)}{G(u)^q}.                       \tag{9}
$$
For a lift $b_0$ of $T$ the quasi-period of $(\lambda-1)b_0$ is $(\bar\lambda-1)\bar b_0/A_\Lambda$, with $A_\Lambda=\operatorname{area}(\Lambda)/\pi_{\mathbf R}$. Also $\zeta(b_0)=\bar b_0/A_\Lambda$ for the half-period. Therefore all the linear exponential terms cancel in (9), since $\lambda\bar\lambda=q$. The constant is fixed by (6). Equivalently one can obtain (9) directly by centering each factor in (1) at its half-period. From (3) one gets the exact divided coefficient
$$
  [u^4]\,\frac1q\log
      \left(\frac{u^{2(q-1)}R_n(T+u)}{\lambda^2c_{n,T}}\right)
            =315(1-\pi^{4n}/p^n).                                  \tag{10}
$$
It is a unit at every split $p>7$. In (10) the distinguished place is the one where $\pi$ has positive valuation. More generally the coefficient in every degree $j\ge1$ is $(\pi^{nj}/p^n-1)[u^j]\log G(u)$.

Thus (8) determines the constants to arbitrary depth, and (10) exhibits a nonzero elliptic term at precisely the mark used in the single-mark residue. Its raw section coefficient is the $z^6$ term of (3), which (5) identifies with the original $35$ after normalization. The complete angular readings of (2) return the original sixfold coefficients at every degree. The rational kernel in the native ordinary residue also has a pole whose order grows with $p$ and includes the Witt logarithm. Taking the value at the mark or the single coefficient (10) does not compute that residue. These formulas do not imply its nonvanishing at infinitely many study primes.
