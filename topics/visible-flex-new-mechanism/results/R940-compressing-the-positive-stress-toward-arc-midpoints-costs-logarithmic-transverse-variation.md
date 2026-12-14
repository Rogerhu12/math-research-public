# Compressing the positive stress toward arc midpoints costs logarithmic transverse variation

**Proved.** Take an exact pose as in the [pointwise release profile](./R940-the-sharp-pointwise-tube-release-profile-on-every-contact-arc-of-a-fixed-metric.md), with the chosen polynomial metric, radius $r>0$, and without antipodal contacts. Use arbitrary finite signed symmetric tangent stress $T$ in the pressure identity with $\lambda=0$. The only countability fact needed below is finiteness of arcs above each positive length. Set $P=\int\operatorname{tr}(dT)_+$, the positive spectral mass, and let $W$ be the maximum circular weight
$$
 w=\frac{\cos t}{\cos h}-1,\qquad -h<t<h
$$
on open arcs, using angular distance $t$ signed from the midpoint and half-length $h$. Take $W=0$ if there are no arcs. The [positive-mass price](./R940-the-positive-transverse-stress-pays-only-the-mean-circular-price-in-the-small-radius-limit.md) gives $F(1)\le W P$.

For $W>0$ put $D=W P-F(1)$. We give a transverse work estimate for **either sign** of stress on every arc. Select the finitely many arcs with $W_i=\sec h_i-1>W/2$, and write $p_i$ for their midpoints. Choose $R>0$ such that

* $R\le r/2$ and $R\le r\sqrt W$,
* the closed radius-$R$ balls about these midpoints are disjoint, each misses all other selected closed arcs, and each meets its own arc only where $w\ge W_i/2$.

Such a radius exists by disjointness of the open arcs even from other endpoints. For $L>0$ take $\rho=R e^{-L}$ and $\delta=\rho^2/(2r^2)$. Then the nuclear variation in the intervening shells satisfies
$$
    |T|_*\left(\bigcup_i\{\rho<|x-p_i|<R\}\right)
       \ \ge\ L\left[\frac78\left(P-\frac{D}{\delta}\right)
                                     -\frac{4+W}{W}D\right].                    \tag{1}
$$
In particular with $L=2(2+W)$ and
$$
          k=\frac{3/8}{\,7/(8\delta)+(4+W)/W\,}>0
$$
one has
$$
                   F(1)\le (W-k)P,\qquad
              F(1)\le\frac{W-k}{2+W-k}\|T\|_* .            \tag{2}
$$
The second inequality follows by using $2P=\|T\|_*-F(1)$ in the first inequality. The improvement is strict at any fixed pose, with no assumption on a sign for the longitudinal density. The shell estimate permits arbitrarily many shorter contacts crossing the shells.

## The budget off the selected centers

On the open arcs write $dT=\tau v\otimes v\,ds$ with unit tangent $v$ and arclength $s$. By the [row and normal calculation](./R940-a-pointwise-nonstretching-tube-release-at-arbitrarily-small-integrated-price.md),
$$
     F(1)=\sum_i\int_i w\tau\,ds,\qquad
             \int DV:dT=\int N\cdot V\,dH,\qquad
                    dH|_i=-\frac{\sigma_i}{r}\tau\,ds.                         \tag{3}
$$
The sum here and in the budget uses **all** nonsingleton fibers. The whole $H$ is carried on their open arcs. Indeed by the [separate measure identities](./R940-a-gap-above-the-most-negative-curvature-splits-the-two-focal-pressure-operators-into-finite-measures.md) it is carried on nonsingletons, and the remaining endpoints form a countable set of zero $|T|_*$ measure. Also $|H|\le |T|_*/r$.

Define $P_i=\int_i\tau_+\,ds$, $M_i=\int_i\tau_-\,ds$ using nonnegative parts. We have
$$
                            M_i\le(1+W_i)P_i.                                  \tag{4}
