# R2323 — Square-root discrepancy for the original theta energy at moving split-prime cusps and in fixed angular progressions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-square-root-discrepancy-for-the-original-theta-energy-at-moving-split-prime-cusps-and-in-fixed-angular-progressions.md)。以下保留全部证明正文。

# Square-root discrepancy for the original theta energy at moving split-prime cusps and in fixed angular progressions

Let $C=s_{225}$ be the degree-$d=90$ section of the marked curve $E_1$, with its original Néron variable, $u_n=C^{(n)}(0)$, $\Lambda=\omega_0\mathcal O_K$, $K=\mathbf Q(\sqrt{-3})$, and $A=\operatorname{area}(\mathbf C/\Lambda)$. Put $a=\pi d/A$, and use
$$
 b_n=\frac{|u_n|^2}{n!a^n},\qquad
 \mu=\frac1A\int_{\mathbf C/\Lambda} e^{-a|z|^2}|C(z)|^2\,dA(z)>0.
$$
All positive energy belongs to $6\mid n$. For a strong split ray specified below, choose a prime generator $\varpi$ of norm $\ell$ on that ray. Uniformly for $\ell\le cX$ with a fixed sufficiently small $c>0$,
$$
 \sum_{0\le n\le X} b_n(\varpi/\bar\varpi)^n
    =\frac{\mu}{\varpi}(\lfloor X\rfloor+1)
            +O_C\big(\sqrt X\log^3(2X)\big).                         \tag{1}
$$
Thus the relative error tends uniformly to zero through $\ell\le X^{1-\delta}$ for each $\delta>0$. For every fixed $6\mid M,\ 6\mid j$, and every $\epsilon>0$,
$$
 \sum_{\substack{0\le n\le X\\n\equiv j\bmod M}} b_n
    =\frac{6\mu}{M}(\lfloor X\rfloor+1)+O_{C,M,\epsilon}(X^{1/2+\epsilon}).
                                                                        \tag{2}
$$
Consequently an interval $(X,X+H]$ with $X^{1/2+\delta}\le H\le X$ has original energy $(6\mu/M+o(1))H$ in each such class. The fixed-progression first moment and the global second moment were proved in [the original angular calculation](../notes/2026-12-10-the-second-moment-in-every-fixed-angular-progression-and-a-common-denominator-of-the-original-cm-inverse-jet.md). The [finite Fock Gram theorem](../notes/2026-12-10-finite-fock-gram-bounds-on-simultaneously-growing-native-progressions-of-the-original-theta-moments.md) allows the progression to grow on a subpower scale. Here (1) has an absolute error independent of the prime, and (2) estimates the unsmoothed count in every short interval in the indicated range.

## The fixed weight-one input

Use $\tau_* = i/(2d\sqrt3)$, $y_*=\operatorname{Im}\tau_*$ and $\tau(w)=(\tau_*-\bar\tau_*w)/(1-w)$. The original energy has a holomorphic weight-one representation
$$
 B(w)=\sum_{n\ge0}b_n w^n=\frac{f(\tau(w))}{1-w},\qquad
                  f(\tau)=\sum_{x\in\mathcal O_K}h(x)e^{2\pi i\tau Nx}.
                                                                        \tag{3}
$$
The [two separate coefficient-225 angles](../notes/2026-12-09-mehlers-formula-for-the-two-separate-coefficient-225-angles-on-a-fixed-three-isogeny-curve.md) already give a Cayley weight-one realization. We specify (3) in the Hermitian frame to fix the exact cusp phases in (1). This is the one-variable calculation of [the physical Hermitian Gram](../notes/2026-12-11-the-physical-hermitian-gram-is-the-cm-taylor-expansion-of-a-fixed-weight-two-eisenstein-series.md). For $S_v C(z)=e^{-a\bar vz-a|v|^2/2}C(z+v)$ one has $h(x)=\langle S_{\omega_0 x/d} C,C\rangle$ in the normalized compact metric, linear in the first argument. In particular $h(0)=\mu$. The even degree and the lattice multiplier give $h(x+2d\alpha)=h(x)$ for every $\alpha\in\mathcal O_K$.

Here are details of the rank-one transform. Write $P(z)=e^{-a|z|^2}|C(z)|^2$. Its complexification $P(z,v)=e^{-azv}C(z)\overline{C(\bar v)}$ is entire and periodic on the real diagonal lattice. Consequently the Fourier series of the real function extends on all compact complex shifts, by shifting contours in the two periodic coordinates. For a Euclidean dual frequency $\lambda=i\omega_0 x/A$, put $v=-i\pi\lambda/a=\omega_0 x/d$. The identity
$$
 e^{-a|z|^2}S_v C(z)\overline{C(z)}
 =e^{-a|v|^2/2}e^{a(v\bar z-\bar v z)}P(z+v,\bar z)
