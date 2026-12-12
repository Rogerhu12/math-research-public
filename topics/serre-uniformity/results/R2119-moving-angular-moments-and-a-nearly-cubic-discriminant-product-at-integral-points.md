# Moving angular moments and a nearly cubic discriminant product at integral points

**Theorem (proved).** Let $d=|\operatorname{disc}K|$ be the discriminant size of the actual Cartan sign field. Use either applicable row and the stripped conductor $D$ of [the angular moment theorem](R2119-an-angular-second-moment-and-the-nine-fourths-conductor-window-for-every-actual-denominator.md). Then for every $\epsilon>0$,
$$
        D\le p^{3-\epsilon}
       \quad\Longrightarrow\quad
        1+\log^+|j(E)|\ll_\epsilon p^{1+\epsilon}D^{1/3}.           \tag{1}
$$
The exponent loss on the right can be taken arbitrarily small independently of the fixed gap below $3$ on the left. At **integral** points,
$$
                             Dd^{3/2}\gg_\epsilon p^{3-\epsilon}.    \tag{2}
$$
Thus the previous [Hecke matrix product](R2078-hecke-moment-multiplicity-and-the-four-fifths-original-sign-discriminant-bound.md) gains nearly a full power of $p$ for integral points. For arbitrary rational points we obtain
$$
              Dd^{3/2}\gg_\epsilon p^{7/3-\epsilon}
$$
by the [cubic-root support theorem](R2119-a-cubic-root-of-residual-cusp-support-and-the-seven-thirds-window.md), and the exponent is $3-\epsilon$ at every prime satisfying [the maximal-order criterion](R2119-maximal-order-at-every-residual-cusp-and-a-density-one-nearly-cubic-conductor-window.md). In particular these bounds apply to $D$ itself up to constants for each fixed $K$, including the Gaussian field.

## 1. A trace estimate uniform in the Hecke index

Use the notation of the angular moment proof. For odd $m$ prime to $p$, $1\le m\le p^2$ and $mD\le p^3$, put
$$
 M_m(\mu)=\sum_h
   \frac{\overline{\lambda_h(m)}L((h\otimes\bar\mu)\otimes\omega,1)}
        {\langle h,h\rangle_{4p}},
                \qquad\lambda_h(m)=a_m(h)/\sqrt m .
$$
For either required parity, summing over $\mu^2\ne1$ of that parity, we have
$$
 \sum_\mu\left|M_m(\mu)-\frac{8\pi}3
        \frac{\xi(m)\bar\nu(m)}{\sqrt m}e^{-m/M}\right|^2
                   \ll_\kappa p^\kappa(1+mD/p^2)                  \tag{3}
$$
for every $\kappa>0$. We detail the changes, in particular the terms which were only estimated pointwise in the earlier count.

Use the odd-odd Petersson projection of R2078. In (3) of the angular moment proof the phase is now $mx+an/x$ with inner summation variable $n$; the Bessel argument is $4\pi\sqrt{man}/c$. In (4) the prefactor is divided by $\sqrt m$ and $\alpha$ multiplied by $m$. Thus (5) holds with $R^2=mD/p$. The paired tail argument still works: $\alpha/(\gamma L)=2\pi am/c^2=O(1)$ since $c\ge p$. For bounding the original tail take $c>p^{16}$, using the extra factor $\sqrt m$ in the Bessel bound and at most $\sqrt m$ for $(m,an,s)^{1/2}$ in the ordinary Weil bound. This tail is $O(m M p^{-8}\log(2p))=O(p^{-2}\log(2p))$ or smaller.

At $p\nmid r$ set $y=mx/r$ in the completed $p$ part. This gives the same $K_\nu$ of (6) with $t=hr/(maD)$ and an overall unit phase $\bar\nu(m)$ in addition to the previous Gauss phase. The outside-$p$ phase changes to $e_r(mx/p)$ and does not affect the count of congruence solutions. Thus (7) has $g/\sqrt{mD}$ in place of $g/\sqrt D$. For $h=0$ the bound is at most $R/\sqrt{mD}=1/\sqrt p$ per divisor, and summing gives $O(p^{-1/2+o(1)})$ for each $\mu$. When $p\mid r$ the lift Gauss sum still has nonzero additive slope since $p\nmid m$. The analogue of (8) is $O(\sqrt{mD}\,p^{-2}\log^2(2p))$. Squared and summed over the angles these three pointwise errors are $O(p^{o(1)}(1+mD/p^3))$.

