# A connected kernel with one unit logarithm on the entire first layer and a fixed old remainder after one common scaling

Write $E:y^2=x^3+225$, $f=90$, $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$ and $D=2f^2$. Use the [original conductor-$f$ function $G$](2026-12-13-the-exact-symplectic-fourier-self-duality-of-the-original-elliptic-function-and-its-unit-at-every-nonzero-additive-frequency.md), with residue $r_P$ at each primitive old pole $P$, and $d/dz=\partial$ for the physical invariant differential. Work on the positive-density set of sufficiently large marked primes $(\pi)$ of rational prime norm $p$, with $\pi\equiv1\bmod D^2$. Chebotarev in the principal ray class gives this set. Put $e=p-1$. At the marking, $v_\pi(p)=1$.

There are six endomorphisms $m_\zeta=1+D\zeta\pi$ of norm $D^2p+O_D(\sqrt p)$, indexed by $\zeta\in\mu_6$, and nonnegative integer multiplicities $c_\zeta$ satisfying
$$
 \sum c_\zeta=e/D^2,\qquad \sum c_\zeta\zeta=\delta\bar\pi,\qquad
 \sum c_\zeta(Nm_\zeta-1)=pe.                                        \tag{1}
$$
Use $\Psi_\beta(Z)=\sigma(\beta z)/\sigma(z)^{N\beta}$ and set
$$
 C=\prod_\zeta m_\zeta^{-c_\zeta},\qquad q=p^b,\quad \alpha=\pi^b,\quad
 K_b=\frac{\alpha^e}{\Psi_\alpha^e}
              \prod_\zeta(\Psi_{m_\zeta}/m_\zeta)^{c_\zeta q/p}.
$$
For **every depth** $b\ge1$ the pole divisor is exactly $e\sum_{T\in E[\alpha]}[T]$. For $R_b(T)=e^{-1}\operatorname{Res}_T(\partial G)K_b\,dz$ one has
$$
 \begin{split}
 R_b(O)&\equiv L_p=\partial^eG(O)/e!\pmod{\pi^b},\\
 \sum_{T\in E[\alpha]}R_b(T)
   &= \alpha^e C^{q/p}(D\delta q/e-\alpha)\,\mathcal H_e.             \tag{2}
 \end{split}
$$
Here $\mathcal H_e$ is one term of a **fixed finite exponential sum** on the old field, independent of depth, independent of the chosen marking over $p$, and given below. At *each* old pole, division by the single common scalar $\alpha^e C^{q/p}$ leaves a fixed old value with no remaining $b$-dependence at any embedding or finite place. The right side in (2) has marked valuation at least $bp$ outside a fixed finite exceptional set. Thus the genuine nonzero-kernel residues alone recover $L_p$ modulo $\pi^b$.

On the fixed first shell the [first depth derivative](2026-12-14-the-first-depth-derivative-on-the-actual-connected-shell-has-an-independent-logarithm-of-three-with-the-original-critical-value-as-coefficient.md) now has a single logarithm. There is an explicitly determined algebraic number $A_p$ such that
$$
 \lim_{b\to\infty}p^{-b}\sum_{0\ne T\in E[\pi]}(R_b(T)-L_T)-A_p
    =\frac{\log_p C}{p}(\pi^p-1)L_p,\qquad L_T=\partial^eG(T)/e!.    \tag{3}
$$
The multiplier on the right is a marked unit: $\log_p C/p\equiv-D\delta\bmod\pi$. This equality preserves the full local valuation without taking a quotient by any space of logarithms. The normalized difference on the left is transcendental, since $L_p\ne0$ and $C$ is algebraic with nonzero logarithm.

## Multiplicities and the pole divisor

The integer $e/D^2$ is integral by the ray condition. Express $\delta\bar\pi$ in the lattice basis $1,\omega$ with coefficients $O(\sqrt p)$, where $\omega$ is a primitive cube root. Using signed unit directions expresses it as a sum of $O(\sqrt p)$ members of $\mu_6$ with positive multiplicity. The gap to $e/D^2$ tends to infinity. Fill it by the zero vectors $1+(-1)$ and $1+\omega+\omega^2$, since every integer at least two is a sum of twos and threes. The norm identity follows by expansion, as $\operatorname{Tr}_{K/\mathbf Q}(\pi\delta\bar\pi)=0$. We also have
$$
       \sum c_\zeta(m_\zeta-1)=D\delta p,\qquad
       \log_p C\equiv-D\delta p\pmod{\pi^2}.
$$
All endomorphisms used in the sigma quotients have odd norm. Their division functions are rational, with pole of order $N\beta-1$ at $O$ and simple zeros on the nonzero kernel. The kernels of the $m_\zeta$ intersect $E[\alpha]$ only at $O$, since $m_\zeta\equiv1\bmod\pi$. The nonnegative multiplicities preclude any additional poles and (1) gives the exact order $e$ at $O$. All $m_\zeta$ and $\alpha$ act as the identity on the old poles.

## The same old value at every depth

