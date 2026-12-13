# One odd stress test for the closed Airy sphere including the full polar disk

**Proved.** Fix a sufficiently small **nonzero** amplitude in the [exact closed Airy construction](R940-an-exact-nonrotational-embedding-of-a-thick-rotational-sphere-and-a-continuous-material-motion.md). Use material coordinates $t,\theta$ from the waist to the north pole, the prescribed reflection in the waist, and $\pi$-periodicity of the angular data. Write $g$ for the material metric, $X$ for the closed embedding, $B=I\!I$ for its second form with outward normal differential, $Z=\partial_\theta$. Set
$$
     L=\mathcal L_Z B,\qquad
     S_X^{ij}=g^{ij}\operatorname{tr}_g L-g^{ik}g^{jl}L_{kl}.              \tag{1}
$$
For a smooth symmetric metric variation $h$ with the same half-period and waist symmetry, supported on a compact part of the open positive ramp away from the curvature zero and the terminal circle, the equation
$$
                  X_i\cdot V_j+X_j\cdot V_i=h_{ij}                       \tag{2}
$$
has a global solution if and only if
$$
                    \int S_X^{ij}h_{ij}\,dA_g=0 .                       \tag{3}
$$
The output is at least $C^2$ on the closed sphere. This statement uses the material registration of the static nonrotational embedding. The same assertions hold for the [radially perturbed reference having every even harmonic](R940-every-even-harmonic-of-the-rotational-bending-stress-on-one-closed-Airy-sphere.md) for sufficiently small fixed profile change and sufficiently small nonzero amplitude. The support can be in the indicated internal band of that result. The even inverse used here is the [certified cubic calculation](R940-a-certified-cubic-coefficient-removes-the-even-obstruction-on-the-exact-Airy-sphere.md).

There is also a version for one order of the nonlinear Taylor equations with the lower orders **already matched**. When a new metric coefficient $h$ is allowed on that same band, the residual obstruction is an affine functional of it, with linear part a fixed nonzero multiple of (3). The inhomogeneous value at zero includes the lower orders on the strip and on the true polar disk. In particular a temporal Fourier synthesis at a given Taylor order need only remove one scalar per odd temporal coefficient in the class where simultaneous reflection of angle and temporal phase preserves the data. We do not assert convergence of a series of such metric changes.

## The angular sectors and terminal data without an angular mirror

Work in ordinary material coordinates for the prescribed variation; to solve the differential equations use the fixed computational assignment of the exact embedding. It commutes with angular reflection. In this proof “even” and “odd” for a tensor refer to its parity under pullback by $\theta\mapsto-\theta$. Thus in the odd sector its diagonal entries are sines and its mixed entry is a cosine series **with a possible mean**. Only even angular frequencies enter in either sector. At $e\ne0$ the reference tensors themselves are even. Coefficients of a prescribed parity may always be obtained by projection.

The exact nonlinear disk response used in the [actual sphere inverse](R940-an-approximate-differential-inverse-for-the-actual-Airy-sphere-with-a-scalar-residual.md) extends to fields of period $\pi$ without any imposed reflection. We detail this to keep track of the missing mean. Use the notation of (3) through (8) of the [ellipsoidal disk](R940-an-exact-nonlinear-boundary-map-on-the-entire-ellipsoidal-cap-with-all-even-frequencies.md), including $Q=U+iV$ on that disk. Take $A_j,B_j$ complex at $e^{-ij\theta},e^{ij\theta}$ respectively for $j>0$ even. The mean $Q_0$ is real, since the imaginary mean obeys $y(V_0)_y=-2V_0$ and must be bounded at the pole. With $T_j$ now the signed complex Fourier coefficients of the **real** quotient $T=|Q|^2/(1+dU)$ there, (4) becomes
$$
 \begin{aligned}
 y Q_0'+2Q_0&=\gamma T_0,\\
 y A_j'&=(j-2)A_j+(\gamma-jd) T_{-j},\\
 y B_j'&=-(j+2)B_j+(\gamma+jd) T_j .
 \end{aligned}
$$
Use a complex $a$ at the pole with $Q_*=c+a e^{-2i\theta}$ and
$c=(\sqrt{1+d_0^2|a|^2}-1)/d_0$. The identity
$|Q_*|^2=(2c/d_0)(1+d_0\operatorname{Re}Q_*)$
is unchanged. In the regular Cartesian frame at the pole the limiting tensor is the constant tensor from the disk proof with its axes rotated by half the phase of $a$ (with the sign determined by the angle convention). Equivalently apply the rotation of the angular variable that makes $a$ real to compute that limit. The tensor depends smoothly on the real and imaginary parts even at zero, since the scalar part depends on $c$ and the trace-free pair is linear in $(\operatorname{Re}a,\operatorname{Im}a)$.

