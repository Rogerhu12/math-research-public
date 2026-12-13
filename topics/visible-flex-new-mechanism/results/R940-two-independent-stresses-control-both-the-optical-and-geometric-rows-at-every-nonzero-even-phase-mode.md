# Two independent stresses control both the optical and geometric rows at every nonzero even phase mode

**Proved.** Work at one sufficiently small fixed nonzero amplitude of the [closed Airy sphere](R940-an-exact-nonrotational-embedding-of-a-thick-rotational-sphere-and-a-continuous-material-motion.md) with the [positive-band preparation](R940-every-even-harmonic-of-the-rotational-bending-stress-on-one-closed-Airy-sphere.md). Keep the fixed angular translations of this embedding as the reference family. For the linearization that also keeps the characteristic return conjugate to its original rotation, there are two independent scalar rows on material metric variations supported in the prepared band and its reflected copy:

* the odd geometric stress of the [closed differential](R940-one-odd-stress-test-for-the-closed-Airy-sphere-including-the-full-polar-disk.md);
* an even stress measuring the change of optical length after the physical waist amplitude has been adjusted by the [cubic inverse](R940-a-certified-cubic-coefficient-removes-the-even-obstruction-on-the-exact-Airy-sphere.md).

For every nonzero even phase frequency a **single static material perturbation** in the meridian-meridian entry, using that angular frequency and a choice of radial profile, independently prescribes the two phase coefficients. The mean of the optical row can also be prescribed, using a static axial perturbation. The geometric stress has zero phase mean. The controls can be supported in any chosen open subband. We prove a nonzero test for the optical row by calculating its limit on compact profile changes as the nonrotational branch approaches the rotational sphere. This uses the actual vanishing of the auxiliary Codazzi forcing at the selected amplitude.

These statements include solvability of the material coordinate equations at the level of the differential. They give finite Fourier control, with no asserted bound on the cost at high phase frequency.

## The optical row of the fixed-coordinate linearization

Use $t,\theta$ as material coordinates on the north half, with $l=-a$ the waist and zero the parabolic level, and write $\hat t,z$ for the computational strip of the [actual inverse](R940-an-approximate-differential-inverse-for-the-actual-Airy-sphere-with-a-scalar-residual.md). For a static metric variation $h$ supported in the indicated positive band, separate its even and odd parts by reflection in angle. At first use its even part. Solve the physical linearized shape equations with **zero auxiliary scalar** by the cubic result, taking the material coordinates fixed. In computational coordinates denote its two geometric unknowns by $p,q$ as in (8) of the actual inverse. In particular on $\hat t\le0$ the shape variation has entries
$$
           s(-\hat t p\,d\hat t^2+2q\,d\hat t\,dz+p\,dz^2)
$$
with $s=e^{-h_0/4}$ and $h_0=\log(K/\hat t)$ for the computational metric, using $h_0$ to distinguish it from the input variation. There is no direct metric change on this part. Write $\rho$ for the scalar in the base second form $\rho(\hat t\,d\hat t^2+dz^2)$. Define
$$
           \mathcal P(h)=
          \int_l^0\sqrt{-\hat t}\,
                        \left\langle s p/\rho\right\rangle_z\,d\hat t .     \tag{1}
$$
The convention is to use the even part in (1) also for a general input. Thus $\mathcal P$ is well defined independently of the odd compatibility row. The latter is the integral of the angular stress $\operatorname{cof}_g(\mathcal L_{\partial_\theta}I\!I)$ against the input.

Once the geometric row vanishes, (1) is precisely the extra obstruction to the coordinate recovery. In the even sector this is (10) of the [material angle inverse](R940-a-fixed-principal-operator-for-the-moving-belt-and-a-separate-inverse-for-the-material-angles.md). In the odd sector $p$ is odd and $q$ even; the two scalar transports in that proof now have $U_-(\hat t,z)=U_+(\hat t,-z)$ and the initial function is even. At the terminal level the positive function must be even, so its sine coefficients are canceled by the initial cosine coefficients with the same denominators $\sin(j\gamma)$ and there is no mean equation. The additive constant in the initial angular variation is free. The same integral for $\xi/\hat t$ gives regularity. In particular no choice of the residual angular phase, whose shape variation is odd, changes (1).

