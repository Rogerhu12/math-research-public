# Exact transfer of the full clipped oblique rim to a flat exit with changing rulings

**Proved.** The input is the actual [clipped translation disk](R940-a-finitely-bending-thick-translation-disk-has-a-complete-flat-outer-annulus-and-four-moving-planar-open-seats.md) at its positive orthogonal cut. We construct a new common-metric shoulder with a flat straight material outlet. It carries the entire curved arc, its curvature zeros, all clipping interfaces and the planar wings, for the full phase interval. The outgoing rulings are not the incoming parallel rulings. This is a local construction with a positive uniform width, not a bound of 51 degrees, a completed return or a global tube certificate.

## Input, geometry and fixed target

Use the [actual orthogonal cut and frame](R940-a-fifty-one-degree-turn-of-the-complete-curved-translation-disk-side-has-a-uniform-single-metric-error-below-forty-four-parts-per-billion.md) with $P_*=\tanh(.99\cdot3.2)$ and $dw/dy=\sqrt{1-P_*^2 q^2}$. Put
$$
 h=\frac{q}{\sqrt{1-P_*^2 q^2}},\quad a=h_w,\qquad
 m=\sqrt{\lambda^{-2}-P_*^2},\quad
 \nu_0=\frac{m}{\sqrt{1-m^2h^2}},\qquad .02\le\lambda\le1 .
$$
The input tangent is $m h n_0+\sqrt{1-m^2h^2}\,e_y$ in the transverse plane. The unit longitudinal vector is the original cylinder direction. Choose orientation so that the initial signed transverse curvature is $n=a\nu_0$. The metric at the input is Euclidean with vanishing first derivatives in the cylindrical material coordinates $s,w$. In the orthonormal frame $e_1=Y_s,e_2=Y_w/r$ the second form entries start as $(L,M,N)=(0,0,n)$.

Use the analytic pieces of the specified clipped $q$, including their closed one-sided endpoints. The change $y\mapsto w$ is analytic with positive derivative on each such piece. On each finite nonconstant piece $[u,v]$ in $w$ set
$$
 d(w)=4(w-u)(v-w)/(v-u)^2,\qquad p=a^4 d^4.
$$
On flat pieces set $d=p=0$. No cut at a zero of $a$ inside an analytic piece is needed. For a small fixed $\delta>0$ set
$$
 f(z)=z^3(1-z)^3,\qquad
 r(s,w)=1-\delta^2 p(w) f(s/\delta) \quad(0\le s\le\delta),
 \qquad g=ds^2+r^2dw^2.
$$
Before and after this interval use $r=1$. These data are independent of phase, $C^2$ across the indicated joins, and $r>0$ for small $\delta$. The smooth input is only required piecewise up to the two-sided physical matching order. The construction gives one exact solution for each sufficiently small **fixed** width. No limit in width is being used to reduce strain.

## A regular first-order initial value problem, even at zero transverse curvature

For this metric Gauss and Codazzi in the unit frame read
$$
 LN-M^2=-r_{ss}/r,\quad
 M_s=L_w/r-2(r_s/r)M,\qquad
 N_s=M_w/r+(r_s/r)(L-N).
$$
These follow by differentiating the frame with $e_{1s}=L\mathcal N$, $e_{2s}=M\mathcal N$, $e_{1w}=r_s e_2+rM\mathcal N$, $e_{2w}=-r_s e_1+rN\mathcal N$, where $\mathcal N$ is the unit normal. Use
$$
 L=a^3d^4 b,\qquad M=a^2d^2\mu,\qquad N=a\nu,\qquad
 b=\frac{f''(s/\delta)/r+\mu^2}{\nu}.
$$
On the flat outlet replace $f''$ by zero. Gauss is then an identity. The correct regular equations are
$$
 \begin{aligned}
 \mu_s&=\frac{(3a_w d^2+4ad d_w)b+ad^2 b_w}{r}
               -2\frac{r_s}{r}\mu,\\
 \nu_s&=\frac{(2a_w d^2+2ad d_w)\mu+ad^2\mu_w}{r}
              +\frac{r_s}{r}(a^2d^4 b-\nu).
 \end{aligned}
$$
Multiplication back by the displayed weights verifies Codazzi everywhere, including at zeros, without a nonzero curvature assumption. Initial data are $\mu=0,\nu=\nu_0>0$. In particular the only curvature-related denominator is uniformly separated from zero initially on all the closed pieces and all phases.

For completeness, existence through the **whole** scaled interval is obtained by setting $z=s/\delta$. The right sides for $\mu_z,\nu_z$ then have a factor $\delta$, with $r=1-\delta^2 p f(z)$ and $r_s=-\delta p f'(z)$. They are analytic in $z,w,\delta,\lambda$, the unknowns and their first $w$ derivatives near the constant-in-$z$ solution at $\delta=0$. Cauchy–Kowalevski in normal form gives solutions analytic also in the parameters. Here is a justification of the uniform continuation in $z$: extend each initial piece and its coefficients to a slightly larger complex neighborhood with $\nu_0$ nonzero. Cover $[0,1]$ by a bounded complex $z$ neighborhood. Subtract the initial data, writing the new unknown as $U$. In a local variable $v=w-w_0$ the equations are $U_z=\delta(\mathcal A U_v+\mathcal B)$, with coefficients analytic in $v,\delta,U$ uniformly for real $z\in[0,1]$ and the compact phase range. Their Taylor coefficients in those variables are bounded by geometric majorants, including on a small complex neighborhood of each phase. Both components are majorized by the same scalar normal-form problem
$$
 W_z=\frac{\delta C(1+2W_v)}
             {1-(v+\delta+2W)/R},\qquad W(0,v)=0
