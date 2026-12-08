# Six controlled periods on the thick inflected torus

**Proved.** There is a nonconstant continuous family of complete smooth embedded tori starting at the [certified inflected tube](R940-a-complete-analytic-torus-containing-the-inflected-asymptotic-circle-has-reach-at-least-1-73-and-diameter-at-most-17-15573.md), with reach greater than $D_0/10$ for a nonempty parameter interval. The material spine moves, every material transverse curve closes with its initial pointwise speed, and the entire metric agrees with the initial metric through transverse order two along the spine. Each sufficiently small nonzero parameter changes the unmarked image. This gives neither a common metric away from the spine nor a macroscopic lower bound on that interval.

Use the initial arclength $s$ of $\Gamma$. Write $T,e,N$ for its Darboux frame, $k$ for its signed geodesic curvature, and $\tau$ for its signed torsion. The initial shape matrix on $(T,e)$ is $S_0=\left(\begin{smallmatrix}0&\tau\\\tau&l_0\end{smallmatrix}\right)$ with $l_0=1/\rho-\rho\tau^2$. Its eigenvalues are $\lambda_+=1/\rho$, $\lambda_-=-\rho\tau^2$. We use the genuine circular tube here. Replace its eigenvalues by $\lambda_+e^z,\lambda_-e^{-z}$ in the same eigenprojectors, then conjugate by a plane rotation of angle $\phi$. Denote the resulting matrix by $\left(\begin{smallmatrix}n&m\\m&l\end{smallmatrix}\right)$ and use the rotation convention giving $\partial_\phi n=2\tau$, $\partial_\phi m=l_0$ at zero. The determinant stays $K=-\tau^2$. Integrate the actual rod equations
$$
P_s=T,\quad T_s=k e+nN,\quad e_s=-kT+mN,\quad N_s=-nT-me
$$
from the fixed initial basepoint and frame.

At zero let a rotation control have variation $\delta\phi=h$ and $\delta z=0$. In the initial spatial gauge the infinitesimal angular rate is $W=h(l_0 T-2\tau e)$. Thus the simultaneous rotation and displacement derivative of the return is
$$
\left(\int W(s)\,ds,\quad\int W(s)\times[\Gamma(0)-\Gamma(s)]\,ds\right).
$$
The displacement formula follows by integrating $\delta T(s)=(\int_0^sW)\times T(s)$ and interchanging the integrations. The closed reference curve makes the endpoint in brackets $\Gamma(0)$.

Take six disjoint windows in turns $t/(2\pi)$ centered at $25/48,\ 7/24,\ 19/24,\ 43/48,\ 1/16,\ 11/16$, each with half-width $1/262144$. In each take a nonnegative smooth bump supported in the window with unit arclength integral. For example normalize $\exp[-1/(1-y^2)]$ on $|y|<1$ in the rescaled coordinate. The six return columns lie in the six interval vectors calculated from the analytic positions, frame and torsion on the entire closed windows. The 120-bit determinant of the interval matrix excludes zero. This step checks the entire averaged columns, rather than merely nonzero point values. Separately, 512 intervals cover the whole spine and give $-1/2<\tau<-1/50$ everywhere. All calculations use the analytic formulas extended through the inflections.

Choose a seventh smooth bump equal to one at $t=\pi/2$, supported off the six windows; set $z$ to the main parameter times this bump. Let $\phi$ be the linear combination of the six earlier bumps. At zero the rotation logarithm and return displacement vanish. The six verified independent derivatives and the ordinary smooth implicit function theorem give a smooth choice of the six coefficients on an actual interval about zero that makes the complete pose return identical. All inputs are periodic, hence the returned material curve and frame are smooth across their seam. At the seventh station $n$ now moves away from zero: its derivative with respect to $z$ is $2\tau^2/(\lambda_+-\lambda_-)>0$. Thus the previously inflected material point has nonzero spatial curvature there at every sufficiently small nonzero parameter.

## Full physical transverse curves

Put $\lambda=\rho\tau(s)$ using the *initial* torsion, $w=\sqrt{1+\lambda^2}$, $E=(e+\lambda T)/w$, $B=E\times N$ and $\alpha=T\cdot E=\lambda/w$. These use the moving Darboux frame. Let $v$ be actual transverse arclength and $x=v/\rho$. Set
$$ b=II(E,E)=(l+2\lambda m+\lambda^2n)/w^2,\quad
\omega=E_s\cdot N=(m+\lambda n)/w,\qquad d=(\alpha b^2-\omega b)/(T\cdot B).$$
This uses $T\cdot B=1/w>0$. Prescribe the actual unit tangent
$$
\theta=x+(\rho b-1)\sin(2x)/2,\qquad
\varphi=\rho^2 d(\cos x-\cos3x)/8,\qquad
U=\cos\varphi(\cos\theta\,E+\sin\theta\,N)+\sin\varphi\,B.
$$
The surface is $F(s,v)=P(s)+\int_0^v U(s,y)\,dy$. Since $U(x+\pi)=-U(x)$, this integral gives an exactly closed material section of period $2\pi\rho$, with $g_{vv}=1$ everywhere for all parameters. Full spine closure gives periodicity in $s$. At zero parameter $b=1/\rho$, $d=0$, reproducing exactly the initial circular normal tube. Smooth compact $C^2$ proximity of these immersions to that embedding gives embedding on a smaller parameter interval. Reach remains above $D_0/10$ there: near the diagonal the normal-ball inequality has uniform curvature slack by the uniform Taylor expansion, and away from the diagonal compactness retains the strict inequality from the initial surface at any intermediate radius between $D_0/10$ and $1.73$.

At $v=0$ one has $F_s=T,\ F_v=E,\ F_{ss}\cdot N=n,\ F_{sv}\cdot N=\omega,\ F_{vv}=bN$. The three shape values are therefore exactly the prescribed matrix expressed in the basis $(T,E)$. The metric and its first transverse derivative agree: $g_{sv}=\alpha$, $(g_{sv})_v=0$, $(g_{ss})_v=2T\cdot E_s$; the last expression depends only on fixed $k,\lambda,\lambda_s$. Differentiation again gives
$$ (g_{sv})_{vv}=\omega b-\alpha b^2+(T\cdot B)d=0,\qquad
(g_{ss})_{vv}=2(|E_s|^2-bn).$$
The tangential part of $E_s$ has fixed length. The normal contribution $\omega^2-bn=-K/w^2$ is fixed by the exact determinant. This proves all the claimed common jets. A planar-section restriction $d=0$ would instead fix $\omega b-\alpha b^2$ and can block the intended contact variation.

At the seventh station $\phi=0$ and $z$ is the nonzero main parameter. Both principal curvatures there differ in absolute value from $1/\rho$ for all sufficiently small nonzero parameters, because already $|\lambda_-|<1/\rho$ there. The initial tube has an absolute principal curvature $1/\rho$ at every point. Thus no rigid motion, including an orientation reversal, aligns the images; compactness then gives $\delta_{\rm E}>0$ for this family. The resulting guaranteed parameter interval is qualitative. The unmarked change arises from the released rod and section shape themselves.

Native 47952476052, job 147093848906, artifact 16118118582 (397 bytes), SHA-256 5aae98af98abe2050d8ff3725210a6217aeecefd5079e328b8cb9cd7183dad65. The executable tests the sign of the Arb determinant by directed comparison. [Six-window checker](../scripts/r940_enclose_six_actual_darboux_endpoint_controls_on_the_positive_radius_inflected_torus.py)
