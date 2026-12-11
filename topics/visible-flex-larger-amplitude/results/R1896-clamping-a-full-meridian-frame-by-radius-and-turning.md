# Clamping the full spatial end frame of a real shoulder by its meridian radius and turning

**Status: proved for the relative end-frame control and its application on the R1808 waist.** The actual balanced waist and the finite waist of R1892 both have a fixed, positive-width region in which a change to two scalar functions on the free side supplies all three independent terminal frame rotations of every meridian. The controls have compact support and preserve the exact meridian speed. The complete functions of material angle and time can be controlled together. Small changes of the outer spatial germ, including its rigid position, can consequently be attached with their full material two-jets. This is a local result in the space of spatial germs. The other two metric rows in the adjusting strip have to be imposed separately.

## A terminal-frame derivative with no division by the Gauss curvature

Work in a meridian arclength coordinate $s$ about a fixed origin. For a smooth regular space curve $X$ of unit speed put $\rho=|X|>0$, $n=X/\rho$, $\beta=\sqrt{1-\dot\rho^2}>0$. Its moving positive orthonormal frame is
$$
    e_1=(\dot X-\dot\rho n)/\beta,\qquad b=n\times e_1,\qquad R=(e_1,b,n).
$$
Use the matrix $[a]_\times v=a\times v$. There is a scalar $w$ such that
$$
   \dot R=R[(0,A,w)]_\times,\qquad A=\beta/\rho,\qquad
   \dot X=\dot\rho n+\beta e_1,\qquad w=\ddot X\cdot b/\beta .
$$
Conversely this initial value equation and $X=\rho n$ give the specified unit speed exactly for any such $\rho,w$. All constructions may use a different arclength coordinate along each material meridian, through $ds=\sqrt E\,dx$. This change leaves the material angle fixed and is undone when computing the angular and mixed metric entries.

Fix an open interval $I$ strictly within the meridian. Change $\rho$ by $\eta$ and $w$ by $\xi$, compactly supported in $I$. The infinitesimal terminal rotation in spatial coordinates, meaning the axial vector of $\delta R(L)R(L)^T$, is
$$
    \mathcal L(\eta,\xi)
       =\int_I(n\,\xi+b\,\delta A)\,ds,\qquad
    \delta A=-\frac{\beta}{\rho^2}\eta
             -\frac{\dot\rho}{\rho\beta}\dot\eta .
$$
Indeed differentiating $(\delta R)R^T$ cancels the terms containing the unperturbed skew matrix. Integration by parts therefore gives
$$
    \mathcal L(\eta,\xi)=\int_I(z\,\eta+n\,\xi)\,ds,\qquad
    z=\left(b\frac{\dot\rho}{\rho\beta}\right)^{\!\boldsymbol\cdot}
                  -b\frac{\beta}{\rho^2}.
$$

The range is all of $\mathbb R^3$ unless $X(I)$ is a straight segment. If a nonzero constant vector annihilates the range, testing $\xi$ forces $n(s)$ into its fixed orthogonal plane throughout $I$. Since $\dot n=(\beta/\rho)e_1$ never vanishes, $b$ is the constant unit normal to that plane, and it is parallel to the proposed annihilator. Testing $\eta$ now gives
$$
   z=b\,\frac{\rho\ddot\rho+\dot\rho^2-1}{\rho^2\beta^3}=0.
$$
The unit-speed curve is planar about the origin. Differentiating $\dot X=\dot\rho n+\beta e_1$ with $\dot e_1=-A n$ gives
$$
   \ddot X=\frac{\rho\ddot\rho+\dot\rho^2-1}{\rho}
                         \left(n-\frac{\dot\rho}{\beta}e_1\right).
$$
It is thus straight on $I$. Conversely a straight segment with $\beta>0$ lies in a plane through the origin, has constant $b$, and satisfies this scalar equation. The $n$ vectors span that plane. The missing third direction is genuine on exactly this class.

Choose a smooth nonnegative cutoff $\chi$, compactly supported in $I$ and positive on a connected smaller interval on which the curve is not straight. Then
$$
       W=\int_I\chi(nn^T+zz^T)\,ds>0.
$$
For any desired infinitesimal rotation $a$ one explicit right inverse is
$$
     \xi=\chi n^TW^{-1}a,\qquad
     \eta=\chi z^TW^{-1}a .
