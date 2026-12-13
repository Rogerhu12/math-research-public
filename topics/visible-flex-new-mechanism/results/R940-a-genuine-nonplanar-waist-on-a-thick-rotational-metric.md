# A genuine nonplanar waist on a thick rotational metric

**Proved.** For every sufficiently small fixed real $e\ne0$ there is a rotational metric on a material sphere and a $C^2$ embedding $X_e$ of that metric with the following properties.
$$
 \begin{gathered}
        D_0<7.95,\qquad \operatorname{reach}(X_e)\ge .89,\\
 F_t=X_e\circ T_{\pi t/2},\qquad F_t^*g_{\mathbb R^3}=g_e
                                      \quad(0\le t\le1),\\
           \delta_{\rm mat}(F_0,F_1)>.33|e| .
 \end{gathered}
$$
The material geodesic waist is a space curve, of length $2\pi$, with height in a common axial frame
$$
              -\frac e6\cos(2\theta)+O(|e|^{3/2}).
                                                                         \tag{1}
$$
The metric also has a rotational embedding. Here $T_\tau$ adds $\tau$ to the material angle. Thus the motion on $X_e$ is exactly isometric at every time, with reach greater than $.11D_0$, but has constant image. This construction realizes the [alternating-height linear mode](./R940-a-waist-resonance-with-alternating-heights-and-two-arithmetic-gaps-on-a-thick-Airy-sphere.md) nonlinearly. Neither a large-amplitude bound nor an unmarked change for this background is asserted.

## Fixed coordinates and two profile parameters

Choose one of the sufficiently small fixed positive smoothing widths in the alternating-height proof, with the corresponding resonance root. Denote its actual coefficient by $k(x)$, $0\le x\le b$, in the material coordinate of that proof. Write $x_*$ for the simple zero, and $q_e=\sqrt{k(b)}$ for the constant positive continuation speed. Near $0$ continue evenly. It has optical length $\gamma=\pi/\sqrt8$. Take nonzero nonnegative smooth bumps $b_-,b_+$ compactly supported respectively inside the negative and the positive part, away from the waist, turn and terminal latitude. Use
$$
     k_{\rm mat}=k+\beta b_-+\alpha b_+,\quad f''=k_{\rm mat} f,\quad
     f(0)=1,\quad f'(0)=0,\qquad A^2=1+(f')^2 .
$$
Continue with $k_{\rm mat}=q_e^2$ past $b$. Use the rotational metric and second form (3) of the [fixed principal formulation](./R940-a-fixed-principal-operator-for-the-moving-belt-and-a-separate-inverse-for-the-material-angles.md) with this material coefficient. They remain regular with the same pole type for sufficiently small parameters by the strict inequalities in the example. The material metric is invariant under both angle reversal and $(x,\theta)\mapsto(-x,\theta+\pi/2)$.

Take the computational strip in the same longitudinal interval, writing $t,z$ on it. Keep **$k(t)$ fixed** in its principal form. Use the variables of the [approximate inverse](./R940-an-approximate-differential-inverse-for-the-actual-Airy-sphere-with-a-scalar-residual.md), with the replacements
$$
 g=Y^*G,\quad h=\log(K_g/k(t)),\quad
 \rho=\sqrt{\det g}\,e^{h/2},\quad s=e^{-h/4},\qquad
 B^0=\rho(k(t)\,dt^2+dz^2).
$$
The quotient at $x_*$ uses the fixed material turn condition $Y^x(x_*,z)=x_*$. On the negative part set $B=B^0$. On the positive part allow $B_{zz}=\rho+U,\ B_{tz}=V$ and set $B_{tt}=(k\rho^2+V^2)/(\rho+U)$. The two added fields vanish on the negative part. Extend the changes in $Y$ linearly to a short distance into the positive part as in the approximate inverse, with support away from $b_+$ and from a closed internal positive interval for a forcing. Keep the meridian reflection, so $Y^x,\theta-z$ are respectively even and odd in $z$. At $t=0$ impose (2) of the [nonplanar registration](./R940-an-exact-closed-sphere-reduction-with-no-planar-waist.md) in the signed coordinate $u=\int_0^t\sqrt{-k}\,dt$. This is smooth and odd near zero. It is the *computational* circle at $t=0$ that satisfies this matching, not a prescribed material image of it. At the rotational solutions $Y$ is identity when $\beta=0$.

Use the two Codazzi residuals with a scalar addition $+\Omega s S(t)\sin(2z)$ in the second, supported strictly inside the chosen positive interval, disjoint from $b_+$. Use the exact rotational-cap response (6) of the approximate inverse with $\sigma=1$ and $q_e$ as above. Its actual input variables are
$$
            u_b=(Af B_{zz}-1)/A^2,\qquad v_b=f B_{tz}/A
