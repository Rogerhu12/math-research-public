# R2686. Verified phase nodes for positive rational time interpolation

**Verified time reduction for the R2682 motion.** For each of the three denominator fits and either physical interval, use the nodes in the corresponding attached phase record. There are two rules per fit. In the first test, a whole-sphere metric bound of $.68$ ppm at every node implies a bound below one ppm over the entire interval. In the second, a node bound of $.0066$ ppb implies a bound below $.01$ ppb over the entire interval. The material metric and exact R2151 background at the nodes are those of R2682. These are sufficient conditions. They do not presume that the fine accuracy is achieved by this particular spatial mesh.

Interval|Rule|R2618 degree $d$|Numerator degree $n$|Number of clocks
---:|---|---:|---:|---:
8|Coarse|23|56|113
8|Fine|28|88|177
13|Coarse|17|50|101
13|Fine|21|74|149

**A posteriori phase proof.** Let $h=16$, $u=(1-\cos\theta)/2$, and $D$ be the R2682 denominator. With real binary64 coefficients $b_j$ form $q(z)=\sum_{j=0}^h b_jz^j$. The preliminary polynomial root computation is used only to propose these numbers. Set $\widehat D=|q(\exp(i\theta))|^2$. To prove $q$ zero-free on the closed disk, successively replace a degree-at-most-$l$ real polynomial $p$ by
$$
 p-(p_l/p_0)z^l p(1/z),\qquad |p_l|<p_0.
$$
Drop the zero leading term. Each check uses directed balls. Boundary zeros would persist, so induction from the nonzero constant excludes them. On the circle the subtracted term is strictly smaller in modulus, giving the same interior zero count by Rouché. Also $q(1)>0$.

Subtract from the R2682 cosine coefficients of $D$ the autocorrelations $(2-\delta_{j0})\sum_i b_i b_{i+j}$. The sum of absolute differences is below $1.1\cdot10^{-11}$ on every fit and less than $10^{-7}\min D$. In particular $|\widehat D/D-1|<10^{-7}$. For $\widehat D^2$ the R2558 phase is
$$
 \phi(\theta)=n\theta-4\arg q(e^{i\theta}).
$$
It increases strictly from zero to $n\pi$, as $n>2h$. At each proposed node $\theta_j=\pi\tau_j$, with $\tau_j$ the exact stored binary64, enclose
$$
 e^{i(n\theta_j-j\pi/2)}\overline{q(e^{i\theta_j})}^{\,4}.
$$
Its real part is positive and the absolute imaginary part is less than $10^{-6}$ times the real part. The ordered nodes include both exact endpoints. Therefore $\phi(\theta_j)=j\pi/2+\epsilon_j$ with $|\epsilon_j|<10^{-6}$, initially modulo $2\pi$. Indeed any multiple of $2\pi$ added to a successive difference must be nonnegative by monotonicity. They sum to zero by the exact total phase. Thus the maximal distance to a node is at most $\pi/4+10^{-6}$ in phase. Applying R2558 to a numerator of degree at most $n$ over $\widehat D^2$ and changing denominators at the nodes and over the interval gives the uniform factor
$$
 \sec(\pi/4+10^{-6})\left(\frac{1+10^{-7}}{1-10^{-7}}\right)^2<1.415
$$
for that numerator over $D^2$. The same holds for vector norms by projection.

**Passage to the physical metric.** Fix a unit material direction. In the notation of R2618 let $A$ be the original R2151 derivative and $B$ that of the R2682 displacement. Then $B=U/D$ with $\deg U\le h+1$ because of the linear secant. The coarse node hypothesis implies $|B|<2.03$ there. Apply the factor just proved to $UD/D^2$ to get $|B|<3$ everywhere. Subtract the original drift and replace $A$ by $A_9$ in the cross term, as in R2618. The numerator now has degree at most $d+1+2h$ and the cost of the two changes together is below $.01371$ ppm. Consequently the continuum price is below $1.415(.68+.01371)+.01371<1$ ppm. For the fine rule use $|A_{13}+B|^2-1$ directly, with numerator degree at most $2(d+h)$. The replacement at nodes costs less than $.201\cdot10^{-12}$, and the resulting uniform bound is below $9.63\cdot10^{-12}$. This also bounds $|A_{13}+B|$ by $\sqrt{1+9.63\cdot10^{-12}}$, so the return to the true $A$ costs less than $.201\cdot10^{-12}$ as well.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/808e38215f4d0da6777d7f7a4e24b18fd297afc5/.github/workflows/larger-6b811939-verified-positive-rational-position-grids-on-both-high-intervals.yml) · [Public run 48966373874](https://github.com/Rogerhu12/math-research-public/actions/runs/48966373874), 320-bit arithmetic. Inputs and exact output hashes are in [R2682](R2682-positive-common-denominators-on-the-two-hard-physical-intervals.md). For each interval in order, the following rows give fit index, rule (0 coarse, 1 fine), $h,d,n,2n$, lower and upper bounds for $D$, sum of coefficient errors and largest sampled interior cardinal mass. The last four numbers are printed to binary64. The argument uses the outward inequalities above.

```
[1, 0, 16, 23, 56, 112, 0.04321830708586792, 4.041249684958093, 6.61493147346636e-14, 20.376921188277347]
[1, 1, 16, 28, 88, 176, 0.04321830708586792, 4.041249684958093, 6.61493147346636e-14, 20.500383375198062]
[2, 0, 16, 23, 56, 112, 0.0019616911860044412, 4.072015247249997, 5.4902369066032247e-14, 22.103001427355245]
[2, 1, 16, 28, 88, 176, 0.0019616911860044412, 4.072015247249997, 5.4902369066032247e-14, 22.25232328173123]
[3, 0, 16, 23, 56, 112, 0.0019603983431616887, 4.209369837671127, 2.0339618524935784e-14, 24.392092557033937]
[3, 1, 16, 28, 88, 176, 0.0019603983431616887, 4.209369837671127, 2.0339618524935784e-14, 24.510503389543985]
[1, 0, 16, 17, 50, 100, 0.001969421981228835, 3.25067782203617, 8.431724905113189e-14, 4.506965491164479]
[1, 1, 16, 21, 74, 148, 0.001969421981228835, 3.25067782203617, 8.431724905113189e-14, 4.507303825769568]
[2, 0, 16, 17, 50, 100, 0.001968551701278922, 3.343138361027372, 3.0913669735077566e-13, 4.092486297343323]
[2, 1, 16, 21, 74, 148, 0.001968551701278922, 3.343138361027372, 3.0913669735077566e-13, 4.161506342649002]
[3, 0, 16, 17, 50, 100, 0.001969208456231683, 3.2733632077281576, 1.0640409098405967e-11, 3.9446536089238142]
[3, 1, 16, 21, 74, 148, 0.001969208456231683, 3.2733632077281576, 1.0640409098405967e-11, 4.017066514999853]
```