$$
In particular, first fix these three pairs of perturbing functions at the reference curve. The nonlinear terminal rotation obtained by adding their linear combinations has identity derivative at the origin in the logarithm chart centered at the reference terminal frame. The ordinary three-variable inverse function theorem gives a unique small combination in this slice for each nearby terminal rotation. If the reference and the targets depend smoothly on the angle and time, and the curve is not straight on that same subinterval for any parameter, the least eigenvalue of $W$ has a uniform positive minimum by compactness. Local inverses agree by small-solution uniqueness. They define one smooth periodic choice over the parameter family, including any endpoint times by one-sided extension. For a fixed reference and fixed adjusting width this inverse has no derivative loss in the material angle. In local rotation coordinates it is a smooth map of $(q,t,a)$ into three scalar coefficients, evaluated at the desired rotation vector $a(q,t)$. Its value is zero at $a=0$. On each bounded small $C^k$ neighborhood, differentiating this finite-dimensional map and using the chain rule gives a $C^k$ control bound by a constant times the $C^k$ norm of $a$, for each fixed integer $k$. The constants may depend on the reference derivatives and on the width. This statement concerns matching the terminal frame, before differentiating the resulting position to form the angular metric rows. A target equal to the initial reference needs zero correction. The hypothesis uses a smooth reference on the adjusting interval. It does not claim this coefficient construction introduces extra spatial derivatives on an arbitrary $C^2$ input.

### A finite realization criterion

The preceding three-parameter slice also gives an explicit sufficient test for a given finite terminal rotation. Denote the linear maps from its parameter $a$ to $(\eta,\dot\eta,\xi)$ by rows with respective supremum operator norms $H_0,H_1,H_w$. Let $\ell$ be the length of an interval containing their supports. For a proposed parameter ball $|a|\le h$, put
$
 r=\inf\rho-hH_0>0,\qquad p=\sup|\dot\rho|+hH_1<1,\qquad b_*=\sqrt{1-p^2}.
$
The infimum and supremum can be taken on that interval. Define
$
 \begin{aligned}
 L_1&=\ell\left(\frac{H_0}{r^2}+\frac{pH_1}{rb_*}+H_w\right),\\
 L_2&=\ell\left(\frac{2H_0^2}{r^3}+
       \frac{2pH_0H_1}{r^2b_*}+\frac{H_1^2}{rb_*^3}\right).
 \end{aligned}
$
If $hL_1<1$ and $h(L_1^2+L_2)\le 1/2$, then each target rotation relative to the reference with angle $\theta<\pi/2$ and $\sin\theta\le h/2$ is attained. Indeed these constants bound the integrals of the first and second parameter derivatives of the skew driver, by differentiating $A=\sqrt{1-\dot\rho^2}/\rho$. Variation of constants with orthogonal transports gives $\|DR(L)\|\le L_1$ and $\|D^2R(L)\|\le L_1^2+L_2$. For the mixed second derivative the two orders of the two first-order insertions integrate over the two complementary triangles; the single second-order insertion contributes $L_2$. Use the sine chart $F(a)=\operatorname{axial}(\operatorname{skew}(R_a(L)R_0(L)^T))$. Its derivative at zero is the identity, and the same second derivative bound holds because skew projection does not increase the matrix operator norm. On the proposed parameter ball $a\mapsto y-(F(a)-a)$ has Lipschitz constant at most $1/2$ and maps the ball to itself for $|y|\le h/2$. Its fixed point attains the target sine-chart vector. Every generated rotation has angle at most $hL_1<1$, so the sine chart identifies the desired rotation uniquely. The value of $h$ depends on the actual chosen reference and control windows.

## Applying the control on a true noncharacteristic waist

For the real waist of R1820 with $b=.004$, use R1852 on the whole certified boost interval and R1892 on the reciprocal clock. Its transverse tangent at the central circle is a positive vertical constant and the horizontal projected closed circle is strictly convex and surrounds the horizontal origin. Thus $\rho>0$ and $|\dot\rho|<1$ there, uniformly in angle and time. The initial and terminal normal coefficients satisfy $B_{xx}>0$ everywhere. In fact R1852 gives the bound
$$
 B_{xx}>\frac{.010273}{2}\frac{.004-.000054}{1.119}>0