$$
at $b$. The mixed mean is absent by angular reflection. The constant continuation is the same ellipsoidal solve used there, with $f(b),f'(b),q_e$ in place of the earlier constants. Indeed its linear incoming combination is $(u_b-v_b/q_e)/2$ in cosine and sine amplitudes; the regular linear condition is $v_b+q_e u_b=0$. Its contraction and high bounds apply since the strict pole and bounded coefficient conditions persist for this fixed ellipsoid. For the scalar amplitude impose
$$
          [((Y^{-1})^*B)_{x\theta}\circ Y(0,z)]_{\sin 2z}=e .            \tag{2}
$$
Inside the brackets this uses only $B$ and the inverse matrix of $dY$ at the circle. At every rotational solution the physical mixed entry is identically zero. Thus the Lie contribution in (2) cancels the inverse-matrix variation and the movement of the evaluation point contributes zero there. Its geometric differential is $[s q]_{\sin 2z}$ there, equal to $q_2(0)$ since $A(0)=f(0)=1$. At a general trial the extra contribution uses first derivatives of the physical form multiplied by the assignment variation. It vanishes at the reference and is bounded in the same low norms. This scalar will be set after the assignment solve.

## Uniform inverse near this resonance

Use the decomposition of the geometric differential (8) of the approximate inverse with $k$ in place of its principal $t$, and the same two residual omissions. The derivation for arbitrary $k$ is (4)–(8) of the fixed principal formulation. On the positive side the extra entries use $E=k-B_{tt}/B_{zz}$, $I=2 B_{tz}/B_{zz}$. The divergence term and lower terms in (9) of the approximate inverse are obtained by replacing $t I$ by $k I$. In fact the only extra term in $L_{tt}/s$ is $Ep+Iq$, so the change comes from its angular derivative and the same connection multipliers, with no $k'$ terms. At the reference $a=b_{\rm coeff}=0$ by the rotational formulas with $k$; here $b_{\rm coeff}$ denotes the lower coefficient in the coupled system. All subtracted coefficients on the positive side have the same third-order factor at $x_*$ by extension from the negative side.

First hold $\dot\beta$ fixed and prescribe $q_2(0)=\nu$. In the angular mirror sector $p$ has cosine modes and $q$ sine modes. For $4\mid j$ impose vanishing $q_j(0)$ and for $j=2\bmod4$ impose vanishing $p_j(0)$. By (4) and (6) of the fixed formulation, scalar propagation on the nonzero modes has principal equation $p_j''-j^2 k p_j=D_j$. At the positive end use $p_j'(b)+j q_e p_j(b)$ with the correction terms in (8) of the [coupled inverse](./R940-the-coupled-Airy-inverse-including-the-mean-resonance-and-elliptic-side-terms.md). At the left end write $\mathcal A=a p+b_{\rm coeff}q+F$, so that
$$
 \begin{array}{ll}
 p_j'(0)=\mathcal A_j(0) & (4\mid j,\ j>0),\\
 p_j(0)=0 & (j=2\bmod4),\\
 p_2'(0)=2\nu+\mathcal A_2(0).&
 \end{array}