$$
with uniform $C$ large and $R>0$ small. In fact the power series recursion in $\delta$ only uses earlier orders; absolute coefficients in $v$ are dominated after integrating from $0$ to each nonnegative $z$, by induction. All coefficients of the majorant are nonnegative. The scalar solution is analytic for small $|\delta|,|v|$ throughout $0\le z\le1$: with time variable $\tau=\delta z$ it is the ordinary analytic normal-form problem at $\tau=0$, with $\delta$ an independent parameter. This proves the asserted uniform continuation and the expansions below, including their spatial derivatives on smaller neighborhoods. Uniqueness on overlaps and finitely many patches give the whole interval on each piece.

At the exit $f=f'=f''=0$ and the actual second form therefore continues without a jump into the same regular equations with $r=1$ and zero forcing. The ordinary analytic local theorem for that system gives a positive additional width uniform for small $\delta$ and all phases by the same majorant, now with the actual outlet data. At a material break $d=0$ the trace has $\mu_s=\nu_s=0$ and $L=M=0,N=n$ throughout. The physical frame is constant along that longitudinal line and its position continues as the original straight ruling. Since $r=1,r_s=r_w=0$ there, the adjacent positions and all derivatives through order two match, even between two different analytic pieces. The same holds at the outer flat wings and at $s=0$. The compatible frame system integrated from the actual starting position and frame consequently gives a single $C^2$ immersion of the entire shoulder, continuous in phase in that topology. The two short outlet sides are not independently adjusted poses.

The input transverse projection has derivative $\sqrt{1-m^2h^2}$ strictly positive; the longitudinal derivative initially equals the fixed ruling. On a sufficiently small uniform total width the projected map to these two axes is injective: the symmetric part of its derivative is still positive definite on the convex rectangle, so integrate along each segment. This covers also a short part of the old cylinder. A separate global nonintersection test against the rest of a completed object would still be required.

## What survives the exact return to a flat material chart

On a curved subarc put $k=p/n$ and use primes for $w$ derivatives except on $f$, whose derivatives are in $z$. The equations are invariant under changing the sign of $\delta$ and $M$ together in the scaled problem. They give
$$
 \begin{aligned}
 M&=\delta k' f'+\delta^3 M_3+O(\delta^5),\\
 N&=n+\delta^2\left[(k''+pn)f-\tfrac12pk(f')^2\right]+O(\delta^4),\\
 L&=k f''+\delta^2 L_2+O(\delta^4),\\
 L_2&=-\frac{kk''}{n}ff''+\tfrac12 k^3f''(f')^2
                      +\frac{(k')^2}{n}(f')^2 .
 \end{aligned}
$$
Indeed first integrate $M_z=\delta L_w/r-2\delta r_sM/r$, then $N_z$ and use Gauss. At order three the first equation yields
$$
 (M_3)_z=(L_2)_w+p k' f f''+2p k'(f')^2.
$$
Consequently the exit has
$$
 M(\delta,w)=\delta^3\!\left(\int_0^1(f')^2\,dz\right)
       \left[\left(\frac{kk''+(k')^2}{n}\right)'+p k'\right]
       +O(\delta^5).
$$
Both endpoint values of $f,f'$ vanish. This uses $\int ff''=-\int(f')^2$ and $\int f''(f')^2=0$. The order-one mixed effect cancels; the cubic effect does not.

Take the central piece near its endpoint at $y=.85$, where $a\ne0$ and $d$ has a simple zero. With signed local distance $v=w-w_*$, write $k=c_*v^4+O(v^5)$, $n=n_*+O(v)$, $c_*n_*\ne0$. The bracket is
$$
 168 c_*^2 v^5/n_*+O(v^6).
$$
The coefficient is uniformly separated from zero over the phase interval. First fix one sufficiently close interior label, then take $\delta$ sufficiently small. At this label the outgoing $M$ is nonzero at **every phase**. The straight material exit has $r=1,r_s=0$, so $e_{1w}=M\mathcal N$ there. Thus even the longitudinal tangent at the outlet is no longer common to the whole transverse slice. In the flat continuation the null line is $e_1-(M/N)e_2$ at curved points; it coincides with the longitudinal ruling at the piece boundary but has genuinely nonzero transverse slope inside. Its leading slope coefficient varies with phase since $c_*^2/n_*^2$ is proportional to $\nu_0(w_*)^{-4}$.

This gives an exact local change of the outgoing ruling data beyond both the parallel-tangent and the fixed principal-grid constructions. The width bound is existential. No displacement produced by this small outlet is counted as a closed-surface displacement, and no normal radius from a different shoulder is transferred.