There is an equivalent expression by following the positive asymptotic direction. In fixed computational coordinates, variation of its slope is
$$
                     -s(q+\sqrt{-\hat t}\,p)/\rho .
$$
Indeed the polynomial for the slope at the base is $\rho(\hat t+\omega^2)$ and the displayed shape variation gives the derivative at $\omega=\sqrt{-\hat t}$. Therefore the mean displacement variation of the positive flow from $l$ to zero equals $-\mathcal P(h)$ for even input, by integration along the unperturbed translations. This expression also works in material coordinates with the **fixed base** angle changes at both ends included.

## Why the functional is a local stress

At fixed amplitude the estimates of the coupled inverse and the scalar elimination show that $\mathcal P$ is a distribution in the open positive band of finite order, for instance bounded on compactly supported inputs by $C_e\|h\|_{C^{30}}$. In fact the direct curvature change uses two derivatives of the metric and the differentiated Gauss expression in the Codazzi sources uses at most one more. Only the low estimates of the coupled inverse and one continuous angular trace are needed here. We use variations on the north band and copy the variation by reflection into the south. Densities on the north are understood with this convention. The functional is even in angle.

Any compactly supported infinitesimal deformation of the embedding inside the band gives zero value in (1) on its induced metric change. Indeed, first project the deformation to the angular symmetries of the even problem, by using the ambient symmetries of the base. Equivalently project its metric and second form variations as tensors: the homogeneous coordinate assignment, the base equations and the even inverse respect the same reflections. The resulting shape variation is supported in the band. By the uniqueness in the even sector it is exactly the one the inverse gives, and it vanishes on the negative part. This also applies after averaging over the half-period. In particular tangential and normal test variations show that the representing distribution is divergence free and annihilates $I\!I$. Denote the stress so obtained by $S_{\rm opt}$. It is a local statement, without an assertion of a globally smooth stress across the curvature zero. We use $S_{\rm ang}$ for the other, odd stress.

We justify the local square integrability needed in the [two-branch projection theorem](R940-static-material-controls-detect-every-nonzero-phase-mode-of-each-visible-stress-on-the-exact-Airy-sphere.md). In meridian arclength on the positive collar eliminate the angular-angular density by the algebraic relation as there. The two remaining unknown distributions solve a first-order elliptic system with a smooth enough zero-order term, since the normal form is positive definite and the angular curvature is separated from zero. At least 100 continuous coefficient derivatives are available. Locally the unknowns start in $H^{-33}$, by the above distributional bound and the Fourier inequality controlling 30 uniform derivatives from $H^{33}$ in dimension two. We give the finite bootstrapping detail.

On a small coordinate patch extend the principal coefficients to a torus by cutting off their differences from the center so they stay uniformly close to the constant elliptic matrix system. Extend the lower coefficients smoothly to the needed order. For the resulting operator $P_0$ the estimate
$$
       \|u\|_{H^1}\le C(\|P_0 u\|_{L^2}+\|u\|_{L^2})
$$
holds first on smooth functions by Fourier inversion of the constant symbol and absorption of the small change in the principal part. It holds if both quantities on the right are finite by convolution and weak compactness. The commutator of a Lipschitz coefficient times a first derivative with the smoothing has bounded $L^2$ norm on $L^2$ inputs: integrate by parts to bound the kernel by a constant times the mollifier and the product of its derivative with displacement, uniformly integrable after rescaling.

