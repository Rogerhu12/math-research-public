# A common asymptotic direction on isometric spheres and its location on the two-mode mother

**Status: proved within the stated scope.**

## Two immersed spheres

Suppose $f_0,f_1:(S^2,g)\longrightarrow\mathbb R^3$ are smooth immersions inducing the same metric with the specified material correspondence. Either $f_1=U f_0+a$ for fixed $U\in O(3)$ and $a\in\mathbb R^3$, or there are a point $p$ and a material line $[v]\subset T_p S^2$ with

$$
\mathrm{II}_0(v,v)=\mathrm{II}_1(v,v)=0. \tag{1}
$$

In the second case the $g$-geodesic through $p$ with tangent $v$ has zero ambient acceleration at $p$ in both realizations. The result applies to smooth immersions and permits self-intersections and mixed Gauss curvature.

Choose normal orientations so both shape operators $A,B$ are positive definite at the same point of positive intrinsic curvature. Such a point exists by Gauss--Bonnet. The Gauss equation gives $\det A=\det B$ everywhere. Suppose (1) fails everywhere. Let $S=A+B$, $D=A-B$, and take the connected component of $\{S>0\}$ containing that point. Any boundary value of $S$ is positive semidefinite. Determinant polarization gives $\operatorname{tr}(\operatorname{adj} S\,D)=0$. At a rank-one boundary value, $\operatorname{adj}S$ is a positive multiple of the orthogonal projection on $\ker S$. For $v\in\ker S$ this gives $g(Dv,v)=g(Sv,v)=0$, which is (1). At a zero boundary value $A=-B$. A nondefinite $A$ again supplies (1). If $A$ is definite, then $A$ and $-B$ have the same definite sign in a neighborhood. The difference of two positive definite matrices of equal determinant cannot be positive definite or negative definite, by strict determinant monotonicity in the positive definite order. Negating both matrices gives the same conclusion for the negative definite case. This excludes positive definiteness of $A+B$ in that neighborhood. The component therefore fills the sphere.

The symmetric tensor $d=g(D\,\cdot,\cdot)$ is Codazzi for $g$. The positive metric $\sigma=g(S\,\cdot,\cdot)$ makes $d$ trace-free by the determinant identity. Choose a conformal coordinate for $\sigma$ and write $d=\operatorname{Re}(u\,dz^2)$. In this chart the two $g$-Codazzi equations on $d_{11}=-d_{22}$ and $d_{12}$ give

$$
\partial_{\bar z}u=a u+b\bar u
$$

with smooth coefficients. All connection terms are of order zero. On a small disk put $c=a+b\bar u/u$ where $u\ne0$ and extend it by zero where $u=0$. A local Cauchy transform gives a continuous $W^{1,p}$ solution of $\partial_{\bar z}s=c$ for any fixed $p>2$. Thus $e^{-s}u$ is holomorphic in the distributional and hence classical sense. Unless $u$ vanishes identically, its zeros are isolated and have strictly positive winding. Under conformal coordinate changes $u\,dz^2$ is a section of the square of the canonical bundle of $(S^2,\sigma)$. Its degree is $-4$, so it cannot have only positive-index zeros or no zeros. Consequently $D=0$. The fundamental theorem of surface theory gives ambient congruence with the original material correspondence. The Codazzi equations here use the $g$ connection throughout.

The same comparison gives two useful extensions. On any closed immersed surface in Euclidean space a sphere centered at a fixed point and attaining the maximum distance supplies an elliptic point by differentiating squared distance. The definite-metric argument above then applies whenever there is no shared asymptotic direction. On an oriented torus the degree of the quadratic-differential bundle is zero, hence a nonzero comparison tensor has no zero. On a surface of any genus a nonempty open agreement of the two second forms forces the comparison tensor to vanish throughout by the local holomorphic factorization. When the two unmarked local images agree one must first fix the material correspondence on that patch.

## A finite pair from a first bending