$$
at both ends. During the reciprocal motion $B_{xx}$ is a convex combination of these two actual coefficients. The unit-speed meridional acceleration has normal component $B_{xx}/E$. It is uniformly nonzero on the central circle. Both the exact balanced boost $d^*$ and the stated finite $d_0$ are included.

There is an explicit finite-jet rank test at this actual waist. Write $\kappa_\parallel=(\rho\ddot\rho+\dot\rho^2-1)/(\rho\beta)$ and $\kappa_b=\beta w$, so that $|\ddot X|^2=\kappa_\parallel^2+\kappa_b^2$. Differentiating the frame gives the two determinants
$
 \det(n,\dot n,z)=\frac{\kappa_\parallel}{\rho^2\beta},\qquad
 \det(n,\dot n,\ddot n)=\frac{\beta\kappa_b}{\rho^2}.
$
Their joint Euclidean norm is at least $\beta|\ddot X|/\rho^2$. The projected waist encloses the centered disk of radius $1/2.061$. Indeed its curvature bound makes its support function minus this radius a convex support function, and the remaining body is centrally symmetric about zero. Thus $|X_{xy}|>.48$. The vertical component has $|Z|<.005329$ and the unit meridian tangent is vertical, giving $\beta>.999$. The upper waist radius is below $1.761$ by R1852. The actual speed $u=\sqrt{1+.004^2}\cdot .2415(1+.04904729618807787)$ is below $.254$. The preceding $B_{xx}$ bound is above $.000018$, and hence the joint norm of the two displayed determinants exceeds $.000088$ on the entire waist movie. This is a bound on the four ambient vectors at the centerline; it is distinct from a numerical singular value of a discretized endpoint map.

The analytic positive-width Cauchy development gives actual spatial meridians on a uniform collar. Their meridian speeds, transverse accelerations and centered radial data vary continuously there. After shrinking this collar the nonzero acceleration and positive $\rho,\beta$ persist. Take a smaller protected closed subcollar. On the north side choose a fixed open interval strictly between its edge and the outer edge of the original development, and do the same on the south side. One can choose it in the material $x$ coordinate, transport the cutoff by arclength on each meridian, and pull everything back to $(x,q,t)$ afterward. This produces the positive Gram matrix above for every actual meridian. There is a uniform power bound when narrowing the adjusting interval. Choose a smooth nonnegative fixed bump $\chi_*(v)$ positive on an interior interval of $(-1,1)$, and use $\chi_*\big((s-s_*)/\varepsilon\big)$ in place of $\chi$, with its closure still on the free side. For centers in the above uniform collar, compactness and the two finite-jet determinants give a positive lower bound for the smallest singular value of the matrix with columns $n,\dot n,\ddot n,z$. For sufficiently small $\varepsilon$, independent of $q,t$, the continuous Gram matrix satisfies
$
             \lambda_{\min}(W)\ \ge c\varepsilon^5 .
$
In fact for a unit test vector $a$, Taylor expand $a\cdot n$ and $a\cdot z$ through degree two around $s_*$. On the rescaled interval the weighted squared norm of each quadratic polynomial bounds the sum of the squares of its three coefficients by a fixed positive factor. Returning to $s$, the respective coefficients of derivatives of order $j$ receive weights $\varepsilon^{2j+1}/(j!)^2$. The squared $L^2$ norm of the degree-three remainder is at most $C\varepsilon^7$, uniformly by the smoothness of the reference. The inequality $|p+r|^2\ge |p|^2/2-|r|^2$ then leaves a positive multiple of $\varepsilon^5$ times $|a\cdot n|^2+|a\cdot\dot n|^2+|a\cdot\ddot n|^2+|a\cdot z|^2$ evaluated at $s_*$, less $C\varepsilon^7$. The finite-jet rank absorbs the remainder. In particular the right inverse displayed above has weighted control norm $(\int(\eta^2+\xi^2)/\chi\,ds)^{1/2}\le C\varepsilon^{-5/2}|a|$, with zero contribution where the controls vanish. Bounds on higher derivatives follow by differentiating the fixed smooth cutoff and the smooth right inverse. The constants in this collar-width inequality depend on the chosen analytic waist and are not claimed as directed numerical bounds.

The two controls operate outside the retained exact common-metric waist. They also apply at the material mirror meridians, where the frame directions may be planar. There the variation of the radius supplies the third missing rotation.