$$
picks out the Fourier coefficient $\widehat P(\lambda)$ under compact integration. In the shift of the Fourier character at $\lambda$ its extra factor is $e^{\pi i\bar\lambda v}=e^{\pi^2|\lambda|^2/a}$. Thus $\widehat P(\lambda)=e^{-\pi^2|\lambda|^2/(2a)}h(x)$. For real $0<w<1$, integrate the Taylor series of $|C(z)|^2$ against the probability Gaussian of density $(a/\pi w)e^{-a|z|^2/w}$. Angular integration followed by radial integration gives $B(w)$ by positivity. Integrating the Fourier series of $P$ in the same expression gives
$$
 \frac1{1-w}\sum_\lambda h(x)
  \exp\left(-\frac{\pi^2|\lambda|^2}{2a}\frac{1+w}{1-w}\right).
$$
Since $A=\sqrt3|\omega_0|^2/2$, this is (3). Both sides extend holomorphically to $|w|<1$. The periodic binary norm theta in (3) is holomorphic at all cusps and has weight one on a fixed principal congruence group $\Gamma(N)$, increasing $N$ to kill its finite multiplier. This follows from the theta transformation of the finitely many cosets of $2d\mathcal O_K$, as in the Hermitian Gram calculation. Its constant term at infinity is exactly $\mu$.

## The individual cusp poles

For a primitive integral bottom row $(c,h)$, modulo simultaneous sign, choose $\gamma\in\operatorname{SL}_2(\mathbf Z)$ with that row. Write
$$
 v=h+c\tau_*,\qquad q_v=|v|,\qquad \eta_v=v/\bar v,\qquad
 A_v=\frac{a_0(f|_1\gamma^{-1})}{v}.
$$
Changing the top row translates the transformed cusp expansion, which preserves its constant. Reversing the bottom row changes both signs in the quotient for $A_v$. For all $w$ in the disk,
$$
 (1-w)(c\tau(w)+h)=v(1-w/\eta_v),\qquad
 Y_v=\operatorname{Im}(\gamma\tau(w))
       =\frac{y_*(1-|w|^2)}{q_v^2|1-w/\eta_v|^2}.                    \tag{4}
$$
It follows that $\lim_{r\uparrow1}(1-r)B(r\eta_v)=A_v$. These are also the physical CM rotation correlations by Gaussian integration as in the angular first-moment calculation. Every $\eta\in K^1$ is uniquely $\eta_v$ up to the sign choice on a primitive row, since $\tau_*$ is a nonreal basis element of $K$ over $\mathbf Q$. Distinct cusp directions satisfy the useful separation
$$
              |\eta_v-\eta_s|\ \ge\ \frac{2y_*}{q_vq_s},              \tag{5}
$$
by taking the integer determinant of their rows.

We prove uniformly for $q_v\le c_0\sqrt X$ that
$$
 \sum_{0\le n\le X} b_n\eta_v^n
       =A_v(\lfloor X\rfloor+1)+O_C(\sqrt X\log^3(2X)).              \tag{6}
$$
For (1), take generators $\varpi\equiv1\bmod 12dN\mathcal O_K$. Write $\delta=i\sqrt3$, $\varpi=h+k\delta$. Then $h,k\in\mathbf Z$, $h\equiv1\bmod 6dN$, and $6dk\equiv0\bmod N$. Since $\tau_*=\delta/(6d)$, take $c=6dk$. The row is primitive: a common prime divisor of $h,k$ would have square dividing $N\varpi=\ell$, and $h$ is prime to $6d$. The row extends to $\gamma\in\Gamma(N)$ by adjusting a Bezout top row by a multiple of $(c,h)$. Therefore $A_v=\mu/\varpi$ and $q_v=\sqrt\ell$. In particular this ray exists by the prime ideal theorem in ray classes, with inert prime ideals of norm at most $Y$ contributing only $O(\sqrt{Y})$. Formula (1) now follows from (6).

## The angular integral at finite radius

Put $X\ge2$ and $r=e^{-1/X}$. Write angular distance on the unit circle using the shorter arc, comparable to chordal distance. At points $w=re^{i\theta}$ where every $Y_s$ in (4) is at most a fixed $Y_0>2$, one has $|B(w)|\ll_C\sqrt X$. Indeed one may send $\tau(w)$ into the standard fundamental domain and use boundedness of $(\operatorname{Im}\tau)^{1/2}|f(\tau)|$ on the resulting compact portion for all the finitely many translates of $f$. The identity $\operatorname{Im}\tau(w)=y_*(1-r^2)/|1-w|^2$ gives the bound. Where $Y_s>Y_0$ the cusp direction is unique: two inequivalent primitive rows have heights whose product is at most one by their nonzero determinant. There, the Fourier expansion at the corresponding cusp gives
$$
 B(w)=\frac{A_s}{1-w/\eta_s}+O_C(\sqrt X).
