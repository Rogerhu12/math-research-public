# R30. The first nonzero regular-unit coefficient and its whole second-shell reduction

**已证明（中间结果）；主目标尚未证明。**

Use the original $M=p+1$, integral angular uniformizer $Z$, first radial node $x_*$, and signed relative Frobenius scalar $\lambda$ from [the projective comparison, (4), (11)–(13)](R20-supplement-hasse-reconstruction-and-fixed-cusp-transfer.md). Put
$$
 H=\frac{Z/X}{1-Z^M/(p x_*)}=\sum_{k\ge0}h_k Z^{kM},\quad h_0=1.
$$
The first-node radial factor is $H_0=Z^{-M}(Z^M-px_*)^M$. Normalizing $\Phi/H_0$ to have value one at the origin gives precisely $H^M$. Thus it is the based $M$th root of the genuine regular unit after removing the R67 first-node Miller divisor on the angular radial quotient. Both $H$ and $H^{-1}$ are analytic on the pre-even disk $v(Z)>1/(pM)$: $X$ has its first simple poles exactly at the first nodes, canceled in this ratio, and no more zeros or poles up to that boundary apart from its simple zero at the origin. Equivalently $H^M$ and its reciprocal are the original based R67 units and the given quotient already specifies the meromorphic root. The Newton estimate [R67, averaged estimate (2)](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-first-divided-digit-on-the-elliptic-miller-divisor.md) gives $v_p(h_k)\ge-\lfloor k/p\rfloor$ using the unramified coefficient field. The following statements identify the first saturation of this bound and a stronger interior congruence:
$$
  p^j h_{pj}\equiv(-\bar\lambda)^j\pmod p\quad(j\ge0),\qquad
  H\equiv1-Z^{p^2-1}\pmod{(p,Z^{pM})}.                                \tag{1}
$$
The latter congruence is on the integral truncation through degree $pM-1$. Thus $h_k\in pW$ for $1\le k\le p-2$, while $h_{p-1}\equiv-1$. If $l_k$ are the original R67 radial logarithmic coefficients for $U=H^M$, then
$$
 l_k\in p^{k+1}W\ (1\le k\le p-2),\qquad
 l_{p-1}/p^{p-1}\equiv1\pmod p .                                        \tag{2}
$$
This includes the previously obtained $l_1\in p^2W$ and locates the first nonvanishing correction in the logarithmic series.

Write $y=\mathcal M_{12}/\mathcal M_{11}=t+O(t^2)$ for the original integral projective Frobenius uniformizer. With the periods and their derivatives in the following formula evaluated at $t^p$, superscript $\sigma$ on their coefficients, [the projective comparison (4)](R20-supplement-hasse-reconstruction-and-fixed-cusp-transfer.md) gives the exact identity
$$
 H(p-Z^M/x_*)\left(B^\sigma+p\lambda^{-1}B^{\prime\sigma}/y\right)
       =(Z/y)\left(pT^{\prime\sigma}+\lambda y T^\sigma\right).          \tag{3}
$$
Use [R18, complementary period on the scaled disk](../../Astra-TwoSha-421b40c0-20261203/results/R18-one-fixed-quadrature-on-the-same-nodes-at-all-primes.md) and [R27, scaled period/no-carry section](../../Astra-TwoSha-421b40c0-20261203/results/R27-inert-signed-central-slope-and-actual-cauchy-period.md). For $\pi_1^M=p$, the already known scaled periods are integral, with $T(\pi_1 v)/\pi_1$ reducing to $v$ and $B(\pi_1 v)$ reducing to $1+\bar\lambda v^M$. Here $\bar\lambda=-H_p'(0)^2$ is the R27 first-node scalar, as checked in the projective comparison. In particular $p B_M\equiv\bar\lambda$ for the coefficient $B_M=[t^M]B$. In this fixed rational family those period coefficients are Frobenius-fixed.

