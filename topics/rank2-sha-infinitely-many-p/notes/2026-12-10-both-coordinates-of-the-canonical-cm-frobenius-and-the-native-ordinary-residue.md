# Both coordinates of the canonical CM Frobenius and the native ordinary residue

Take the fixed oscillator curve $E_1:y^2=x^3+1$, its Néron differential $dz=dx/(2y)$ and the germ $w=x^{-1/2}=z+\cdots$. Put $t=w^6=x^{-3}$, $Y^2=1+t$ and $Y(0)=1$, so $dz=dw/Y$. For a good ordinary $p=6k+1$ choose the CM generator $\pi$ inducing the actual $p$-power Frobenius on $E_1$ at the marked split place. In its valuation ring $R$ we have $\pi\bar\pi=p$. Set $d_i=\binom{-1/2}{i}$, $H=d_k\bmod p$, and let $q_p(2)=(2^{p-1}-1)/p$. We retain the degree-fourteen polynomial $P(t)=t^{15}P_{225}(1/t)$ of the native coefficient-$225$ section, including $P(0)=0$. Define
$$
 Q(t)=\sum_{\substack{0\le i\le 3k\\ i\ne k}}
             \binom{3k}{i}\frac{t^i}{6i+1}\quad\text{in }\mathbf F_p[t].
$$
The [divided Frobenius formula](2026-12-10-the-divided-cm-frobenius-of-the-fixed-square-root-coordinate-in-the-ordinary-residue.md) gives, with the actual formal branch and $w_\pi\equiv w^p\bmod\pi$,
$$
 \Delta w=\frac{w_\pi-w^p}{\pi}\bmod\pi
       =wQ(t)+\kappa w^p,\qquad
 \kappa=(d_k-\bar\pi)/p\bmod\pi,\qquad \bar\pi\bmod\pi=H.            \tag{1}
$$
The conjugate generator throughout (1) is for $E_1$. The ordinary residue $y_p$ whose nonzero values test the usual primary group belongs to $E_{225}$.

## The complete reciprocal numerator

Let $\sigma'(0)=1$ be the equianharmonic sigma function and define
$$
 \psi_\pi(x)=\frac{\sigma(\pi z)}{\sigma(z)^p},\qquad
 A_\pi(x)=x([\pi]P_E)\psi_\pi(x)^2,\qquad F_\pi(t)=x^{-p}A_\pi(x),
                                                                    \tag{2}
$$
where $P_E$ denotes the elliptic argument. The divisor of $\psi_\pi$ is $\ker[\pi]-p[O]$; its leading term at the origin is $\pi w^{1-p}$. For rationality, the sigma exponential multipliers cancel by CM and the vanishing of the weight-two correction. Translation signs cancel because $\pi$ acts invertibly on $E[2]$ and $p$ is odd. The divisor and the indicated leading term give descent to $K=\mathbf Q(\sqrt{-3})$. The function is even, regular off $O$, hence a polynomial in $x$ of degree $(p-1)/2$ with leading coefficient $\pi$. Equivalently this is the normalized division polynomial construction of [the fixed-shell division-norm calculation](2026-12-09-a-fixed-hamilton-shell-whose-isogeny-norm-gives-the-original-robert-function-on-the-curve-with-coefficient-225.md).

The numerator $A_\pi$ is monic of degree $p$, by the tangent of $[\pi]$. The good $x$-line isogeny lifts the degree-$p$ special-fiber map $x\mapsto x^p$, so its integral coprime-set presentation has unit resultant and unit leading numerator coefficient. After making the numerator monic this presentation is exactly $(A_\pi,\psi_\pi^2)$: both present the same map with coprime numerator and denominator and the same monic numerator convention. Thus $\bar A_\pi=x^p$, $\overline{\psi_\pi^2}=1$, and $\psi_\pi$ itself is integral by the multiplicative Gauss norm. Rotation by $\mu_6$ makes the exponents of $A_\pi$ congruent to $p$ modulo three. Consequently $F_\pi(t)\in 1+tR[t]$ has degree at most $2k$, and $F_\pi\equiv1\bmod\pi$. Here $\pi$ and $p$ generate the same ideal of $R$.

