# A genuine changing image across three parabolic circles on each hemisphere

**Proved.** There exist continuous $C^2$ motions on the sphere with one fixed intrinsic metric, planar equatorial geodesic of length $2\pi$, and curvature signs $-,+,-,+$ from this geodesic to each pole. More precisely for any fixed nonzero real $a,b$ and sufficiently small nonzero real $e$, one obtains $C^2$ embeddings $F_t$ with
$$
\begin{split}
 F_t^*g_{\rm Eucl}&=\widehat g_e,\qquad
 \operatorname{diam}F_t(M)<4.15,\qquad \operatorname{reach}F_t(M)>.48,\\
 \delta_{\rm E}(F_s,F_t)&\ge c_e(t-s),\qquad c_e>0,\\
 \delta_{\rm mat}(F_s,F_t)&>
 |e|\max\{.666|a|\sin\Delta,\ .205|a|\sin\Delta+.539|b|\sin(2\Delta)\},
 \quad\Delta=\pi(t-s)/2,\quad 0\le s<t\le1 .
\end{split}                                                            \tag{1}
$$
In the rotating frame the equatorial curvature has second and fourth cosine coefficients $e(a,b)+O(e^2)$. The relative reach exceeds $.115$. The bound is local in the two nonzero amplitudes.

## Static mixed spheres with both optical lengths fixed

Use the [certified two-interval reference](./R940-a-negative-equator-a-positive-bridge-and-a-second-resonant-saddle-annulus.md), sufficiently close to the indicated block limit. Write $Y_2=y,\ Y_4=z$ with waist value one. Take the prescribed-amplitude construction of the [mixed proof](./R940-prescribing-all-resonant-waist-harmonics-at-once-on-genuine-closed-spheres.md), now with two optical multipliers $\beta_1,\beta_2$. Each multiplies $B=f''/f$ by $1+\beta_i$ on its own closed negative interval with smooth cutoff of the added term into the neighboring positive collars. Use an even change at the waist. Recompute $f$ from the same waist values. Add the two independent positive-end parameters of (2) of the mixed proof. The extensions from the two negative intervals are disjoint and the metric remains analytic on the regions where the assignment changes. Take the terminal round disk and the two frequency forcings in each parity on the last positive strip as there.

We detail the changed inverse and its normalizations. The fixed-assignment geometric operator has index zero by the [chain result](./R940-any-finite-number-of-separated-saddle-annuli-on-one-hemisphere.md). In the mirror-even solve add both cosine amplitudes at the waist and both forcing columns. In the signed solve add the sine amplitudes and corresponding forcing columns as well. The waist amplitudes are **physical** Fourier coefficients of $U$ in the reciprocity convention. In the computational coordinates one integrates the angular tensor divided by $\theta_z^2$ against the physical harmonic and the measure $\theta_z\,dz$, subtracting the rotational constant and normalizing the coefficient as usual. Indeed $f=G=1$ at the waist and its longitudinal material coordinate is constant there. In the variation at fixed metric the angular Lie term from the assignment variation is exactly the change from pulling back that integral and cancels. More explicitly the reparametrized density has variation a full angular derivative after including the variation of the harmonic and the measure. The transverse assignment component vanishes there and the mixed trace is zero. The direct variations of the profiles do not change $f,G$ at zero. This is the waist gauge calculation of the [planar large inverse](./R940-a-four-row-kernel-test-for-a-large-closed-background.md) applied to all four harmonics. The zero mixed boundary and the angle derivative condition at this negative waist are those of the same inverse.

At the rotational base the physical fixed-assignment equations are the scalar equations of the mixed construction on the entire interval, with Neumann data at zero. The two matching traces across every artificial cut give the usual common Cauchy values in material coordinates. The mean of the first field vanishes by the polar condition, the mixed mean by its waist value. The only possible resonances are 2 and 4, their forcing outputs vanish by Wronskian pairing in the homogeneous problem, and their amplitudes are fixed. Thus the finite border gives a bounded inverse. Each direct optical multiplier has a rotational geometric response with no forcing or amplitude change. In computing coordinates the ratio of the meridian to angular entries of the rotated second form changes by the relative multiplier on just the specified negative interval. Hence $\chi p_{\rm geom}=-1/2$ on that interval and zero on the other, with the direct determinant scale removed. The two optical rows on the multipliers are diagonal and nonzero, namely $-\gamma_1/2,-\gamma_2$ for the half and full intervals. This proves invertibility of the augmented solve.

