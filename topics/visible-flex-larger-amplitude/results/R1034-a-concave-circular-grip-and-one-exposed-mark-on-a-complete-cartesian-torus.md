# R1034. A closed torus with a concave circular grip, one moving exposed mark and two free Cartesian shoulders

The reference in this result is one fixed fourteen-chart Cartesian torus. There are two different constructions on its actual metric. One consists of embedded \(C^2\) surfaces, fixes an open set of diameter \(6.20\), and moves the whole image by more than \(0.20D_0\). Its angular metric row along circles and one complete mixed period on each circle can be paid exactly. The other gives a jointly continuous, globally short map into three-dimensional Euclidean space with the original entire initial map, the same grip and the same exposed marked point at every time. It uses an extension of data on a subset of five-dimensional Euclidean space. We give the two maps separately. The remaining mixed and transverse strains of the embedded map and the thickness of a nearly isometric solution remain problems.

The independent computation 128 uses the same fixed reference, allows all three Cartesian components to vary over the closed body, and measures the three actual metric entries of the resulting map. It retains only the grip and a single point for the lower bound on the held image. In particular it leaves the positive-curvature outside and both complete shoulders available. No execution or success is inferred from these sources.

## 1. The marked embedded circle and all intermediate sections

Use \(R=1.55,\ r=.91,\ D_s=.265,\ A=R^{-1}+r^{-1}\). A material angular variable \(s\) has period \(P_0=2\pi R\). The background circle is \(C_0(s)=-R(\cos(s/R),\sin(s/R))\). Write vectors in the horizontal plane as complex numbers and \(T_0=-i e^{is/R}\). On the half period centered at zero let \(\delta(0)=0\), let \(\delta\) be odd, and prescribe its even derivative as follows. Use \(a=.15,\ e=.032,\ p=.42,\ h=[A(a+e/2)-pe]/p,\ E=a+2e+h\). On the positive side the derivative is \(-A\) up to \(a\), changes to \(p\) over length \(e\), stays there for length \(h\), changes to zero over length \(e\), and then is zero. Each change uses \(S(v)=10v^3-15v^4+6v^5\). Its mean on the unit interval is one half. Thus \(\delta\) itself vanishes from \(E\) onwards. Repeat on all half periods. Directly \(E<.88,\ |\delta|<.32,\ |\delta'|\le A<1.75\). The putative speed \(T_0e^{ib\delta}\), \(0\le b\le1\), is antiperiodic across one half period. Its centered primitive has zero full period. At \(b=1\) the entire arc \(|s|<a\) has speed one and curvature \(-1/r\). The center at \(s=0\) lies \(r\) to the left of the marked point and the tangent there is \(-i\).

The computation fixes its own finite primitive once. We include it in the reference here, so no limit of varying targets is required. Subdivide \([-\pi R/2,\pi R/2]\) into 512 equal intervals and insert zero and the eight signed derivative breaks. On each subinterval use the positive 14-point Gauss-Legendre sum of a prescribed velocity for its displacement. Center the resulting primitive by subtracting half its total half-period displacement. Between knots use the quintic position Hermite polynomial with the two endpoint positions, velocities and accelerations. Extend by the half turn, including all jets. For the full velocity \(T_0e^{i\delta}\) use the exact constant-curvature displacement and arc wherever the angle derivative is constant, including both concave grip arcs. Call that function \(C_1\). For \(1\le j\le8\) use the preceding polynomial construction for the velocity \(T_0(i\delta)^j/j!\), obtaining \(I_j\). Define the real finite position
\[
 C_b=(1-b^9)C_0+b^9 C_1+\sum_{j=1}^8 (b^j-b^9)I_j.                  \tag{1}
\]
The exact circle has its analytic parametrization everywhere. The finite phase-one grip uses the actual center of the same \(C_1\), including both of its Cartesian coordinates. The half-turn and the reflection across the horizontal axis hold in real arithmetic by the parity of the velocities, the symmetric grid, the paired positive quadrature and uniqueness of polynomial interpolation. Binary operations and their measured errors are addressed by the scientific sources, not by declaring a finite difference to be a derivative.

Here are conservative regularity and injectivity estimates for this finite field. Write \(\Delta\le\pi R/512<.00952\) for its largest cell. For a differentiable velocity \(V\) with \(\|V'\|\le K\), the Bernstein controls of the derivative of a quintic position on a cell of width \(l\) are
\[
 V_L,\quad V_L+lV'_L/4,\quad 5Q-2(V_L+V_R)-l(V'_L-V'_R)/4,\quad
 V_R-lV'_R/4,\quad V_R ,
\]
where \(Q\) is its average displacement per unit length. If \(Q\) is either the true mean or the indicated positive quadrature, any control differs from \(V(s)\) by at most \(7.5Kl\) at any point in that cell. This follows from \(|Q-V(s)|\le Kl\) and \(|V_L-V(s)|+|V_R-V(s)|\le Kl\). Formula (1) uses coefficients of magnitude at most one. The sum of the required Lipschitz bounds is at most
\[
 1/R+1/r+(e^{.32}-1)/R+A e^{.32}<4.42 .
\]
A derivative reconstructed on an exact constant-curvature arc needs no interpolation allowance. Before this interpolation, the difference between the sum of velocities in (1) and \(T_0e^{ib\delta}\) is at most \(2e^{.32}(.32)^9/9!<3\cdot10^{-10}\). Consequently
\[
 |C_b'-T_0e^{ib\delta}|<.317 .                                    \tag{2}
\]
For the position bound at knots, all nonconstant rules on the same cell use the same positive weights. Relative to \(T_0\), the combined quadrature velocity differs by at most \(.321\) on the support and vanishes off it. The different use of true means for \(C_0,C_1\) costs at most \((1/R+1/r)\Delta\) per unit length. Centering the half-period sum gives absolute coefficient one half for every cell, whether before or after the knot. Thus the knot difference is at most \(.321 E+(\pi R/2)(1/R+1/r)\Delta<.324\). Within a cell add \((2+.317)\Delta\), whence \(|C_b-C_0|<.347\), \(|C_b|<1.90\). The determinant with the actual tangent is bounded below by
\[
 R(\cos(.32)-.317)-.347(1+.317)>.51 .
\]
The polar angle increases. Its winding number is one by the explicit homotopy to the circle, which avoids the origin. All \(C_b\) are regular simple closed curves, smoothly dependent on \(b\) with two common spatial derivatives. These purposely coarse inequalities are used for embedding, not a sharp curvature estimate.

## 2. Assembly of the reference and a large visible motion

Use \(z_0=3.1,\ W=5.1,\ z_e=z_0+W\). The central section \(|z|\le z_0\) is \(C_1\times[-z_0,z_0]\). On the two complete transitions \(z_0\le|z|\le z_0+1.47\) let \(v=(|z|-z_0)/1.47\), \(b=1-S(v)\), and use \(C_b\) at height \(z\). Next, up to \(|z|=z_e\), use a round inner wall of radius \(R+.455\cdot64v^3(1-v)^3\), now with \(v\) increasing from 0 to 1 over the latter interval. The angular material label there is still \(s/R\). At every one of these seams the varying transverse coefficient and its first two derivatives agree with the attached formula.

The outside plane oval is the sum of a disk of radius \(B=4.30\) and an ellipse with semiaxes \(l/2,\epsilon l/2\), centered at \((l/2,0)\), where \(l=14.2,\ \epsilon=.024\). Its support at \(n=(\cos\theta,\sin\theta)\) is
\[
 H(n)=B+(l/2)(n_x+\sqrt{n_x^2+\epsilon^2 n_y^2}).
\]
Its boundary point \(p(n)\) is the ellipse support point plus \(Bn\); its radius of curvature is at least \(B\). The material normal direction is \(n=(-\cos(s/R),-\sin(s/R))\). Complete its upper and lower vertical-to-flat bends simultaneously. A bend has rise \(v_1(v)\) and horizontal run \(v_2(v)\), \(0\le v\le1\). Prescribe velocity \(Q(\cos\alpha,\sin\alpha)\), \(Q=1.64\). The nonnegative angular velocity \(\alpha'\) is constant \(\pi/(2\cdot .95)\) except over endpoint intervals of length .05, where it turns on or off by \(3w^2-2w^3\). Thus \(\alpha(0)=0,\ \alpha(1)=\pi/2\) and the endpoint accelerations vanish. Use the very same position Hermite/positive Gauss rule as above, now with 128 equal cells and those two breakpoints. At the endpoint \(V=v_1(1)=v_2(1)\le Q/\sqrt2<1.160\). The equality and the inequality follow by symmetry of the quadrature and \(\cos\alpha+\sin\alpha\le\sqrt2\). This defines actual \(C^2\) curves with same-primitive derivatives.

For completeness, the finite bend on each cell differs in velocity from the continuous prescription by at most \(7.5 Q[\pi/(2\cdot .95)]/128<.160\). Its position differs on the whole interval by less than .05: the accumulated knot quadrature error is at most \(Q[\pi/(2\cdot.95)]/128<.022\), then the within-cell error is at most \(.160/128\) relative to integration from the last knot. In particular \(v_2\ge-.05,\ v_1\le V+.05\). The sum \(v_1+v_2\) increases strictly, since its derivative is at least \(Q-\sqrt 2(.160)>0\). Also \(v_1(v)>0\) for every \(v>0\). On the first half its derivative exceeds \(Q/\sqrt2-.160\); on the second half any negative derivative has absolute value at most .160 and cannot erase that accumulated rise. Symmetry gives \(v_2(v)<V\) for \(v<1\). These arguments allow any very small finite endpoint overshoot without charging its ideal sign to the finite surface.

The upper inner bend is at \((R+v_2)n,z_e+v_1\) and the upper outer bend at \(p(n)-v_2 n,z_e+v_1\). The flat face \(z=z_e+V\) uses the marked support interpolation between \((R+V)n\) and \(p(n)-V n\). Its nested ovals have strictly positive radius of curvature and strictly increasing support in every direction, since \(H\ge B>R+2V\). Their union is exactly one embedded annulus. The other side is its reflection. The outside \(p(n)\times[-z_e,z_e]\) can be split into three charts for the terminal mesh. The resulting closed material space is a torus, with fourteen actual nonsingular charts including the true two independent shoulder assemblies.

Each bend is embedded by strict increase of \(v_1+v_2\) in its normal meridian and injectivity of the normal parametrization for every \(-.05\le v_2\le V\). For the outer bend, when comparing points at different \(v_2\), the parallel convex ovals bound strictly nested sets, so equal horizontal points imply equal \(v_2\). The inner and outer bends are disjoint since \(B-V>R+V\). The bounds \(v_1>0,\ v_2<V\) separate their interiors from both adjoining pieces; the planar annulus is on the opposite side of each parallel curve. The upper and lower diagrams are disjoint, the transition sections have radius below 1.90, the bowed round side has radius at most \(2.005\), and the outer wall contains both strictly inside. No seam is a physical crease: at a vertical/flat join tangents coincide and the bend finishes with zero meridional curvature. The full \(C^2\) statement follows, for instance, by taking the signed normal graph over the common tangent plane. The second fundamental forms on the two sides have the same tangent, mixed and transverse entries: on the vertical side these are the actual plane-curve curvature with a fixed normal sign, zero and zero. At the horizontal side all three are zero. The flat-face support interpolation need not have an orthogonal material coordinate vector at a seam. The covariant comparison in §6 accounts for that change of chart.

The horizontal spread of the entire initial surface in any one direction is at most \(l+2(B+.05)\), by the oval support and the .05 finite offset allowance. The height magnitude is at most \(z_e+V+.05\). Thus
\[
 D_0\le\sqrt{(l+2B+.10)^2+4(z_e+1.160+.05)^2}<29.66.             \tag{3}
\]
The support of the complete initial image in direction \(-e_y\) is at most \(B+\epsilon l/2+.05\).

Let \(d=tD_s,\ t\in[0,1]\). Denote by \(Q_{c,\theta}\) a horizontal rotation about the true center \(c=C_1(0)-r e_x\), and by \(R_\theta\) one about the origin. In the outside frame the first embedded guide uses \(R_{d/R} C_b(s-d)\) on the two transitions and the central cylinder; its bowed circle and other pieces have their original locations. At the nominal circle these prescriptions agree as Cartesian maps. Apply the common rigid motion
\[
 M_t=Q_{c,-d/r} R_{-d/R}
\]
to the whole object. On the open grip \(|s-D_s/2|<.008,\ |z|<z_0\), both \(s\) and \(s-d\) stay in the same concave circular arc, hence its actual marked position stays fixed. Its diameter is at least \(2z_0=6.20>.2D_0\). This open set can alternatively be enlarged to the entire overlap of all such arcs. Every horizontal section of the moving body is a rotation of the corresponding original curve and retains the above separation and injectivity bounds in the outside frame. Its two-jet depends continuously on time.

Put \(\beta=D_s(1/R+1/r)>.462\). A single outside-wall point \(q=(p(\sin\beta,-\cos\beta),0)\) supplies the required witness. At the last time its \(-e_y\) support is \(H(\sin\beta,-\cos\beta)-c_x\sin(D_s/r)\), since the true center has \(c_y=0\) in real arithmetic. Here \(c_x<0\) by §1. Its excess above the support of *every* initial point is at least
\[
 l\sin\beta-\epsilon l/2-.05>6.09>.2D_0.                         \tag{4}
\]
Use \(\sin \beta\ge\beta-\beta^3/6\) if desired. The source measures the actual point and retains the .05 allowance. The same inequality applies to every fitted field which preserves that single mark. It does not require the remainder of the outside to stay rigid.

For the uncorrected guide the shape also differs modulo every Euclidean isometry, including reflections. Here is a way to see this without matching an arbitrarily prescribed material labeling. Take its convex hull in the outside frame. The outside ovals, complete outer bends, and their two end planes determine that hull at every time. For each height/normal at the inner bend the corresponding outside parallel oval dominates it strictly. For a supporting covector with nonzero horizontal part, the outer maximizing angle is uniquely that of its horizontal part. Varying the remaining vertical parameter, all extremizers lie in the normal-vertical plane and, by satisfying one nontrivial support equation there, lie on a line. Only the two vertical support directions have two-dimensional exposed faces; even a tiny finite extremal overshoot gives the full convex hull of an oval on its extremal horizontal plane. The outer horizontal projection is the stated translated nonround ellipse plus a rotational disk (a possible finite parallel offset changes only its disk radius). Thus a symmetry preserves the vertical axis direction and each horizontal ellipse axis up to sign, and acts on the horizontal plane as a symmetry about \((l/2,0)\). The plane midway between extreme heights is \(z=0\). In this plane the center of the bounded inner curve is the origin, uniquely so by its half-turn symmetry and boundedness. A symmetry reversing the \(x\)-axis direction about \(l/2\) cannot preserve this center. The remaining horizontal actions preserve the \(x\)-axis. The actual inner curve \(C_1\) has just the two maximal negative circular arcs of curvature \(-1/r\), whose middle radii lie on that axis. This can be checked directly from the constant-curvature pieces; a nonconstant polynomial Cartesian cell cannot be a nonzero circular arc on an interval, since a polynomial vector of constant nonzero norm is constant. At the terminal time their line has rotated by \(D_s/R\in(0,\pi/2)\). This forbids even a reflected congruence. The rigid group infimum is positive, since isometries nearly carrying one fixed compact nonempty set to another have bounded translations and a convergent subsequence in \(O(3)\). The same symmetry proof applies to the corrected embedded images below (the waist section is the same). Arbitrary subsequent Cartesian optimization changes the images and requires a fresh quotient measurement.

Compactness, the \(C^2\) embedding just proved and continuity in that topology give positive uniform reach for this guide, without assigning it the numerical target \(.03D_0\). Explicitly small pairs in fixed regular graph charts have \(|n\cdot(y-x)|\le C|y-x|^2\) uniformly by the second derivative bound and uniform inverse chart bounds. The remaining compact pairs have a positive chord minimum by injectivity, uniformly over time. The signed normal-ball inequality follows with some common positive radius. The sharp all-pair budget is still open in the continuous setting.

## 3. Exact marked angular Gram and the real mixed period on the entire circumference

The following correction works directly for the same *finite* \(C_b\) in (1). Thus an interpolation-induced change in perimeter at \(b=1\) does not become an unreported end slip. On either transition let \(w\) run outward from the central cylinder (the negative side has the corresponding sign when written in \(z\)). Put
\[
 \xi(s,w)=\int_0^s |(C_b)_s|\,ds,\quad P(w)=\xi(P_0,w),\quad
 X(\xi,w)=C_b(s(\xi,w)),\quad \mathcal A(w)=\frac12\oint\det(C_b,dC_b)>0.
\]
All inverses exist by (2). These quantities have the required two jointly continuous derivatives: \(C_b\) is \(C^2\) in \(s\), polynomial in \(b\), its first \(s\) derivative has all \(b\) derivatives, and its speed is bounded away from zero. As a function of \(b\) alone the circumference and area are smooth. Use the full real lift. Although \(X\) has period \(P(w)\), the quantity \(B_0=X_\xi\cdot X_w\), where \(X_w\) is at fixed arclength, satisfies
\[
 B_0(\xi+P,w)=B_0(\xi,w)-P'(w).
\]
Define the new horizontal position in the outside frame by
\[
 Y(\xi,w)=R_{\omega(w)} X(\xi-a(w),w),\qquad a=P\lambda .
\]
The same vertical coordinate is used. Since \(|Y_\xi|=1\), at the **original material labels** the entire angular metric is exactly \(|(C_b)_s|^2\). Moreover the mixed difference at fixed \(\xi\) is
\[
 D_m=B_0(\xi-a,w)-B_0(\xi,w)-a'(w)
     +\omega'(w)\,X_\xi(\xi-a,w)\cdot JX(\xi-a,w),
\]
where \(J\) is rotation through \(\pi/2\). Its integral is
\[
 \int_0^P D_m\,d\xi=aP'-Pa'+2\mathcal A\,\omega'
                   =-P^2\lambda'+2\mathcal A\,\omega'.             \tag{5}
\]
Indeed \(B_0+P'\xi/P\) is periodic, and the last integral is twice the marked area. In the original material \(s,w\) the terms containing \(\xi_w\) cancel because the two \(\xi\xi\) entries are identical. Thus the mixed difference is \(\xi_sD_m\), and (5) is precisely its integral against \(ds\).

At the center and outer endpoint require respectively \((a,\omega)=(d,d/R)\) and \((d,d/R)\). The functions \(m=P^2/(2\mathcal A)\) have different limiting values at these two endpoints. At the round end \(m=2\pi\), and at the other it is strictly larger. To verify strictness, subtract the mean from the arclength curve, use the periodic Fourier (Wirtinger) inequality and then Cauchy-Schwarz in its area integral. This gives \(2\mathcal A\le P^2/(2\pi)\), with equality only for a first Fourier harmonic with constant speed, hence a circle. The two distinct signed curvatures of \(C_1\) exclude it. Choose two fixed smooth nonnegative unit-integral bumps in the interior with unequal averages \(m_1,m_2\) of \(m\). Solve the real nonsingular two-by-two system
\[
 b_1+b_2=d/P_{\rm round}-d/P_{\rm center},\qquad m_1 b_1+m_2 b_2=0 .
\]
Take \(\lambda=d/P_{\rm center}+\int_0^w\sum b_i h_i\), and
\(\omega=d/R+\int_0^w m\sum b_i h_i\). Both true endpoint pairs now hold, (5) vanishes identically, and all adjustments vary linearly with \(d\). There is no division by a pointwise curvature zero at either sign change.

On the waist cylinder use its own arclength slide of length \(d\), with outside-frame yaw \(d/R\). Along the true grip its speed is exactly one, so this gives the same marked point as the earlier circular formula. At the round endpoint the actual arclength slide is exactly offset by the yaw. On the bowed circle and all other charts use the unchanged outside reference before applying \(M_t\). Near each transition endpoint \(\lambda,\omega\) are constant and \(b_w=b_{ww}=0\). Hence the boundary value, tangential jets, transverse first jet and all transverse second jets coincide with the attached piece. The complete moving material field is \(C^2\) and bit-independent in its mathematical definition, for all \(0\le t\le1\). Each complete horizontal slice is simply the old slice rotated about the origin, with a genuine circle diffeomorphism of its own labels. Thus the injectivity/separation argument, the macro witness and the positive uniform (unquantified) tubular neighborhood apply to this corrected embedded family as well. Outside the two transitions **all three entries** are exactly the original ones. On them (5) does not say the mixed function vanishes at each address, and the \(ww\) entry contains the full squared transverse speed. These two remaining quantities cannot be replaced by one integrated number.

There is a further physical correction on this same reference near the initial time. Let \(B(s,w,t)\) be the actual \(sw\) difference after (5). Write \(z\) for signed world height now so the baseline axial velocity is one on both vertical transitions and define \(B=g_{sz}-g^0_{sz}\) with its actual lower sign. Its full \(s\)-integral is zero. Set \(H(s,z,t)=-\int_0^s B(\sigma,z,t)\,d\sigma\). It is single-valued including all \(s\)-derivatives. On compact interiors where the coefficient \(b(z)\) is a smooth polynomial it is \(C^2\): for the integral split at the finitely many fixed material knots and at the inverse images of all shifted knots. The latter are smooth in \(z\) through two derivatives by the strictly positive speed. The integrand and its first derivatives match there, and its second \(z\) derivatives on the finite open pieces are locally bounded with one-sided limits. Differentiation twice gives no boundary masses. Even when two ordered breakpoints coincide, dominated convergence along the finite moving partitions gives a continuous second integral. This argument uses the finite spline representation; a generic assertion requiring three continuous derivatives of an arbitrary \(C^2\) map would not suffice.

Choose a time-independent compact subinterval of the interior if only an interior correction is desired. More uniformly, near either endpoint use a smooth cutoff \(\zeta(z,t)\) that is zero within \(\sqrt t\) times a fixed small width of the endpoint, one beyond twice that width, and one away from the two seams. At \(t=0\) set the correction to zero. The bounds needed for this choice follow directly from the vanishing of \(b',b''\) and the constant end values of \(\lambda,\omega\). More explicitly in an end collar \(X(C_b,\lambda P)\) is a \(C^2\) function of the smooth transverse parameter \(b\), piecewise smooth in the angular variable. Every nonzero mixed term has one factor \(b'(z)=O(v^2)\), where \(v\) is distance to that endpoint, and its remaining factor vanishes at \(t=0\). Velocities, second angular derivatives and their Lipschitz constants on each of the finitely many compact polynomial or circle pieces are bounded. For the primitive one can also change variables separately in its two arclength integrals, removing the shifted breakpoints. In fact in these collars
\[
 H=b'(z)\{K(\xi,b,\lambda P)-K(0,b,\lambda P)\}
\]
with a choice of sign absorbed in \(K\). The first two terms defining \(K\) are the primitive in \(\xi\) of \(X_\xi\cdot X_b\) at \(\xi\) and \(\xi-\lambda P\), with the compensating affine term for \((\lambda P)_b\) and the fixed material lower limit. Their difference and its first \(b\) derivative are \(O(t)\), because the shift is \(O(t)\) and the needed first integrands are Lipschitz. When differentiating for the second \(b\) derivative, each integrand can alternatively be written in the original variable \(v\) as integrals of \(C_{b,v}\cdot \partial_b C_b\), arclength and their \(b\) derivatives, together with evaluations of their primitives at the true inverse shifted label. The inverse at fixed \(s\) is defined by \(\xi(\psi,b)=\xi(s,b)-\lambda P\); its own \(\partial_b\psi,\partial_{bb}\psi\) at fixed \(s\) are \(O(t)\), since differentiating the two sides cancels the unshifted terms. The primitive integrands and their first \(s\) derivatives are bounded across all cells. These formulas give the same \(O(t)\) bound for the differentiated primitive on either side of a crossed knot and continuous second integral values. Thus
\[
 |H|+|H_s|\le Ct v^2,\quad |H_z|\le Ct v,\quad
 |H_{zz}|\le Ct
\]
on the one-sided end collars. On the remaining compact interior \(|H|+|H_s|+|H_z|=O(t)\); for strong \(C^2\) at zero the twice-differentiated finite integrals tend to zero by bounded convergence, while angular and mixed derivatives tend to zero by continuity of the unshifted \(C^2\) data. The same conclusions follow using separate small coordinate neighborhoods of the two ends. Multiplication by \(\zeta\) preserves uniform convergence through order two to zero; derivatives of the cutoff cost \(O(t^{-1/2})\) and \(O(t^{-1})\) only where \(v\asymp\sqrt t\).

Add just \(h=\zeta H\) to the physical axial coordinate. This is a genuine periodic displacement of the very same marked surface with all seam jets and the hard points intact. Its new metric changes are exactly
\[
 (g_{ss}-g^0_{ss},\,g_{sz}-g^0_{sz},\,g_{zz}-g^0_{zz})
       =(h_s^2,\ (1-\zeta)B+h_s h_z,\ 
              g_{zz}^{\rm prior}-g^0_{zz}+2h_z+h_z^2).             \tag{6}
\]
The first two rows are uniformly \(O(t^2)\), including the shrinking endpoint collars where \(B=O(tv^2)\). The \(zz\) row remains. Small time preserves embedding by \(C^2\) continuity. To combine this optional small-time correction with the entire macro guide, multiply it by a fixed smooth time cutoff supported in the resulting open embedding neighborhood and equal to one near zero. This preserves all physical terminal points and the macro amplitude. No \(O(t^2)\) assertion supplies the specified threshold at \(t=1\).

## 4. All marked data simultaneously admit an initially exact globally short \( \mathbb R^3\) family

The free-field calculation imposes only the concave grip and the moving nose. One can prove compatibility of all material paths at all times, including paths diagonal in both coordinates, without assuming the approximate metric of the embedded guide. In fact there is a **single continuous family of globally short maps** from the entire initial metric into genuine physical three-space realizing these hard data. This construction is independent of the signed mixed integral.

Keep the horizontal coordinates of the actual \(F_0\) in all of what follows. Construct a comparison \(J\) into four-space replacing the two axial coordinates \((z,0)\) by \((g,h)\). On the central, transition, bowed and inner-bend pieces use
\[
 g=\operatorname{clip}(z,-z_0,z_0),\qquad h=(|z|-z_0)_+.
\]
On each flat face use its constant value from this prescription. On the outer bend and outer wall use
\[
 g=z_0\operatorname{clip}(z/z_e,-1,1),\qquad h=H_*:=z_e+V-z_0 .
\]
At a planar seam the two sides are exactly \((\pm z_0,H_*)\). Along a bend a possible overshoot still uses the stated formula for its own piece. The two-coordinate axial map has speed at most one with respect to the original signed height, on each piece. Since horizontal vectors have been left unchanged and the new axial pair is orthogonal to them, **every** material tangent has length no larger than in \(F_0\), including mixed directions. Integration, or local Lipschitz chart estimates and subdivision, gives the same inequality along every rectifiable material path. The same conclusion holds for
\[
 J_t=(1-\sqrt t)(F_0,0)+\sqrt t\,J ,
\]
by the Euclidean triangle inequality. At all grip points its last coordinates are exactly \((z,0)\), at the nose they are \((0,H_*\sqrt t)\).

We give a uniform numerical budget for all these labels. The open grip may take the larger range \(|s-D_s/2|<.016,\ |z|<z_0\); both arguments still lie strictly within the signed circular arc. The solver's spatial zero mask there uses a horizontal distance .010 from the midpoint. It selects no extra central angles outside this larger range. Indeed throughout this small circular interval \(|(C_1)_x|>1.17,\ |(C_1)_y|\le.15\), the tangent has vertical component of magnitude at least \(\cos(.15/.91)\) and horizontal component at most \(\sin(.15/.91)\). Its determinant with the midpoint position divided by the length of that position is therefore greater than .95. Integrating to each endpoint at distance .016, and allowing the length ratio between the two positions of at least \(1-.016/1.17\), places the ray at each endpoint more than .014 from the midpoint. By strict polar monotonicity the disk .010 is inside this angular wedge. The axial cutoff restricts that fixed region to \(|z|\le z_0\); the outside wall has horizontal radius at least \(B\) there.

For a grip point \(p\), its pullback by \(M_t^{-1}\) is \((R_{d/R}C_1(s-d),z)\). Since the actual grip speed is one and \(|C_1|\le1.90\),
\[
 |M_t^{-1}p-p|\le d(1+1.90/R)<.591t .
\]
The nose has horizontal norm at most \(l+B=18.50\). Thus the horizontal squared separation from it can increase by at most
\[
 2(18.50+1.90)(.591)t+.591^2t^2<24.47t < H_*^2 t .                \tag{7}
\]
The axial separation \(z\) is unchanged. This proves the simultaneous mixed hard comparison against the *particular lifted coordinates*, not just against an unknown intrinsic distance. Two grip points keep their actual Euclidean separation.

To impose the whole exact original surface at time zero as well, adjoin a fifth coordinate \(32\sqrt t\). On the subset of Euclidean five-space consisting of
\[
 (J_0(x),0)\quad(x\in M),\qquad
 (J_t(p),32\sqrt t)\quad(p\hbox{ in the grip or }p=q)
\]
prescribe outputs \(F_0(x)\), \(p\), and \(M_tq\), respectively; for simplicity a material name denotes its initial position when it occurs as a Euclidean vector. This assignment is 1-Lipschitz. The mixed-time grip/nose comparison follows from (7) at the nose time, since the grip has the same first four coordinates at every time. The physical speed of the nose is less than
\[
 D_s[(1/R+1/r)18.50+(1.90+r)/r]<9.5 .
\]
Two times for it therefore cost at most \(19|\sqrt t-\sqrt{t'}|\). An arbitrary time-zero label and a positive-time grip cause no increase. For an arbitrary initial label and the positive-time nose, the squared spatial separation can increase by at most
\[
 (2D_0\cdot9.5+9.5^2)t<32^2t
\]
using (3). The free fourth-coordinate term is already nonnegative. Initial versus initial is equality. These checks include all pairs in the set, including \(t=0\).

One application of the Euclidean Kirszbraun extension theorem now gives a map \(K:\mathbb R^5\to\mathbb R^3\) of Lipschitz constant one. Then \(K(J_t(x),32\sqrt t)\) is the claimed single family. It starts at exactly the original Cartesian map, is jointly continuous, realizes the precise curved nose orbit and the open grip at all times, and is nonexpanding along all spatial paths for the same \(g_0\). In particular even an intermediate time and an arbitrary initial off-grip point were handled; no incompatible independent timewise choice of extensions was made. The extension can collapse material, lacks the required \(C^2\) guarantee, and cannot transfer reach or nearly equal metric to the embedded family. For the Euclidean theorem see M. Kirszbraun, *Fundamenta Mathematicae* 22, 77–108, DOI [10.4064/fm-22-1-77-108](https://doi.org/10.4064/fm-22-1-77-108). An independent constructive proof is in Azagra, Le Gruyer and Mudarra, [Kirszbraun's theorem via an explicit formula](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/15797B44C630B0E2A4BB12547759929D/S0008439520000314a.pdf/kirszbrauns-theorem-via-an-explicit-formula.pdf).

## 5. A whole Cartesian system with an actual three-row differential

The independent finite solve starts from the first embedded guide in §2. It uses (1) and the same rounded primitive at every spatial resolution. Reflection of the input \(z\) coordinate constructs the second shoulder. The two **unknown** shoulder fields have independent coefficients. On each whole shoulder \(w=(|z|-z_0)/W\) ranges from zero to one including the finite transition and the bowed circle. Add full periodic nonuniform angular cubic splines times radial cubics with envelope \(64w^3(1-w)^3\). Their value and two derivatives vanish at the two exterior edges, whereas they span across the internal transition/bow seam. Enriched bases and added breakpoints put angular freedom on both signed and translated grip arcs. The parameter matrix has three independent Cartesian columns.

Crucially these are not the only unknowns. On the **entire** closed shell superpose compact ambient functions of \(F_0\) of the form \((1-|F_0-c_j|^2/h_j^2)_+^5\), as well as the four full functions \(1,(F_0)_x/20,(F_0)_y/20,(F_0)_z/20\). All are multiplied by the same spatial mask. If \(p_*\) is the grip midpoint, the grip factor is
\[
 1-[1-S_+((|F_{0,xy}-p_{*,xy}|^2-.010^2)/(.15^2-.010^2))]
    [1-S_+((z^2-z_0^2)/((z_0+.30)^2-z_0^2))]
\]
with \(S_+\) the quintic switch clipped to its two constant sides. The nose factor is \(S_+(|F_0-q|^2/.24^2)\). Both are \(C^2\) across all material charts. The nose factor and its jets vanish at the point, and is positive at every other point. Outside the true fixed mask, even where local balls are sparse, the four global affine columns supply arbitrary values and arbitrary two first tangent vectors at one prescribed regular point. Indeed an affine real function of the three coordinates realizes any prescribed value and differential on the two independent material tangents there. Multiplication by a fixed positive function preserves this local jet surjectivity. Apply it independently to all three Cartesian components. In particular, at any immersed fitted field \(F\), its individual metric differential \(Dg[V]_{ab}=F_a\cdot V_b+F_b\cdot V_a\) has the full rank three at each such point: take the two tangential components of \(V_a\) to be one half the desired symmetric form in the dual tangent basis. This is a local rank assertion. It neither assumes independent control at all points with the same four columns nor assumes global invertibility. There is no fixed open outside oval, elliptic cap, full stem or closed angular trace hidden among the imposed data. The finite span has, of course, ordinary finite approximation limitations.

At each phase a fitted map \(F=\text{guide}+\sum B_j c_j\) is evaluated by differentiating that single position through order two. The unknowns may change height, horizontal position and angle. Frame normalization uses the original \(g_0\) and its Cholesky factor, and the solve uses all three entries of \(S^\top(g-g_0)S\), \(S^\top g_0 S=I\), with the off-diagonal scaled by \(\sqrt2\). To charge curvature, a current \(g\)-unit principal direction \(v\) contributes a hinge at \(r_*|\kappa_v|>1,\ r_*=.895\). For perturbations of a simple principal value its physical derivative is
\[
 \delta\kappa_v=\delta II(v,v)-\kappa_v\,\delta g(v,v),\qquad
 \delta n=-\sum_{ab}g^{ab}(n\cdot\delta F_a)F_b .
\]
At a repeated eigenvalue the computed orthonormal direction supplies an active directional form. The nonlinear reevaluation uses both real eigenvalues. Nonlocal costs use the actual ordered inequality \(2r_*|n_i\cdot(F_j-F_i)|/|F_j-F_i|^2-1\). All training vertices are queried within the sufficient radius \(2r_*\); a bounded active set of up to 512 of their worst oriented violations or near-active inequalities is refreshed on each accepted outer iteration. For fixed pairs the sparse derivative differentiates numerator, normal, chord and denominator. The independent terminal test maximizes over **all** ordered vertex pairs with a justified far-distance pruning, independent of the optimization active set. A same-point principal curvature is charged separately. By (3) the radius used for this optimization exceeds \(.03D_0\).

The actual three-level step budgets are encoded by the rows \((40,4,10,16,4,5,45),(60,6,18,22,5,7,65),(84,8,35,30,7,9,85)\). The first two entries set the independent angular and transverse subdivisions before inserted material features; the third sets the number of native times; the next two control the angular and radial spaces, then the outer step and Krylov budgets. Enrichment adds four angular base knots, one radial subdivision/space order count, two outer steps and twenty linear iterations. More physical angular/radial samples are used in both enriched mesh evaluations. The doubled spatial case inserts all native angular midpoints (including intervals at the two real negative-curvature transitions and the narrow ends of the actual ellipse) and two more transverse subdivisions. The original symbol \(w\) retains the same fixed material meaning on each of them. Forward and reverse continuations are independent; in both the actual coefficients at zero are precisely zero. A natural cubic in time in the fitted Cartesian coefficients supplies one strong \(C^2\)-continuous represented map for every time in each returned level/mode. This interpolation interpolates the physical words and must still be charged between sampled times for a continuous certificate. At the next level the first continuation seed can be projected through position and first-jet sparse least squares; this changes a seed, never the original metric.

## 6. What the sources measure

All fourteen chart seams are compared at the same physical addresses, including the full angular period and the flat faces. When chart transverse coordinates do not coincide, compare the current covariant Hessian
\[
 F_{;ab}=F_{,ab}-(g_0)^{cd}(F^0_d\cdot F^0_{,ab})F_c .
\]
On each side use the common initial orthonormal directions given by the unit angular tangent and its positive transverse orthogonal complement. Pull the first and second forms into this initial frame and compare the full position, two first vectors and three second vectors. Comparing untransformed transverse derivatives of two different support coordinates would measure a parametrization change. Conversely comparing only positions/normals would miss a \(C^2\) defect.

The welded mesh uses one copy of each material seam, two triangles per angular-transverse cell and the full doubly periodic indexing. At each actual native and doubled phase, the sources return the worst three-row relative operator norm and its address, the actual generalized principal curvatures and minimum area ratio, both ordered normal-ball directions, triangle contact candidates including overlaps beyond a shared vertex or edge, and both directed whole-image distances. One endpoint at zero is charged against the independently fixed reference, not against a density fitted to the resulting map. The vertex chord/curvature result is a finite proxy for reach. The closed polyhedral Hausdorff comparison uses the actual complete initial and current point clouds with edge-length allowances; the support witness (4) is independent. The diameter difference divided by two is a rigorous lower bound for the Euclidean quotient of the two **polyhedral** meshes. An upper bound is independently evaluated at actual rigid alignments allowing both determinants. A zero finite lower bound supplies no misrepresented proof of congruence. The guide proof above is independent of these numerical tests and does not transfer to a fitted geometry by assumption.

The exact program interface is
\[
 \texttt{python r1034\_whole\_solver.py --family FAMILY --out DIR}.
\]
The four families are standard-forward, standard-reverse, enriched-forward and enriched-reverse. The native/doubled time counts are \(10/19,\ 18/35,\ 35/69\). Each of the four families produces five original logical files at each level, namely ports, transfer, stage, images and meshes, and seven true complete spatial PLY files per level. That is 60 logical reports and 84 whole meshes if all original branches return. Each mesh has full source binding, physical coefficient checksum and the complete compressed and uncompressed checksums, with the mesh payload only on the producing runner. The output reader independently hashes each original returned report and each actually present compressed mesh. An absent or unfinished output provides no terminal conclusion.

The final scientific sources in \(\texttt{scripts/resume_20261126/}\) are as follows. The full SHA-256 identities also appear in the independent run delivery.

| Source | Bytes | Git blob |
|---|---:|---|
| r1034_cartesian_torus.py | 9934 | de170815d135ff33ac05640276a02cc181057bf1 |
| r1034_closed_field_space.py | 7750 | 122f0661883e7f26f37ca652afa926cb5fb6709a |
| r1034_physical_step.py | 6425 | f6bf0ec65361a72c2fd4e367dab597d8d5d179ca |
| r1034_whole_diagnostics.py | 7476 | 76d8b2615885de84d6466da99a583d5bfefc6b6a |
| r1034_whole_solver.py | 5883 | 091d7f2e55ebad5bd30fe8e640614448c5fbaa9f |

The two existing measurement sources under \(\texttt{scripts/resume_20261128/}\) are closed_body_mesh_geometry.py (8315 bytes, Git 23ce25eeb6c3ca89667537152fe59c59a5c2d1a1) and closed_body_mesh_terminal.py (16874 bytes, Git e86f09bfd360b67abfe8075f0a1b6bf0dace7279). The separate compact return reader is r1034_closed_family_observer.py (6267 bytes, Git f653f8f3a4919b013c6638331475ac93ebf1641a). The reader leaves the scientific budgets and physical source untouched.

The missing mathematical implication is specific. No global right inverse for the actual remaining pointwise mixed and transverse equations, no all-time \(10^{-6}\) two-sided metric bound on an embedded thick map, and no \(.03D_0\) lower bound for its full continuous normal tube follow from either (5) or the nonexpanding extension. An eventual solution needs those statements simultaneously on this or another single fixed input, plus the required same-input refinement. No outcome of computation 128 is assumed here.
