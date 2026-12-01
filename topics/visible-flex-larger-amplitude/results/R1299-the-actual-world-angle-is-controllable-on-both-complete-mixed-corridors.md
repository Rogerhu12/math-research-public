# R1299. Closing the longitudinal world angle on each complete mixed-type corridor

**Proved for the original reference of R1291 and the nonlinear boundary graphs of R1298.** On either whole material mixed cylinder, one scalar positive-side height control suffices to close the actual two-dimensional horizontal deck near the reference. The resulting closed-longitude exact isometric immersions form a local infinite-dimensional family with nonrigid material variations and a common regular injective signed normal product through $[-.316,.316]$. The full longitudinal circle, all folds and all angular modes are included. The two cylinders are solved separately; this does not identify their traces with one central and one negative-side immersion or prove a full transverse period or macro amplitude.

## The true flux behind the angle

Take upper Dirichlet data even about $q_*=\pi/20$ and invariant under $q\mapsto q+\pi$ as in R1297. The R1298 normalized Darboux problem is invariant under these symmetries, so its actual nonlinear solution is symmetric. Its horizontal developing plane has a proper isometry as half-deck, a rotation close to $\pi$; doubling its angle removes the full translational part whenever the half-angle is $\pi$. It remains to show that this rotation angle has a nonzero differential in this particular boundary graph. Constants of integration or periodic shape tensors alone cannot solve this problem.

The reference horizontal planar projection is locally regular everywhere, and its two physical coordinates are globally single-valued on the material cylinder. In any such local Cartesian chart $(X,Y)$ write the actual reference vertical height as $f(X,Y)$. Let $u$ be an infinitesimal height in the R1298 graph, and $(\xi,\eta)$ the corresponding variation of its *developed* horizontal map on the universal material cover. Use $X,Y$ as material coordinates while taking this variation. Isometry gives
$$
 \operatorname{sym}\nabla((\xi,\eta)+u\nabla f)=u\,\nabla^2 f .
$$
For the skew scalar $\omega$ in this last gradient, equality of mixed derivatives gives
$$
 d\omega=(u_Xf_{XY}-u_Yf_{XX})\,dX+(u_Xf_{YY}-u_Yf_{XY})\,dY .
 \tag{1}
$$
This is, up to the fixed sign set by orientation, the rotation of the cofactor flux $(\operatorname{cof}\nabla^2 f)\nabla u$. In these coordinates $n^2=(1+|\nabla f|^2)^{-1}$, $\det g=1/n^2$, $\nabla_g^2 f=n^2\nabla^2 f$. Hence the tensor density of R1298 (4) is exactly the ordinary cofactor in (1), up to its fixed overall sign. Its material coefficients at the reference are $\operatorname{diag}(A,B)$ as in R1298. The integral over a full material longitude of (1) is consequently the full-angle variation, equal up to a fixed sign to
$$
                      \int_0^{2\pi}B(q,x_+)u_x(q,x_+)\,dq.           \tag{2}
$$
Indeed the reference full deck is the identity. Differentiating the deck shows that the change of the gradient of $(\xi,\eta)$ over one turn is the infinitesimal ambient planar rotation matrix; translation has zero derivative in the spatial coordinates. The added gradient of $u\nabla f$ has identical coefficients after a full material turn. This proves the angle identity without choosing a periodic variation of position. For half-periodic data (2) is twice the half-angle variation. The same flux is obtained on every longitude since (4) is divergence form.

## A dual field and the consequence if the flux vanished

For this paragraph the functions $A>0$ and $B$ are just the two real analytic coefficients of the R1298 reference on one chosen corridor, including its strict end collars. Given a symmetric upper value $b$, the linear solution has gradient $w=u_q,z=u_x$ and equations
$$
 z_q-w_x=0,\qquad \partial_q(Aw)+\partial_x(Bz)=0 .
$$
There is an $L^2$ dual pair $(\psi,\varphi)$ satisfying
$$
 \psi_x=A\varphi_q,\qquad \psi_q=-B\varphi_x,\qquad
 (\psi,\varphi)|_{x_-}=0,\quad \varphi|_{x_+}=1 .                    \tag{3}