For an outer meridian germ with the same prescribed positive meridian speed, first set the desired $\rho$ and $w$ on a short outer open collar using the actual target position and its derivatives. Extend their small changes toward the reference with a cutoff disjoint from the adjusting interval. Integration across this outer open collar determines the needed frame at its entrance. The right inverse on the inner adjusting interval supplies exactly that frame. Uniqueness of the rotation equation then identifies the entire target germ. Both rims agree on open neighborhoods, so the material angular derivatives are the derivatives of the same physical position there. In particular this gluing preserves $X,X_x,X_q,X_{xx},X_{xq},X_{qq}$ on the two protected sides. An outer rigid rotation and translation change its radius, terminal frame and spin in precisely this way and leave its prescribed meridian speed unchanged. This relative conclusion holds for sufficiently small changes of the germs. It provides no global determinant or nonlinear radius bound for arbitrarily large end rotations.

Holding the two material germs fixed, this calculation also describes all local changes that preserve the meridian speed on the regular radial branch. Every such smooth curve has the data $\rho,w$ from the first formulas, and its initial frame and those data determine it by uniqueness of the rotation equation. For changes supported between the two germs, the three components of the outer-frame mismatch are the only endpoint equations once the terminal scalar jets are prescribed. In a neighborhood where the correcting interval above is available, decompose any variation into its component in $\ker\mathcal L$ and its three right-inverse components. Solving for the latter by the parameter-dependent implicit function theorem leaves unrestricted small changes in the former, with the true outer frame attained. The remaining angular and mixed metric rows are functions of this resulting physical immersion and still give two independent field equations. Recovering $w$ from a position uses two meridional derivatives; the zero angular derivative loss of the three-component terminal control does not bound a right inverse for those remaining field equations.

## One position for all three numerical metric errors

For the finite R1876 disk the material speed at the exact cut can differ slightly from that of the analytic balanced endpoint used to construct a shoulder. Exact two-jet matching in a numerical shoulder consequently uses the speed $E=|X_x|^2$ and $E_x=2X_x\cdot X_{xx}$ of the actual chosen target on both rims. A Hermite lift of these two scalar data can be made before developing the shoulder. Subsequently the reference metric for the complete candidate is taken from the resulting initial position itself.

There is also a direct relative construction when an approximate terminal rotation has been obtained. For positive $\rho$ and $E-\rho_x^2$ write $\beta=\sqrt{E-\rho_x^2}$ and $A=\beta/\rho$. Evolve the above frame in $x$ with angular vector $(0,A,w)$, starting at the actual waist frame. If $M=\log(R_{\mathrm{cap}}R(L)^T)$ is in the principal skew logarithm chart, let $\chi_1(x)$ vanish on a full waist neighborhood and equal one on a full cap-rim neighborhood. Set
$$
    \widehat R(x)=\exp(\chi_1(x)M)R(x),\qquad
    \widehat X=\rho\,\widehat R e_3 .
$$
Use the material positions and two-jets at the rims for $\rho,\rho_x,\rho_{xx}$ and both values of $w=X_{xx}\cdot b/\beta$. The new position matches all six material two-jets at the two rims. For example writing $m$ for the axial vector of $M$, $U_0=\rho_x\hat n+\beta\hat e_1$ gives
$$
 \widehat X_x=U_0+\chi_1' m\times\widehat X ,
$$
and with $\beta_x=(E_x/2-\rho_x\rho_{xx})/\beta$ one has
$$
 \begin{aligned}
 \widehat X_{xx}={}&(\rho_{xx}-\beta A)\hat n+
       (\rho_x A+\beta_x)\hat e_1+\beta w\hat b\\
 &+2\chi_1' m\times U_0+\chi_1''m\times\widehat X+
                   (\chi_1')^2m\times(m\times\widehat X).
 \end{aligned}
$$
At the two rims all cutoff derivatives vanish. Thus matching the material cap radii, frames and spins matches the actual position and its meridional derivatives there; periodic angular differentiation gives the other three entries. Within the cutoff region the correction changes $E$, and its actual contribution must be measured. The exact local right inverse instead supplies $M=0$ when its stated smallness and regularity conditions apply. The formula distinguishes both constructions and lets an approximate solver measure its three errors on one actual joined position.