$$
Use the trial fields in $\mathcal A$, and recover each new $q_j$ as $((p_j^{\rm new})'-\mathcal A_j)/j$. At $j=2$ integrate the initial value problem and choose the new $\dot\Omega$ in the differentiated sine forcing so the terminal equation holds, keeping the trial value for its lower-order product. The slope of the terminal defect is $2\int_0^b P S/P(b)$, with $P$ the reference solution $P(0)=0,\ P'(0)=2,\ P''=4 k P$. This follows by the Wronskian and $P'(b)+2q_e P(b)=0$. Choose $S$ supported where $P$ has one nonzero sign so this slope is nonzero. The mean $p_0$ uses the backward first-order integration of the coupled proof.

The estimates (5)–(11) of that proof apply to this iteration. To specify the changes, take the Green estimate of the alternating-height calculation in the $x$ coordinate. The weights are $w_j=(|t-x_*|+j^{-2/3})^{-1/4}$, and $\Phi$ is now the positive-side optical integral given there. On $t>x_*$, $\Phi'$ is comparable to $\sqrt{t-x_*}$ with positive fixed constants. Thus the two weighted integral estimates (6) of the coupled proof follow by the identical integrals with $s-x_*$ in place of $s$ on the positive side. For the terminal source the kernel at $b$ still costs $O(w_j/j)$. The left derivative source costs $O(w_j)$ and occurs only for the Neumann modes. On the other modes the value is identically zero and no left derivative kernel is needed. The finite initial value problem costs fixed constants. The potentials are $a_t+a^2+k(b_{\rm coeff})_z+k b_{\rm coeff}^2$ and $(b_{\rm coeff})_t-a_z$ exactly by (6) of the fixed formulation. The positive-side terms group in the same way into derivatives through order two on fields with the third-order vanishing factor. Hence the linear part of the iteration is small in the low weighted norm, and in every fixed higher norm has a small top coefficient plus a bounded high coefficient norm times the low field norm. The regular cap term is covered by (7) of the approximate inverse. This proves existence, uniqueness and the same fixed loss by contraction. The first-order equations hold by the reconstruction (12) of the coupled proof, since the coefficient $b_{\rm coeff}$ is odd in angle.

Now use the optical row $\int_0^{x_*}\sqrt{-k}\langle (s/\rho)p\rangle=0$. At the reference, varying the negative profile at fixed assignment has $(s/\rho)p=-b_-/(2k)$ for unit $\dot\beta$ by the last computation of the fixed formulation. It has $\nu=0$, the correct homogeneous geometric and terminal equations including direct terms and $\dot\Omega=0$. Thus the optical slope is nonzero. Determine $\dot\beta$ by this row. Recover the assignment by the two divisors in the nonplanar registration, with no mean ambiguity for the odd angle. Its trace and higher interface derivatives have the stated symmetries by that proof, which uses only $B^0=\rho(-du^2+dz^2)$ in $u$ near the interface. In particular $s$ and $d=\sqrt{-k}$ are invariant there at the middle and the geometric traces are exactly the required ones. The source and positive corrections vanish near that interface apart from the true residual. The normalization (2) now determines $\nu$, since its slope at the reference is one. Both scalar solves stay nonsingular on decreasing the low neighborhood.

Extend and reconstruct the variations of the two additional positive fields as in the approximate inverse. The extension can be supported before the forcing, so no Lie variation of the forcing is omitted. Its direct variation through $s$ is included. The bounds (12),(13) there hold with the same margins through the finite orders used in the closed construction. Indeed $K_g/k$ requires just one division at a simple zero with fixed smooth nonvanishing quotient $k(t)/(t-x_*)$. The extra coefficient quotients still cost three derivatives, the angle solve four more derivatives, and (2) only uses a first jet and the recovered fields. Both scalar solves use bounded low functionals and their nonvanishing slopes. All fixed profiles here are smooth on the strip up to each endpoint, and the waist extension is smooth across the middle. Analytic composition of the profiles is not needed for this real iteration. The two omitted products and the Lie derivative of the true Codazzi residual give exactly the same low error bound. Use only the actual residual as right side when requiring the full central jet symmetry.

## Eliminating the scalar forcing at a fixed nonzero amplitude

At $e=0$ and small $\alpha$ the rotational solution with $\beta=0$ has identity assignment, $\Omega=0$ and the physical positive second form of the varied metric. Let $Z(\alpha)$ be the exact first differential solve for unit increase of (2), with all other residual changes zero. It uses only frequency two in the geometric and coordinate part and has $\dot\beta=0$ by the mean row. Write $\Lambda(\alpha)=\dot\Omega$. In physical coordinates the normalized entries of the geometric change are $p_*=(k/k_{\rm mat})^{1/4}p$ and the same factor times $q$ for $q_*$. The physical equations linearized at the rotational solution give
$$
                p_{*,2}''=4 k_{\rm mat}p_{*,2}+2\Lambda(\alpha) S .
$$
This follows from the fixed formulation with material coefficient, since the ratio is one on the forcing support. Initial data are $(0,2)$ and the terminal row is unchanged. In the homogeneous shot the derivative of the terminal defect at $\alpha=0$, multiplied by $P(b)$, is $4\int_0^b b_+P^2>0$ by differentiating the equation and taking the Wronskian. The forcing slope is nonzero. Thus $\Lambda(0)=0,\ \Lambda'(0)\ne0$. All these first variations are continuous in $\alpha$ through arbitrarily high fixed spatial orders by the scalar ODE and the fixed angle solve.

Use the real smoothing and sign iteration of the [closed construction](./R940-an-exact-nonrotational-embedding-of-a-thick-rotational-sphere-and-a-continuous-material-motion.md), on a small fixed interval $|\alpha|\le\alpha_0$ with opposite signs of $\Lambda$ at its ends. Specifically start at the rotational state plus $e Z(\alpha)$, giving uniformly $O(e^2)$ residual in order 100 and bounded state in order 10000. Smooth with the doubled central cutoffs of the nonplanar registration, keeping the angular mirror. With $N_0=|e|^{-1/600}$ and $N_{n+1}=N_n^{3/2}$ the cited estimates (3)–(6) there apply with the unchanged order counts. They give residual bounded by $N_n^{-1000}$, state bounded by $N_n^{400}$ at the top order and a total correction $O(|e|^{3/2})$ in order 200. They use just the spatial estimates proved above, the two omitted residual terms, continuity and the smoothing bounds. In particular the limiting $\Omega$ is continuous in $\alpha$ and equals $e\Lambda(\alpha)+O(|e|^{3/2})$ uniformly. Take a zero for each fixed sufficiently small $e\ne0$. The root satisfies $\alpha=O(|e|^{1/2})$ by the simple zero after shrinking the interval. This uses no continuation in the amplitude of the final motion.

We now have exact equations and the true polar trace, with its mixed mean matched by angular reflection. Extend across the middle by (1) of the nonplanar registration and attach the second cap. The tensors are compatible by the jet conditions, and frame integration on the simply connected sphere gives an immersion. After normalization it tends to the rotational reference in $C^2$ by convergence of the tensors, the regular cap estimates and the frame equations. The normal layer through $.89$ of the reference is a nonsingular embedding since its reach is at least $.90$. The compact layer argument of the closed construction thus gives the asserted tube, embedding and diameter, decreasing $|e|$ as needed.

## The actual height and marked displacement

The material half turn is represented by a spatial half turn about the line through the two poles. Indeed the isometry of the fundamental forms gives a proper rigid motion of order two, nonidentity by embedding, fixing the two poles. The quarter shift composed with waist reflection is an improper rigid motion with square this half turn and interchanging the poles. Take their midpoint as origin and their line as vertical. The two waist labels at $0,\pi$ have midpoint on this line at height $h_e$, and those at $\pi/2,3\pi/2$ have midpoint at $-h_e$. The same symmetry holds starting at any angle.

The actual first-order height is computed in **material coordinates**. To justify using the reference differential, on the negative band convert the solved tensors by the inverse of $Y$, comparing first to the rotational tensors at the chosen $\alpha$. This operation through two derivatives has quadratic Taylor error on the bounded high neighborhood, by differentiating the inverse-map identity. The first-order Lie and inverse-assignment terms cancel. The rotated metric has no change there to first order, and the physical variation of the second fundamental form has coefficient $p_{*,2}$ above. More precisely its first-order coefficient at the selected roots differs by $O(|\alpha|)$ from $P$ in fixed low norms by the scalar equation. Throughout the sphere the comparison is to the corresponding rotational solution at $\alpha$ and the differentiated tensors at $\alpha=0$ with error $O(|e|^{3/2})$ after multiplying the latter by $e$. This follows also on the cap by the analytic dependence of the boundary solve. Integration of the frame and position has the same Taylor estimate along fixed finite coordinate paths by the linear integral equations with bounded coefficients. The normalization by pole midpoint and axis is smooth since the poles remain separated. At the reference the pure frequency-two displacement in the alternating-height proof already fixes both pole positions to first order. Its transverse components have only frequencies one and three and its vertical component frequency two, so continuity at the poles forces zero there. Remaining axial rotation has no effect on height. Thus the waist height is $-eP'(0)\cos(2\theta)/12+O(|e|^{3/2})$, proving (1). Since the waist has two independent horizontal tangent directions and half-turn symmetry, if planar it would have to lie in a horizontal plane: a vertical invariant plane would project it to a line, impossible near the circle. Hence it is nonplanar.

Let $H_e$ be half the polar distance, bounded away from zero. For any rigid alignment with linear part $O$, the maximum marked error $M$ at the two endpoint poses bounds the differences of the midpoint pairs and of the polar pair, giving
$$
 M\ge |h_e|\,|O e_3+e_3|,\qquad M\ge H_e\,|O e_3-e_3| .
$$
This uses the triangle inequality on the errors after subtraction and is valid also for improper $O$. The sum of the squared vector factors is four. Therefore
$$
      M\ge \frac{2|h_e| H_e}{\sqrt{h_e^2+H_e^2}}
                      \ge |e|/3-O(|e|^{3/2})>.33 |e| .
$$
The angular shifts are smooth material diffeomorphisms including at the poles. Composition gives the stated continuous motion with a fixed metric, geometry and range of times. An image-changing realization and a large enough value of this or another marked bound are still required.