$$
To verify existence with exactly these boundary conditions, take the formal adjoint of the positive symmetric system R1298 (8). Its symmetric zero-order energy matrix is the same positive matrix as for the forward problem; its outward flux is the negative of the forward one. Thus both components are prescribed at $x_-$ and only its second component at $x_+$. In original divergence/curl multipliers these unknowns are $(\psi,\varphi)$: if the two symmetrized rows are $g_1(z_q-w_x)$ and $\alpha[\partial_q(Aw)+\partial_x(Bz)]$, then multiply their two adjoint unknowns by $g_1,\alpha$, respectively. This gives (3) by integration by parts. Subtract a smooth lift of its one nonzero boundary value. The same positive-energy viscous construction with negative spectral boundary penalty as R1298 §2 gives an $L^2$ solution of the adjoint and its weak prescribed traces. No high-order adjoint estimate at a fold is needed. At each true end its normal matrix is invertible, so the equations identify continuous traces into $H^{-1}(S^1)$ locally there by integration in $x$. Periodicity and the finite reflection group permit symmetrization: $\varphi$ is even and half-periodic, $\psi$ is odd and half-periodic. In the interior, elimination without division gives in distributions
$$
                  \partial_q(A\varphi_q)+\partial_x(B\varphi_x)=0 .
 \tag{4}
$$

Test (3) against the smooth forward solution. The periodic Green identity, equivalently the adjoint weak boundary identity after subtracting the lift, gives
$$
           \int_{x_+} B z\,dq=\langle\psi(x_+),b_q\rangle .
 \tag{5}
$$
The other boundary vanishes. If (2) were zero for every permitted $b$, (5) would give $\psi(x_+)=0$: derivatives of smooth even half-periodic tests span every smooth odd half-periodic zero-mean test. The two traces of (3) at the positive end would then be the constant pair $(0,1)$ and at the negative end $(0,0)$. Extend each constant pair a little past its endpoint. The normal matrix there is invertible and both traces agree, so the extended equations have no interface distribution. By analytic Cauchy uniqueness at the noncharacteristic positive end, and elliptic analyticity in the connected positive region, $\varphi=1$ throughout that region. Likewise both zero Cauchy data give $\varphi=0$ in a strict negative collar of the lower circle by hyperbolic uniqueness, or by analytic Cauchy uniqueness for distributions. These statements will contradict the actual characteristic geometry. A generic local model with a horizontal fold could instead admit a piecewise constant adjoint.

## Every interior characteristic reaches known analytic data at one end

The two corridors are genuine circular arcs with fixed offset $d_0$ in the Bishop plane, so all their reference coefficients are real analytic. They extend analytically slightly beyond their true endpoints; the remote flat cutoffs of R1291 play no role in this assertion. In north material variables the graph of the only type change in that corridor is
$$
 v_0(q)=\frac{\pi}{2}-\delta_0+\mu(q),\qquad
 \mu=P_B+\arctan(u'/W),\qquad u=.05\cos10q .
$$
The reflected south $x$ graph has the opposite $\mu$ and a constant offset. In either case the genuine negative side is $x<x_0(q)$. Direct differentiation using $P_B'=u/W$, $u''=-100u$ and $W'=uu'/W$ gives
$$
                \mu'=-\frac{99uW}{W^2+(u')^2}.
 \tag{6}
$$
The alternating minima and maxima are exactly the zeros of $\cos10q$, separated by $\pi/10$. Adjacent minima are $\pi/5$ apart. The maximum exceeds the minimum by more than $.90$, since at consecutive extrema $u=0$, $u'=\pm .5$, and $|P_B|<.0051$. The lower end is strictly below the minimum, and the upper end strictly above the maximum, by the strict sign bounds in R1298.

On a nonextremal fold arc the analytic graph is noncharacteristic: its conormal $(-x_0',1)$ at $B=0$ has positive principal value $A(x_0')^2$. Holmgren's uniqueness theorem for distributions applied to $\varphi-1$, already zero on the positive side, gives $\varphi=1$ in an open neighborhood across every such point. No assertion at a glancing point has been made.

In the strictly negative region the two projected bicharacteristics are the graphs
$$
 \frac{dx}{dq}=\pm\sqrt{-B/A}.
$$
Each branch is strictly monotone in $x$. On both sides and at every such point,
$$
 \left|\frac{dx}{dq}\right|
 \le \frac{W(1+|\gamma||d_0|)}{2\sigma}<1.26 .                      \tag{7}
