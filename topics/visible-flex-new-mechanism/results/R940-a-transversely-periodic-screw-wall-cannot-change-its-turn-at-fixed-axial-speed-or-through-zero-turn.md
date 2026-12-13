# A transversely periodic screw wall cannot change its turn at fixed axial speed or through zero turn

**Proved.** A single Bour surface continued around a complete transverse period has a restriction relevant to the [two rotating end caps](R940-smooth-rotating-end-caps-with-connected-flat-entrances-and-full-reach.md). Permit an arbitrary fixed shear in the material period. Suppose that the same longitudinal material vector field generates a Euclidean screw motion at each time. Require its axial speed to be nonzero.

* If the axial speed is fixed and the motion has nonzero angular speed at even one time, the entire marked wall is rigid. This includes cross sections that meet the axis and does not assume radial monotonicity, convexity or nonzero winding about the axis.
* A single transverse material section whose axial heights are preserved up to adding a constant already fixes the axial speed. It suffices that the axial derivative along the section be fixed at one extremum of the norm of the longitudinal generator. The section can be a single material rim lying in a plane perpendicular to the screw axis at every time.
* Even when the axial speed is allowed to vary freely, the angular speed cannot pass through zero in a nontrivial family of screws. A time with zero angular speed forces zero angular speed throughout. The resulting generalized cylinders may still bend.

The statements allow the axes and reference planes to move continuously in the ambient space. They apply to an open wall carrying the transverse period, without requiring that either cap has already been filled. They do not apply to [separately controlled axial cells](R940-the-two-twisting-caps-are-joined-by-a-whole-strip-of-fixed-metric-with-independently-turning-stations-and-parallel-saddle-bands.md) with no common screw generator.

## 1. Coordinates and the two periods

After changes of ambient frame take the axis to be the $y$ axis. Write $Q_\theta$ for rotation in the perpendicular plane and let $J$ denote its infinitesimal quarter turn. In material coordinates $(u,s)$ assume
$$
       g=du^2+j(u)^2ds^2,\quad j>0,\qquad
       (u,s)\sim(u+P,s+D),\quad j(u+P)=j(u).
$$
Here $D$ is any real number, including zero. The maps are
$$
              X(u,s)=\big(Q_{\Omega s} q(u),\,z(u)+h s\big),                \tag{1}
$$
where $h>0$ by choosing the axis direction. Quantities $q,z,\Omega,h$ may depend continuously on time, with the profiles continuous at least in $C^1$. For a zero angular speed it is enough that the generator is a translation, so the location of the axis is irrelevant. Only the portion between two end curves need be embedded. The formula can be used on the cover to express periodicity. We require a full transverse section and a regular immersion with the given metric.

The orthogonal coordinates involve no restriction on the fixed shear. For a metric $E(v)dv^2+2F(v)dv\,dt+G(v)dt^2$ in periodic transverse coordinates, take $ds=dt+(F/G)dv$ and $du=\sqrt{E-F^2/G}\,dv$. This adds a fixed constant to the axial shift over the period. The material generator remains the same.

The metric and period equations are
$$
 \begin{split}
       h^2+\Omega^2|q|^2&=j^2,\qquad
       \Omega\,q'\cdot Jq+h z'=0,\qquad |q'|^2+(z')^2=1,\\
       q(u+P)&=Q_{-\Omega D}q(u),\qquad z(u+P)=z(u)-hD .
 \end{split}                                                               \tag{2}
$$
When $\Omega\ne0$ and $\rho=|q|>0$, write $q=\rho(\cos\varphi,\sin\varphi)$ and $\psi=\varphi-\Omega z/h$. Then
$$
 \begin{split}
          \rho&=\sqrt{j^2-h^2}/|\Omega|,\qquad
          \rho^2\varphi'=-h z'/\Omega,\\
          (z')^2&=\frac{j^2-h^2}{j^2}(1-\rho'^2),\\
          \psi'&=-\frac{j^2}{\Omega h\rho^2}z',\qquad
          |\psi'|=\frac{|\Omega|j}{h\sqrt{j^2-h^2}}\sqrt{1-\rho'^2}.
 \end{split}                                                               \tag{3}
$$
In particular, if $\rho>0$ everywhere the two periods give $\int_0^P\psi'\,du=2\pi m$ for an integer $m$, despite the shear.

## 2. A zero turn cannot be crossed

At a time with $\Omega=0$, (2) gives $j=h$ constant, $z'=0$ and $D=0$. At any time with $\Omega\ne0$ the same constant $j$ forces $\rho$ constant. It must be positive, since $q\equiv0$ would violate immersion. Consequently $z'$ is continuous of constant nonzero magnitude by (3). This contradicts $z(u+P)=z(u)$. This argument uses no fixed value of $h$ across times.

## 3. Fixed axial speed

Assume $h$ fixed and $\Omega\ne0$ throughout a connected interval. If $j=h$ at $u_*$ then $q(u_*)=0$, so $z'(u_*)=0$ and $|q'(u_*)|=1$ by (2). Thus
$$
                \lim_{u\to u_*}\frac{j(u)^2-h^2}{(u-u_*)^2}
                                      =\Omega^2 .
$$
This fixes the magnitude, and continuity fixes the sign. Every such zero is isolated.

Otherwise $j>h$ throughout. Put $B=\sqrt{j^2-h^2}$. The inequality $\rho'^2\le1$ gives
$$
                              |\Omega|\ge\max |B'|.
$$
Above this threshold $\psi'$ never vanishes. The integer period condition therefore forces
$$
              2\pi |m|=
              \int_0^P\frac{j}{hB}
                      \sqrt{\Omega^2-(B')^2}\,du .                          \tag{4}
$$
The right side is strictly increasing in $|\Omega|$ above the threshold at every point of the integration interval. This holds also for constant $B>0$. It cannot take values in a discrete set on a nontrivial interval. Any continuous variation of $|\Omega|$ would contain such an interval, even when a time at the threshold has zeros of $\psi'$.

With the two speeds fixed, on each nonzero-radius interval the magnitude of $z'$ is fixed by (3). Continuity in time fixes its value pointwise, including all zeros. Then $\varphi'$ is fixed and the only freedoms are constant height and phase shifts. The height shift is global by (2) and continuity. At a zero of $q$, the nonzero derivative of $q$ forces the rotations on adjacent intervals to agree. Thus one global rigid motion gives the labeled equivalence in (1).

## 4. What a single rim fixes

Take a fixed transverse material section $s=s_0(u)$, with axial heights $Y(u)=z(u)+h s_0(u)$. At any extremum $u_*$ of $j$, if $\Omega\ne0$ and $j>h$, (3) gives
$$
             (Y'-h s_0')^2=1-h^2/j^2 \qquad\text{at }u_* .
$$
The same identity follows from (2) when $j=h$ or when $\Omega=0$. If just $Y'(u_*)$ is fixed in time, this is a fixed quadratic equation for $h$ with strictly positive leading coefficient $(s_0')^2+1/j^2$. It gives finitely many possibilities. Continuity fixes $h$. Another sufficient condition is that the axial separation of two fixed points on a common longitudinal orbit be fixed and nonzero, directly from (1).

In particular a complete screw wall between a pair of end frames rotating through different angles cannot use these fixed sections. A construction with a changing axial speed has to release even those first-derivative data or leave the single longitudinal symmetry.
