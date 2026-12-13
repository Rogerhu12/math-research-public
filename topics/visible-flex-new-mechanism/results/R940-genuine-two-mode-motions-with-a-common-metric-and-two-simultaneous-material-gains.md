# Genuine two-mode motions with a common metric and two simultaneous material gains

**Proved.** Fix any nonzero real $a,b$. There exist, for every sufficiently small nonzero real $e$, a single metric $\widehat g_e$ and a $C^2$-continuous motion of $C^2$ embeddings of the sphere having the following properties throughout $0\le t\le1$:
$$
 \begin{gathered}
 F_t^*g_{\rm Eucl}=\widehat g_e,\qquad
        \operatorname{diam} F_t(M)<2.01,\qquad \operatorname{reach} F_t(M)>.230,\\
 \delta_{\rm E}(F_s,F_t)\ge c_e(t-s),\qquad c_e>0,\qquad
              0\le s<t\le1,\\
 \delta_{\rm mat}(F_s,F_t)>
 |e|\max\{2.266|a|\sin\Delta,\
       1.444|a|\sin\Delta+3.746|b|\sin(2\Delta)\},
              \qquad \Delta=\pi(t-s)/2 .                                \tag{1}
 \end{gathered}
$$
The equator is a planar geodesic of length $2\pi$ with positive curvature in its neighborhood. Its waist curvature density in the rotating frame has second and fourth material harmonics $e(a,b)+O(e^2)$. For $|a|=|b|=1$ the bound at half time is above $4.767|e|$. The available range of $e$ depends on both coefficients. This does not warrant setting $e$ to meet a given diameter fraction.

## Two free shots in each parity

Use the [two-frequency closed spheres](./R940-prescribing-all-resonant-waist-harmonics-at-once-on-genuine-closed-spheres.md) and the same smoothed [double resonance](./R940-two-independent-resonances-of-a-single-thick-rotational-reference-and-a-nonzero-quadratic-coupling.md) as in the [two optical estimates](./R940-positive-optical-coefficients-of-both-resonances-and-the-two-meridian-gains.md). Write $y=Y_2,z=Y_4$ and $I_2=I_4/5\ne0$ by [reciprocity](./R940-exact-reciprocity-for-a-resonant-frequency-and-its-double.md). For brevity all geometric linear solves below hold the actual assignment fixed. They include the regular polar differential with both pole entries free and the same projected mixed trace as in the [elliptic waist transfer](./R940-from-a-static-sphere-with-an-elliptic-waist-to-changing-images.md). The fixed second sine gauge refers to the physical angular curvature at the waist.

Consider the signed normalized inverse from the mixed construction with all four waist harmonics prescribed and all four forcings allowed. In each mirror parity, let $d=(d_2,d_4)^t$ be the prescribed harmonic changes in its two frequency components. Use the complex signs in the reciprocity result, taking real and imaginary increments in the respective parities. Write $L_e^E,L_e^O$ for the maps from these two changes to the negatives of the two forcing outputs with no metric input. Then
$$
 \begin{aligned}
 L_e^E &=e
       \begin{pmatrix}0&I_2a\\2I_4a&-I_4a^2/b\end{pmatrix}+o(|e|),\\
 L_e^O &=e
       \begin{pmatrix}-2I_2b&I_2a\\2I_4a&-I_4a^2/b\end{pmatrix}+o(|e|).
 \end{aligned}                                                           \tag{2}
$$
Here the actual metric includes the detuning $B_e=B+e h+O(e^2)$ of (3) in the mixed construction. It is held fixed in taking $d$. To prove (2), use the differential of (4) in the reciprocity result on the true physical variations. At $e=0$ the unit responses are the two pure modes of the chosen parity. Their changes at small $e$ are $o(1)$ on compact intervals by the normalized inverse. The term in $B_e-B$ therefore gives the detuning diagonal, and the nonlinear term gives the derivative of the quadratic products in (5) there. At the pole the actual physical fields are $O(|e|f^{-2})$, the shots are $O(f^{-2})$, and $\dot W=O(|e|f^{-4})$ with $f$ comparable to the original profile uniformly on the tail. The tail rate is fixed and $h$ compactly supported. Thus dominated convergence gives the expansion of the integrated differential. Both Wronskian endpoints vanish because the varied mixed form is zero at the planar waist and the pole is regular. This proves (2) directly for the geometric shots before solving any optical or gauge row.