Use the repeated-order smoothing and trace projections in the [two-interval transfer](./R940-two-negative-intervals-one-analytic-pole-test-and-five-conditions-for-a-true-motion.md). The added rotational parameters have analytic dependence as in the mixed proof, including in the round terminal solution because the tail rate is unchanged. The projected mixed mean vanishes by meridian parity for the initial real solve. Consequently there are analytic solved coefficients at prescribed cosine amplitudes $ea,eb$. Dividing the two forcings by $e$ gives the same invertible diagonal derivative in the two positive-end controls as in the mixed proof. Both optical multipliers are $O(e^2)$ by rotationality at $e=0$ and zero mean of the first variation. Thus the two controls remove the forcings with first-order profile change $h$ satisfying
$$
                   2\int h y^2=-I_2 b,\qquad
                   4\int h z^2=-I_4 a^2/b .                              \tag{2}
$$
This uses the [reciprocity identity](./R940-exact-reciprocity-for-a-resonant-frequency-and-its-double.md), in particular $I_2=I_4/5\ne0$. The actual forms integrate to a closed sphere with planar reflection, as in the mixed proof, since the regular disk kills all periods and the mixed form vanishes on the geodesic waist. The physical fields have (1) of the mixed proof and the unequal pole values follow from frequency two. The geometry margins persist.


## The two optical rows remove both even freedoms

Fix the actual metric and solve the linear geometric problem with free pole, before the optical and gauge rows, allowing all four forcings and prescribing all four waist variations. Take $d=(d_2,d_4)^t$ in either parity, in the complex amplitude signs of the reciprocity identity. Write $L_e d$ for the two negative forcing outputs with zero metric input. Then $L_e=O(e)$ in each parity and in the odd sector
$$
                 L_e(0,1)^t=e(I_2a,-I_4 a^2/b)^t+o(|e|).
$$
Indeed the differential of the physical Wronskian equations gives precisely (2) of the [single-interval double-mode argument](./R940-genuine-two-mode-motions-with-a-common-metric-and-two-simultaneous-material-gains.md). Its only inputs are the initial mixed trace, the regular pole, (2) above and convergence of the normalized shots to the pure modes. The integral calculation is over the entire half meridian. At the regular pole the fields of the actual solution are $O(|e|f^{-2})$ and the shots $O(f^{-2})$, so the same product domination holds. The gauge is $d_2=0$ in the odd sector and automatic in the even sector.

In the even sector denote the two optical rows on the shots by $O_e$. In the signs of the [optical calculation](./R940-positive-optical-coefficients-of-both-resonances-and-the-two-meridian-gains.md),
$$
                    O_e=-2e C\,\mathrm{diag}(a,b)+o(|e|).
$$
Here are details about its application to the waist interval. Use the positive characteristic from the material waist to the first turn. Its endpoint map $M$ obeys $\psi_+\circ M=\psi_-+\gamma_1$ for the actual solution, with inverse angular charts at the turn and waist, respectively. This follows by integrating the straight characteristic in the assigned coordinates. The reflected characteristic at the waist uses the same initial chart, since the transverse angular derivative there vanishes. Both inverse charts are odd under angular mirror, as for the two turn charts of the other interval. The differential of the positive transit with both endpoints at the fixed material sections is weighted by the two chart densities in the mean, from differentiating the outgoing chart and changing the incoming variable. The variations of the inverse charts in their own computational variables have zero mean by oddness. Equivalently this is the integral of the infinitesimal positive characteristic speed in the assigned variable, giving minus the optical row. Indeed the angular shear term has zero angular mean by parity and the variation of the magnitude of the relative speed is minus the summand of that row. This identifies the same normalization at the waist.