For the remaining terms use the same operator $T$. In a dyadic box the multiplicity bound for $t$ is unchanged, as the factor $m$ is invertible modulo $p$. Equation (10) now gives $p^{o(1)}(1/p+mD/p^3)$, and (9) gives (3). This checks all dependencies on the moving index and allows $m$ to share factors with the Petersson modulus.

## 2. A large rank in a maximal-order type

Assume $D\le p^{3-\epsilon_0}$ with fixed $\epsilon_0>0$ and take any $0<\alpha<\epsilon_0/4$. Set
$$
          U=p^{1-\alpha}D^{-1/3},\qquad
       \mathcal P=\{r\text{ prime}:U/2<r<U,\ r\nmid2pD\},
       \qquad k=\#\mathcal P\asymp U/\log p .
$$
The set has this size since $U$ grows at least as a fixed power, and $D$ has $O(\log p)$ prime factors. Then $U^2D\le p^3$ and $U^2\le p^2$. Restrict to the $\varphi(m_0)=p^{1-o(1)}$ characters of exact order $m_0=p-1$ or $(p-1)/2$ according to parity. Form the matrix
$$
   H_{rs}(\mu)=\sum_h
     \frac{L((h\otimes\bar\mu)\otimes\omega,1)}
          {\langle h,h\rangle_{4p}}\lambda_h(r)\overline{\lambda_h(s)}.
$$
The Hecke relations give $H_{rs}=\beta(r)M_{rs}+\mathbf1_{r=s}M_1$. Let $c_0=(8\pi/3)e^{-1/M}$. By (3), averaging the squared Hilbert–Schmidt distance over these characters gives
$$
 \operatorname{Avg}\|H-c_0 I_k\|_{\rm HS}^2
 \ll_\kappa \frac{k^2}{U^2}
   +p^{2\kappa}\left[
       k(1/p+D/p^3)+k^2(1/p+U^2D/p^3)\right].
$$
Here the off-identity main terms have size $O(1/U)$, also for $r=s$. Dividing by $k$, the right side tends to zero for sufficiently small fixed $\kappa$ because $U/p\le p^{-\alpha}$ and $U^3D/p^3=p^{-3\alpha}$. At some maximal-order character the matrix has rank at least $k/2$ by testing on its kernel. Each summand has rank at most one. Thus at least $k/2$ different normalized systems have nonzero central value at that very character.

## 3. The same archimedean and CM periods

All these systems give torsion projection of the actual point difference by R1923. Use [R1947 §3](R1947-short-integral-hecke-operators-and-near-linear-original-height.md) exactly at this maximal-order type, where the number of good systems per type embedding is now $\gg k$. Its short integral correspondence and fixed-cusp first coefficient yield
$$
              1+\log^+ |j(E)|\ll p^2\log(2p)/k
                       \ll p^{1+\alpha} D^{1/3}\log^2(2p).
$$
The archimedean step also applies to nonintegral points as explained in [the full height proof](R2119-all-rational-heights-in-the-nearly-cubic-binary-conductor-window.md). This proves (1) with arbitrary loss.

For integral points use [R2065 (2)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md), giving $1+h(j(E))\gg p^2/(\sqrt d\log^2(2d))$. If $D$ or $d^{3/2}$ exceeds $p^{3-\epsilon}$ then (2) already holds. Otherwise apply the preceding estimate with $\epsilon_0=\epsilon$ and a loss less than $\epsilon/4$, absorbing the logarithms after cubing. This proves (2). The nonintegral bounds follow from the cited conductor exclusions without any assumption on the size of the denominator.