Impose the optical and gauge conditions. In the even sector the gauge is automatic and the optical row on $d$ is, up to sign,
$$
                  o_e d,\qquad o_e/(2e)\ \longrightarrow\
                            (C_2 a,C_4 b)
$$
with both $C_l>0$. In the odd sector the optical row is automatic and the gauge fixes $d_2$. Hence for the homogeneous normalizations the remaining free direction $v_e$ in the even sector can be taken as the perpendicular to $o_e/(2e)$, and in the odd sector as $(0,1)^t$. They converge respectively to
$$
                     (-C_4 b,C_2 a)^t,\qquad (0,1)^t .
$$
Write $w_e=L_e v_e/e$ in each sector. The **second** entry of its limit is respectively
$$
                -I_4(a/b)(2C_4 b^2+C_2 a^2),\qquad -I_4 a^2/b .          \tag{3}
$$
Both are nonzero. Thus, with zero metric input and zero forcing, optical and gauge conditions already imply that the free-pole solution is zero. In particular the two-mode result needs no further angular gauge.

## Reduction to two regular observations

For each fixed annular metric input $k$ on the outer positive side or in the punctured polar disk, in its indicated parity, first solve with $d=0$. Denote the two negative forcing outputs by $\ell_e(k)$ and, in the even case, its optical residual in the same sign as $o_e$ by $r_e(k)$. These are continuous to $e=0$ with uniform bounds by $C\|k\|_{C^{30}}$ on each fixed compact polar annulus, by the normalized inverse as in the [single-mode stress argument](./R940-exact-image-change-on-a-thick-sphere-with-an-elliptic-equator.md). There are now four fixed finite forcing columns, each separated from the pole. In the odd sector the zero initial amplitudes already set the gauge to zero. In the even sector set
$$
                d^0=-o_e^t r_e(k)/(o_e o_e^t)
$$
and in the odd sector set $d^0=0$. This change in waist data imposes all normalizations. Eliminate the second forcing by the remaining direction $v_e$. Equivalently put
$$
       \ell_e^*=\ell_e+L_e d^0,\quad
       d=d^0-v_e\frac{(\ell_e^*)_2}{e(w_e)_2},\qquad
       \Lambda_e=(1,-(w_e)_1/(w_e)_2)\ell_e^*.                         \tag{4}
$$
Subscripts $1,2$ on vectors in (4) denote entries, corresponding to frequencies two and four. These formulas define the unique normalized solution with only a frequency-two forcing allowed, and $\Lambda_e$ is the negative of this remaining forcing.

The even change $d^0$ may be of order $1/|e|$. Its effect in (4) has a limit by (2), since $e d^0$ has a limit. At the rotational reference $r_0(k)$ involves only the zero angular mode of the input. This is because the angular mean of the geometric solution is selected by the optical row and each frequency solves independently in the prescribed-amplitude inverse. Thus both functionals $\Lambda_e$ converge on compact polar annuli with the same uniform bounds. Their respective limits are
$$
                 (\ell_0)_1+\nu(\ell_0)_2+\xi r_0,                       \tag{5}
$$
for finite constants, with the last term absent in the odd sector. In particular the coefficient of the frequency-two functional is one, irrespective of the ratio $a/b$. Using only the rank of the real matrix in (2) without (3) would not give this assertion.

## Central tensors and the four controls

For either parity at the rotational limit, restricted to frequency two, $(\ell_0)_1$ is a nonzero multiple of the cofactor-stress pairing of the homogeneous mode of that frequency. Indeed when this output vanishes the other forcing vanishes by independence of frequencies. The remaining projected trace matches by the infinitesimal planar period argument of the transfer proof. The solution integrates to a displacement by the regular pole and reflection, hence its strain pairs to zero with that cofactor. The pairing is nonzero on some test in every annular band by ODE uniqueness. The scalar kernel inclusion gives the assertion on the whole frequency-two space. The center of this cofactor is trace free and nonzero for each parity since the mode has a nonzero decaying coefficient on the pole tail.

