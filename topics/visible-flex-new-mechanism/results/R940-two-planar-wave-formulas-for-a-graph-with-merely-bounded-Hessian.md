# Two planar wave formulas for a shallow graph with merely bounded Hessian

**Proved.** On a planar disk let $f$ be a scalar function with Lipschitz gradient, $\operatorname{Lip}(Df)\le M$. We allow continuous dependence in $C^1$ on an interval. Write $u^2=u\otimes u$ for a covector and
$$
     G_f(p)=(Df+Dp)^2-Df^2,\qquad \mathcal EV=DV+DV^t .
$$
We use smooth scalar perturbations $p$, with $\|D^2p\|_\infty\le\delta$ for any prescribed $\delta>0$. All actual perturbations are continuous in time with all their spatial derivatives. The useful identity is
$$
                 G_f(p+q)=G_f(p)+G_{f+p}(q).                           \tag{1}
$$
Here are two formulas with wavelength $s$ small compared with the cell size $d$. Use nonnegative smooth envelopes $\chi_i\le1$ on squares at spacing $d$, supported in the open squares of half-side $d$, with $|D^j\chi_i|\le C_j d^{-j}$ through order three. Bounds can also be imposed using more general fixed multiples of $d$ and boundedly many colors of disjoint supports. Enlargements below have room in the original disk. Uniformity in the input applies to $p$ and the estimates on the **corrected tensors**. An affine summand of $f$ is free, absorbed by a symmetric derivative.

### A. All lines on good squares

Suppose on each indicated support
$$
                 |Df-L_i|\le\alpha d
$$
for a fixed-in-time affine vector field $L_i$ with symmetric linear part of norm $\le M$. The constant part can alternatively vary continuously in time. For a finite number of colors with disjoint supports within each color, one can use a *single* $p$ supported on this family and find $V$ supported there so that
$$
     s^{-2}\big(G_f(p)+\mathcal EV\big)
             \ \ge\ (a\sum_i\chi_i^2-\tau) I .                         \tag{2}
$$
Here $a>0$ can be fixed first, depending only on $M,\delta$ and the overlap and color bounds. For any sufficiently small $\tau>0$ take $s/d$ sufficiently small and then $\alpha$ sufficiently small. The loss is only on the union of the closed supporting squares with nontrivial envelopes at that time.

For detail use the **pure** slots of the [positive waves](./R940-positive-waves-even-at-double-compression-with-arbitrarily-small-Hessian-cost.md) in the common plane, starting with Hessian allowance $\delta/2$ and $h=s$. Use its scalar waves $p_i$ with shape $B=-DL_i$ (including prescribed reversals as signs of the wave), set $p=\sum p_i$ over all waves, and include $-\sum p_i L_i$ in $V$ with the corresponding cell index for each. Indeed this converts the term linear in each $p_i$ exactly to
$$
            2 p_i B + (Df-L_i)\otimes Dp_i+Dp_i\otimes(Df-L_i).
$$
The last two terms divided by $s^2$ have size at most $C\alpha d/s$. All pair corrections $-p_i\nabla p_j$, the doubled-phase correction and the cosine correction are planar vectors, included unchanged in $V$. The proof there through the pure pair estimates gives a positive constant times $\sum_i\chi_i^2$ before truncating the bands. Truncate with absolute loss below $\tau/3$ by the same geometric sums. Derivatives on the finitely many envelopes then cost $O(s/d)$, and the displayed affine errors can be made smaller than the remaining allowance. This proves (2) with $\|p\|_\infty\le C s^2$, $\|Dp\|_\infty\le C s$. No derivative of $L_i$ other than the assigned matrix is used. All estimates with unscaled derivatives of any finite order on $p$ hold for fixed scales and the corresponding envelope bounds.

### B. Every square, with the line chosen after the wave