Normalize the lattice as $\Lambda=\Omega\mathcal O_K$ and choose $z_P=\Omega a_P/f$, with $a_P\in\mathcal O_K$, for every old point. Put
$$
 A_\Lambda=\operatorname{area}(\Lambda)/\pi_{\rm real},\qquad
        d_P=\exp(|z_P|^2/(2A_\Lambda))/\sigma(z_P).
$$
If $\beta\equiv1\bmod D$, quasi-periodicity on this equianharmonic lattice gives exactly $\Psi_\beta(P)=d_P^{N\beta-1}$. Indeed $(\beta-1)z_P\in2\Lambda$, so the sigma sign is one. The remaining phase in the translation formula is
$$
    \exp\big((\bar\beta-\beta)|z_P|^2/(2A_\Lambda)\big)=1,
$$
because $|z_P|^2/A_\Lambda=2\pi_{\rm real}Na_P/(\sqrt3 f^2)$ and $(\bar\beta-\beta)/\sqrt{-3}$ is an integer divisible by $2f^2$. It follows that all $d_P$ are algebraic by taking $\beta=1+D$. In fact $d_P^{2D}$ belongs to the fixed old field, because for $\beta=1+D,1+2D$ the gcd of $N\beta-1$ is $2D$ ($4\mid D$). This power is independent of the chosen lift. Hence, by (1),
$$
 K_b(P)=\alpha^e C^{q/p}\,d_P^e,\qquad
        \mathcal H_e=\sum_P r_P E_1^*(P)(d_P^{2D})^{e/(2D)} .
$$
The exponent is integral and all bases and coefficients of this finite exponential sum are fixed. The completed old zeta value $E_1^*(P)$ is algebraic: integer multiplication and the rational logarithmic derivative of $\Psi_{1+D}$ give it since $(1+D)P=P$. The old field contains the displayed bases and the old zeta values. Logarithmic differentiation at $P$ gives $\partial\log\Psi_\beta(P)=(\beta-N\beta)E_1^*(P)$. By the two sums in (1) this yields $\partial\log K_b(P)=(D\delta q-e\alpha)E_1^*(P)$. Applying the global residue theorem to $(\partial G)K_b\,dz$ proves the second equality of (2). The fixed old entries are integral at the marking outside a fixed finite set, $v_\pi(C)=0$ and each of $q,\alpha$ has valuation $b$.

## Origin congruence and the exact first-shell correction

In the ordinary formal disk use the integral equianharmonic sigma of the preceding first-depth calculation. With $Z$ the formal point define
$$
 V(Z)=\prod_\zeta
   \left(\frac{\sigma([m_\zeta]Z)}{m_\zeta\sigma(Z)}\right)^{c_\zeta}.
$$
Each factor is an analytic unit on the disk, with value one at the origin, since $m_\zeta$ is a local unit. The local identity is $K_b=\alpha^e V^{q/p}/\sigma([\alpha]Z)^e$. In the flat coordinate $z$ at the origin put $S(z)=\sigma(z)/z$; the factors of $V$ there are $S(m_\zeta z)/S(z)$. The coefficients of $S$ through degree $p-7$ are marked integral by the [two short integrals for the physical model](2026-12-13-the-nonzero-connected-kernel-alone-reads-the-original-critical-value-at-arbitrary-depth-and-the-entire-old-remainder-has-one-exponential-denominator.md). Since $m_\zeta\equiv1\bmod\pi$, these ratios are $1\bmod\pi$ in that jet. Their product to the power $q/p$ is $1\bmod\pi^b$. Also $S(\alpha z)=1+O(\pi^{6b})$ there. The derivative $\partial G$ starts in degree five, so this proves the first congruence of (2).

At each fixed $0\ne T\in E[\pi]$, the congruence $[m_\zeta]T=T$ gives the exact identity $V(T)=C$. Use a flat parameter $u$ at $Y=Z-T$ and let $G_T(u)=G(T+Y)$. Then
$$
 R_b(T)= e^{-1}[u^{e-1}]G'_T(u)V(T+Y)^{q/p}S(\alpha u)^{-e}.
$$
Consequently the leftmost limit in (3) equals $\sum_{T\ne O}L_T\log_p C/p+A_p$, where the algebraic correction is explicitly
$$
 A_p=\frac1{ep}\sum_{T\ne O}[u^{e-1}]G'_T(u)
       \sum_{j=1}^{e-1}\frac{u^j}{j!}
        \left(\sum_\zeta c_\zeta(m_\zeta^j-1)\right)
                       (\partial^j\log\sigma)(T).
$$
All positive-order derivatives here are algebraic. For the first use $[1+p]T=T$ and the logarithmic derivative of the corresponding multiplication identity; for $j\ge2$ use $\partial^2\log\sigma=-x$. The limit is obtained by ordinary exponentiation in a fixed finite truncated local algebra; the terms quadratic in $p^{b-1}$ disappear after division by $p^b$. Finally the original distribution law gives $\sum_{T\ne O}L_T=(\pi^p-1)L_p$, because $t(\pi)=1$ on the chosen old ray. This proves (3). The formula leaves the marked size of the original critical value as the unresolved input for infinitely many usual-primary finiteness tests.
