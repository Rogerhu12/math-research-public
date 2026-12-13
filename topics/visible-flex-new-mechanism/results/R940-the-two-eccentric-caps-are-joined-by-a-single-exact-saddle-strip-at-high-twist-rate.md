# The two eccentric caps are joined by a single exact saddle strip at high twist rate

**Proved.** The [eccentric tube and broad end disks](R940-two-broad-rotating-caps-connected-by-an-eccentric-tube-tangent-to-the-entire-twist-axis.md) admit $C^3$ replacements, continuous in spatial $C^3$, with
$$
        D_0<9.977,\qquad {\rm reach}>1,\qquad
        \delta_{\rm mat}>3.034,\qquad \delta_{\rm E}>.001 .
$$
The same final pose has both changes. An entire positive-width strip through the eccentric waist and **both rigid end disks**, with all eight marks, have one fixed metric. They lie on a single material disk. The other disk is free. The exact strip can have any prescribed area fraction less than one occupied by negative curvature. Its physical axial rate can reach the $.84$ range in the reference, where the earlier small-rate graph extension does not furnish a sufficient bound.

We give the stronger extension estimate here. It allows a prescribed range of rates up to any fixed $W<\sqrt{3}/2$ with a curvature bound strictly below one, assuming slow variation between cells. We also quantify the area change that remains on the complementary disk in this particular geometry.

## 1. The required data on an axis

Follow the [longitudinal strip construction](R940-the-two-twisting-caps-are-joined-by-a-whole-strip-of-fixed-metric-with-independently-turning-stations-and-parallel-saddle-bands.md) using the [sharp joint](R940-a-longitudinal-twist-between-two-flat-seats-has-sharp-unit-curvature-cost.md) instead of the original four pulses. Take $\Gamma=.73$, $W=.841$, $p>.995$, and choose the number of cells inside each signed block large enough to have the bias in (1) of the sharp joint below $.0005$ in absolute value and the curvature strictly below $.90$. These are fixed choices before making the axial subdivision. In this proof $b=1.005$ denotes the tube radius.

Choose $a<h=1.71$ inside the fixed straight end collars of the spine, so $\theta(\pm a)=\pm q$. Set $\epsilon=2a/N$ and
$$
  \phi_j=\theta(-a+j\epsilon),\qquad
         \omega_j=(\phi_{j+1}-\phi_j)/\epsilon,\qquad 0\le j<N .
$$
Use $\phi_N=q$. The speeds are less than $.84$ in magnitude and successive speeds differ by $O(\epsilon)$ by smoothness, uniformly in $q$. The joints concatenate exactly, with the same metric and affine end collars. The negative area fraction can be taken arbitrarily close to one by choice of the inner pulse gaps.

Use the scaled **world** coordinate $S=(y+a)/\epsilon$. On $j\le S\le j+1$ define $F_*(S)$ by twice integrating $k_0$ of the sharp joint at $\omega_j$ from zero on that unit interval, with zero integration constants at $j$. By its moment equations $F_*=F_*'=0$ at the other end. Define $\Phi(0)=0$ and $\Phi'=m_0$ on each interval. Thus $\phi_j=-q+\epsilon\Phi(j)$. Outside $[0,N]$ take $F_*=0$ and continue $\Phi$ constantly.

In transverse coordinates write
$$
        (x,z)=Q_{-q+\epsilon\Phi(S)}(\epsilon X,\epsilon^2 U(X,S)).         \tag{1}
$$
On a cell use also the fixed frame $Q_{\phi_j}$. There the first scaled planar coordinate is $X+o(1)$ and the scaled height is
$$
                U(X,S)+X(\Phi(S)-\Phi(j))+o(1).                            \tag{2}
$$
The calculation of Section 2 of the longitudinal strip proof holds in $C^2$ on any fixed bounded $X$ range with bounded scaled height and two derivatives. Outside the interval take the frame of the nearer end. In particular it transfers a fixed-frame Hessian estimate on the leading expression in (2) to the actual physical graph with $o(1)$ loss.