Let $L(t)=\sigma(z)/w$. Its logarithm and $L$ have integral coefficients through degree $2k$. For example, use $6t(\log L)'=(1+t)^{-1/2}(w\zeta(z))-1$ and
$$
      w\zeta(z)=-\sum_{i\ge0}\frac{d_i t^i}{6i-1}.
$$
For $1\le i\le2k$ none of $6i-1$, $6i$ and $i!$ is divisible by $p$. From (2) one has exactly
$$
                  F_\pi(t)=\frac{L(w_\pi^6)^2}{L(t)^{2p}}.           \tag{3}
$$
Through $w$-degree $2p-2$, every positive term of $L(w_\pi^6)$ is zero modulo $p^2$. Only the coefficients of $L$ through $2k$ occur. Each positive power $w_\pi^{6i}$ contributing in this range uses at most one factor of degree at least $p$. Every remaining factor has coefficient divisible by $\pi$, since $w_\pi$ is an integral formal coordinate map with reduction $w^p$. There are at least five such remaining factors. Thus (3) may be compared modulo $p^2$ through this entire range independently of the denominators of higher sigma coefficients. Expanding $L^{-2p}=\exp(-2p\log L)$ in these degrees gives a complete polynomial identity
$$
 N_\pi(t):=\frac{1-F_\pi(t)}{2p}\bmod p
        =\sum_{i=1}^{2k}[t^i]\log L(t)\,t^i\pmod p.                  \tag{4}
$$
In particular the finite part of the actual native sigma factor comes from the reciprocal numerator of the same homomorphism as (1). The denominator in (4) is $2p$, including its unit $\bar\pi$ relative to $2\pi$.

## The constant at the rational three-torsion point

The formal square root of $F_\pi$ with constant one satisfies $w_\pi/w^p=\psi_\pi/\sqrt{F_\pi}$. This follows either from (2) and the leading coefficient $\pi$ of $\psi_\pi$, or directly from its sigma expression. Squaring and comparing to first order at the generic point gives
$$
 \frac{\psi_\pi(x)^2-1}{2\pi}\bmod\pi
       =t^{-k}Q(t)+\kappa-HN_\pi(t).                               \tag{5}
$$
The left side is a polynomial in $x^3=t^{-1}$, since $\psi_\pi$ has rotation weight $1-p$. Its positive $t$ coefficients vanish. Equation (5) therefore gives every nonconstant coefficient in (4) directly:
$$
 [t^i]N_\pi(t)=\frac{\binom{3k}{k+i}}{6iH},
                  \qquad 1\le i\le2k.                               \tag{6}
$$
One check on (6) is the characteristic-zero Euler transformation
$$
 (1+t)^{-1/2}w\zeta(z)
 ={}_2F_1(1,1/3;5/6;-t).
$$
Indeed the ratio $\binom{3k}{k+i}/\binom{3k}{k}$ reduces to $(-1)^i(1/3)_i/(5/6)_i$ in this range. The recurrence in (6) is for the coefficients of the actual sigma logarithm, not an auxiliary hypergeometric solution chosen modulo $p$.

At $A=(0,1)\in E_1[3](\mathbf Q)$ we have $[\pi]A=A$. Its reduction is rational, Frobenius fixes it, and specialization is injective on three-torsion. Let $s=\psi_\pi(0)$. The exact multiplication identity for the normalized division functions is
$$
 \psi_\pi(2A)\psi_2(A)^p=\psi_2([\pi]A)\psi_\pi(A)^4.
