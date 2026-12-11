# R1988. An endpoint-regular Codazzi test on the affine balanced shoulder direction

On the unchanged R1808 shoulder, let $S_0,S_1$ be the two true covariant second forms in the original marked $(x,q)$ coordinates. They obey both linear Codazzi equations and have the same determinant $\Delta=K\det g$. Set
$$ \bar S=(1-t)S_0+tS_1=(\bar h,\bar m,\bar n),\quad
 H=\det\bar S,\quad L=\det(S_1-S_0),\quad \tau=t(1-t). $$
Then $H=\Delta-\tau L$. R1972 gives $\bar n<0$ throughout the closed phase interval. Fix exactly the direction $f=-\bar m/\bar n$ and the affine waist angular coefficient of R1980. Its conjugate rays have material derivative $D_f=\partial_x+f\partial_q$. They exist to the cap cut irrespective of the sign of $K$.

The following system uses only the two known endpoint tensors and their angular derivatives. Write $C=\Gamma^x_{qq}$ and integrate
$$D_f z=A z+B,\qquad A={2CH\over\bar n^2},\qquad B={-2CL\over\bar n^2},\qquad z(0,q)=0.$$
Where $y=1+\tau z>0$ put $s=\sqrt y$ and
$$b={L-Hz\over s\bar n},\qquad S=s\bar S+\tau b\,dx^2.$$
This is the unique tensor with negative angular coefficient, direction $f$, prescribed waist angular coefficient, and exact Gauss and first Codazzi. Its **entire remaining Codazzi defect**, with the convention of R1976, equals $\tau$ times
$$
 \mathcal C=-{H\over 2s\bar n}z_q-b_q+(\Gamma^x_{xq}+Cf)b.
$$
Compute $z_q$ along the same ray by $D_f z_q=(A-f_q)z_q+A_q z+B_q$ with zero launch value. Thus $\mathcal C$ extends through both endpoint phases with no division by a small $t$ or $1-t$. This evaluates the missing compatibility and each endpoint's first normalized test from known coefficients of one physical metric.

To prove the identities, a tensor with the chosen direction must have the form $s\bar S+d\,dx^2$ where $s=n/\bar n>0$. Gauss requires $d=(\Delta-s^2H)/(s\bar n)$. Subtract $s$ times the first Codazzi equation of $\bar S$, which already holds by linearity. The remainder is $\bar n D_fs+Cd$. Hence $D_f y=2C(Hy-\Delta)/\bar n^2$ with $y(0)=1$. The displayed equation for $z$ and $d=\tau b$ follow, including the phase endpoints by continuation. For the second Codazzi equation the remainder is $\bar m s_x-\bar h s_q-d_q+\Gamma^x_{xq}d$. Substituting $D_fs=-Cd/\bar n$ and $s_q=\tau z_q/(2s)$ gives the claimed expression. Differentiating the transport equation proves the angular sensitivity formula.

At an interior phase $y>0$ and $\mathcal C\equiv0$ suffice to realize this tensor on the **whole shoulder** with the actual framed waist. Both Codazzi equations and Gauss hold, so the Euclidean position and frame connection is flat on the simply connected cover. Its monodromy around the waist is trivial because the prescribed incoming position and frame are periodic and obey the initial angular Gauss–Weingarten equations: the coefficients $m,n$ at $x=0$ give precisely that waist data. Flatness transports the same monodromy to every latitude, hence the realization descends to the material cylinder. The cap position and conormal, intermediate embeddedness and all normal-ball inequalities still have to be checked. A certified nonzero $\mathcal C$ at an interior material point would exclude this prescribed-direction branch there.

The sampled curvature allowance for these same directions and the prescribed waist is in [R1980](R1980-a-curvature-interval-along-each-conjugate-ray-of-the-balanced-shoulder.md). R1980 did not measure $\mathcal C$. Its vanishing on the full shoulder remains open.