The integral equations (7) of the disk proof with these right sides give a real analytic response on a small ball. Indeed the absolute Fourier norm controls complex conjugation and real part, and the same pole subtraction makes the forcing divided by $y$ quadratic, with Lipschitz constant of order the ball radius. The radial exponents and the uniform bounds of the mode integrals are unchanged. Complexify the real components for analytic dependence, or iterate the real convergent power series on smaller balls. The same frequency support and multilinear estimate proving (7) of the actual sphere inverse applies with signed indices. Thus the returned mean and $B_j(1)$ vanish to second order and their differential at small input satisfies the required low smallness and higher bounds. The disk immersion itself has derivatives in the input through any fixed order for sufficiently regular data. This follows by integrating the frame and position with a fixed initial frame in a regular chart. The pole tensor plus its vanishing remainder has the same uniform estimates after input derivatives; the convergent linear frame integrals on fixed bounded paths may be differentiated. The spatial frame derivatives follow from the frame equations, giving two spatial derivatives of position at the pole as well. In particular the same disk response can be used for nonlinear Taylor coefficients.

At the terminal circle use
$$
       u=(Af B_{\theta\theta}-1)/A^2,\qquad v=f B_{t\theta}/A,\qquad b_*=\sqrt T
$$
in the scaled convention of the cubic proof, now with $T$ denoting the terminal latitude. The disk takes the negative coefficients of $u+i v/b_*$ and returns its positive coefficients and mean. The imaginary mean of the trace must vanish. For an odd increment with $u_j$ a sine and $v_j$ a cosine amplitude the negative and positive coefficients of that increment are
$$
               i(u_j+v_j/b_*)/2,\qquad i(v_j/b_*-u_j)/2
$$
respectively. At the symmetric reference this gives the odd terminal equations with linear part $q_j(T)-b_* p_j(T)$ in the geometric unknowns of (8) of the actual inverse. Here $p,q$ denote the two shape variation fields on the computational strip. The actual derivative of the disk correction satisfies (3) of the [coupled Airy inverse](R940-the-coupled-Airy-inverse-including-the-mean-resonance-and-elliptic-side-terms.md), exactly as for the even sector. The remaining odd terminal row is the condition on the mixed mean. We will first leave that row out.

## An inverse with one added scalar and no imposed mixed mean at the top

Any direct metric perturbation produces known terms in the geometric equations in the fixed computational assignment. To see this explicitly, write its pulled-back metric change as $g_1$, and use the second form variation $m B+L_1$ where $m=\tfrac12\delta\log(|K_g|\det g)$ and $L_1$ has the three entries in (8) of the actual inverse with the assignment held fixed. The direct metric term vanishes near the parabolic latitude by support. Thus it is smooth with no division by a vanishing curvature. This gives the full linearized Gauss constraint. In the two Codazzi rows insert the direct variation of the metric connection and $m B$ as known sources. At an exact base there is no residual error in (9) of that inverse. There is no equation to restore the original computational form on varying the surface; here we solve for general variations of the second form in one given chart.

For the even sector the cubic proof gives the actual inverse without its added scalar, by choosing the waist normalization. In the odd sector impose $p_2(l)=0$ with a sine coefficient, $l$ the waist, and add a scalar source $\lambda S(t)\cos(2z)$ to the second equation in (1) of the coupled proof. This function $S$ is the fixed interior profile with $\int Y_2 S\ne0$, unrelated to the stress (1) above. We show that the resulting equations, omitting just the terminal mixed mean, have a linear inverse with the same derivative bounds as in the coupled proof.

For clarity use $a,b,J,F,H$ as in (1) of the coupled proof. Now $p$ is odd and $q$ even. The scalar equation (8) there holds on the sine amplitudes of $p$. Write $A=a p+b q+F$. The mixed mean is propagated by
$$
 q_0(l)=0,\qquad q_0'=(t b p-a q+H+J)_0 .                               \tag{4}