$$
In fact the error before removing the factor $1/((1-w)(c\tau+h))$ is $O_C(e^{-c_1Y_s})$, and the absolute value of that factor is $O(\sqrt{X Y_s})$. All constants are uniform because there are finitely many cusp expansions and a common width. Outside the region $Y_s>Y_0$ the individual pole is $O_C(\sqrt X)$ by (4). A contributing cusp satisfies
$$
 q_s\ll\sqrt X,\qquad |\arg(w/\eta_s)|\ll\frac1{q_s\sqrt X}.          \tag{7}
$$

Let $\xi$ be the direction at which prefix sums are taken. When $\xi=\eta_v$, subtract $A_v/(1-w/\eta_v)$ from $B$ and denote the remainder by $B_\xi$. At a direction outside $K^1$ set $B_\xi=B$. For an arc centered at $\xi$ of angular radius $T$ with $X^{-1}\le T\le\pi$, group the possible noncentral cusps in dyadic blocks $Q\le q_s<2Q$, starting at the fixed positive minimum of the lattice length. Their centers are contained in the enlarged arc of radius $T+O(1/(Q\sqrt X))$. By (5) their number is $O(1+Q^2T+Q/\sqrt X)=O(1+Q^2T)$ in view of (7). The integral of each pole over the arc is $O_C(\log(2X)/Q)$ since $|A_s|\ll_C1/Q$. If $Q_{\min}$ denotes the smallest contributing noncentral block, these estimates give
$$
 \frac1T\int_{|\theta|\le T}|B_\xi(r\xi e^{i\theta})|\,d\theta
 \ll_C \sqrt X+\log(2X)\left(\sqrt X+\frac1{TQ_{\min}}\right),       \tag{8}
$$
omitting the last term if no block contributes. The sums of $Q$ and $1/Q$ over dyadic blocks are geometric.

For $\xi=\eta_v$ with $q_v\le c_0\sqrt X$, (5) and (7) give
$$
 1/(Qq_v)\ll T+1/(Q\sqrt X).
$$
Choose the fixed $c_0$ small enough to absorb the second term. This gives $1/(TQ_{\min})\ll q_v\ll\sqrt X$. For any fixed algebraic $\xi$ of absolute value one outside $K^1$, one instead has, for every $\rho>0$,
$$
                    |\xi-\eta_s|\gg_{\xi,\rho}q_s^{-2-\rho}.
$$
Indeed the inverse Cayley map sends $\xi$ to the real algebraic irrational $\tau(\xi)$, and the other points to rational cusps. In a bounded chart about this irrational point chordal distance is comparable to the real difference, and the reduced rational denominator is bounded by a constant times $q_s$. The assertion follows from [Roth's theorem](https://doi.org/10.1112/S0025579300000644). Thus either $Q^{-1}\ll T^{1/(2+\rho)}$ or $Q^{-1}\ll X^{-1/(2+2\rho)}$ by (7). As $T\ge1/X$, the last term $1/(TQ_{\min})$ in (8) is $O_{\xi,\epsilon}(X^{1/2+\epsilon})$ by choosing $\rho$ sufficiently small.

Finally, put $m=\lfloor X\rfloor$. Cauchy's coefficient formula for $B_\xi(\xi z)/(1-z)$ at radius $r$ bounds its $m$th coefficient by a constant times
$$
       \int_{-\pi}^{\pi}
       \frac{|B_\xi(r\xi e^{i\theta})|}{X^{-1}+|\theta|}\,d\theta .
$$
Use (8) on the central arc of radius $1/X$ and on dyadically enlarged arcs up to $\pi$. This proves (6), even with two powers of the logarithm, and gives $O_{\xi,C,\epsilon}(X^{1/2+\epsilon})$ for the original twisted prefix at each fixed algebraic non-CM direction. For the $M$th roots of unity the only CM directions are the six units. At these six points $B(\xi w)=B(w)$ and $A_\xi=\mu$. The finite roots-of-unity filter proves (2).

The estimates evaluate complex correlations of the genuine derivatives with uniform control of the moving prime in (1). The first derivative of the principal local interpolation still requires its own valuation estimate; (1) and (2) alone do not decide the existence of infinitely many simple principal zeros.
