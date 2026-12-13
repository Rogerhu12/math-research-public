# Continuously switchable full expansion on every graph of bounded Hessian

**Proved.** Use planar notation $G_f(p)=(Df+Dp)^2-Df^2$ and $\mathcal EV=DV+DV^t$ from the [two formulas](./R940-two-planar-wave-formulas-for-a-graph-with-merely-bounded-Hessian.md). Let $f$ be given on $B_6(0)$ in the plane, continuous in $C^1$ on a compact time interval, with $|Df|,\operatorname{Lip}(Df)\le M$. Fix $\delta>0$.

There are constants $a,\lambda,\alpha>0$ and an integer $J$ **before** prescribing the relative loss $\epsilon>0$. For every sufficiently small starting spacing $d_0$ (allowed to depend on $\epsilon$), use any one reference time. From that profile select a spacing $2^{-J}d_0\le d\le d_0$. Set $s=\lambda d$. On any closed time interval on which the gradients differ from the reference gradient by at most $\alpha d$, there is the following construction for **any** continuous switch $u(t)\in[0,1]$.

There are smooth planar $p,V$, scalar and vector respectively, supported in $B_4(0)$ and continuous in time with their spatial derivatives. They vanish when $u=0$, and
$$
 \begin{gathered}
  \|D^2p\|_\infty\le\delta,\quad \|Dp\|_\infty\le C s,\quad
                  \|p\|_\infty\le C s^2,\\
       G_f(p)+\mathcal EV
              \ \ge\ s^2\left(a(2u-1)_+\zeta(x)-\epsilon\right)I .     \tag{1}
 \end{gathered}
$$
Here $0\le\zeta\le1$ is fixed, equal to one on $B_{1/2}$ and zero outside $B_{3/5}$. At fixed scales all needed spatial $C^2$ bounds including those on $V$ are uniform. The construction on an interval can use a reference from outside the interval. In particular, after picking the reference we can allow additional changes within the indicated gradient tolerance. The independence of $J,\lambda$ from $\epsilon$ matters when combining many disks.

## Plan of the switch

Apply the [good-center theorem](./R940-a-good-scale-and-center-for-every-radius-without-a-curvature-modulus.md) at the reference time with fixed parameters chosen below. Use its center $z\in B_{1/10}$, the chosen square spacing $d$, and enlarged-square parameter $A=5$. A good square admits the affine input of formula A throughout the interval, by taking the goodness tolerance and $\alpha$ small enough relative to $\lambda$. The flags are fixed in time. For every radius $R\le1$ the number of bad centers in $B_R(z)$ times $d^2$ is at most $\xi R^2$.

We construct waves on a disk centered at $z$ of variable radius $r_*\le R\le1$. The radius will be one when $u\ge1/2$. In fact take it equal to one there, vary linearly down to $r_*$ on decreasing $u$ to $1/4$, and keep it at $r_*$ below that. At first construct the unattenuated waves on this disk throughout the interval. Only when $u<1/4$ multiply their **sum** by $4u$. The radius $r_*>0$ may depend on $\epsilon$ and is fixed before taking $d_0$ small.

Use $0<b<1/20$ and write $r=|x-z|$. Take a smooth nonincreasing radial envelope $w=w(r/R)$ equal to one up to $1-b$, zero from $1-b/2$ on. Use a second smooth switch $(P,Q)$ on the quarter unit circle equal to $(1,0)$ up to $1-3b$ and $(0,1)$ from $1-5b/2$ on. On a square lattice of spacing $d$ use nonnegative bumps $\chi_i$ supported in the open squares of half-side $d$, with $\sum\chi_i^2=1$ throughout the disk. One can normalize translates of a product bump positive on the closed square of half-side $.6d$. Use the finite part centered in $B_3(0)$.

## Waves at this radius

On good squares use formula A simultaneously, with envelopes $\chi_i P$ and wavelength $s$. The shape data are fixed affine approximations to the reference gradient. Reserve half the Hessian allowance for this step. Its error after dividing by $s^2$ is at most $\tau$ on the union of contributing squares, all where $w=1$ for small $d_0/r_*$. Its guaranteed scalar gain is $a_1\sum_{\rm good}\chi_i^2 P^2$.

For the remaining waves put $q_i=Q$ on good squares and $q_i=1$ on bad ones. On $0<w\le1$ use a smooth partition $\sum_{j\ge0}\beta_j(w)^2=1$ with $\beta_j$ supported where $2^{-j-1}<w<2^{-j+1}$, by translates in $-\log_2 w$ as in the positive-wave construction. Truncate at $j=N$. On each square and each retained band use formula B, isotropic choice, with wavelength $s_j=2^{-j}s$ and envelope
$$
                          \chi_i q_i\, 2^j w\beta_j(w)/2 .
$$
Run these finitely many operations successively, using the current scalar profile as input. Their $G$ tensors then add exactly by the telescoping identity. In their separate tests one may use a different line on each square and band. The bound on $|Df|$ and the Lipschitz constant needed in formula B may be taken as $M+2\delta+1$ for small $d_0$.