If the unknown is locally $H^{-m}$, $1\le m\le33$, multiply it by a compact cutoff to obtain $u$ with $P_0u\in H^{-m}$ since the cutoff commutator is order zero. Apply the preceding estimate to $\langle D\rangle^{-m}u$ on the torus, with Fourier symbol $(1+|\xi|^2)^{-m/2}$. The additional commutator lies in $L^2$. Indeed
$$
    |\langle\xi\rangle^{-m}-\langle\eta\rangle^{-m}|(1+|\eta|)
        \le C_m \langle\xi-\eta\rangle^{m+1}\langle\eta\rangle^{-m}
$$
by the mean value estimate if $|\xi-\eta|\le\langle\eta\rangle/2$ and the trivial bound otherwise. Convolution against the weighted absolute Fourier coefficients of the smooth enough coefficients is bounded on $\ell^2$ by summability. This proves a gain of one derivative. Iteration on smaller patches gives $L^2_{\rm loc}$. This argument applies to the prepared radial metric without assuming a smooth radial profile at every order.

## A compact radial change that produces the second stress

We first calculate on the unprepared example, then show uniform persistence. Use the physical variables $u,v$ and $g=1+\sigma^2 f'^2,\ D=\sigma^2 f f'$ as in (2) of the cubic proof. In this calculation $g$ denotes that scalar. Set $\epsilon=e/\sqrt\sigma$. Write $f_0,k_0,Y,R=Y'/2$ for the limiting profile and normalized second mode of that proof, and $C$ for its nonzero cubic coefficient. The actual positive profile parameter tends to the retuned limit with error $O(|\epsilon|^{3/5})$. Take any smooth nonnegative nonzero function $b$ of compact support inside the chosen positive subband. Change the **actual** scalar profile $f$ by the increment
$$
            \dot f=\epsilon b,\qquad
            \dot k=\epsilon(b''-k b)/f .
$$
The material metric change $h$ obtained from (1) of the actual inverse is compactly supported there. In a finite regularity setting it can also be used as a test by approximation in the low norms. The nonzero scalar
$$
 \begin{aligned}
     J_b&=\int_l^T Y^2 (b''-k_0 b)/f_0\,dt\\
        &=2\int_l^T \frac b{f_0}
              \big[(Y'-Y f_0'/f_0)^2+3 k_0Y^2\big]\,dt>0                 \tag{2}
 \end{aligned}
$$
comes from integration by parts and $Y''=4k_0Y,\ f_0''=k_0 f_0$.

We claim that for the **unforced** geometric inverse on this metric change,
$$
      (P,Q)=(\dot u,\dot v)
             =\mu (Y\cos(2\theta),R\sin(2\theta))+o_*(1),\qquad
                   \mu=P_2(l)\longrightarrow -J_b/C .                   \tag{3}
$$
The star norm includes the polar $y^2$ decay as in the cubic proof. To verify it, first prescribe physical $P_2(l)=0$ and retain the auxiliary source $\lambda$. By the augmented inverse the physical fields are $o_*(|\epsilon|)$ in this normalization. In detail, divide the data by $\epsilon$ and pass to the reference solution by continuity of the inverse with the fixed normalization. The reference response is the direct change of the rotational embedding, which has $u=v=0$ for every such profile, thus $P=Q=0$ and $\lambda=0$ in these material variables. The physical normalization is valid by the same nonzero slope at the circular reference as in the cubic proof. The solution of this auxiliary problem includes the full polar trace.

For the actual fixed $e$ form the variation of the Wronskian equation (10) of that proof, allowing $k,g,D$ to change. Its right side is now
$$
 (D v_2-2g u_2)\dot W_2+(2g P_2-D Q_2)W_2
       +2\dot k\,u_2^2 +\dot D v_2 W_2-2\dot g\,u_2 W_2
                                  +\lambda u_2 S/\sqrt\sigma .            \tag{4}