Now adjoin $\pi_2$ with $\pi_2^{pM}=p$, set $t=\pi_2 s$, and take $\pi_1=\pi_2^p$. The Newton bound makes $H(\pi_2s)$ integral coefficientwise: in the angular expansion each $h_k\pi_2^{kM}$ is integral and $Z(\pi_2 s)/\pi_2$ is integral of tangent one. Divide (3) by $\pi_2^M$ and reduce as a *formal* series modulo the maximal ideal. The expressions $y/\pi_2,Z/\pi_2$ reduce to $s$ and $Z/y$ to one. The terms $p/\pi_2^M$ vanish and $T^{\prime\sigma}(\pi_1 s^p)$ is integral by differentiation of the scaled integral $T$. The term $pB^{\prime\sigma}(\pi_1s^p)/y$ reduces to zero: differentiation of $B(\pi_1v)$ costs at most $1/M$ in valuation, removal of $y$ costs $1/(pM)$ and the quotient by the formal $s$ introduces no pole since $B'$ is odd and starts in degree one. Thus with $a=\bar x_*=-1/\bar\lambda$ the reduced identity is
$$
       \overline{H(\pi_2s)}\,(-s^M/a)(1+\bar\lambda s^{pM})
                      =\bar\lambda s^M.
$$
This gives $\overline{H(\pi_2s)}=(1+\bar\lambda s^{pM})^{-1}$. Only indices $p\mid k$ can survive the scaled angular coefficient bound and at $k=pj$ the coefficient equals $\overline{p^j h_{pj}}$. This proves the first assertion of (1) for all $j$, including $p h_p\equiv-\bar\lambda$.

For the integral interior jet, now write $z=Z$, express $t=t(z)$ integrally, put $L=p\lambda^{-1}B^{\prime\sigma}(t^p)/y$, and $q=p^2-1=(p-1)M$. Formula (3) becomes
$$
 H(B^\sigma+L)=-x_*\lambda T^\sigma/z^p+
    (p x_*/z^M)\big(H(B^\sigma+L)-(z/y)T^{\prime\sigma}\big).           \tag{4}
$$
The last summand is zero modulo $p$ through degree $q$. To see this, inspect the bracket through degree $q+M=pM$ before the shift. The coefficient bounds make $H$ integral there except possibly in its last coefficient $h_p$. The base $B^\sigma(t^p)$ is integral through this order except possibly in degree $pM$, where its nonintegral contribution is $B_M$: $B$ through degree $p-1$ is integral by the Picard–Fuchs recurrence and $B_p=0$. The signed $t=z+O(z^2)$ does not change the leading coefficient. Thus $p h_p+p B_M\equiv0$ cancels the only nonintegral contributions in their product. The jet of $L$ is integral through $pM$ and its constant is zero: through $pM$ plus one before division by $y$ only derivative indices up to $p+1$ are needed, and $p(M B_M)$ is integral, $B_{p+2}=0$. Likewise $T^{\prime\sigma}(t^p)$ is integral through $pM$; near the boundary one needs $T_p$ integral as proved in the projective comparison and $T_{p+2}$ integral by the recurrence at $n=p$, while $T_{p+1}=0$. All the other coefficients are in the elementary integral range. This proves the claim about the last term of (4).

