# A linear logarithmic profile at all but boundedly many dyadic scales

Let $-D$ be the discriminant of a single actual quadratic rotation field of the original curve, with enhanced product $P$ of [the fixed-power bound](R2119-a-fixed-power-below-three-eighths-for-every-actual-enhanced-product.md). Write
$$
  \theta_D=\log_D P,\quad Y=\log D,\quad
  F_D(z)=\frac{L(1+z/Y,\chi)}{L(1+1/Y,\chi)},\quad
  U_R(z)=R^{-1}\log|F_D(Rz)|,
$$
with $\chi$ the quadratic character of the field.

**Theorem (proved).** Fix $\xi>0$. There is a constant $c_\xi>0$ with the following property. Suppose $\theta_D\ge1/4+\xi$ and $D$ is sufficiently large. For each $\epsilon>0$ and each fixed $B\ge2$, at all but $O_{\xi,\epsilon,B}(1)$ of the scales
$$
                         R=2^j,\qquad 1\le R\le Y/8
$$
there exists a number
$$
              2\theta_D-\tfrac12+c_\xi\le b_R\le\tfrac14           \tag{1}
$$
such that both of the following hold.

* In plane Lebesgue measure on the disk $|z|\le B$ one has
$$
            \big\|U_R(z)-b_R(-\Re z)_+\big\|_{L^1}<\epsilon .      \tag{2}
$$
* Uniformly for $-B\le s<t\le B$, the count, with multiplicities, of zeros of $L(s',\chi)$ satisfying
$$
      sR/Y<\Im\rho\le tR/Y,\qquad 0<1-\Re\rho<\epsilon R/Y
$$
divided by $R$ differs from $b_R(t-s)/(2\pi)$ by less than $\epsilon$.

Thus on these scales a whole region just to the left of the line of absolute convergence must exhibit large values, with a coefficient strictly exceeding the length of the forbidden interval of prime exponents. This complements [the lower count at every scale](R2119-many-nonreal-zeros-at-every-scale-above-the-enhanced-quarter-power.md) by giving the normalization and the distribution in height. The proof uses the ordinary Burgess exponent for the upper endpoint. Along sequences with fixed limiting factor data of [the common dilation theorem](R2119-a-common-burgess-dilation-and-the-total-mass-of-large-discriminant-factors.md), this upper endpoint can be replaced by $b_*$ of that theorem.

## 1. Selecting a scale without interior zeros of positive density

First consider an arbitrary sequence with $D\to\infty$, $\theta_D\to\theta\ge1/4+\xi$ and scales $R\to\infty$, $R/Y\to0$, satisfying
$$
 \frac1R\#\{\rho:\ z_\rho=(\rho-1)Y/R\in Q\}\to0                  \tag{3}
$$
for each compact subset $Q$ of the **open** left half-plane.

If unboundedly many dyadic scales violate the conclusion with any fixed constants in the statement, one can choose such a sequence of violating scales. Indeed the completed Dirichlet logarithmic derivative at $1+1/Y$ gives
$$
           \sum_\rho\frac{1-\Re\rho+1/Y}{|1+1/Y-\rho|^2}
                               \ll Y,                             \tag{4}
$$
over nontrivial zeros. This follows by taking real parts in the Hadamard product and using the functional equation to cancel the constant against the real parts of the convergence terms. Equivalently pair the factors at $\rho$ and $1-\rho$ in the product about the centre, using the even completed function. The conductor and gamma terms cost $O(Y)$ and $|L'/L|\le-\zeta'/\zeta$ there.

For fixed large $m$ restrict to $m\le R\le Y/(10m)$. In $Q_m=\{|z|\le m,\ \Re z\le-1/m\}$ each counted zero costs $\gg_m Y/R$ in (4) and can occur at only $O_m(1)$ dyadic scales. Hence all but $O_m(1)$ of the scales satisfy (3) with $Q_m$ and upper bound $1/m$ in place of the limit. Choose violating scales with $m$ tending slowly to infinity. Passage to a subsequence gives $\theta$ by the fixed-power bound.

## 2. The logarithm at the selected scales

For each $d>1/4$, the polynomial bound (4) of the lower count theorem can be sharpened to
$$
          |F_D(z)|\ll_d(2+|z|)^{A_d}\exp(d(-\Re z)_+)
                              \qquad(\Re z\ge-\delta_d Y)           \tag{5}
$$
for some $\delta_d>0$. Indeed choose $1/4<d'<\min(d,1)$. By Burgess, initial character sums save a fixed power $D^{-c}$ relative to length for lengths $\ge D^{d'}$, as in [the positive convolution theorem, §1](R2119-a-strictly-shorter-interval-of-split-primes-from-positive-logarithmic-convolution.md). On the line $\Re z=-\delta_d Y$, sum trivially through $D^{d'}$, then use partial summation through $D^2$ and periodicity thereafter. With $2\delta_d<c$ and $\delta_d<1/4$ this bounds the unnormalized function by $O_d((2+|z|)D^{d'\delta_d})$. The normalization costs at most $O(Y)$. Apply the same strip maximum argument as in the lower count theorem, multiplying by $\exp(d(z-1))/(2-z)^{A_d}$ in the strip ending at $\Re z=1$. The spare exponential absorbs $Y$. The same proof along a fixed factor sequence works for every $d>b_*$ by §4 of the common dilation theorem.