$$
This is the derivative in $t$ of $u_2 Q_2-v_2 P_2$ by (2) of that proof. Its integral is zero. Here $W=(k u^2+v^2)/(1+g u)$, and $\dot W$ includes the direct variations. In the auxiliary problem $\dot W=o_{*_4}(\epsilon^2)$ since $P,Q=o_*(|\epsilon|)$ and the direct variations are order $\epsilon$ with compact support. The terms with $\dot D,\dot g$ are higher order by $W_2=O_{*_4}(|\epsilon|^3)$. The leading integral preceding the $\lambda$ term is therefore $2\epsilon^3 J_b+o(|\epsilon|^3)$. This gives
$$
     \lambda_{\rm direct}
       =-2\sqrt\sigma\,\epsilon^2 J_b/(\int Y S)+o(\epsilon^2).
$$
By (3) of the cubic proof the scalar change for a homogeneous unit shot of $P_2(l)$ has the same formula with $C$ replacing $J_b$. Canceling the two contributions and using (4) there for the homogeneous fields proves (3).

## Variation of the characteristic phase at the true solution

The scalar coefficient in (3) alone does not test the optical row, because a pure second harmonic gives zero average at the rotational surface. We calculate its first nonzero effect. On $[l,0]$ put $b_0(t)=\sqrt{-k_0(t)}=\sqrt{-t}$, $\tau(t)=\int_l^t b_0$, and let $Z_0$ denote the mean field $Z$ of (6) of the cubic proof. Define
$$
 \begin{aligned}
    W_1(t)&=g_0(b_0Y-iR)e^{2i\tau},\qquad
    K_1(t)=\int_l^t W_1,\qquad K_1(0)=r+i s_1,\\
    H_0&=\int_l^0
       \left[b_0 g_0(g_0Y^2/2-Z_0)
                           -\operatorname{Im}(W_1\overline{K_1})\right]dt,\\
    d_*&=H_0-r(r\cot(2\gamma)+s_1).                                     \tag{5}
 \end{aligned}
$$
Here $\gamma=\tau(0)$. Then
$$
                  -\mathcal P(h)=2\mu\epsilon d_*+o(|\epsilon|).           \tag{6}
$$

We verify (6) taking care to differentiate at the actual solution and with the correct angular measure. In physical material coordinates the characteristic equation is
$$
                   \theta'=\frac{\sqrt{-k}-g v}{1+g u}.                 \tag{7}
$$
Let $C_+$ denote its terminal lift. Put $\phi,\psi$ equal to the inverses of the base assignments $z\mapsto\theta$ at the waist and at the parabolic edge respectively. The base equation gives $\psi(C_+(\theta))=\phi(\theta)+\gamma$ **exactly**. The direct metric change above is zero on this belt. In the following derivative $\phi,\psi$ are held fixed. By the slope calculation after (1),
$$
        -\mathcal P(h)=
              \left\langle \phi'(\theta)\psi'(C_+(\theta))
                                    \dot C_+(\theta)\right\rangle_\theta. \tag{8}
$$

The actual negative coefficient $k$ differs from $k_0$ by $O(|\epsilon|^{1+3/5})$ supported away from both ends. The fields there have the expansions (4) of the cubic proof. Thus the positive lift at an intermediate time is
$$
    \theta+\tau(t)+\epsilon\operatorname{Re}(K_1(t)e^{2i\theta})
                            +o(|\epsilon|).
$$
The first-order displacement of its variation is $\mu\operatorname{Re}(K_1(t)e^{2i\theta})+o(1)$ by (3). These expansions, including any needed low angular derivatives, follow from (7) by integrating the scalar equations. For the **mean** of the variation we need the sharper identity
$$
                 \langle\dot C_+\rangle=2\mu\epsilon H_0+o(|\epsilon|).