$$
To see this use [the arc equation](./R940-an-exact-price-on-genuine-contact-arcs-at-positive-radius.md) in angle, writing $p$ for the pressure density on this individual fiber. Since the nontrivial fibers are countable, we can take the actual restricted measures there rather than normalized conditionals. In the interior
$$
           p''+p=-r\tau,\qquad p\ge0,\qquad p(-h_i)=p(h_i)=0 .
$$
Integrating gives
$$
       P_i-M_i=p'(-h_i+)-p'(h_i-)-\int p\ge-\int p\ge-W_iP_i
$$
by the same signed Green formula on that fiber. This includes the case of zero pressure on a fiber, in which case $\tau=0$ there.

Let $P_{\rm off}$ be the positive spectral mass off the open arcs. The deficit has the decomposition
$$
                D= W P_{\rm off}+\sum_i D_i,\qquad
       D_i=\int_i\big((W-w)\tau_++w\tau_-\big)\,ds .                             \tag{5}
$$
On an arc the difference $W_i-w$ is $(1+W_i)|x-p_i|^2/(2r^2)$. Hence the total positive longitudinal mass **on the selected arcs within their own closed inner balls** is at least $P-D/\delta$ by $\delta\le W/2$.

## Ambient normal tests with logarithmic shells

Choose smooth nonincreasing radial cutoffs $\phi_i$ equal to one up to $\rho$ from $p_i$ and zero at and outside $R$. They can be chosen with
$$
                      |x-p_i|\,|D\phi_i|\le(1+o(1))/L
$$
by using a smoothed linear ramp on the logarithmic interval. Test (3) with the ambient field
$$
                          V=-\sum_{i\ {\rm selected}}\sigma_i N(p_i)\phi_i .
$$
By the rolling inequalities, $|N(x)-N(p_i)|\le |x-p_i|/r$. Thus $N(x)\cdot N(p_i)\ge7/8$ in each ball. The tangent projection of the constant direction there has norm at most $|x-p_i|/r$. Consequently
$$
            r\left|\int DV:dT\right|
             \le \frac{1+o(1)}{L}\,
                      |T|_*\left(\bigcup_i\{\rho<|x-p_i|<R\}\right).            \tag{6}
$$
On the right side of (3) multiplied by $r$, the selected positive mass contributes at least $(7/8)(P-D/\delta)$. The selected negative contribution can cost at most $\sum_{\rm selected}4D_i/W$ by the choice of $R$. The unselected fibers can cost at most
$$
 \sum_{\rm unselected}(P_i+M_i)\le\sum_{\rm unselected}(2+W/2)P_i
                        \le\sum_{\rm unselected}\frac{4+W}{W}D_i
$$
by (4)–(5) and disjointness of the test balls. These estimates in (6) give (1).

Finally dilation gives $\|T\|_*=2P+F(1)\le(2+W)P$. With the specified $L$ the right side of (1) divided by $L$ is at most $P/2$. Rearrangement gives $D\ge kP$, proving the two advertised estimates.

## Uniform strictness without an explicit separation radius

For any fixed $a>0$ on the polynomial comparison class with exact metric, exact lower chord bound and $a\le r\le .2987721$, there is also $\kappa(a)>0$ independent of the pose and radius such that
$$
             F(1)\le (1-\kappa(a))\,c(r)P ,                                    \tag{7}
$$
where $c(r)$ is the upper bound in [the full radius comparison](./R940-the-pressure-price-at-every-polynomial-tube-radius-and-two-integrated-bounds.md). This does not require a uniform choice of $R$ in (1). In fact if (7) failed, normalize $\|T\|_*=1$. By dilation $P=(1-F(1))/2$. Use the same translation, compactness and weak measure passage as in that comparison. The limiting radius is positive and the limiting pressure mass is positive because $c$ has positive minimum. The limiting positive spectral mass is at most the limit of $P$, by lower semicontinuity. Thus the limit would satisfy $F(1)\ge c(r)P>0$ (positivity of the limiting $P$ follows also from the arc bound). This is impossible by the strict inequality at the limiting pose and $W\le c(r)$. This proof applies verbatim to sequences with the two distance comparison errors tending to zero and with $r\|\lambda\|=o(\|T\|_*)$ on this fixed positive range, with a smaller uniform gap if necessary.
