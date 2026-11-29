# R866. One real mean-curvature field, both marked Hopf moments and the complete Enneper shell

## 1. The two actual boundary forms

Use the complete R858 §6 binary-source-lift material, including the ten native coefficients. In the notation of R864 set $x=b(t)$, $W(x)=R(x)^2$, $u=(\log R)'$ and $K=-u'/W$. The prime in this paper is physical conformal radius differentiation. The whole finite cylinder is $0\le x\le B$, $\phi\in\mathbb R/2\pi\mathbb Z$. The physical radius is positive. The actual target and its entire outer dyadic law enter $u$ and $K$. A numerical approximation to $b,R,u,K$ has a separate identity and approximation debt.

For a correctly oriented immersion define the real mean curvature $H=(II_{xx}+II_{\phi\phi})/(2W)$ and the complex number
$$
 q=(II_{xx}-II_{\phi\phi})/2-iII_{x\phi}.
$$
Here $q$ denotes a scalar field, not an inherited native parameter vector. On the Enneper core use $\zeta=\rho e^{i\phi}$, horizontal coordinate $\zeta-\bar\zeta^3/3$, and height $\Re\zeta^2$. Its conformal metric is $(1+\rho^2)^2|d\zeta|^2$. The normal is the oriented product of the two Cartesian partials. Differentiating the Cartesian formula gives diagonal normal second derivatives $2,-2$ and mixed derivative zero, including at nonzero $\zeta$. In the logarithmic collar coordinate $\zeta=T e^{x+i\phi}$ with $T=3/4$, the genuine boundary data are
$$
 H(0,\phi)=0,\qquad q(0,\phi)=2T^2 e^{2i\phi},\qquad R(0)=T(1+T^2).
$$
At the outer plane $H(B,\phi)=q(B,\phi)=0$, $R(B)=R_b$ and $u(B)=1$. These are the true normal traces, regardless of any spatial trial. The inner value $u(0)=(1+3T^2)/(1+T^2)$, the curvature $K(0)=-4/(1+T^2)^4$, and $K(B)=0$ follow from the actual hard metric two-jets. Indeed the R858 radial radius has first two arclength derivatives $(1+3T^2)/(1+T^2),\,4T/(1+T^2)^3$ at the inner rim. The central ten-parameter window has zero two-jet there. On the outer end $W_{\rm slope}\to0$ and $W_{\rm slope}W'_{\rm slope}\to0$. In particular intrinsic curvature is nonconstant on the connected material.

The Christoffel symbols give both Codazzi equations in one form,
$$
 (\partial_x+i\partial_\phi)q=W(\partial_x-i\partial_\phi)H.                    \tag{1}
$$
For example if $a=RH+\Re(q)/R$, $c=RH-\Re(q)/R$, $d=-\Im(q)/R$, they are $d_x=a_\phi-ud$ and $c_x=d_\phi+ua$. The remaining real equation is
$$
 G=W^2(H^2-K)-|q|^2=0.                                                          \tag{2}
$$
No sign of mean, principal or azimuthal normal curvature is prescribed. R766 solves both Codazzi equations after a positive azimuthal-curvature parametrization on R764. R768 integrates its two remaining Codazzi defects with Gauss imposed. Here both Codazzi equations on the fixed Enneper material are solved linearly for the full trace-free form with genuine conditions at both ends. Equation (2) is nonlinear. A scalar-height Darboux chart and a fixed positive laboratory normal component are unnecessary.

## 2. Bounded two-sided propagation and every signed moment