$$
In fact $P_0(l)=0$ now, by frame closure without auxiliary source, and $P_0(t)=2\mu\epsilon Z_0(t)+o(|\epsilon|)$ by the mean equation on the negative belt and (3). The variation of the right side of (7) at fixed angle is
$$
     -g(Q+\sqrt{-k} P)
       +g^2\{P(v+\sqrt{-k}u)+u(Q+\sqrt{-k}P)\}+O(\epsilon^2).
$$
Its mean uses $Q_0=0$ by odd angular parity of $Q$ in this even problem. The result is $2\mu\epsilon b_0g_0(g_0Y^2/2-Z_0)+o(|\epsilon|)$. Composing the first term with the moving angle adds the product of the first-order angle displacement with the angular derivative of the variation. Differentiating the angle in the unvaried velocity contributes the product in the opposite order. Each has mean $-\mu\epsilon\operatorname{Im}(W_1\overline{K_1})+o(|\epsilon|)$, by multiplying the two second harmonics. This proves the mean identity without requiring any higher Fourier control of the solution of the varied problem beyond (3) and the mean equation.

Finally the actual angle assignments have first-order changes in the pure second sine by the first-variation construction in the smoothing proof. Write
$$
  \phi=\mathrm{id}+\epsilon L\sin(2\theta)+o(|\epsilon|),\qquad
  \psi=\mathrm{id}+\epsilon N\sin(2\theta)+o(|\epsilon|).
$$
Expanding the exact translation condition gives $N=-r/\sin(2\gamma)$ and $L=-s_1+N\cos(2\gamma)$. The change to the mean in (8) contributes
$$
        \mu\epsilon\{Lr+N(r\cos(2\gamma)+s_1\sin(2\gamma))\}
                     =-2\mu\epsilon\,r(r\cot(2\gamma)+s_1)
$$
to first order. This proves (6). The two terms in braces are equal; omitting the waist density would lose one of them.

## Certification and independent controls

The [integer Taylor script](../scripts/r940_certify_the_quadratic_optical_drift_on_the_closed_Airy_belt.js), run with Node and no dependencies, gives
$$
                        .002951889647<d_*<.002951889648.                  \tag{9}