Here are uniformity details. Once $b,N,r_*$ have been specified, take $d_0$ so small that each enlarged square of half-side $2d$ meeting a retained envelope has $w$ comparable throughout to $2^{-j}$, say within factors four. On that square, in $d$ units all derivatives of the radial factors through order three can be made bounded by absolute constants, as they are smooth fixed functions at radii at least $r_*$. This applies also to $P,Q$. The number of enlarged contributing squares and bands at a point is therefore bounded by an absolute $H$, independent of $N,b,r_*$. Use allowance $\delta/(2H)$ in each B operation. The earlier profile bound now follows by induction and the scaled first derivative bounds. Bounds on the sum of the scalar waves and their gradients follow from the same overlap. Even if a square is inactive at some time its formula can be used on the whole interval. Formula B gives norm bound $K$ and error $\tau$ in units of $s_j^2$, after the line-dependent symmetric derivative. Its scalar gain in units of $s^2$ is
$$
                  \frac{a_2}{4}\chi_i^2 q_i^2 w^2\beta_j(w)^2 .
$$
All constants $a_1,a_2>0$ can be fixed before $\tau$. Take $a_0=\min(a_1,a_2/4)$. Without truncation the sum of the scalar gains dominates $a_0 w^2$, since $P$ vanishes when $w<1$. The lost terms have total bounded by $C4^{-N}$. The scaled $\tau$ errors are at most $C\tau w^2$ by the overlap and comparability. Take $\tau$ small enough to cost at most $a_0 w^2/8$, then fix $K$ and take $\lambda$ sufficiently small for both formulas. This choice uses only the uniform envelope bounds just specified.

## Testing by an arbitrary positive stress

For this paragraph take $T$ a positive semidefinite stress divergence free in $B_4(0)$, on the closed disk, $\mu=\operatorname{tr}T$ and $m=\int w^2\,d\mu$. All the auxiliary symmetric derivatives just used have zero pairing with it. The unattenuated sum of scalar waves is denoted by $p_0$. We prove
$$
           s^{-2}\int G_f(p_0):dT
              \ge \tfrac12 a_0 m-C4^{-N}\mu(\overline B_4).              \tag{2}
$$

First take the B terms at centers of radius at most $(1-7b/2)R$. Nonzero envelopes here are confined to bad squares, with $w=1$ and only the band at zero. Their enlarged squares are inside $B_{(1-2b)R}(z)$ with bounded multiplicity. For each take the greater eigenline of the integrated stress on its enlarged square. By (1) of the [stress estimates](./R940-planar-positive-stresses-in-bad-squares-and-at-the-edge-of-a-moving-disk.md) the sum of the lesser eigenvalues is at most $C_b\sqrt{\xi}\,m$. The last estimate in that proof and Cauchy–Schwarz therefore bound the loss beyond the stated $\tau$ errors by $C(K+1)C_b'\xi^{1/4}m$.

For all other B operations, their enlarged squares are in $(1-4b)R<r<R$. Take the line perpendicular to the radius to the center of the square. It differs from the local circle tangent by $O(d/r_*)$. For a positive matrix of trace one, replacing its evaluation against a bounded tensor by the evaluation on this line costs at most $C(K+1)$ times the square root of the radial component plus $C(K+1)d/r_*$, by the determinant inequality for the off-diagonal entry. Apply this to $dT/d\mu$. After restoring the factors $4^{-j}$, the sum is bounded using overlap by
$$
 C(K+1)\left[
     m^{1/2}\left(\int_{(1-4b)R<r<R} w^2 n^t\,dT\,n\right)^{1/2}
              +(d/r_*)m\right],
$$
where $n$ denotes the radial vector. By (2) of the stress estimates this is at most $C'(K+1)(\sqrt b+d/r_*)m$. Choose $b$ small, then $\xi$ small, then require $d_0/r_*$ small enough so the two losses together are below $a_0 m/4$. These choices and the affine tolerance fix $J$ in the good-center theorem, independently of $N,r_*,\epsilon$. This proves (2).

## Terminating the switch and removing the stress

Choose $N$ large enough that the absolute loss in (2) is at most $\epsilon\mu(\overline B_4)/8$. At radius one, $w=1$ on the support of $\zeta$. Up to the start of attenuation, (2) suffices for the integrated version of (1), with $a=a_0/4$. During attenuation, using any auxiliary pairs from B, the whole normalized tensor of the unattenuated sum after auxiliary symmetric derivatives is bounded by a fixed constant on $B_{2r_*}(z)$ and zero outside. This uses also the bounded corrected tensor in A, immediate from its finite formulas. For $\sigma=4u\le1$,
$$
         G_f(\sigma p_0)=\sigma G_f(p_0)-\sigma(1-\sigma)(Dp_0)^2.
$$
The last term divided by $s^2$ is bounded there too. By (3) of the stress estimates the resulting absolute integrated lower loss is at most $C r_*\mu(\overline B_4)$. Take $r_*$ small enough for this to be below $\epsilon\mu(\overline B_4)/8$, and finally $d_0$ sufficiently small for all the preceding bounds. This establishes the required stress inequality with $\epsilon/8$ throughout.

Apply the separation assertion of the stress estimates to the actual $p$ and subtract the target scalar matrix first. It gives a smooth compactly supported vector $V$ with loss below $\epsilon s^2/2$ at each fixed time. For uniformity, the family of input matrices $G_f(p)-a s^2(2u-1)_+\zeta I$ at fixed scales is precompact in the uniform norm by the gradient and Hessian bounds. Its closure satisfies the same stress tests. Thus finitely many vector choices suffice by strict inequalities with the final tolerance. Use convex combinations via a continuous partition on this compact set, including the zero vector on a neighborhood of the zero matrix and excluding that matrix from all other neighborhoods. This gives the asserted continuity and uniform bounds and makes $V=0$ when $u=0$. All supports are interior, and the losses outside $B_4$ are zero. This proves (1).
