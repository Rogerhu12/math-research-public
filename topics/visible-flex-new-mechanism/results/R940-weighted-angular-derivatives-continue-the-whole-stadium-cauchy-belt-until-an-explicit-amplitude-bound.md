# Smooth continuation of the periodic stadium belt at larger negative curvature

Keep the true full material curves and common angular arclength of [the original stadium belt](R940-a-complete-periodic-belt-of-constant-negative-curvature-carries-a-large-marked-and-unmarked-motion-between-two-opposed-stadium-axes.md). This argument permits stronger initial saddle curvature than the previous unweighted derivative comparison. It applies to a general smooth strictly convex full circle with curvature radius between $R_{\min}>0$ and $R_{\max}$.

For $g=dv^2+P(v)^2ds^2,\ P=\cosh(dv)$ and centered geodesic waist, put $\alpha=P'/P,\ p=\tan A,\ q=\tan B$. The true Riemann variables obey
$$
D_+A=\alpha q,\quad D_-B=\alpha p,\quad D_+=\partial_v+(q/P)\partial_s,\quad D_-=\partial_v-(p/P)\partial_s .
$$
Initially $p=q=dR(s)$. Positivity persists for $v\ge0$. Starting from $z_0=dR_{\max}$, comparison along both characteristic families with $z'=\alpha z(1+z^2)$ gives
$$
 dR_{\min}\le p,q\le z(v)=
 \frac{z_0\cosh(dv)}{\sqrt{1-z_0^2\sinh^2(dv)}} .
$$
Consequently the amplitude and strict hyperbolicity are controlled on every compact subinterval of
$$
0\le v < d^{-1}\operatorname{arsinh}(1/z_0).
$$

For the angular derivative set $U=(p+q)A_s,\ V=(p+q)B_s$. Differentiating the actual equations yields
$$
 D_+ U=\alpha[(1+pq)U+(1+q^2)V],\qquad
 D_- V=\alpha[(1+pq)V+(1+p^2)U].
$$
Indeed $D_+q=(1+q^2)(\alpha p+(p+q)B_s/P)$, which cancels the product $A_sB_s$ arising from the derivative of the positive speed. The negative family gives the second identity with the opposite speed. If $M(v)=\max(\|U\|_\infty,\|V\|_\infty)$, integration along both characteristic families gives
$$
 M(v)\le M(0)\exp\left(\int_0^v 2\alpha(1+z^2)\,dv\right)
       =M(0)[z(v)/z_0]^2 .
$$
Division by $p+q\ge2dR_{\min}$ bounds both true angular derivatives. Higher derivatives solve linear characteristic inequalities at their highest order. Local smooth periodic existence and the continuation criterion therefore give a smooth solution on the entire displayed open interval. Reflection gives the lower half. Periodicity of the full initial position and frame gives trivial spatial monodromy after Gauss–Weingarten development, as in the original belt. The bound is a guaranteed interval. The proof makes no assertion that a singularity occurs at its upper endpoint.

For the moving stadium $R_{\min}\ge1,\ R_{\max}\le23$ at every phase. The following entries round in the indicated safe directions.

| $d$ | Guaranteed width on each side exceeds | $z(.30)$ below | $d z(.30)$ below | $d z(.4125)$ below | $d z(.46)$ below |
| ---: | ---: | ---: | ---: | ---: | ---: |
| .12 | 2.956 | 2.776 | .334 | .335 | .336 |
| .18 | 1.329 | 4.254 | .766 | .786 | .797 |
| .20 | 1.078 | 4.795 | .959 | .998 | 1.021 |

The entries for radii up to .46 can be checked rationally by the power series for $\sinh x,\cosh x$: keep through degrees 11 and 10 respectively, and bound the remaining positive tail by $100/99$ times the next term for $0\le x\le.1$. For the width lower bounds it suffices to test $z_0\sinh(d\,v)<1$ at the printed lower endpoints; the same series estimate, with $15/14$ times the next term, applies up to $x=.36$.

On the complete compact belt $|v|\le.30$, the principal curvatures are $d\cot[(A+B)/2]$ and $-d\tan[(A+B)/2]$. Their absolute values are at most one for all three parameters. Moreover $|X_{vv}|=|n|\le d z(.30)$, so the distance to the vertical extrusion is at most $\eta=.30^2 d z(.30)/2<.04316$. Labels with waist-arclength separation at least $\pi$ have full chord at least $2-2\eta>1.9136$. Other labels have an intrinsic minimizing geodesic staying inside the belt with length at most $\sqrt{.60^2+\pi^2\cosh^2(.06)}<3.21$. The unit-curvature short-geodesic and initial conormal estimate of the original proof applies since $3.21<\pi+2\arccos(.95)$. Thus all three new compact belts are embedded and have reach at least $.95$, including the full proximal cones at their edges. Their four original material witnesses are unchanged at the central waist.

The exact negative curvature integral of the full belt is $2Ld\sinh(.30d)$, where $L$ is the fixed waist perimeter. On the $.18$ and $.20$ inputs this increases the available integrated saddle curvature while retaining the strict compact-belt tube. Beyond the proven belt, a spatial return, a closed-surface tube and a fixed metric for both full caps require their own verification.