$$
Use $t=-a(1-u)^2$ on $0\le u\le1$. The script integrates the two profile equations for $f_0,Y$ and their derivatives (using $R=Y'/2$), the mean $Z_0$, real and imaginary parts of $K_1$, the integrand accumulated for $H_0$, and the pair $\cos(2\tau),\sin(2\tau)$ by its rotation equation. All right sides after substitution are polynomial. Integer endpoints of scale $2^{-224}$ are rounded outward. Each of the 64 steps uses the same Picard box enclosure and degree-15 series with interval degree-16 Taylor remainder as in the cubic proof. The calculation uses the entire negative interval and no positive-side truncation.

The quantities in (5) depend only on the limiting negative coefficients and the normalized harmonic from the waist. The further small radial preparation lies in the positive region, so (9) is unchanged. The limiting resonance parameter is retuned on the positive side. The cubic coefficient, with its explicit integral and polar response, remains nonzero by continuity. The profile tests (2) and (3) and all preceding finite-order estimates persist under this preparation. Hence a test supported in the prescribed open positive band gives a nonzero optical stress there for every sufficiently small nonzero $e$. One can first fix a single such test to choose the small amplitude bound. The subband assertion at one fixed amplitude follows from the argument below.

On the prepared annulus the angular stress is odd, the optical stress even, and both are nonzero. Thus they are linearly independent over the complex numbers. By the two-branch projection theorem their meridian-meridian densities at any given nonzero even angular frequency are linearly independent as radial functions. A single complex radial profile for that frequency therefore prescribes both coefficients. Taking conjugate pairs gives real controls. In the class of cosine material input the geometric output is a sine of the phase and the optical output a cosine; independence of the corresponding real radial functions lets one specify both real amplitudes. The phase-mean optical component can be prescribed by (2), (6), (9) with a compact axial change. If smooth test data are required, approximate that finite-regularity change by smooth compactly supported axial variations in the same interval.

## Uniformity in the choice of subband

A homogeneous stress on the positive open annulus that vanishes on any smaller open subannulus vanishes throughout. Here is a direct proof requiring only a few coefficient derivatives after the local regularity above. Eliminate the angular density as before and use meridian arclength $v$ and angle $x$. On each compact subannulus the real system has the form
$$
       \partial_v u+A\partial_x u+B u=0
$$
with $A$ having two distinct nonreal eigenvalues. Complex diagonalization gives two scalar principal operators $\partial_v+(a\pm i b)\partial_x$ with bounded coupled terms of order zero and $|b|$ bounded away from zero. One may take periodic eigenvectors since the first row of the principal matrix in the two-branch proof is $(0,1)$; the eigenvectors are $(1,a\pm i b)$. The transformed fields have at least one local square-integrable derivative by the same elliptic estimate.

Set $X_0=\partial_v+a\partial_x+a_x/2$ and $Y_0=b\partial_x+b_x/2$, both skew-adjoint on compactly supported tests. Use the weight $\varphi(v)=e^{\pm K v}$ with either choice of sign and large fixed $K>0$. On conjugating a principal operator by $e^{\lambda\varphi}$, up to bounded zeroth-order terms the result is $X_0+D_\lambda$ where $D_\lambda=\pm iY_0-\lambda\varphi'$ is symmetric. Then
$$
 \|(X_0+D_\lambda)f\|_2^2=
      \|X_0 f\|_2^2+\|D_\lambda f\|_2^2+
       \langle(\pm i[Y_0,X_0]+\lambda\varphi'')f,f\rangle .
$$
The commutator contains only bounded multiples of $\partial_x$ and order zero. Since $|b|$ has a positive lower bound, the absolute cost of that term is at most
$$
      \tfrac12\|D_\lambda f\|_2^2+
         C\int(1+\lambda|\varphi'|)|f|^2
$$
by solving for $f_x$ and applying the product inequality. Choose $K>2C+1$, so $\varphi''=K|\varphi'|$. For sufficiently large $\lambda$ the sum of the two estimates controls $\lambda\|f\|_2^2$ times a positive fixed constant, even after the bounded coupled terms are included. Approximation gives the same estimate for compactly supported $H^1$ fields. If the solution vanishes on the right of a latitude in an open interval, cut it off near a left endpoint and again inside the zero interval on the right. Use the increasing weight. Only the left cutoff contributes to the weighted source, so letting $\lambda\to\infty$ forces vanishing between that cutoff and the known zero interval. The decreasing weight gives the continuation to the right. The compact subannulus can be chosen to include any tested latitude and a smaller zero interval. This proves the assertion. In particular the two independent stresses remain independent on every open subband.

For the mean optical control on any such subband one can use the meridian-meridian entry alone. Indeed if its angular mean vanished against all radial tests there, repeat the moment calculation of the two-branch theorem at frequency zero for the even stress density $(u,w,z)$ in its notation. All moments of $u$ against powers of $L^{-2}$ then vanish, so $u(x,v)+u(-x,v)=0$ by the strict two-branch monotonicity. Evenness gives $u=0$. The first divergence equation now says $(\partial_x+2RaM/L)w=0$ there; oddness of $w$ gives $w=0$ by uniqueness from the mirror, and the remaining component is zero by the algebraic relation. This contradicts the just established nonvanishing. The odd stress has zero mean on such inputs by parity. Thus the mean and finite nonzero Fourier rows can all be controlled inside the same arbitrarily chosen open subband at this one fixed amplitude.

The two rows here are different requirements. Only the odd one is needed for the first variation of the embedding with free asymptotic return. With the optical row included the material-coordinate inverse also applies. This gives the simultaneous finite-frequency solvability at the differential level. Infinite-frequency compatibility would require estimates for the costs of the two projections on the specific nonlinear residuals.