In particular if the complex velocity primitive for mode $l$ ends at $X+iI$, the first-order sine coefficients are $s_+=-X/\sin(l\gamma_1)$ and $s_-=s_+\cos(l\gamma_1)-I$, by the displayed translation law. Both denominators for this interval and their counterparts with $2\gamma_2$ for the other interval are nonzero. The velocity and path integrals giving (2) of the optical calculation use no turning assumption at the incoming section. The mean primitive $Z_l$ starts at zero on the waist by the Neumann condition and its primitive identity there, and runs across the bridge for the second interval. Both profiles on the characteristic intervals have only second-order changes. Cross frequencies disappear by angular integration. This gives the stated $C$ for the two rows. In the odd sector both rows vanish.

Use metric inputs $k$ supported in compact annuli on the positive end beyond the last extension, including punctured polar tests. With $d=0$ write the negative forcing outputs as $\ell_e(k)$ and the even optical residual as $r_e(k)$. They converge at zero and are bounded uniformly on each fixed such annulus by $C\|k\|_{C^{30}}$ by the prescribed-amplitude inverse. In fact
$$
                                r_0(k)=0.
$$
At rotation only the mean of the input can contribute. Its mixed entry vanishes by meridian parity. An infinitesimal rotational solution for this mean is obtained by varying the radius as the square root of the angular metric and integrating the positive square root of the meridian metric minus the square of the radius derivative for the height. On the compact support the original height derivative is strictly positive. The immersion is unchanged before the support and just translated after it, hence regular through the pole. The solution has zero waist data and zero forcings, and its second form on both negative intervals is unchanged. Uniqueness proves the claim.

In the even problem take $d=-O_e^{-1}r_e(k)$ and keep both outputs $\Lambda_e^E=\ell_e+L_e d$. In the odd problem use $d_2=0$ and choose $d_4$ to cancel the second output, retaining the first as $\Lambda_e^O$. These prescriptions are unique by (1) of the reference and the odd column above, for each sufficiently small nonzero $e$. In particular the homogeneous unforced kernel is zero with free pole and all normalizations. Uniform bounds on the three outputs on fixed compact annuli persist since both shot corrections cost at most $O(1/|e|)$ and $L_e=O(e)$. The limits are
$$
             \Lambda_0^E=\ell_0^E,\qquad
             \Lambda_0^O=(\ell_0^O)_1+\frac{I_2b}{I_4a}(\ell_0^O)_2 ,
$$
where subscripts 1 and 2 denote entries. The vanishing of $r_0$ is useful here since it isolates the pure frequency four functional in the second even limit.

## Verification of the five tests

At rotation each component of $\ell_0$ is proportional with nonzero factor to the cofactor stress of the corresponding homogeneous mode. Indeed on that frequency alone zero output implies zero for all forcings. The missing projected mixed trace vanishes by the infinitesimal planar period calculation of the transfer theorem. The resulting fields integrate to a displacement through the disk and by reflection, so the input pairs to zero with the cofactor by integration by parts. The pairing is nonzero on some probe in every annulus by the scalar equation and uniqueness. Inclusion of scalar kernels proves the claim. Fourier orthogonality gives the same proportionality on all inputs of the given parity.

For the convergence of these observations through two derivatives we use the [single-mode stress argument](./R940-exact-image-change-on-a-thick-sphere-with-an-elliptic-equator.md). Compact displacement strains beyond the last extension have solutions with all the prescribed normalizations and no forcing. Thus the three actual observations have the homogeneous stress equations, including transmission at the disk interface. Solving the local strain equation and cutting off the displacement inside a fixed positive disk gives uniform $L^2$ extension through the pole. Indeed for inputs on a smaller disk the cutoff strain error in the fixed outer annulus is bounded in $C^{30}$ by the input $L^2$ norm, by the local estimate and homogeneous elliptic regularity. The pole is free and the annular bounds on the outputs above are uniform. The estimates for the interior cofactor equations give uniform $C^{2,\nu}$ bounds for some $\nu>0$ on a smaller disk. Hence the punctured annular limits imply convergence of central values and quadratic jets by compactness.

The two frequency-two cofactors at the pole are nonzero trace-free tensors, one diagonal and one mixed. The frequency-four cofactor has zero value and nonzero quadratic jet. To see this, in the meridian frame its meridian component, up to sign and constant, is the angular curvature variation
$$
                      f\sqrt G\,Y_4\cos(4\theta).