On a small fixed $X$ interval the actual strip gives a graph in (1), continued by zero past its affine ends. The joint graph estimate gives at $X=0$
$$
              U=F_*+O(\epsilon),\quad U_S=F_*'+O(\epsilon),
                       \quad U_X=O(\epsilon).
$$
Indeed in each initial cell frame the transverse coordinate of the material middle line is $O(\epsilon^3)$, its longitudinal coordinate differs from the corresponding affine coordinate by $O(\epsilon^3)$, and the graph Hessian is bounded by $.91$. The height and slopes follow from the frame expansions of the joint. All assertions use a single smaller graph width after fixing the inner pulse count.

## 2. A two-point bound for the auxiliary graph

We need a graph on a much larger scaled window with the limiting axial values and derivatives just given. In a fixed frame, up to an affine term, the required scalar and gradient on the line of points $P=(0,S)$ are
$$
                         f_P=F_*(S),\qquad v_P=(\Phi(S),F_*'(S)).
$$
For two such points $P,Q$ at distance $d>0$ let
$$
  A_{PQ}=\frac{2}{d^2}\left|
           f_Q-f_P-\frac{v_Q+v_P}{2}\cdot(Q-P)\right|,\qquad
  B_{PQ}=\frac{|v_Q-v_P|}{d}.
$$
We claim that for $L=.996$ and all sufficiently large $N$,
$$
                     2L A_{PQ}+B_{PQ}^2\le L^2 .                          \tag{3}
$$

First take an interval of length $d\le1000$. Use one rate $\omega$ throughout it for this estimate, retaining the pulse signs and profiles and temporarily suppressing the small bias. The actual rates differ by $O(\epsilon)$ over that interval by slow variation. With linear rescaling to $0\le t\le1$ in increasing order, the unbiased second longitudinal derivative has the form $k=c z(t)$ with
$$
 c=\sqrt{\Gamma-\omega^2/p^2},\qquad |z|\le1 ,
$$
and the other derivative $m$ is bounded by $|\omega|/p$. Zero continuations are allowed in these inequalities. Put $u=\int_0^1 z$. The corresponding quantities satisfy
$$
   A_{PQ}=\left|\int_0^1(1-2t)k\,dt\right|
                  \le c(1-u^2)/2,\qquad B_{PQ}^2\le c^2u^2+\Gamma-c^2 .
$$
For the first inequality the largest signed integral with given mean is achieved by $z=1$ on the initial interval of length $(1+u)/2$ and $-1$ elsewhere. Subtracting the weight at the jump proves this directly, and reflection gives the negative bound. Since $c<1$ we get
$$
                      2 A_{PQ}+B_{PQ}^2\le\Gamma+c-c^2\le .98 .
$$
These estimates concern integrals of the derivatives over the interval, so changing $k,m$ by less than $.0005+O(\epsilon)$ in vector norm changes $2A_{PQ}+B_{PQ}^2$ by less than $.003+o(1)$. Here $c(\omega)$ has bounded derivative because $p\sqrt\Gamma>W$. This proves (3) on the short intervals also for the actual limiting data.

On $d>1000$, $|F_*'|<1$ gives $A_{PQ}\le4/d$ and $B_{PQ}^2\le4/d^2+(W/p)^2$, which suffice. The same proof works for any fixed $W<\sqrt3/2$ by taking $W^2<\Gamma<3/4$, $p$ sufficiently close to one, then a sufficiently small bias and $L<1$ sufficiently close to one. Use a larger fixed cutoff in $d$ if needed.

## 3. Constructing the auxiliary function

Here is a direct convex extension proof to control both derivatives in the surrounding graph. Use all points of the line in a compact interval containing $[0,N]$ and long additional intervals at the two ends. Set
$$
       h_P=f_P+\tfrac L2 |P|^2,\qquad g_P=v_P+LP .
$$
Expanding (3) in the two orders gives
$$
        h_Q\ge h_P+g_P\cdot(Q-P)+|g_Q-g_P|^2/(4L).
$$
Take the function on the gradient plane
$$
 u(p)=\max_P\left(P\cdot p-h_P+\frac{|p-g_P|^2}{4L}\right).
$$
At $p=g_Q$ the term $Q$ is active and $Q$ belongs to the subgradient there. Subtracting $|p|^2/(4L)$ leaves a convex function. Thus the conjugate $u^*$ has gradient with Lipschitz constant $2L$. Indeed its maximizing $p$ is unique by strong convexity, and the strengthened subgradient inequalities in the two orders give
$$
                 (Z_1-Z_2)\cdot(p_1-p_2)\ge |p_1-p_2|^2/(2L)
$$
for the maximizers at $Z_i$. Comparison of the conjugate values with the two maximizers gives differentiability. This inequality also shows directly that
$$
                        E(Z)=u^*(Z)-\tfrac L2|Z|^2
$$
has gradient with Lipschitz constant $L$. It has the specified value and gradient at every line point. The construction is continuous in $C^1$ on compact sets in the pose parameter, by compactness of the index interval and uniqueness and local boundedness of the maximizer. For this continuity $N$ is fixed.

Mollify $E$ with an even smooth kernel of radius $\gamma$ in the scaled plane. The Hessian norm is at most $L$. The errors in value and gradient on the line are $O(\gamma^2)$ and $O(\gamma)$ uniformly, independently of the large affine part. In (1) use
$$
                  U_{\rm aux}(X,S)=E_\gamma(X,S)-X\Phi(S).
$$
Its leading fixed-frame height (2) is $E_\gamma-X\Phi(j)$, so its Hessian retains the bound $L$. In those frames values and gradients are bounded by $C(1+X^2)$ and $C(1+|X|)$ respectively by integration from the line, with uniform $C$. This is the step that allows the larger turn rates. Adding separate longitudinal and mixed Hessian norm estimates would not give the required margin.

## 4. Joining to the tube and to the rigid end collars

On $d_0 e^{-J_1}\le |X|\le d_0$ join the actual strip to the auxiliary graph by a smooth cutoff of $\log(|X|e^{J_1}/d_0)/J_1$. Here $d_0$ is within the strip graph window, and take the exact strip on the inner side. In leading fixed frames the difference in values is $O(X^2+\gamma^2+\epsilon)$ and in gradients is $O(|X|+\gamma+\epsilon)$. This follows by Taylor's formula from the line estimates. The first two cutoff derivatives are bounded by $C/(J_1|X|)$ and $C/(J_1 X^2)$. Accordingly the Hessian is a convex combination up to $O(1/J_1)+o(1)$, choosing $J_1$ first, then $\gamma$ small and $N$ large. The exact material retained inside includes a rectangle of some positive half-width $c_1\epsilon$ by the middle-line estimates.

For the outer join smooth the original carrier as in Section 2 of the [two returned ends](R940-one-exact-material-disk-of-arbitrarily-near-full-area-on-a-thick-sphere-moving-over-forty-percent.md) by radial convolution of signed distance, now of radius $o(\epsilon^2)$. Its principal curvature norm is at most $1/b+o(1)$. This bound follows by letting the Taylor chord length tend to zero in the convolution estimate there. The level and its first derivatives in fixed charts converge uniformly to those of the carrier, with position error $o(\epsilon^2)$ and first derivative error $o(\epsilon)$ by the uniform distance gradient bound in the tube. The part beyond $|y|=a$ and a fixed adjacent collar rotate rigidly in each end frame. Indeed this assertion holds before smoothing on larger collars by the straight ends of the spine. If the last moving spine station is $y_0<a$, the axial component bound $b|v(y)|\le(y_0-y)/2$ for $y\le y_0$ keeps its normal circles out of the straight end. The lower side satisfies the reflected bound. The signed distance is consequently rigid on smaller neighborhoods, by local normal coordinates and compactness.

On the axis the old carrier has zero transverse position and prescribed tangent direction $Q_{\theta(y)}e_x$. Its angle in each chosen cell frame is $O(\epsilon)$. Thus the smoothed graph fits (1) on any fixed large scaled width, for sufficiently large $N$. In fixed frames its scaled heights and gradients have bounds $C(1+X^2),C(1+|X|)$ as before, and the graph Hessian has norm at most $1/b+o(1)$. These follow from the axis values and first derivatives and the curvature estimate, since physical slopes tend to zero on each fixed scaled window. The constants in the growth bounds can be kept independent of that window by increasing $N$ after choosing it.

On $20\le |X|\le X_*=20e^{J_2}$ join the auxiliary construction to the smoothed background by a second logarithmic cutoff. Leading fixed-frame heights interpolate by the very same cutoff, since their additive term in (2) is common. The Hessian cost is again $O(1/J_2)+o(1)$.

For precision at the ends, beyond $[0,N]$ the inner strip has been continued by an affine plane in the end frame. On each outer axial collar, over a scaled distance $J_3$, cut the **whole inner construction** before its outer logarithmic cutoff to that zero height in (1), independent of $X$. Use the same outer logarithmic cutoff to the background. On $|X|\le X_*$ the new axial error in the fixed-frame Hessian is at most
$$
               C(1+X_*)/J_3+C(1+X_*^2)/J_3^2 .
$$
This follows from the value and gradient bounds, since $\Phi$ is constant past each end. After this axial cutoff the graphs are rigid in the respective end frames. Continue the planar center with its outer logarithmic join through a further scaled distance $J_3$. Over the next $J_3$ remove the center modification by interpolating the remaining graph to the background, with the same axial derivative estimate. This last step takes place entirely in a rigid end frame. In Section 3 one may use the line interval $[-4J_3,N+4J_3]$ throughout.

Choose $J_1,J_2$ large, then $J_3$ large compared with $X_*$, then $\gamma$ sufficiently small and finally $N$ sufficiently large. The physical axial additions fit inside the straight collars. Since $\max(.996,1/b)<.997$, all fixed-frame graph Hessians on the joining regions can be kept below $.999$. The estimates also give convergence in $C^1$ in local physical charts. Embedding and a common reach strictly above one follow by the near and far chord argument of Section 3 of the longitudinal strip proof. More explicitly, the modified parts are graphs on the same domains with unchanged outer boundaries. A violation with nonvanishing limiting chord contradicts reach $b$ of the limiting carrier, and at chords tending to zero the common low-slope graphs and strict normal curvature margins give the two normal ball inequalities with a fixed radius greater than one.

The narrow affine channel continuing each end of the strip reaches into the rigid region past the first axial cutoff. Include the entire rigid end beyond a cross section there, trimming the two corners at its junction with the channel inside the open common-metric region. This gives one disk. The maps vary continuously in spatial $C^3$ and can be registered on the remaining disk by the small-interval extension of the [near-full area construction](R940-one-exact-material-disk-of-arbitrarily-near-full-area-on-a-thick-sphere-moving-over-forty-percent.md). All numerical motion and diameter claims now follow with strict margins from the carrier by taking $N$ sufficiently large. No new material motion is required at the marks.

## 5. Cost on the complementary disk

In this realization the area obstruction on the rest can already be measured without using its registration. Put $\alpha=\arcsin(D/R)$ in the notation of the eccentric tube. At $q=0$ the limiting area of the sphere is
$$
 \begin{split}
 A_0={}&2\big[2\pi b(R\alpha-b\sin\alpha)
       +2\pi b(F(\alpha+\pi/2)+b(1+\sin\alpha))+\pi F^2\big]+4\pi bh\\
      &<110.11 .
 \end{split}
$$
The terms are the two arcs of the meridian, the terminal disk and the spine tube. At $q=-\pi/4$ the spine length exceeds the chord in its cylinder development or equals it, so the area increase is at least
$$
             2\pi b\left(\sqrt{4h^2+b^2\pi^2/4}-2h\right)>2.189 .
$$
The bounds use $1.12591<\alpha<1.12592$, verifiable by cosine through degree fourteen against $1-F/R$. By the uniform $C^1$ convergence, a common target with relative metric error $e$ at these two poses would require
$$
             \frac{1+e}{1-e}\ge \frac{A_0+2.189}{A_0}-o(1)
$$
from the area density bounds alone. Thus $e>.0098$ for all sufficiently large $N$. Any uniform small-error completion keeping these ends and strip must change the geometry of the remaining region.