$$
Indeed in the negative region $y=d_0+\sigma e^{i\theta}$, $s_1=\sigma\gamma\cdot e^{i\theta}>0$, and $-B/A=W^2s_1(1-\gamma\cdot d_0-s_1)/\sigma^2$; maximize the elementary quadratic at a fixed $q$. Reflection does not change its absolute speed. In particular a strictly negative characteristic cannot connect two extremal fold points. Monotonicity excludes equal-height endpoints. A path from a minimum to a maximum, remaining above the minimum height in its interior, stays over the single gap between successive minimizing longitudes. Its whole height change would be at most $1.26\pi/5<.80$, whereas (6) gives more than $.90$.

Every maximally extended strict-negative ray endpoint relevant here is either on the lower end or on the fold (or already in the lower open collar). On a bounded $q$ interval this follows by the speed bound and ordinary continuation away from the closed boundaries. Infinite winding of a monotone bounded $x$ without hitting the lower collar or the fold is impossible: it has a limiting height, and in a whole fixed interval of each turn where $x_0$ is uniformly above that limit, $-B/A$ has a positive lower bound so each turn changes $x$ by a fixed amount. If the limiting height exceeded the minimum, the ray could not pass a minimizing longitude at all. These arguments also exclude convergence to a glancing point under repeated complete windings. Since both endpoints cannot be glancing, every negative bicharacteristic has one end entering a neighborhood where (4)'s solution is already analytic, either zero or one.

Apply propagation of *analytic* wave front for a linear differential operator with analytic coefficients and real principal type, only in this strictly negative open region. At every nonzero characteristic covector in that open set the characteristic variety is a regular involutive hypersurface (any smooth characteristic hypersurface is locally involutive), and the scalar principal symbol vanishes to precisely first order on it. Its Hamilton vector has nonzero spatial projection, since $\xi_q\ne0$ there. The source in (4) vanishes. These are the simple-sheet hypotheses of the cited analytic theorem. Locally the two sheets are given by $A\xi_q^2+B\xi_x^2=0$. The Hamilton vector projects onto the rays in (7), independently of the sign of the covector. Regularity on an open neighborhood of one end therefore propagates along the whole open ray. Analytic elliptic regularity removes all other covectors. It follows that $\varphi$ is real analytic on the entire connected negative region. It is zero on its lower open collar and one on the negative-side open collar of any nonextremal fold arc. This is impossible. The argument never invokes analytic wave-front propagation at the double characteristic of a fold. The propagation theorem used on each simple sheet is the codimension-one, simple real-principal-type case of J.-M. Bony and P. Schapira, *Propagation des singularités analytiques pour les solutions des équations aux dérivées partielles*, Ann. Inst. Fourier 26 (1976), no. 1, 81–140. [Original article and theorem description](https://numdam.org/articles/10.5802/aif.601/)

## Nonlinear closed world and the remaining two interfaces

This contradiction proves that (2) is nonzero on a smooth symmetric boundary direction $b_0$ on each real cylinder. The nonlinear half-angle is smooth in all boundary grades by R1298, including its horizontal frame reconstruction. Impose the exact equation that its lifted value equal the reference half-angle, using the coefficient of $b_0$ as a scalar control. The ordinary parameter implicit theorem gives an actual solution near any sufficiently small remaining boundary variations (or the equivalent tame scalar graph with the low continuous nonzero derivative). For an explicit family in the sense of degrees of freedom, choose any smooth element $b_1$ in the kernel of (2) outside the finite-dimensional span of the restrictions of $1$ and the three reference Cartesian coordinates. In $b_*+\tau b_1+\eta b_0$ the unique scalar $\eta(\tau)$ restoring the half-angle has $\eta(0)=\eta'(0)=0$. Thus the resulting family is not a family of rigid motions of the parameterized material surface. Boundary directions of arbitrary finite dimension can be treated simultaneously; locally the closed-half-angle set is a smooth graph over the kernel of a nonzero real functional.

A half-deck with angular part $\pi$ is a genuine half-turn about some point of the horizontal developing plane. Its square has zero translation and identity rotation; the vertical height itself is periodic. Hence all three spatial coordinates and the full frame are truly longitudinally periodic for this one immersion at every transverse station. The family is $C^2$ close to the original compact embedded cylinder after consistent anchoring. The reference signed product through $[-.317,.317]$ is supplied by R1291; the compact-box inverse function and separated-pair argument gives regularity and injectivity on $[-.316,.316]$ uniformly for small parameters. This also proves embeddedness of the two actual material cylinders considered separately.

Their traces still have to match those of the *same* central and negative-side immersions, with the unique relative world placements and a true transverse period. The proof does not prescribe an arbitrary negative-end bank, and it gives no macroscopic displacement for the complete torus.