Let $X$ be a smooth immersed mother, $Y$ a first bending, and $dY=W\times dX$. The rotation field $W$ exists and is unique pointwise by the three linearized Gram equations. Closedness of $W\times dX$ gives $dW(T_p S^2)\subset dX(T_p S^2)$. In orthonormal tangent coordinates the relation is $W_1\times X_2=W_2\times X_1$, whose two tangent components give the two zero normal components. At each amplitude $a\ne0$ for which both $F_\pm=X\pm aY$ are immersions they have the common metric $g_a=g_X+a^2\langle dY,dY\rangle$. Their common asymptotic directions $[v]$ are exactly the solutions of

$$
\mathrm{II}_X(v,v)=0,\qquad
n_X\cdot\bigl((d_vW)\times dX(v)\bigr)=0. \tag{2}
$$

For necessity take a $g_a$-geodesic tangent to $v$. Its two ambient accelerations in $F_\pm$ vanish. Its accelerations under $X$ and $Y$ therefore vanish separately. The former gives the first condition and zero intrinsic acceleration for $g_X$ at the point. Differentiating $dY=W\times dX$ gives the second condition. Conversely take a $g_X$-geodesic tangent to $v$ satisfying (2). Its acceleration under $X$ vanishes. The two vectors in the scalar triple product are tangent, so their cross product vanishes, giving zero acceleration under $Y$ as well. Both finite realizations have zero ambient acceleration on this curve at the point. This proves the equivalence for every regular amplitude with the same set of material lines.

The entire pair of quadratic forms can be reconstructed before any normal differentiation of the finite endpoints. Write $L_\pm=I\pm a[W]_\times$ and

$$
d=\frac{1+a^2(W\cdot n_X)^2}{1+a^2|W|^2},\qquad
b(v)=\mathrm{II}_X(v,v),\qquad c(v)=n_X\cdot((d_vW)\times dX(v)).
$$

The transported normal is $n_\pm=L_\pm^{-T}n_X/\sqrt d$. Indeed $L_\pm^{-1}L_\pm^{-T}=(I+a^2WW^T)/(1+a^2|W|^2)$ and $n_X\cdot L_\pm^{-T}n_X=d$. Taking the inner product with $n_\pm$ in the second derivative along a $g_X$-geodesic gives

$$
\mathrm{II}_\pm(v,v)=d^{-1/2}b(v)\ \pm\ a\sqrt d\, c(v). \tag{3}
$$

In particular the characteristic set is independent of $a$, while $a$ remains in the conditioning of the relative equations.

One can test a full rotation vector on the strictly negative band. Identify $dW$ with an endomorphism of the mother's tangent plane using $dX$. Its trace vanishes by the normal component of $W_1\times X_2=W_2\times X_1$. Differentiating the tangency of $dW$ and antisymmetrizing gives $\mathrm{II}_X(u,dW(v))=\mathrm{II}_X(v,dW(u))$. In a pair of asymptotic directions the shape form has zero diagonal and nonzero off-diagonal. The latter identity makes the two diagonal entries of $dW$ equal in that basis, so both vanish. Along one asymptotic direction $dW$ points in the other. Condition (2) there is consequently equivalent to $d_vW=0$. A stretch of common bicharacteristic would make the physical infinitesimal rotation vector constant along that stretch.

A nonrigid $Y$ gives a marked noncongruent pair whenever $X$ is nonplanar. Indeed $X+aY=U(X-aY)+b$ would give $(I-U)X+a(I+U)Y=b$. Any $-1$ eigenvector of $U$ would put $X$ in a plane. Otherwise the Cayley matrix $(I+U)^{-1}(I-U)$ is skew-symmetric and $Y$ would be an infinitesimal rigid motion. An independent material registration can still align the two images.

## The two-mode physical input