For clarity, (5) determines the actual central test even though it also has frequencies zero and four. For the normalized solutions (4) the only allowed forcing is a fixed frequency-two column. Displacement strains supported beyond the extension already solve with no forcing and with the correct normalizations. As in the single-mode argument, the two $\Lambda_e$ are regular stresses. The $L^2$ extension through the pole by the cutoff strain solution there uses only the bounds on **the two outputs** on the fixed cutoff annulus. These bounds are uniform by (2)–(4), regardless of the size of $d$. The pole is free in this solve, the coefficients in the positive germ have uniform $C^{3,\nu}$ estimates, and the annular cutoff errors are bounded through order 30 by the input $L^2$ norm. Thus the interior stress estimates give uniform $C^{2,\nu'}$ bounds on a smaller disk, for some $\nu'>0$. Compactness gives convergence of the central values by the annular limits (5).

A continuous symmetric Cartesian stress at the rotational pole, orthogonal to its scalar positive second form, is trace free there. The trace-free representation of material rotations on such tensors has frequency two. Concretely its meridian entry in a radial orthonormal frame has limit $A\cos2\theta+B\sin2\theta$ for central entries $(A,B,-A)$. Its two coefficients are read off using only frequency-two annular meridian probes as the radius tends to zero. By (5) these are those of the nonzero cofactor just identified, with even and odd values independent. Therefore the actual two regular central tensors are independent for sufficiently small $e\ne0$.

Complete the four outputs by the two physical pole changes on the solutions (4), in the ratio and direction coordinates of the single-mode stress argument. That argument applies now with the following verified inputs. The unique free-pole solve allows just the one residual per parity. Compact cutoff displacements satisfy the optical and gauge requirements. At fixed $e$ the correction (4) is bounded in terms of the fixed annular data, so its contribution to the pole outputs after cutoff is bounded there. Consequently the leading order $-4$ singular stresses are unchanged. Their two independent parts, followed by independence of the regular central tensors, imply independence on every fixed positive band past the extension by elliptic continuation and transmission across the joining curve. This gives four controls of the required parities by taking a nonsingular evaluation matrix on smooth tests there. In the homogeneous bordered solve the control combination would have all four outputs zero, so it vanishes and the remaining solution vanishes by (3). The pole-column rank is two by the zero unforced kernel with free pole. The even $\Lambda_e$ on the controls gives the even left annihilator of the pole columns exactly as in the single-mode proof, and its nonzero diagonal central tensor now has nonzero trace because the two pole curvatures differ. This verifies the final scalar test. The transfer theorem gives the claimed common metric and unmarked assertion, preserving the strict diameter and tube margins.

## Simultaneous material estimates

For the two fixed stations $P,Q$ in (3) of the optical estimates, the radius-height vector in the rotating frame has the expansion
$$
       C_e(x)+e(a M_2(x)\cos(2\theta)+b M_4(x)\cos(4\theta))+O(e^2).
$$
The rotational changes at order one are absorbed into $C_e(x)$, common to all angles. The remaining first-order displacement follows from (1) of the mixed construction and the [meridian displacement formula](./R940-a-monotone-quantity-for-the-meridian-gain-and-the-price-at-the-pole.md). The choice of polar axis and planar reflection fixes the relevant rigid freedoms. The static remainder is bounded through one angular derivative by the finite-order solve and frame integration. Choose the radial preparations and the final nonzero phase load in the transfer theorem to change the rotating-frame map by at most $e^2$ through first derivatives of position in angle and phase. The same smallness through two spatial derivatives retains the stated waist harmonics to this order. The two material stations have positive height for all these choices.

Take a point and its orbit by half turn and horizontal reflection. For each pose the four horizontal signs are $(+,-,+,-)$ and the height signs $(+,+,-,-)$, with zero centroid. Orthogonal projection and Cauchy-Schwarz therefore give a lower bound for any rigid alignment by the Euclidean difference of the two radius and absolute-height pairs, as in (3) of the single-mode argument. This works at every starting label angle. If the two translated arguments have midpoint $\omega$, the leading pair difference, up to overall sign and the factor $2e$, is
$$
              a M_2\sin(2\omega)\sin\Delta+
                      b M_4\sin(4\omega)\sin(2\Delta).
$$
The remainder is $O(e^2\Delta)$ by the derivative estimates, uniformly in the times. At $Q$ take $\omega=\pi/4$, cancelling the fourth mode. At $P$ choose an odd multiple of $\pi/8$ to prescribe independently the signs of $\sin(2\omega)=\pm1/\sqrt2$ and $\sin(4\omega)=\pm1$. Choose the two terms to project positively onto the unit direction $M_4(P)/|M_4(P)|$. The two lower bounds now follow from (3) of the optical estimates. The strict spare constants there absorb the remainders for fixed $a\ne0$ since $\sin\Delta\ge2\Delta/\pi$. This proves (1) simultaneously for all pairs. In particular the fourth-mode gain is available in the interior of the quarter interval with the same metric and material sphere as at its endpoint.