Through degree $q$ the only possibly surviving coefficient of $L$ modulo $p$ is its first surviving term $z^q$, with coefficient $p\lambda^{-1}M B_M\equiv1$: it arises at $t^{p^2}$ before division by $y$. All earlier derivative indices are integral. Also $T^\sigma(t^p)/z^p\equiv B^\sigma(t^p)$ through degree $q$. In fact the quotient of these jets is $X^\sigma(t^p)/z^p$; through degree $q+p$ before that division, one needs only $X_n$ for $n\le p$, all integral and equal to the respective coefficients of $Z(t)$ since $Z=X+O(t^{p+2})$. Frobenius on coefficients then gives $X^\sigma(t^p)=Z(t)^p$ to this degree after reduction. Using $-x_*\lambda\equiv1$, equation (4) now implies $H\equiv1-z^q\pmod{p,z^{q+1}}$. The angular expansion has no further exponents between $q$ and $pM$. This completes (1). Finally $l_k/p^k=[Z^{kM}](ZH'/H)$ by R67 (2) for $U=H^M$. Since $q=p^2-1\equiv-1\bmod p$, the two logarithmic conclusions (2) follow. The singular term $h_p$ explains why one cannot simply extend the integral-jet argument past the second shell.

## The whole logarithmic coefficient bound, with its saturation classes

Write $L=ZH'/H$ with derivative in $Z$, $q=(p-1)M$. At the second-shell Gauss valuation its full rescaled series satisfies
$$
 \frac{L(\pi_2s)}{\pi_2^q}\bmod\pi_2
               =\frac{s^q}{1+\bar\lambda s^{pM}}.                       \tag{5}
$$
Consequently, with the **same** $l_k$ used in the R67 secondary,
$$
 v_p(l_k)\ge k+1-\left\lfloor\frac{k+1}{p}\right\rfloor \quad(k\ge1),
 \qquad p^{j-k}l_k\equiv(-\bar\lambda)^j
                       \quad(k=pj+p-1,\ j\ge0).                          \tag{6}
$$
The lower bound is one full power stronger than the previous $k-\lfloor k/p\rfloor$ except when $k\equiv-1\bmod p$; at every such index it is sharp.

For completeness these are Gauss valuations of formal boundary series, not evaluations at a pole of the analytic function. The pre-even Newton bounds for $H,H^{-1}$ ensure each of $H(\pi_2s),H^{-1}(\pi_2s),L(\pi_2s)$ has integral coefficients. For the last series use $L=ZH'/H$ in the scaled $Z$-coordinate, where differentiation with its Euler factor does not lose a valuation, and then substitute $Z(\pi_2s)/\pi_2$, which is integral with invertible tangent. For any nonzero series with bounded coefficients over this discrete valuation field the minimum coefficient valuation is attained. It is a valuation on this ring and its fraction field because reduction of a pair of nonzero normalized series has nonzero product in $k[[s]]$. Reductions of field elements may be computed in $k((s))$.

Put $Q_*=Z^M/(p x_*)$. From the definition of $H$ one has
$$
 L=1- Z\frac{d\log X}{dZ}+\frac{M Q_*}{1-Q_*}
    =-p-\frac{M}{Q_*-1}- Z\frac{d\log X}{dZ}.
$$
The period Wronskian $BT'-B'T=D(t)^{-1}$, here $D=1-ct^2$, gives $Z(d\log X/dZ)=Z(dt/dZ)/(DBT)$. The true matrix relation $P=\mathcal M A P^\sigma(t^p) A^{-1}$ gives its first row as
$$
 B(t)=\mathcal M_{11}\left(T^{\prime\sigma}(t^p)+\lambda y T^\sigma(t^p)/p\right),
 \qquad
 T(t)=\mathcal M_{11}\left(p\lambda^{-1}B^{\prime\sigma}(t^p)+y B^\sigma(t^p)\right).
$$
Since $\mathcal M_{11}$ is integral with value one at zero, the two scaled reductions at $t=\pi_2s$ are
$$
       B(t)/(\pi_2^M/p)\longmapsto \bar\lambda s^M,\qquad
       T(t)/\pi_2\longmapsto s(1+\bar\lambda s^{pM}).
$$
For the second term the possible $B'$ contribution divided by $\pi_2$ has positive valuation by the same first-shell derivative bound as in (3). Also $D$, $dt/dZ$ reduce to one. Now $p/\pi_2^M=\pi_2^q$, and $Q_*$ has Gauss valuation $-v_p(\pi_2^q)$ with $Q_*\pi_2^q$ reducing to $s^M/a$. Thus both nonconstant terms in the expression for $L$ have valuation at least $v_p(\pi_2^q)$, while $p$ has strictly larger valuation. Dividing by $\pi_2^q$, their sum reduces to
$$
 -a/s^M-\frac1{\bar\lambda s^M(1+\bar\lambda s^{pM})}
             =\frac{s^{(p-1)M}}{1+\bar\lambda s^{pM}} .
$$
This proves (5) in the fraction field and hence as an integral power series. The same reduction holds in the formal variable $Z/\pi_2$ since the substitution is tangent one and reduces to $s$. At exponent $kM$ the coefficient of $L$ is $l_k/p^k$ in the unramified field. Its valuation is at least $(p-1-k)/p$, hence at least $1-\lfloor(k+1)/p\rfloor$. Only exponents $k=pj+p-1$ can survive the rescaling in (5), and reading their actual coefficients gives (6).

## Scope and priority

The first-node divisor, the first-shell period reduction and its Fuss–Catalan inverse are previously registered in the cited R67 and R27 sources. The new assertions here are the full second-shell reduction of the regular unit, its integral interior jet, and the sharper complete logarithmic coefficient bound with its exact saturation classes. The function is the specified radial regular factor of the original $\Phi$; it is not a replacement for the original secondary functional. No nonvanishing of that secondary at infinitely many study primes follows from these universal coefficients.