Take the exact resonant mother and the real meridional angular modes $2$ and $m$ from [R1678](R1678-a-thick-high-mode-sphere-and-a-macroscopic-four-frequency-motion.md). Here $m$ is supplied beyond the input cutoff and satisfies $m\equiv 2\pmod 4$. The mother has an open band of strictly negative Gauss curvature. The smooth spatial choice with constant tail is described in [R1680](R1680-two-shared-meridian-controls-for-independent-phases.md). At a regular strictly negative-curvature latitude of this surface of revolution the two asymptotic directions are invariant under longitude translations and can be written $v_\pm=\partial_x\pm k(x)\partial_q$ with $k(x)>0$. In the rotating meridian frame the coefficients of $W$ inherit the same two angular frequencies from $Y$, because the passage from $dY$ to $W$ is linear and equivariant. Differentiation in either invariant direction and contraction with $dX(v_\pm)$ and $n_X$ preserve those frequencies. Thus each of the two scalar functions in (2) at the fixed latitude satisfies

$$
s_\pm(q+\pi/2)=-s_\pm(q).
$$

If a function is not identically zero choose a nonzero value and use its translates by successive quarter turns. The intermediate value theorem gives a zero in each of the four open intervening intervals. If it vanishes identically all longitudes satisfy that condition. Therefore every strictly negative latitude has at least four common directions on each branch. The same directions work at all amplitudes for which $F_\pm$ are regular. The existence theorem supplies a sufficiently large resonant index and the corresponding physical parameters. Its quarter-turn conclusion applies conditionally at $m=38$ if that particular simultaneous resonance is exact. The frozen $m=38$ and floating parameters used for the numerical input of R1680 carry a separate finite matching diagnostic.

There is a direct transversality test for these common directions. Set $v=(\xi_q,-\xi_x)$; a metric-perpendicular vector to the covector $\xi$ differs from this by a scalar. Write $b=l(x)\xi_q^2+j(x)\xi_x^2$ using the two diagonal entries of the mother's second form. On the branch $\xi=(-k(x),1)$, where $l+j k^2=0$, let $s(x,q)=c(1,k(x))$. Hamilton's equations for $b$ give $\dot x=-2jk$, $\dot q=2l=k\dot x$, and $\dot\xi_q=0$. Differentiating $b(x,\xi)=0$ gives the other lifted component. In the convention $\{b,c\}=H_b c$, this yields

$$
\{b,c\}=-2 j k\,(\partial_x+k\partial_q)s \qquad\text{on this branch}. \tag{4}
$$

The same formula uses the negative signed $k$ on the other branch. At a joint zero (3) multiplies this bracket by a nonzero factor when passing to the two endpoint quadratic symbols. At a simple angular zero $q=g(x)$ it is nonzero precisely when $g'(x)\ne k(x)$. Thus a curve of common directions in the material unit tangent bundle need not be a shared bicharacteristic. Higher contact is tested by higher derivatives of $s$ along the mother's characteristic. No uniform finite type or nonlinear right inverse for the whole surface is asserted.

At a fixed latitude write $s(q)=a_2\cos(2q-\alpha_2)+a_m\cos(mq-\alpha_m)$ with nonnegative amplitudes. If $a_m>a_2$, successive extrema of the high term give at least $2m$ zeros. If $a_2>0$ and $r=a_m/a_2<2/\sqrt{m^2+4}$, the four regions $|\cos(2q-\alpha_2)|\le r$ contain all zeros. In each region the magnitude of the low-term derivative is at least $2a_2\sqrt{1-r^2}>m a_m$. The four roots are simple and unique in their respective regions, including the limiting case $r=0$ directly. These tests separate angular root count from the longitudinal transport in (4).

For the actual meridian normalize $r'=-ur$, $z'=Lr^2$, $u'=-Q-u^2$. Direct differentiation yields $l=-Lr^2Q/\sqrt{u^2+L^2r^2}$ and $j=Lr^2/\sqrt{u^2+L^2r^2}$ in (4), so $k=\pm\sqrt Q$. The explicit first bending of angular order $n$ has components $(rh_n\cos\theta,-rh_n\sin\theta/n,(u h_n-h_n'/n^2)\cos\theta/L)$ in the rotating frame, with $\theta=nq+\psi_n$ and $h_n''=-n^2 Q h_n$. Its angular derivative identifies the vertical rotation component without numerical differentiation:

$$
W_z=\sum_n a_n(n-1/n)h_n\sin(nq+\psi_n).
$$

Here $a_n$ is the coefficient of the bending field. The other asymptotic tangent has vertical component $z'=Lr^2>0$. The common directions are consequently exactly the zeros of $D_k W_z$ on each branch, where $D_k=\partial_x+k\partial_q$. At a zero, (4) is nonzero exactly when $D_k^2W_z\ne0$.

On a positive $k$ branch set $A_n=h_n'$, $B_n=nk h_n$. Each summand in $D_k W_z$ has positive amplitude
$$
R_n=|a_n|(n-1/n)\sqrt{A_n^2+B_n^2}
$$
and an angular phase $\Theta_n=nq+\psi_n+\arg(A_n+i B_n)$, with a possible fixed addition of $\pi$. The real nonzero solution $h_n$ and its first derivative cannot vanish simultaneously. The differential equation gives
$$
\frac{R_n'}{R_n}=\frac{k'}k\frac{B_n^2}{A_n^2+B_n^2},\qquad
D_k\Theta_n=2nk+\frac{k'}k\frac{A_n B_n}{A_n^2+B_n^2}.
$$
The signed formula also holds on the negative branch. In particular, if the amplitude $R_H$ of one of the two modes dominates the other $R_J$, let $r_*=R_J/R_H<1$ and $t_*=|k'/k|$. At every zero the relation $R_H\sin\Theta_H=-R_J\sin\Theta_J$ gives
$$
\frac{|D_k^2W_z|}{R_H}\ \ge\
(2H|k|-t_*/2)\sqrt{1-r_*^2}
-r_*(2J|k|+3t_*/2). \tag{5}
$$
The first term bounds the derivative of the dominant phase. The other phase costs at most $r_*(2J|k|+t_*/2)$. The two logarithmic amplitude derivatives differ by at most $t_*$, accounting for the last $r_*t_*$. A positive right side certifies transversality for all longitudes on the specified latitude using only one-dimensional meridian data.

There is a genuine positive-width annulus satisfying the strict test on the exact R1678 family. On its northern meridian $Q(0)=0$, $Q>0$ at some interior point, and $Q<0$ along the terminal pole tail. A positive maximum $Q(x_*)>0$ occurs in the interior with $Q'(x_*)=0$. At $x_*$ the pure low mode $H=2$ gives $2H|k|-t_*/2>0$. The same strict lower bound holds on a smaller closed interval of positive length about $x_*$. The low-mode amplitude there has strictly positive minimum. Once an exact high index $m$ and its regular solution have been chosen, its unit-coefficient amplitude has finite maximum on this interval. Choose the nonzero high coefficient sufficiently small. Uniformly on this fixed interval (5) is then strictly positive, and $R_m/R_2<2/\sqrt{m^2+4}$ as well. Each branch has exactly four simple common directions at every latitude, and the Hamiltonian crosses their zero locus transversally with a uniform positive bracket bound. Compactness gives the bound simultaneously for all low and high phases and both branches on the unit cotangent bundle restricted to that annulus. The coefficient can be chosen within the smallness requirements that give the full macroscopic displacement and geometric margins of R1678. This proves a transverse open region on the same closed physical family; each opposite finite pair has its own common metric as the phases vary. No claim is made here about the bracket at the parabolic boundaries.

The observation gives the principal-symbol test for attempts to move both physical surfaces while equalizing their entire material first forms. In a local common metric frame the first variation has the form $\operatorname{sym}\nabla V-u_0\mathrm{II}_0+u_1\mathrm{II}_1$, up to a common nonzero factor and choices of normal signs. For a cotangent frequency $\xi$ choose $v\perp_g\xi$. The principal tangential term vanishes on $(v,v)$. The two remaining normal coefficients are precisely $\mathrm{II}_i(v,v)$. Equation (1) forces their simultaneous loss on any noncongruent exact sphere pair, and (2) locates these directions on the physical seed. An exact continuation must solve the differential compatibility at this shared characteristic set. The common metric of the two finite realizations alone leaves a path between the two marked endpoints open.

For the Codazzi and quadratic-differential comparison method see J. A. Aledo, J. M. Espinar and J. A. Gálvez, *The Codazzi Equation for Surfaces*, Adv. Math. 224 (2010), [arXiv:0902.2283](https://arxiv.org/abs/0902.2283).

## Transversality on the whole actual open hyperbolic band

For the original rational meridian put $t=\tanh x$ and $C=4P'^2-4P^2P'-P P''$, where primes are physical $x$ derivatives. The two exact polynomials $Q/t^2$ and $C/t^4$ have degrees 20 and 30. The five rational Bernstein leaves in the paired native computation certify $Q/t^2<0$ or $C/t^4>c_*$ at every $0\le t\le1$, taking any $c_*$ below
$$
\frac{35271896720517731629430383672534740000439528077}{106338239662793269832304564822427566080000000000}.
$$
The exact Sturm computation independently isolates the unique simple open root of $Q/t^2$ between $1385190/1481869$ and $1613359/1725963$. The only open root of $C/t^4$ lies farther out between $2041751/2053541$ and $1457973/1466392$, and its other root is at 1. The rational source and all original outputs are identified in the accompanying sphere ledger. The compact perturbation $P+\lambda\psi$ that selects a true resonance in R1678 can be made arbitrarily small in $C^2$, since $\psi$ is fixed and the count argument allows arbitrarily small $\lambda_\pm$. Its support stays a fixed positive distance from the equator and the outer turning root. These strict signs persist, and the equatorial expansion and simple turning point stay unchanged.

For the pure low mode, $h_2'=-2Ph_2$, so the actual transported phase speed is
$$
D_k\Theta_2=4k-\frac{2Pk'}{P'}=\frac{C}{2kP'},\qquad P'=2(Q+P^2)>0.
$$
It never vanishes in the open hyperbolic belt. Fix a true higher index $m$ as above. The ratios $R_m/R_2$, with the high coefficient removed, remain bounded at both ends: at zero all $R_n$ have a simple zero in the one-sided variable $x$, and at the outer turning point $R_2$ has a nonzero limit because $P,h_2>0$. Put $p_n=R_n'/R_n$ on the open belt. The ratio of the unit-high expression
$$
\frac{D_k^2 W_{z,m}-p_2D_k W_{z,m}}{R_2|D_k\Theta_2|}
$$
is also bounded uniformly there, including its angular phase. At the equator $k=\pm\kappa x+O(x^3)$, $h_n'= -n^2\kappa^2x^3/3+O(x^5)$, $p_m-p_2=O(x^3)$ and $D_k\Theta_n=(5/3)nk+O(x^3)$. Use the displayed formulas for $R_n$ and $D_k\Theta_n$ to obtain the bound. At the outer simple turn $R_2,p_2$ are bounded, $R_2$ is bounded below, and $|D_k\Theta_2|$ is comparable to $1/|k|$. Direct differentiation gives
$$
D_k^2(h_n\sin\theta)=-2n^2 Qh_n\sin\theta+n(2kh_n'+k'h_n)\cos\theta .
$$
This is $O(1/|k|)$ and also handles a vanishing high-mode turning derivative. All bounds hold on the intervening compact subinterval by smoothness.

Shrink the already free nonzero high coefficient. At every root of the full $D_k W_z$, $|\sin\Theta_2|\le R_m/R_2$ is uniformly small. In $D_k^2 W_z-p_2D_k W_z$ the pure low term has absolute value $R_2|D_k\Theta_2||\cos\Theta_2|$, and the preceding unit-high ratio times its coefficient is uniformly smaller. Thus the bracket is nonzero at every actual root. Shrinking further ensures the four-simple-root criterion everywhere. The result holds on both hemispheres and both branches for every phase in the family. The equator and outer turning circles are excluded from this transversality statement.
