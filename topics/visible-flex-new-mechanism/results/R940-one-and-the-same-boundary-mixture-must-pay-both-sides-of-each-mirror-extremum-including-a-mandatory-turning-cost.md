# Recover the horizontal translation at the actual extremizing latitude

Keep the positive disk and [mirror notation](R940-the-unit-height-section-of-the-rotation-hull-controls-both-horizontal-spans-and-the-entire-mirror-defect.md). Let $e$ be the chosen horizontal axial direction, $d=e_3\times e$. Write $x=x(Z)$ for the coordinate on this mirror, $x(Z_0)=a$, and $w=\omega\cdot e$, $t=(X_\phi-\omega\times X)\cdot d$. Set $D=C-x$, $B=\sigma(a-C_0)>0$ with $\sigma=\pm1$, $F=\sigma f$ and $M=\max F$. If $H\le H_+$ and
$$
 \frac{B}{H_+-Z_0}>\max(0,F(v_0)),
$$
then the maximum is interior because $F(\infty)=0$, $D_Z=f$, $D(H)=0$. At any global maximizer $Z_*$, the *joint* data are
$$
 \omega_3=1,\quad M=-\sigma w,\qquad \tau=\sigma t=\sigma D(Z_*)-Z_*M .
$$
Indeed $X_\phi=C d$ on this radius, $t=C-x\omega_3+Zw$. Integrating $D_Z$ on both sides gives the exact identities
$$
 \begin{split}
 -\tau-Z_0 M-B&=\int_{Z_0}^{Z_*}(M-F)\,dZ,\\
 \tau+H M&=\int_{Z_*}^{H}(M-F)\,dZ .
 \end{split} \tag{1}
$$

The [six-dimensional hull](R940-the-six-simultaneous-angular-and-translational-coordinates-of-an-infinitesimal-bending-share-one-boundary-convex-combination.md) implies that $(1,M,\tau)$ must lie in the convex hull of the **same triples** $(\omega_3,-\sigma w,\sigma t)$ on the full mouth. One may sharpen the set to the half-mouth on the side of $e$ together with $(z,0,0)$ for $z$ in the full mouth vertical rotation range: on the dividing mirror $w=t=0$. No choice of boundary weights depending on which row is being checked is allowed.

## Linear inequalities with positive physical cost

Assume $-1<q<1$ and the focal radius is at least $r$. Along these positive radii $-1\le C'\le q$. If $\sigma=1$ then $F\le q\sec\beta+\tan\beta$ is bounded above by a strictly increasing function. If $\sigma=-1$ the upper bound is $\sec\beta-\tan\beta$, strictly decreasing. At $\beta_*$ the relevant bound is at least $M$. Therefore the positive part of $M$ minus that bound is on the entry side in the first case and the polar side in the second. Using $dZ\ge r\cos\beta\,d\beta$, for **every** $\beta_0\le u\le\pi/2$ we obtain:
$$
\begin{array}{ll}
 \sigma=+1:&-\tau-Z_0 M-B\ \ge
 r[M(\sin u-\sin\beta_0)+\cos u-\cos\beta_0-q(u-\beta_0)],\\
 \sigma=-1:&\tau+H_+ M\ \ge
 r[M(1-\sin u)-(\pi/2-u)+\cos u].
\end{array}
$$
Indeed each right side integrates the corresponding affine integrand *without* its positive part over the initial or final interval. Taking both nonnegative inequalities from (1) as well, this is a convex feasibility problem on the actual boundary triples. It is enough to use a single $u$ to disprove feasibility; satisfying a finite selection is not sufficient to realize an immersion. Optimizing over $u$ recovers the exact integrals of the positive parts. The first bound uses the location $Z_0$ of the given mouth, not the distance to a hypothetical pole. The second continues to hold with any allowed upper polar height $H_+$.

If the assumption forcing an interior extremum is not satisfied, one must test the initial and terminal cases as well. Nothing excludes additional sign changes of curvature in a different filling. The application here is to the branch that initially stays positive all the way to the pole.

### Include the endpoint alternative

Let $L_1(m)$ be the maximum of zero and the entry lower bounds in the table (zero if $\sigma=-1$), and $L_2(m)$ the analogous pole lower bound (zero if $\sigma=1$). For arbitrary $B>0$ take the greater of the two available budgets:
$$
 \begin{split}
  &F(v_0)(H_+-Z_0)-L_2(F(v_0)) \quad\text{if }F(v_0)>0,\\
  &\max[-\tau-Z_0 M-L_1(M)]\quad
   \text{subject to the triple hull},\quad M\ge0,\quad
          \tau+H_+M\ge L_2(M).
 \end{split}
$$
For a maximum at entry the first line is necessary by the same integration from the entry to the pole; no unit-height slice is then assumed. A polar maximum is impossible since $B>0$. For finitely many cuts the second line is a linear program after adding one budget variable.
