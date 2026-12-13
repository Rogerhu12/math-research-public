# Four upper marks force a local curvature mismatch and prevent transport by the full travelling wave

**Proved.** Keep only the four marks in row II of the [travelling twist](R940-a-travelling-twist-on-a-fixed-box-preserves-every-parallel-volume-and-keeps-the-twelve-end-marks.md) at the first pose $t=0$ and the intermediate pose $t=\pi/2$. Consider arbitrary $C^2$ replacements of reach at least $.97$ within Hausdorff distance $.000003$ at each pose, with corresponding mark errors at most $.0002$. With these four labels fixed there is no common metric within relative error $.0001$ at both poses. The positions of all other labels may vary arbitrarily. This applies in particular to the [area-registered sphere](R940-an-axial-strip-and-two-rigid-caps-on-one-C2-travelling-twist-with-fixed-volume-area-form-and-total-mean-curvature.md) once its approximation scale is sufficiently small.

Both reference poses are nonconvex. The incompatibility here comes from **where** negative curvature is present. We use paths on the upper side only, so changing just the bottom face while preserving the relevant upper geometry would still leave this issue. Separately, we give a restriction on using the axial translation that locally preserves the side metric.

## 1. Locating an initially unmarked point at the middle pose

Keep the notation $b=1.01$, $H=2.9$, $a=1.74$, $A=.318$, $c=\pi/5.8$, $\lambda=\theta'$. On the top longitudinal face of the reference write
$$
  W=\sqrt{1+\lambda^2x^2},\quad z=b/W-b,\qquad
  P(x,y)=(Q_{\theta(y)}(x,z),\,Y),\qquad Y=y-b\lambda x/W .
$$
In particular $O=P(0,0)$ is the origin. We first bound all four intrinsic distances from $O$ to the initial row II marks by $3.958$. Run along this face with $x=h y$, $|h|=.6$, and $y$ from zero to either end. At that end $\lambda=0$. Finish to the mark by the circular arc in the upper edge rounding through angle $\arctan(.56)$ in the end frame. The arc is available at the corner since the entire sector is in the normal cone.

For the length bound set $u=\lambda x$, $v=u'$. With primes in $y$ the squared speed along the face is
$$
             (h-\lambda z)^2+(u+z')^2+(1-bv/W^3)^2.
$$
In integration over the axial interval of length $H$ the terms $2uz'$ and $-2bv/W^3$ integrate to zero since $z$ is a function of $u$ and $u$ vanishes at both ends. Also $(z')^2+b^2 v^2/W^6=b^2v^2/W^4$. Since $|z|\le b u^2/2$ and $|u|\le Aa$, the integrated square is at most
$$
 \begin{split}
     &1.36 H+1.21\int u^2+b^2\int v^2,\\
     &\int u^2=h^2 A^2 H^3(1/6-1/\pi^2),\qquad
       \int v^2=h^2 A^2 H(\pi^2/24+1/4).
 \end{split}
$$
Here $\lambda=-A\cos(cy)$, and the same formulas hold at either end. The last two integrals are below $.05802$ and $.06981$ respectively. Cauchy–Schwarz for the length, followed by addition of $b\arctan(.56)$, gives the claimed upper bound. For instance $\arctan(.56)<.5105$ by the alternating series.

Project $O$ onto the first replacement, follow its proposed label to the second replacement and project there onto the middle reference. Call the result $P_*$. Write $\delta=.000003$, $a_*=1-\delta/.97$, $c_*=1-\delta/1.01$, $q=\sqrt{1.0001/.9999}$. The [normal projection estimates](R940-a-four-point-test-on-the-twisted-face-rules-out-one-hundred-ppm-even-without-fixing-the-marks.md) imply that the four middle reference marks are all within **Euclidean** distance $3.97$ of $P_*$. Indeed the initial lengths increase by at most a factor $1/a_*$ on projection, and the difference between a projected mark and its replacement mark is at most $.000203$ in position and $.000204$ in intrinsic distance by projecting their chord. The transported distance then increases by at most a factor $q$. At the middle end add $.0002+\delta$ to the chord estimate.

Write $(X,Z,Y)$ for the transverse pair and axial component of $P_*$. With $l=b/\sqrt{1+.56^2}$ the four marks have coordinates
$$
                  (\pm a,\,-b+l,\,\pm(H+.56l))
$$
with both independent signs. In particular
$$
            (a+|X|)^2+(Z+b-l)^2+(H+.56l+|Y|)^2\le3.97^2.
$$
This gives $|X|<.321$, $|Y|<.175$ and $\sqrt{X^2+Z^2}<1.25$. Thus $P_*$ is on the top face. Indeed axial end strata have $|Y|\ge H-b$, and the remaining side or lower strata have transverse radius at least $a$ or $B$, respectively, by the signs of the transverse normal cone components. At the middle time $\lambda=A\sin(cy)$ and therefore
$$
          |Y|\ge(1-b A c a)|y|,\qquad |y|<.26,\qquad |z|<.0032 .
$$
Since $|\theta|<.59$, the bound on $|X|$ gives $|x|<.395$. In particular $|P_*|<.44$.

## 2. The initial and middle polar comparisons