For *one* envelope $\chi$, on a square as above, there exist a scalar $p$ supported on its support and $a'>0$ fixed before $\tau$, such that for **each** orthonormal pair $e_1,e_2$ there is a $V$ supported in the square of half-side $2d$ with
$$
 \begin{aligned}
 H&=s^{-2}\big(G_f(p)+\mathcal E V\big),\qquad |H|\le K,\\
 \left|e_j^t H e_j-a'\chi^2 m(e_j)^2\right|&\le\tau,\qquad j=1,2.       \tag{3}
 \end{aligned}
$$
Here $m(e)^2$ is either $|e|^2$ or $(n\cdot e)^2$ for a single prescribed fixed unit vector $n$. The former choice permits a freely chosen test line, the latter permits a directed gain. The constant $K$ can depend on $\tau,M,\delta$ and the envelope bounds but is independent of $s,d$ once $s/d$ is sufficiently small. We again have $|p|\le C s^2$, $|Dp|\le C s$. When the envelope vanishes identically as a function of space the construction is zero. The input $f$ may include all earlier waves of (1).

To prove this, rescale a square to $d=1$ and divide the scalar heights by $d^2$. Use the notation $s$ in these rescaled units. Smooth $Df$ at scale $s$ to obtain $L$. Thus $|Df-L|\le C M s$, $|DL|\le M$, $|D^2L|\le C M/s$. Include $-pL$ in $V$. The normalized tensor before the remaining correction is
$$
        s^{-2}\left((Dp)^2+(Df-L)\otimes Dp+Dp\otimes(Df-L)-2p\,DL\right).
                                                                         \tag{4}
$$
Use smooth cutoffs $\omega_k$ with $\sum\omega_k^2=1$ at spacing $Ds$, supported on squares with bounded overlap and derivative bounds $C_j(Ds)^{-j}$, where $D\ge1$. For a time label put
$$
 p=\sqrt{2a'}\,s^2\chi\sum_{k,\nu}
            \omega_k\cos(n_\nu\cdot x/s+\theta_{k,\nu}).
$$
Use a fixed orthonormal basis of phases, or just $n$, as appropriate. Use independent uniform phases on the four quarter turns. Between successive time labels interpolate two independent copies by cosine and sine of a quarter turn. Then $\|D^2p\|\le C\sqrt{a'}$ uniformly for $D\ge1$ and small $s$, so fix $a'>0$ accordingly. The expectation of (4) is $a'\chi^2\sum n_\nu^2+O(a'(s^2+D^{-2}))$ by independence, including during interpolation. Choose $D$ large.

The centered parts of (4), expanded in the two label weights, are bounded with Lipschitz bound $C/s$ in space by the displayed bounds on $L$ and the uniform Hessian bound. Apply the [short-line selection](./R940-short-line-cancellation-on-a-whole-movie-at-one-fixed-ratio-of-scales.md) to their components at tolerance a sufficiently small multiple of $\tau$. The planar version follows also by multiplying the planar fields by a smooth cutoff in the third variable equal to one at zero and supported in $[-s,s]$, with all sites in the plane. We obtain the same choice for all directions and the entire time interval. If $E$ is the normalized fluctuation, smooth it at a small fixed multiple of $s$ to within $\tau/8$ uniformly, writing the result as $\bar E$. Segment averages over length $\ell=L_*s$ are still at most $\tau/8$ in norm, with $L_*$ fixed. Add to $V$ the vector
$$
      \frac{s^2}{2}\sum_{j=1}^2 e_j\int_0^\ell
          (1-r/\ell)e_j^t\bar E(x+r e_j)e_j\,dr .
$$
On $e_j$ its normalized symmetric derivative is minus the smoothed fluctuation plus its segment average. Orthogonality removes the other summand. Its normalized first derivative is bounded by $C L_*$ uniformly. For small $s$ all needed supports fit within the indicated enlargement. Taking $s$ small for the expectation error as well proves (3). Scaling back uses $p=d^2p_{\rm scaled}$ and $V=d^3 V_{\rm scaled}$. Both formulas use fixed smoothing lengths in the chosen units, so uniform bounds for any fixed number of spatial derivatives of $p$ and the auxiliary $V$ follow at fixed scales, given bounds on $Df$ and the envelope derivatives. No time modulus appears in their spatial constants.
