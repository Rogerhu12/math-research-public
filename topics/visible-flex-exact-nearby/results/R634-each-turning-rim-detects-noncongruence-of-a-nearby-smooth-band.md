# Each turning rim detects noncongruence of a nearby smooth two-turn band

Consider the original R607 rotational metric, the [period-corrected spatial closure](R634-closing-the-spatial-period-on-the-physical-two-turn-annulus.md) on its compact two-turn annulus, and any sufficiently $C^2$-close smooth isometric embedding on this same annulus in the physical positive-$Q$ branch. Assume smooth real angular data up to the roots with smooth evolution by its regular curvature equations there, as for the [smooth middle families](../notes/2026-12-10-e68bc6c3-R634-a-smooth-pinned-family-on-the-original-complete-negative-annulus.md).

**Proved.** If either single turning boundary as a compact space curve is Euclidean-congruent to the corresponding original rim, the entire spatial annulus is Euclidean-congruent to the original, after one constant material angular shift. Congruence here permits all reflections. In particular a nearby smooth family having genuine whole-image separation from the original must change the spatial shape of *each* turning circle, even if one considers its image without labels or orientation.

## Cauchy data of an aligned curve

First align the two boundary curves without choosing normals. For sufficiently close embeddings, if their two selected rims are congruent, a comparison can be made using a proper Euclidean motion arbitrarily close to the identity. Indeed from any sequence of congruent rims tending to the original, compactness of orthogonal matrices and boundedness of translations give a subsequence of registrations converging to a symmetry of the original rim. Composing on the original side by its inverse produces near-identity registrations, even if that symmetry reverses ambient orientation. This argument applies to the images of that single original rim. It does not assume that every rim symmetry extends to the whole original band.

Both angular parametrizations are simple, traverse once, and have the same constant speed $w_R$. Their identification has the form $\theta\mapsto\pm\theta+\alpha$. In the near-identity choice it preserves orientation: otherwise a subsequence of the angular parameters would converge to an orientation-reversing map representing the identity on the original injectively parametrized circle. Translate the original material angle by the resulting $\alpha$ everywhere on its rotational metric. The aligned rim parametrizations now agree pointwise, and the proper rigid motion and orientation-preserving angular shift preserve the chosen branch $Q>0$ there.

Write $\Gamma'=w_R V$ on that circle. With $U$ the unit increasing meridian, $N=U\times V$ and $u$ fixed by the metric, its derivatives give
$$
 V'=-uU+QN,\qquad Q=\sqrt{|V'|^2-u^2}.
$$
The positive square root is strictly positive at both true turns. On $V^\perp$ let $J_V x=x\times V$. Then $V'=(-uI+QJ_V)U$, and this real two-dimensional map has determinant $u^2+Q^2>0$. Thus the single parametrized curve recovers $U,N,Q$ and finally $P=U'\cdot N$, all along the rim.

## Uniqueness from the simple parabolic turn into the negative side

The real Darboux equations have meridional and angular connection axials $(P,-S,0)$ and $(Q,-P,u)$. Put $k=u'=-Kw^2$. On the open negative cylinder $k>0$, with a simple zero at the turn. The flatness equations are
$$
 S=(P^2-k)/Q,\qquad
 (Q,P)_\tau=\partial_\theta(P,S)+u(S,-P).
$$
Take two smooth solutions with the aligned rim data just obtained and write $Y=(\Delta Q,\Delta P)$. Set
$$
 c=\tfrac12(P_1/Q_1+P_0/Q_0),\qquad
 e=\frac{k}{Q_1Q_0}+\tfrac14(P_1/Q_1-P_0/Q_0)^2 .
$$
An exact subtraction gives $\Delta S=(e-c^2)\Delta Q+2c\Delta P$. The differential equation for $Y$ has the form $Y_\tau=A Y_\theta+BY$ with
$$
 A=\begin{pmatrix}0&1\\e-c^2&2c\end{pmatrix},\qquad
 H=\begin{pmatrix}c^2+e&-c\\-c&1\end{pmatrix}.
$$
Here $B$ is bounded and smooth at the turn, since it consists of $\partial_\theta A$ and the displayed zeroth-order terms. The matrix $HA$ is symmetric. For inward time $x=|\tau-\tau_R|$ sufficiently small, $\det H=e\ge Cx$ by the simple zero and positive bounded $Q_i$, whereas $H$ is bounded above and hence $H\ge C' x I$. The entries of $H_x$ and $(HA)_\theta$ stay bounded there. On the angular circle integration by parts in the energy $E(x)=\int Y^t H Y\,d\theta$ gives $E'(x)\le C'' E(x)/x$, valid in either inward coordinate orientation. At $x=0$ the difference and all angular derivatives vanish identically. Differentiating the regular first-order equation repeatedly shows that all inward derivatives vanish as well; compactness then gives $E(\varepsilon)=O(\varepsilon^j)$ for each fixed $j$. Integration from $\varepsilon$ to $x$ gives $E(x)\le E(\varepsilon)(x/\varepsilon)^{C''}$. Taking $j>C''$ and sending $\varepsilon$ to zero proves equality on an interior collar. Ordinary strictly hyperbolic uniqueness continues it throughout the negative interval; the opposite rim follows by continuity.

The recovered frame and position of the two solutions agree at the aligned initial rim. Integrating their same meridian connection and position equations forces pointwise agreement on the whole band in this alignment. This proves the assertion. For example every small nonzero normal-translation endpoint of the independent open-patch construction changes the unregistered congruence class of both boundary curves. It therefore requires genuinely adaptable outer caps at both ends.