The Gauss curvature on the offset top sheet follows from the wave's face formulas:
$$
 K=\frac{-\lambda^2/W^4}
       {1-b\lambda' x/W^3+b^2\lambda^2(W-1)/W^4}.
$$
At a point of world norm at most $R$, $|x|\le R$ and $|y|\le R\sqrt{1+b^2A^2}$ since $|Y-y|\le bA|x|$. For $R\le .87$ these balls only meet the top face as above. The following bounds hold.
$$
 \begin{array}{c|c|c}
      t & R & K\\ \hline
      0 & .75 & K\le-.066\\
      \pi/2 & .87 & -.027\le K\le0
 \end{array}
$$
For the first row use $W\le W_*=\sqrt{1+A^2 R^2}$ and bound $-K$ below by
$$
      \frac{A^2\cos^2(cR\sqrt{1+b^2A^2})}
           {W_*^4(1+bAcR+b^2 A^2(W_*-1))}>.06619 .
$$
For the second row use the upper bound $A^2\sin^2(cR\sqrt{1+b^2 A^2})/(1-bAcR)<.02689$.

As in the [three-radii test](R940-a-four-point-test-on-the-twisted-face-rules-out-one-hundred-ppm-even-without-fixing-the-marks.md), take three points of initial intrinsic radius $.4$ about $O$ separated by initial angles $2\pi/3$. Their three mutual distances exceed $.693124$. A shorter path stays in the $.75$ ball since $.4+.693124/2<.75$. The same polar Jacobi comparison in the negative rectangular patch gives the lower bound
$$
              d(.066,.4)>.693124,\qquad
     d(\kappa,s)=\frac2{\sqrt\kappa}
                        \operatorname{arsinh}\left(\frac{\sqrt3}2
                                      \sinh(\sqrt\kappa\,s)\right) .
$$
Projecting, transporting the labels and projecting again gives three points at intrinsic radii at most $s_*=.4 q/(a_*c_*)$ from $P_*$. Their mutual distances are at least
$$
                a_*\left(c_*(.693124-2\tau)/q-2\tau\right)>.693037,
                                   \qquad \tau=.00000301 .
$$
Here $\tau>\delta/a_*^{3/2}$ pays for each projected return exactly as in the linked test.

But the exponential map of the tangent disk of radius $s_*$ at $P_*$ only uses the middle ball in the table, by $.44+s_*<.87$. The Jacobi factor is positive by $K\le0$ and bounded above by $\sinh(\sqrt{.027}\,s)/\sqrt{.027}$ by $K\ge-.027$. Two of the three minimizing radial directions make angle at most $2\pi/3$. The corresponding distance is at most $d(.027,s_*)<.693019$. Indeed compare the two tangent vectors in polar coordinates with the hyperbolic segment between them, which stays in the model disk. In the hyperboloid model the height on such a unit-speed segment is convex, so never exceeds the larger endpoint height. The maximum endpoint distance for angles at most $2\pi/3$ occurs at that angle and with both radii maximal by the hyperbolic cosine formula. The upper comparison only requires a length bound along the image of that segment. This contradicts the lower bound.

All bounds involving sine and cosine here can use the alternating series through degree twelve with the first omitted term. For the two $d$ bounds compare $\cosh(\sqrt\kappa\,d)$ with $1+\tfrac34(\cosh(2\sqrt\kappa\,s)-1)$ using terms through degree ten and the positive tail bounded by a geometric series of ratio $.3^2/(11\cdot12)$. Use $3.14159265358<\pi<3.14159265360$.

## 3. The axial translation of the side metric also has a distance cost

There is a tempting exact local motion on every longitudinal face and edge rounding of the reference. Follow the same transverse core foot and transverse normal direction in the rotating frame and replace $y$ by $y-t/c$. As long as the coordinates stay inside the axial range, the actual surface points just translate by $-(t/c)e_y$. This holds on any whole open patch satisfying the range condition, since $\theta,\lambda$ remain the same at the translated label. Thus this is a true isometric prescription there.

No one such trajectory across the full time interval, even on a narrow longitudinal patch, can be carried together with the four upper marks in a motion of the reference within one ppm. Indeed $5.458<t_1/c<5.459$ by $T\cos t_1=.01-T$ and $T=.318/c$ (or by the cosine bounds at the two candidate arguments). Therefore the initial axial coordinate of the core foot must be in $[H-.342,H]$. At $t=0$ on this range, $|\lambda|<.060$, $|\lambda'|<.173$. We bound the initial surface distance to a row II mark on the upper axial end.

First follow the same transverse foot and unit transverse cone direction $\eta$ to the end. With $p$ the transverse foot in the core rectangle, the normal has transverse and axial components
$$
          \frac{(Q_\theta\eta,-\lambda C)}{\sqrt{1+\lambda^2 C^2}},
                         \qquad C=\eta\cdot Jp,\quad |C|\le L<2.853 ,
$$
where $J$ is the transverse quarter turn. Its derivative norm is at most $|\lambda|+L|\lambda'|$ by normalization. This gives length below $.55$ for the step, using
$$
         .342\left(\sqrt{1+(.060L)^2}
                              +b(.060+.173L)\right)<.55 .
$$
At the end $\lambda=0$, and an arc of length $\pi b/2$ takes this normal to the axial direction. On the plane go to the nearer upper corner of the end rectangle, at distance at most $\sqrt{a^2+k^2}$. Follow the rounding from there to row II for length $b(\pi/2-\arctan(.56))$. The total is below $5.36$. On the other hand the initial axial coordinate of the surface point is at most $H+b(.060L)$. After the prescribed translation its distance in that coordinate alone to the same row II mark is at least
$$
                 H+.56l-(H+b(.060L)-5.458)>5.77 .
$$
This contradicts the common distance test. The large gap also survives sufficiently small perturbations retaining the specified paths and marks. A continuation using moving side labels must release the full translation long before all of that phase travel is spent.
