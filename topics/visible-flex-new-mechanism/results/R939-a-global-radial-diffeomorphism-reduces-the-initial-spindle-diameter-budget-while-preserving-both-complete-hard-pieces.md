# A positive radial map reduces the diameter budget of a different initial spindle

An alternative continuous family begins at a spindle enclosed by the ball of radius 1.780275 and keeps both original hard pieces on open neighbourhoods. Its resulting initial-diameter bound is 3.56055. This changes the physical initial body and requires its own fixed induced metric and curvature test.

Let the original corrected initial object lie in the ball $|X|\le R=1.785$. The positive polar gauge brings the physical bridge into that ball; the following BallField is globally injective and equals the identity outside the same ball. Its inverse therefore also preserves the ball. The analytic upper disk and native shoulder have the smaller directed radial bounds proved [for the two complete hard pieces](R939-both-corrected-hard-disks-of-the-initial-spindle-have-strict-two-sided-focal-and-inner-parallel-support-bounds.md).

Set $a=1.77930$, $w=.0009$, $c=.1$. Let $\eta(u)$ be zero on $u\le0$, one on $u\ge1$, and $10u^3-15u^4+6u^5$ on $0\le u\le1$. For $s\ge0$ set
$$
f(s)=s-(1-c)w\int_0^{(s-a)/w}\eta(v)\,dv,\qquad
\Phi(X)=\frac{f(|X|)}{|X|}X.
$$
Use $\Phi(0)=0$. The radial derivative $f'$ lies in $[c,1]$; the tangential scale $f(s)/s$ is positive and $f$ is unbounded. Hence $\Phi$ is a global diffeomorphism equal to the identity on $|X|<a$. The average of $\eta$ on $[0,1]$ is $1/2$, and $R>a+w$, giving
$$
f(R)=a+\tfrac12(1+c)w+c(R-a-w)=1.780275.
$$
The exact upper hard radial bound 1.771125 and lower bound 1.622406 leave open margins to $a$. All subsequent localized shape fields of this new initial stage are required to have complete supports in $|X|<1.735$. For each globally invertible field, identity outside its supporting ball implies that its image stays in that same ball; compositions thus preserve the established outer radius. Reflection in $z=0$ preserves the radius and the construction extends across the waist. The local fields have positive clearance from both true hard pieces by their physical height supports.

To form a continuous movie, let $\beta(t)$ be one at $t=0$ and smoothly decrease to zero at the first positive saved time. Use $(1-\beta)s+\beta f(s)$ in the radial map and multiply each local field's amplitude by the same $\beta$. The radial slope remains at least $c$. Every local line map keeps its strictly positive speed because the amplitude changes by a factor in $[0,1]$. This gives an explicit family whose first surface is the new one and whose later recorded positive-time surfaces keep their original positions. The fixed comparison metric is the induced metric of the new first surface; all later material errors must be computed with this same tensor at the same inputs. The sufficient common tube radius from this diameter bound is .356055.

For evaluating the map at any material point, put $d=|X|$, $g=f(d)/d$ and $e=X/d$. Then
$$
g'=(f'-g)/d,\quad g''=(f''-2g')/d,\quad
d_i=e\cdot X_i,\quad
d_{ij}=e\cdot X_{ij}+(X_i\cdot X_j-d_i d_j)/d.
$$
Consequently $(gX)_i=gX_i+g'd_iX$ and
$$
(gX)_{ij}=gX_{ij}+g'(d_iX_j+d_jX_i)+(g''d_i d_j+g'd_{ij})X.
$$
The inverse-transpose image of the original unit normal before normalization is $N/g+(1/f'-1/g)(N\cdot e)e$. These formulas evaluate only on the changed radial region. A thin transition can produce large curvature even when the position changes very little. Both the transition and the separate local focal corrections need true two-jet and whole-domain verification. [Computable map](../scripts/r939_change_one_actual_initial_spindle_with_a_positive_radial_diffeomorphism_and_localized_normal_quadratics_continuously_in_time.py) · [New initial and eight comparisons](../computations/20261205-a-different-size-bounded-true-initial-spindle-with-curvature-peak-release-and-all-later-material-comparisons.json)