$$
Here $2A=-A$, $\psi_\pi$ is even, and $\psi_2=-2y$ for the given additive parameter. It follows that $s^3=2^{p-1}$. Since $s^2\equiv1\bmod p$, this implies $s^2\equiv1+\tfrac23p q_p(2)\bmod p^2$. Taking the constant coefficient in (5) now identifies the previously omitted term:
$$
 \boxed{\ \kappa=\frac H3q_p(2)\ ,\qquad
         d_k\equiv\bar\pi\big(1+\tfrac p3 q_p(2)\big)\pmod{p^2}.\ }  \tag{7}
$$
The normalization of $s$ matters here. A twist or a generator inducing Frobenius followed by a rotation would require its own calculation on $A$.

In the [single-mark residue calculation](2026-12-10-the-etale-cover-for-the-native-sigma-germ-and-one-marked-residue-for-the-ordinary-test.md) one may remove the leading polar term of $B=Y^{-p}Q(t)$ at the six points $Y=0$ by subtracting $\xi w^{p-1}/Y^p$, where $\xi=(H/6)\sum_{i=1}^{3k}1/i$. For $3k=(p-1)/2$ the elementary binomial identity $2q_p(2)\equiv\sum_{i=1}^{p-1}(-1)^{i-1}/i\equiv-\sum_{i=1}^{3k}1/i\bmod p$ gives $\xi=-\kappa$. Consequently the primitive with its leading pole removed is precisely $Y^{-p}\Delta w/w$. In the residue the replacement preserves the answer because $C_k=0\bmod p$ and $C_0=0$ for the native section.

## One rational differential with the two poles fixed

Use the integral Witt addition polynomial and the finite exponential
$$
 W_p(Z)=\frac{Z^p-(Z-1)^p-1}{p},\qquad
 E_p(X)=\sum_{i=0}^{p-1}\frac{X^i}{i!}\pmod p .
$$
Around $Z=1$ the reduction of $W_p$ is $\sum_{i=1}^{p-1}(-1)^{i-1}(Z-1)^i/i$. On the fixed projective $t$-line set
$$
 \Psi_p=P(t)(1+t)^{3k}E_p(90N_\pi(t))
      \left(Q(t)t^{-2k-1}-H W_p(Q(t))t^{-k-1}\right)\,dt .         \tag{8}
$$
The original two-weight test is
$$
 y_p=[t^{2k}]C V_0-H[t^k]C\log V_0,\qquad
 C=P(t)L(t)^{90}(1+t)^{-1/2},\quad
 V_0=\sum_{i\ge0}\frac{d_i}{6i+1}t^i-\frac{d_k}{p}t^k .
$$
Through degree $2k$, the reduction of $V_0$ is $Q$ and the reduction of $(1+t)^{-1/2}$ is $(1+t)^{3k}$. Equations (4) and (6) give $E_p(90N_\pi)\equiv L^{90}\bmod(p,t^{2k+1})$. These facts prove $\operatorname{res}_0\Psi_p=y_p$, with the original $P$ and both terms of the test. One can also use $Q+\kappa t^k$ in both occurrences in (8): the two changes in the residue vanish by $C_k=C_0=0\bmod p$.

The only possible poles of (8) are at $0,\infty$. At zero the order is at most $2k+1$. At infinity a bound for the order is $16+3k+2k(p-1)+3k(p-1)$, strictly below $p^2$ for $p>110$. Thus two absolute Cartier operators leave at most a simple pole at each point. Residues lie in $\mathbf F_p$ and Cartier preserves them. Since the projective line has no holomorphic differentials,
$$
                 \mathcal C_p^2(\Psi_p)=y_p\,dt/t.                  \tag{9}
$$
This realizes both coefficients entering the native second Cartier image by the canonical Frobenius of one fixed CM curve and universal polynomial operations. The coordinate curve for (2)–(7) is $E_1$; (8) retains the specified $E_{225}$ section. The characteristic-$p$ input differential still varies with $p$, and (9) gives no lower bound for the number of primes at which the primary group is finite.