$$
The mean of the added angular source is zero. At nonzero frequency $j$ the end rows and reconstruction are
$$
 \begin{aligned}
 p_j'(l)&=A_j(l),\\
 p_j'(T)+j b_*p_j(T)&=A_j(T)-j\big(g_j+\mathcal B_j(p(T),q(T))\big),\\
 q_j&=-(p_j'-A_j)/j .
 \end{aligned}
$$
The new slope of the second-mode terminal defect in the added scalar, when taking the old iterates in all the small terms, is $-2\int Y_2 S/Y_2(T)$, since angular differentiation of the cosine in the forcing supplies $-2\sin(2z)$. Take the same affine iteration: update (4) by integration, all positive modes by (8) of the coupled proof using the new scalar only for the derivative of its source, then the nonzero $q_j$ by the displayed reconstruction. The estimates (5) through (11) there are unchanged. In (4) the differentiated product in $J$ has zero mean, and the other two terms in $J$ are small bounded multiplications. Thus the new mean step has the same required low and high bounds.

At a fixed point the defect $\mathcal E$ of the second equation satisfies $(\partial_z+b)\mathcal E=0$, since this is now odd and all its sine coefficients vanish by the scalar equation and the first row. The homogeneous solutions are multiples of the positive integrating factor $\exp(-\int_0^z b(t,x)\,dx)$. Their mean is zero by (4), so the defect vanishes. This verifies the inverse including the mean evolution. In particular $\lambda=\lambda(h)$ is a real linear functional of the input data with the normalization specified above. At this point it remains possible that $q_0(T)$ is incorrect.

## The period forces the last odd terminal equation

Suppose $\lambda=0$. Consider first the ordinary linear problem with the odd input. The metric and its first derivatives are unchanged in a collar of the waist. The meridian unit vector at the waist is still constant to first order because the mixed second entry there remains zero. The normal curvature on the unit-speed planar waist has variation of zero mean by oddness, and period $\pi$. It gives a periodic frame variation and a closed curve variation: the turn on every half-period has zero variation and the tangents on opposite halves remain negatives of each other to first order. Choose any initial frame and point variations and integrate on the waist. Now propagate these along the strip by the longitudinal frame and position equations. The result is periodic. The angular equations hold because their defects have zero initial values and a homogeneous longitudinal equation by linearized Gauss and Codazzi. This is the same compatibility argument as in the realization of the exact sphere.

On the other side the matched pole input gives a genuine periodic disk variation. At their common boundary the metric is fixed, and the two second form variations have equal angular entries and equal nonconstant mixed entries. Their mixed difference is a constant, say $d$, in the coordinate entry $B_{t\theta}$, since $A,f$ are constant on that circle. We show $d=0$ from the **position** period.

At each point of the terminal circle compare the two infinitesimal orthonormal frame variations on the actual base immersion. Their difference is multiplication by the skew map $w(\theta)\times$. Use the frame consisting of unit meridian, unit angular tangent and normal. Differentiating the frame difference in angle, the base frame terms cancel, leaving only the change of the angular connection. The tangent connection agrees by the metric, and the two components in the angular derivative of the normal differ by $d/\sqrt{g_{tt}}$ in the unit meridian direction and zero in the angular direction. Here $g$ denotes the material metric at the terminal level. Therefore
$$
                w_\theta=c\,X_\theta,\qquad
                c=\pm d/(\sqrt{g_{tt}}\,\sqrt{g_{\theta\theta}})
$$
with a constant sign set by the orientation. Indeed the only skew map rotating meridian and normal with that rate and fixing the angular tangent is rotation about it. Thus $w=c X+w_0$ on the boundary. The difference of position variations has angular derivative $w\times X_\theta$ because the angular lengths agree. Integration gives
$$
                          0=c\oint X\times dX .
$$
The vector integral is nonzero: it tends to that of a round circle of positive radius as the parameters tend to zero. This proves $d=0$ for the small examples. After a single infinitesimal rigid alignment at one boundary point the full variations agree on the boundary, including the frame. The remaining shape entry agrees by linearized Gauss since $B_{\theta\theta}>0$. Thus there is a joint solution with two continuous derivatives, and reflection gives the second half.

For even data the terminal equations already match the entire trace including both means. Start at the disk and propagate towards the waist. Periodicity then holds by the same frame equations. The mixed entry vanishes at the waist, so it is planar to first order and the reflection is available. An infinitesimal rigid alignment may be chosen so that this plane is fixed. The even solution and odd solution may be added. This proves sufficiency of $\lambda(h)=0$ for (2).

## Identifying the one functional

The field $L$ in (1) is the variation of the second form under angular shifts, which preserve the metric. Consequently it satisfies linearized Gauss and the homogeneous Codazzi equations. In two dimensions they imply
$$
                 S_X^{ij} B_{ij}=0,\qquad \nabla_i S_X^{ij}=0 .
$$
Indeed the first equality is the determinant differential up to the metric factor, and the divergence is the contracted Codazzi defect. For a solution of (2) decompose $V$ into tangential and normal parts. In the variation of the metric the normal part is a scalar multiple of $B$ and the tangential part is a symmetrized covariant derivative. Integration against (1) gives (3). This argument applies piecewise at the two joins; the normal fluxes of the stress agree since the angular derivatives of the second forms have common traces. At a pole the angular derivative of the tensor in the rotational action is bounded in orthonormal frames by the disk estimates, including the limiting constant tensor and the weighted angular remainder. The boundary term on a shrinking polar circle tends to zero. There is no singular term.

The stress is odd as a tensor, so its pairing with even data is zero. It is nonzero on some admissible odd data. For example in the unperturbed Airy family, on a small internal positive band take only $h_{tt}=\chi(t)\sin(2\theta)$ and the reflected copy. Here $S_X^{tt}=(\partial_\theta B_{\theta\theta})/\det g$ and
$$
 B_{\theta\theta}=\frac1{Af}
                  +\frac{e A}{\sqrt\sigma f}\,Y_2(t)\cos(2\theta)
                  +o(e)
$$
in low angular norms by (4) of the cubic proof. Take a nonnegative cutoff where the limiting $Y_2$ is positive. This gives a nonzero integral for sufficiently small $e\ne0$. It also works under a small positive-side profile change with the retuned limiting $Y_2$. More generally the every-harmonic result linked above shows that one may use any positive even frequency on its prepared band.

Thus $\ker\lambda$ is contained in the kernel of the nonzero functional (3) by the sufficiency just proved and the stress necessity. A linear functional with this property cannot be zero, and its kernel has codimension one. Therefore the two kernels are equal and the functionals are nonzero scalar multiples of each other. This establishes (2) exactly under (3). If one wants the homogeneous odd kernel prior to the normalization, it is precisely the angular variation of the second form, up to scale. This variation is an exact solution and its computational sine coefficient $p_2(l)$ is nonzero by the waist expansion, angular registration close to the identity, and $s>0$. Subtract its multiple to set the normalization to zero and use uniqueness of the augmented inverse. The corresponding position kernel also allows infinitesimal rigid motions.

## One order of a nonlinear continuation on the same strip

Here are precise conventions for using this inverse at a given Taylor order. They avoid extending a free metric perturbation across the pole. All metric changes are supported on the indicated interior band and its reflection. Use the fixed assignment of the exact closed example on the strip. At every order impose Gauss by solving for the $tt$ entry from the angular and mixed entries, possible since the angular entry is positive. On the polar disk use the full analytic response to the terminal negative coefficients. Here the metric changes are supported off that disk.

Suppose a finite jet through order $j-1$ of the strip and disk equations, periods and reflection has been obtained, starting with the exact nonrotational example at order zero. Substitute the known terms in the nonlinear equations at order $j$. The new unknown shape entries enter linearly by (8) of the actual inverse in fixed coordinates. The $tt$ entry has in addition the known coefficient of the determinant equation from lower orders; it is a smooth source divided by the angular entry and involves no division by curvature. The new direct metric coefficient enters by the same variation of the connection and determinant as in the first-order argument. The remaining Codazzi terms are known sources. At the polar circle the new terminal correction is its linearization **plus** the known coefficient from the analytic response applied to the earlier inputs. The imaginary mean of the disk field is identically zero at every order. The exact waist reflection keeps the mixed entry zero there. In particular the two inverses just proved apply to these projected equations, and the odd scalar $\lambda$ is affine in the new metric coefficient. Its linear part is precisely the preceding odd test, independently of the earlier jet.

For clarity the omitted terminal mean in this procedure still follows when $\lambda=0$. On the strip and disk integrate formal frame and position series through order $j$ with their common lower coefficients, using the compatible equations coefficientwise. At the terminal circle the only possible discrepancy is in the mixed mean at order $j$ and is a constant scalar at that order. To start at the waist, the only possible period obstruction there is the total curvature: its value must be $2\pi$ through the working order, since the speed is one and the mixed entry vanishes. The possible mixed discrepancy does not obstruct this condition, as follows.

Use the meridian, angular and outward normal frame in orthogonal material coordinates near the two ends and a smooth orthonormal frame, obtained by Gram-Schmidt from these coordinate vectors, elsewhere. The angular derivative connection is a skew matrix. For a family satisfying the strip equations through order $j$, the angular holonomy on the waist is conjugate by longitudinal parallel transport to the angular holonomy at the terminal circle, through that order. This follows by integrating the zero-curvature identity on the rectangle with the angular seam cut. The two vertical transports on its sides agree by periodicity of all coefficients. The terminal angular holonomy equals the identity through order $j$ even with the possible mixed discrepancy. Indeed the difference from the disk holonomy at order $j$ is given by integrating the base-frame skew generator of that discrepancy, which is rotation about $X_\theta$ with constant coefficient as above. Its integral is zero since $\oint dX=0$. This calculation establishes the waist total turn assertion for the combined data independently of any reflection of their lower orders. At the waist the angular connection is a single planar rotation with integral the total curvature, so equality of its holonomy to the identity through order $j$ gives the required turn through that order. Period $\pi$ of the scalar coefficients then gives opposite tangent vectors on the two half-periods and closure of the position jet.

Starting on this closed waist, propagate to the terminal circle and compare with the disk. The difference there at order $j$ after alignment through lower orders is governed by the base equations for $w_\theta$ and the position difference proved above, since lower differences vanish. The same nonzero vector area forces the last mean to match. A rigid alignment at that order and reflection therefore yield closed jets through order $j$.

For this use there is a fixed finite derivative cost per order. For example, on the compact strip, with the reference and all lower data bounded in $C^{r+30}$ and the direct metric coefficients of that same class, the order-$j$ shape coefficients can be obtained in $C^r$ for each fixed $r\ge 4$ for which the base inverse estimates apply. The metric curvature costs two derivatives; the remaining Codazzi forcing uses one derivative of the shape and connection, and the disk coefficient bounds in weighted angular norms cost at most two derivatives for summation from ordinary angular norms. The new terminal data are sums of multilinear coefficients of the analytic disk response, with at most one high input norm per product as in (7) of the actual inverse. The coupled estimate then costs five more orders, and the direct coefficient operations and fixed chart change fit within the stated margin. The polar position has the two derivatives and parameter jets justified above, without any requirement of arbitrarily high Cartesian derivatives at the pole. For any prescribed finite list of orders the original base construction may use a correspondingly higher fixed regularity. In the smoothing proof one can raise the maintained low norm from 200 to a fixed $R\ge200$, shifting both low and high indices and interpolation indices by $R-200$. The inverse estimates have the same fixed loss and the same exponents in that proof: product and derivative estimates at the shifted low norm follow by the same bounds on the chosen small ball. For the prepared radial profile choose the finite irregularity threshold above all those orders. This argument is for finite jets; it imposes no uniform growth bound in the Taylor order.

## Angular bounds whose low smallness does not shrink with the order

There is a refinement for both parity sectors. Suppose the base coefficients have arbitrary angular regularity, with the same first radial derivatives of $a,b$ as used in the scalar equation. In the weighted angular estimates (5) through (11) of the coupled inverse, including their odd version, the smallness radius of the **low** coefficient norms can be fixed independently of the requested high angular order.

Indeed, for $r\ge1$ and signed convolution indices,
$$
        (1+|i+k|)^r\le 2(1+|k|)^r+C_r(1+|i|)^r .
$$
Split at $|i|=(2^{1/r}-1)(1+|k|)$. With $k$ the unknown field index, the weight ratio $w_{|k|}/w_{|i+k|}$ in the Airy estimate still costs at most $C(1+|i|)^{1/6}$. Thus in (5) there the coefficient multiplying $[p]_r$ is at most $C|A|_1$ with $C$ independent of $r$, while the other term is $C_r|A|_{r+1}[p]_0$. The potentials and the grouped products after the $t_+^3$ factor use this estimate once on the unknown, grouping all coefficients first. The scalar Green estimates have constants independent of $r$, including the boundary factors. All exceptional single-frequency insertions, such as data proportional to $\lambda S$ and products from a trial $\lambda$, can be bounded by $C_r$ times the **low** norm of the trial, since $\lambda$ is scalar. In the positive-mode reconstruction the derivative divided by $j$ uses the same diagonal estimates. The mean step is entirely controlled by the low norm.

For the disk derivative, on an order $n$ product with one variation mode $k$ and $n-1$ data modes $i_l$ the output weight is at most
$$
     2(1+|k|)^r+C_r n^r\sum_l(1+|i_l|)^r .
$$
Summing the first term on the multilinear estimate from the disk gives $C|v|_0|w|_r$ with $C$ independent of $r$, since the correction starts at order two. The other term gives $C_r|v|_r|w|_0$ on any fixed smaller low ball. Hence the coefficient of the high trial norm in (10) of the coupled inverse is bounded by $C\delta$ independently of $r$. The iteration first contracts in the low norm. After reducing that low radius once so $C\delta<1/2$, summation of successive differences lifts the same solution to every finite angular order for which the sources and coefficients have the required bounds. This assertion does not require arbitrary radial derivatives of a finitely regular profile. Recovery of mixed derivatives is limited by the available radial regularity in (1) of the coupled proof.