Use Fourier coefficients $f_j=(2\pi)^{-1}\int f e^{-ij\phi}\,d\phi$. The reality condition is $H_{-j}=\overline{H_j}$, while $q_j$ and $q_{-j}$ are independent. Put $V_j=q_j-WH_j$ and $g_j=(2jW-W')H_j$. Then $V_j'-jV_j=g_j$. The actual bounded-direction formula is
$$
\begin{aligned}
 V_j(x)&= e^{-j(B-x)}V_j(B)-\int_x^B e^{-j(s-x)}g_j(s)\,ds &&(j>0),\\
 V_j(x)&= e^{j x}V_j(0)+\int_0^x e^{j(x-s)}g_j(s)\,ds &&(j<0),\\
 V_0(x)&= V_0(0)-\int_0^x W'(s)H_0(s)\,ds .
\end{aligned}                                                                  \tag{3}
$$
Both fixed endpoints have $H=0$. For $j>0$ define real weights
$$
 k_j^+(x)=2W(j-u)e^{-jx},\qquad k_j^-(x)=2W(-j-u)e^{-j(B-x)} .
$$
The remaining conditions on the single complex coefficient $H_j$ are
$$
 \int k_j^+ H_j=-2T^2{\bf1}_{j=2},\qquad \int k_j^- H_j=0 .                    \tag{4}
$$
The second row uses the conjugate of the negative-frequency boundary datum. The zero mode has the single real condition $\int W'H_0=0$. Its imaginary integration constant is fixed by the two actual caps. Equations (3) and (4) yield the full prescribed $q$ on both rims. In particular two different radial integrals of the same physical $H_2$ have specified values. Discarding the negative Fourier branch, or projecting the mean curvature onto only one radial row per positive mode, loses a hard datum.

For $j\ne0$ the operator bound is
$$
 \lVert q_j\rVert_\infty\le |V_j(\text{starting rim})|
 +(3\lVert W\rVert_\infty+\lVert W'\rVert_\infty/|j|)\lVert H_j\rVert_\infty .
$$
It follows by integrating the decaying kernel, including the factor $2j$ in the forcing. First radial derivative bounds follow from (1), paying one angular derivative and the actual first radial derivative of $H$. For example on the class $\sum_j\big[(1+|j|)^2\|H_j\|_\infty+(1+|j|)\|H'_j\|_\infty\big]<\infty$, the sums for the frame and its needed first angular derivatives converge uniformly. At a true material seam the continuous equation uses common traces. On the genuine infinite collar no cutoff or numerical depth is part of (3). The construction also applies to a full smooth field whose angular and radial derivatives satisfy these bounds. Nothing requires it to vanish on an open end collar.

## 3. A real seed with all cap moments, and free functions that preserve them

For every $j\ge1$ the two weights are linearly independent. Otherwise one vanishes identically, giving $u=\pm j$ and $K=0$, or on every interval where its denominator is nonzero one has
$$
 \frac{j-u}{j+u}=c e^{2jx},\qquad
 R=C e^{jx}/|1+c e^{2jx}|.
$$
A pole $1+c e^{2jx}=0$ is incompatible with finite $u$. Vanishing of $j+u$ at a single point contradicts a nontrivial relation with nonzero coefficients. Thus this formula holds across the full cylinder. Direct differentiation gives constant curvature $4c j^2/C^2$, contradicted by the two actual endpoint curvatures. The weight $W'$ for $j=0$ also has a nonzero interval because $u(B)=1$.

One practical projection for each fixed bounded frequency uses $d(x)=x^2(B-x)^2$ and the positive Gram matrix $M_{ab}=\int d\,k^a k^b$. Independence on the open interval proves strict positivity. For any proposed $H_j^0$ with zero endpoint values set $r_a$ equal to the specified moment minus its value on $H_j^0$ and add
$$
 d(x)\sum_{a,b}k_j^a(x)(M^{-1})_{ab}r_b .
$$
Define the negative coefficient by conjugation. A single $dW'$ and its positive squared integral implement the zero row. An entirely explicit initial source takes only $H_2$ nonzero, uses $r=(-2T^2,0)$ in this formula, and adds its negative-frequency conjugate to the real field. Its $q$ meets the two physical cap forms exactly. This statement makes no claim that its Gauss defect, outer position or length budget vanishes. A seed obtained from an actual inherited material six-jet can be projected by the same formula, after recording the actual native angle, metric normalization, reconstruction and both new integral costs. A native raw Fourier coefficient or a Hessian in the old raw chart is not itself this projected mean curvature.

There is also a uniformly bounded all-frequency projection. Fix a smooth nonnegative $\chi$ supported on $[1,2]$ and positive somewhere, $j_0$ large enough that $j_0>2\|u\|_\infty$ and $j_0 B>4$. For $j\ge j_0$ use $\chi(jx)$ and $\chi(j(B-x))$. On the near support, $j\mp u\ge j/2$, so the absolute main entries exceed $\min W\int_1^2 e^{-y}\chi(y)dy$. Both cross entries are at most $3\max W e^{2-jB}\int_1^2\chi$. Increase $j_0$ once so their row norms are below half the main lower bound. Solving the two by two systems therefore has a uniform inverse. All weight functionals have uniform sup-norm operator bound. A $k$th radial derivative of either correcting window costs at most $j^k\|\chi^{(k)}\|_\infty$. Consequently the projection preserves every mixed scale in which a radial derivative and an angular derivative have equal weight, with constants depending on the finite lower modes and the fixed material. It produces the affine space (4) and a bounded projection onto its homogeneous directions. The finite low-mode Gram inverse and the large-mode constants must be estimated on the actual frozen material whenever claimed numerically.

Smooth general radial functions reaching arbitrarily close to the true cap remain free. An axisymmetric rigid collar of positive width is a further constraint, not used here. The zero-mean angular projection does not enforce equation (2). In particular the explicit second harmonic has an order-four component in the quadratic equation which must be kept. All Fourier products require the full angular spectrum of the chosen fields, independently of the truncation used to represent $H$.

## 4. One actual spatial development and the last hard pose

Write $E=(P,T,n)$ for a positively oriented orthonormal frame. Introduce the skew matrices
$$
 A=\begin{pmatrix}0&0&-a\\0&0&-d\\a&d&0\end{pmatrix},
 \qquad C=\begin{pmatrix}0&-u&-d\\u&0&-c\\d&c&0\end{pmatrix}.
$$
At every material angle integrate $E_x=EA$ and $Z_x=RP$ from the actual Enneper position and frame at $\rho=T$. These are ordinary differential equations with periodic coefficients. Their unique solutions preserve orientation, orthonormality and angular periodicity. There is no missing translational or rotational monodromy around the inner circle. Angular closure of the *desired coframe* throughout the cylinder must still be justified.

With the two exact Codazzi equations the curvature matrix $L=C_x-A_\phi+[A,C]$ has only entries $L_{12}=-G/W$, $L_{21}=G/W$. Define $S=E_\phi-EC$ and $d_0=Z_\phi-RT$. The actual signed identities and boundary values are
$$
 S_x=SA-EL,\qquad (d_0)_x=RS e_1,\qquad S(0)=0,\quad d_0(0)=0 .             \tag{5}
$$
They follow by differentiating the two radial ODEs. In the second identity the tangential coefficient cancels because $R'=Ru$ and the normal coefficient cancels because $C_{31}=A_{32}=d$. With the spectral matrix norm, two orthogonal evolutions give
$$
 \|S(x,\phi)\|\le\int_0^x |G|/W,\qquad
 |d_0(x,\phi)|\le\int_0^x R(y)\int_0^y |G|/W .
$$
For $Z$ itself the conformal radial Gram is identically one. Its normalized mixed error is $P\cdot d_0/R$, and the angular error is $2T\cdot d_0/R+|d_0|^2/R^2$. This is an estimate in the same physical material chart. Differentiating (5) in angle adds $S A_\phi-E_\phi L-E L_\phi$ to the first inhomogeneous right side; the latter contains the actual angular derivative of the Gauss defect. One cannot replace that second-jet input by its zeroth-order norm.

If $G=0$ then $S=d_0=0$. The two true metrics and second fundamental forms agree with the core through its boundary. At the outer rim $u=1$, $a=c=d=0$. Thus $C(B)$ is the same constant matrix as for the stationary circular plane in its marked material angle. Equality of $E(B,0)$ to its prescribed matrix makes $E(B,\phi)$ equal on the full circle by the true angular equation. Specifying $Z(B,0)$ then fixes the full outer position by $Z_\phi=RT$. Orientation is fixed. A position vector and an element of $SO(3)$ suffice only on the exact Gauss and cap-moment locus. Together they exclude a displaced axis, a reflected normal, a residual world yaw, and an independent translation of the active shell. The six physical jets follow from $Z_x=RP$, $Z_\phi=RT$ and the frame equations. At the plane, $Z_{xx}=R'P$, $Z_{x\phi}=RT$ and $Z_{\phi\phi}=-RP$. At the Enneper rim the normal terms are the prescribed ones from §1. Substitution of the same $x=b(t)$ restores the actual original $t$ derivatives.

Off the solution, keep the raw full-rim values and first two physical derivatives. A closed physical trial can be realized by adding
$$
 Z_c=Z+\sum_{\nu=0}^2 l_\nu(x)\,
          [\partial_x^\nu Z_{\rm hard}(B,\phi)-\partial_x^\nu Z(B,\phi)] .
$$
The functions $l_\nu$ are the ordinary quintic Hermite cardinal polynomials with all three inner traces zero and $\partial_x^j l_\nu(B)={\bf1}_{j=\nu}$ for $j=0,1,2$. Their scale factors are in the true coordinate $x$. All three coefficients are functions of the complete marked angle. Consequently every tangential and mixed derivative required for $C^2$ gluing also matches. The hard outer position is $(R_b\cos\phi,R_b\sin\phi,z_{\rm top})$, with radial frame $(e_r,e_\phi,e_z)$ in the chosen orientation. Boundary values of $Z_{\rm hard}$ are germs of the prescribed collar, evaluated at the terminal rim, and include $R'(B)$. The correction vanishes at a fully matched solution. Its actual spatial derivatives contribute to all three Gram entries, immersion, curvature, distances and both ordered signs of the normal balls. The raw bounds (5) alone concern $Z$; they cannot confer qualification on $Z_c$. Likewise a finite ODE, reconstruction or interpolant must pay its actual matrix, position and differentiation defects.

## 5. Fixed material, physical source selection and open obligations

The material angular variable here is the original material label, not the polar azimuth of an arbitrary off-solution physical point. At the outside these labels are the genuine stationary boundary angles. On the core they are the phases of $\zeta=T e^{i\phi}$. Given one marked immersion satisfying (1), (2) and the six ambient conditions, the material family on the moving shell is $R_z(\alpha)Z_c(t,\phi-\alpha)$ with fixed stationary material. Its metric is the same single $g$ for every $\alpha$, because the design coefficients and all radial functions in $g$ are fixed. Its phase-dependent mixed balls with the stationary nonaxisymmetric marks, held diameter, global diameter and complete-image movement have to be paid on that actual shell. No projection of $H$ alone addresses these conditions.

A finite heat map of mean curvature can seed the source. At a paid Cartesian six-tuple $(Z,Z_t,Z_\phi,Z_{tt},Z_{t\phi},Z_{\phi\phi})$, compute the oriented normal from the two actual first derivatives and take one half of the actual inverse *induced* metric contracted with its three normal second derivatives. This is the mean curvature of that old three-dimensional surface, even when its metric differs substantially from $g$. Interpolating this scalar in the marked variables, imposing the hard endpoint traces and applying (4) creates a new input field with new costs. It is distinct from carrying forward an old surface or its full Jacobian. A stage must identify its native ancestral radial labels, Fourier angular measurements, complete accepted vector and retained one-sided data. An incomplete angular ring is not a substitute for a full Fourier row.

The all-angle nonlinear response is explicit before the frame integration. At fixed $g$, vary $H$ in the homogeneous moment subspace. Formula (3) gives the full corresponding $\dot q$ on the same true material. The Gauss row then has derivative
$$
 \dot G=2W^2 H\dot H-2\Re(\bar q\dot q).
$$
With a degree-$J$ field, (3) preserves angular support except for the prescribed second harmonic, and (2) retains all modes up to $2\max(2,J)$. This applies to exact radial integration; truncation, quadrature, moment-system conditioning, and any discrepancy from the real R858 metric require separate bounds. Shape sensitivities of the frame solve $(\dot E)_x=\dot E A+E\dot A$, $(\dot Z)_x=R\dot E e_1$ with zero inner data. Outer-frame values and all angular coefficients of the Hermite correction must be differentiated as well. The finite world reconstructed from these operations has its own source, both true cap attachments and its own full geometric qualification.

No common Gauss zero or globally matched nonzero candidate is asserted here. The new affine source solves both actual Codazzi equations and every cap moment for the chosen metric, including its nonzero second harmonic, and leaves a single real interior Gauss equation and the true outer rigid pose.

## 6. The actual third derivative of the frozen R858 radius

Use the precise binary-source-lift convention of R858 §6 and the R851 native terminal vector from run 46235399877. Write $Q(c)$ for the real value of a listed binary64 constant. The inner radius is $D_0=75/64$, the central reference meridian length is $\mathcal L=Q(1.52)$, and the reference meridian speed at zero is $m_0=Q(.60)(1+T^2)$. Let $D_1,p_1,q_1$ denote respectively the outer value and the first and second meridian-arclength derivatives of the central Hermite radius at the cut, with $p_0,q_0$ its corresponding inner derivatives. In this paragraph $q_0,q_1$ are real radius derivatives. The exact Hermite control formula in r851_reference_arclength_material.py gives at the inner end
$$
 D_{\ell\ell\ell}^{\,\mathrm{ref}}
 =\frac{60(D_1-D_0)}{\mathcal L^3}
  -\frac{36p_0+24p_1}{\mathcal L^2}
  +\frac{3q_1-9q_0}{\mathcal L}.
$$
In particular $D_1=Q(1.02)-S_{\rm sim}/512<D_0$, $p_0=(1+3T^2)/(1+T^2)>1.7$, $q_0=4T/(1+T^2)^3>.7$. The true endpoint slope is $w=(1/512)^4/2$ and its derivative in its prescribed tail parameter is $w'=2(1/512)^3$, giving $p_1=1/\sqrt{1+w^2}>.99$ and $0<q_1=ww'/[S_{\rm sim}(1+w^2)^2]<.001$. With $1.519<\mathcal L<1.521$ the reference third derivative is less than $-39$.

The last five native frozen design coefficients, in order, are $0.027248921937265608,\ 0.038373612875431735,\ 0.029458449513032312,\ 0.0034299452184936674,\ 0.008335729447249729$. Their alternating sum $Y=\sum_{i=0}^4(-1)^i y_i$ lies between $.022$ and $.025$. In original meridian label $t$ the radius log-design begins $64Q(.30)Yt^3+O(t^4)$ because the shifted Chebyshev polynomials have values $(-1)^i$ at zero. The speed log-design has the same cubic vanishing order. It changes $\ell(t)$ only at order four. Consequently the physical designed $D_{\ell\ell\ell}(0)$ is exactly the reference derivative plus $384 Q(.30)D_0Y/m_0^3$, a positive quantity less than $4.2$. The resulting true third derivative is **less than $-34$**. This is a bound using the five saved numbers and the reference endpoint coefficients. It uses neither the terminal finite Gram peaks nor differentiation of sampled second derivatives.

R867 proves that angular derivatives of the true $q,H$ continuous up to one of the four Enneper characteristic marks require
$$
 D_{\ell\ell\ell}(0)=4(1-5T^2)/(1+T^2)^5\ \in(-1,0).
$$
The stated regularity class therefore has no exact solution for this frozen material. This conclusion supplies no quantitative lower bound on an arbitrary finite Gram tolerance. The original fixed-target numerical diagnostics and their costs stay attached to that same input. R870 gives a separate compatible material with the full inner Enneper germ; R871 constructs angularly nonanalytic true isometric bendings on its inner collar. The remaining extension to a flat outer cut requires a different global solution.