$$
In the final positive layer $Y_4=c\exp(-4qx)$ with $c\ne0$, and $f$ is asymptotic to a nonzero multiple of $\exp(qx)$. The radius $1/f$ is asymptotic to geodesic distance $r$ from the pole, so the displayed expression is a nonzero constant times $r^2\cos(4\theta)$ to leading order. The central tensor vanishes by its frequency and its first derivative by half turn. A vanishing quadratic jet would give $o(r^2)$ in every radial direction. The same calculation with frequency two gives the stated nonzero values. For the actual even stresses both values belong to the same diagonal line by mirror symmetry and orthogonality to the positive second form. Thus the second value cancels by subtracting a multiple tending to zero of the first stress. The remaining quadratic jet is nonzero for all sufficiently small $e\ne0$. The odd central value remains nonzero as well.

At each fixed such $e$ add the physical pole ratio and direction observations on the normalized responses. As in the single-mode stress argument the two leading singular terms of order $-4$ are independent. In the cutoff calculation for these terms the annular correction is bounded for fixed $e$, since the two separate finite substitutions made above are bounded there. Thus the singular terms first, then the regular values and the even jet, prove independence of all five observations. It holds on every fixed positive band beyond the last extension by elliptic continuation and transmission. Choose five smooth metric controls there, three even and two odd with invertible evaluation matrix. In the homogeneous bordered solve the five observations of the resulting metric combination would all vanish. Thus the controls vanish and then the field vanishes by the normalized solve. This gives the required order-zero kernel claim. The free-pole kernel was already shown zero. The three regular rows on the controls annihilate the pure pole columns and are independent, hence identify their quotient. On general annular inputs those rows applied to the control response give minus the three regular observations because total forcing is zero. This proves the quotient test including the quadratic jet.

Apply the two-interval transfer theorem, choosing the changes arbitrarily small, in particular within $e^2$ in the stated rotating-frame norms. It gives the common metric, genuine image separation and the first line of (1). The adjustments are on positive disks and can preserve strict positivity there. The sign pattern, planar reflection and waist lengths therefore persist.

## Displacements at two latitudes

Use the [meridian formula](./R940-a-monotone-quantity-for-the-meridian-gain-and-the-price-at-the-pole.md) with
$$
            M_j=(U_j,V_j),\qquad U_j=Y_j/((j^2-1)f),\qquad
                        V_j=pU_j-(Y_j'/j)/(j(j^2-1)).
$$
At the waist $M_2=(1/3,0)$. At the end of the positive bridge of the block limit the entries of $M_2,M_4$ differ by less than $2\cdot10^{-7}$ from
$$
             (.14849777,.04483049),\qquad (-.26909470,.01827098).
$$
Indeed the reference script outputs the two pairs $(Y_j,Y_j'/j)$ at this station in its third rows of $x,b$, within $10^{-8}$ of $(.392997808,-.019191930)$ and $(-3.560781707,-5.622754047)$ respectively. With the stated $f,p$ enclosures of that reference this gives the displayed bounds by substitution. At the corresponding nearby station of the smooth reference take
$$
           2|M_4|>.5392,\qquad \sqrt2|M_2\cdot M_4|/|M_4|>.2051.
$$

At either station, in the rotating frame the pair of radius and absolute height equals its rotational part plus
$e\{a M_2\cos(2\theta)+b M_4\cos(4\theta)\}+O(e^2)$,
with one angular and one phase derivative separately controlled. The waist height is identically zero and the other height stays positive. The rotational part includes the common first-order profile change. The orbit of a point under half turn and planar reflection gives the Euclidean difference of the two pairs as a lower bound on maximum error after any rigid alignment, by (3) of the single-mode argument. Duplicated waist points give the same conclusion by just using the diameter pair.

With midpoint argument $\omega$ the leading difference up to overall sign is
$$
            2e\{a M_2\sin(2\omega)\sin\Delta+
                              b M_4\sin(4\omega)\sin(2\Delta)\}.
$$
The remainder is $O(e^2\Delta)$ uniformly. At the waist use $\omega=\pi/4$. At the second station choose an odd multiple of $\pi/8$ to prescribe both sine signs independently and add their absolute projections on the line of $M_4$. The strict spare bounds absorb the errors since $a\ne0$ and $\sin\Delta\ge 2\Delta/\pi$. This proves (1).