By (3) of the lower count theorem $U_R\to0$ locally uniformly in the open right half-plane. By (5) and compactness, pass to an $L^1_{\rm loc}$ limit $u$ subharmonic in the entire plane. Here and below one can use T.-C. Dinh and N. Sibony, [*Introduction to the theory of currents* (2005), Theorems 2.4.8–9](https://people.math.harvard.edu/~demarco/Math274/DinhSibony_Introduction.pdf#page=28). The distributional Laplacians are $2\pi R^{-1}\sum_\rho\delta_{z_\rho}$ on compact sets for large indices. Thus $u$ is harmonic on the open left half-plane by (3), zero in the open right half-plane and bounded above by $\tfrac14(-\Re z)_+$ everywhere by (5) and sub-mean. On the imaginary axis it is zero by upper semicontinuity.

In fact
$$
                            u(z)=b(-\Re z)_+,\qquad 0\le b\le1/4.   \tag{6}
$$
To check the boundary regularity, set $h(z)=\tfrac14(-\Re z)_+-u(z)\ge0$. By sub-mean at $iy$, the integral of $h$ over the disk of radius $2x$ about $iy$ is $O(x^3)$ for all $x>0$. By the mean value identity on the disk of radius $x/2$ about $-x+iy$, $h(-x+iy)=O(x)$. Consequently the harmonic restriction of $u$ on the left is continuous up to the boundary with zero values. Its odd reflection is harmonic with at most linear growth, hence linear. The slope has the indicated sign by sub-mean at zero. The improved version of (5) gives $b\le b_*$ under the corresponding assumptions.

It follows that the measures $R^{-1}\sum_\rho\delta_{z_\rho}$ tend vaguely to $(b/2\pi)$ times Lebesgue measure on the imaginary axis. The desired rectangular counts follow by taking a strip $-\epsilon<\Re z<1$ since there are no zeros at or to the right of zero. The convergence in both height endpoints is uniform by subdivision and absence of atoms in the limiting height measure.

## 3. A strict lower bound for the slope

Pass to a locally uniform limit $F_D\to F$ as in §1 of the lower count theorem. By its application to the enhanced products $F(0)>0$. The inverse Fourier transform $f$ of $F(ix)$ is supported on $[0,b]$. Indeed apply the Gaussian contour proof in §3 there. On compact subsets in the scaled variable $z$, Hartogs' lemma and (6) give $U_R(z)\le b(-\Re z)_++o(1)$ uniformly. Take $k=R$. For the inverse transform at $t\ge b+d$ move the segment $[-iR,iR]$ to the left by $eR$, where $0<e<\min(d/2,1/2)$. On the shifted segment the integrand has log modulus at most $(-de+e^2+o(1))R$, and on the joining segments at most $(-1+e^2+o(1))R$. For $t\le-d$ shift right instead. The original tails are exponentially small by (4) there. Let $d$ decrease to zero. This proves the support bound.

Consider the positive logarithmic measures
$$
     \mu_D=\frac1{Y L(1,\chi)}\sum_n\frac{(1*\chi)(n)}n
                       \delta_{\log n/Y},\qquad
     \nu_D=\frac1Y\sum_n\frac{\Lambda(n)(1+\chi(n))}n
                       \delta_{\log n/Y}.
$$
For each real $s>0$ the Laplace transform of the first tends to
$$
                       \frac{F(s)}{s F(0)}
$$
by the simple pole of zeta. Hence they have locally bounded masses and we may pass to vague limits $\mu,\psi(t)\,dt$, with $0\le\psi\le2$. The transform passes to $\mu$ by the bound at $s/2$. Thus the distributional derivative of $\mu$ is $f/F(0)$ by uniqueness of Laplace transforms, as $f$ is compactly supported. We conclude that $\mu$ is constant Lebesgue density beyond $b$, with that constant equal to one by the residue at $s=0$.

As in the positive convolution theorem we have
$$
         t\mu=\mu*(\psi\,dt),\qquad
                     \psi=0\quad\text{on }(1/2,2\theta).           \tag{7}
$$
For the gap use §8 of [the common-value theorem](R2119-the-sharp-quarter-power-bound-for-the-entire-common-ideal-fibre.md) on every compact subinterval, deleting prime powers and ramified primes as in the lower count theorem. If $b=0$, then $\mu=m\delta_0+dt$ and the identity gives $\psi=1$ for $m=0$ or $\psi=1-\exp(-t/m)$ for $m>0$, impossible. If $0<b\le2\theta-1/2$, rescale time by $b$ and divide the pushed measure by $b$, so that the constant tail starts at one. The prime density becomes $\psi(bt)$ and vanishes throughout $(1/(2b),1/(2b)+1)$. This contradicts [the two-end argument of the positive convolution theorem, §2](R2119-a-strictly-shorter-interval-of-split-primes-from-positive-logarithmic-convolution.md), since $1/(2b)>1$. Hence necessarily
$$
                         b>2\theta-1/2 .
$$

This strict inequality has a uniform positive margin for all limits with $\theta\ge1/4+\xi$. Otherwise select a diagonal sequence approximating the successive slopes and exponents to within $1/m$, requiring $m\le R\le Y/(10m)$, $D\ge m$, the bound $1/m$ for (3) on $Q_m$, and $L^1$ error at most $1/m$ in (6) on the disk of radius $m$. A subsequential limit in this same argument would have equality. Take $c_\xi$ smaller than half the resulting margin. Now a sequence of violating scales selected in §1 must satisfy the conclusion eventually with $b_R=b$ from (6), a contradiction. This proves both versions of the theorem.
