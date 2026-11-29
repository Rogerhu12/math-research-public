# R964. The R960 terminal saddle-face trace alone forces normal curvature above 62 on a true shoulder

Fix the actual R960 initial \(g=F_1^*e\) and the terminal lower face \(C_{.08}\). Any spatial \(C^2\) exact isometric immersion extending that actual face over its low-\(z\) lower shoulder must have a normal curvature greater than 62 in absolute value at an explicitly specified interior material mark. The competing surface need not agree with any of the two former end poses, crown placements, planar-section guides or approximate fits. Consequently a closed exact competitor with that registered terminal face cannot have the README normal radius. The result uses a finite-width, non-axisymmetric Cauchy evolution for the true fixed metric. It does not infer a curvature bound from a fixed positive \(C^0\) Gram tolerance.

## The real coordinate patch and the early curvature of its rounded lip

Use \(x_0=.33\) and material \(x\) in the straight-clock part of the lower face, and the negative-\(z\) end of its transverse interval. For all the \(x\) used below the reference solid has precisely the constant product cross-section of R960. On this entire real neighborhood \(q=Q=0\), exactly, for the fixed positive parameter of R960. Let \(v\) be arclength along the actual rounded transverse profile away from its lower flat face, with \(v=0\) at \(y=0,z=-.18\). Write its material functions \(y(v),z(v)\). Thus \(y'^2+z'^2=1,\ y'(0)=0,\ z'(0)=-1\).

In the core transverse plane use \(h=(-.18-z_c)/.002\) on the lower flank, \(0\le h\le h_*=.17\), and let \(s=.002h\) for this paragraph only. Relative to the flat lower core face its height is \(f(s)=.005(1-\sqrt{1-h^6})\), with
\[
 f'={7.5h^5\over\sqrt{1-h^6}},\qquad
 f''={7.5\over.002}
 \left\{ {5h^4\over\sqrt{1-h^6}}+
             {3h^{10}\over(1-h^6)^{3/2}}\right\}.
\]
The actual lower transverse profile on the material sphere is the outward radius-.10 parallel of this core graph, followed by translation. Its tangent angle above the outward horizontal is \(\alpha=\arctan f'\). If \(k_c=f''/(1+f'^2)^{3/2}\), then
\[
 v(h)=\int_0^{.002h}\sqrt{1+f'(s)^2}\,ds+.10\alpha,\quad
 y'=\sin\alpha,\quad y''={k_c\cos\alpha\over1+.10 k_c}.           \tag{1}
\]
These come from the arclength factor \(1+.10 k_c\) of the true outer parallel and the preserved tangent. For \(h\le .17\), \(f'<.00108,\ f''<15.68\); at \(h=.17\), \(f''>15.65\). Directly using (1) gives, at \(v_*=v(.17)\) and over the full preceding interval,
\[
 v_*<.000451,\quad 0\le y'\le .00108,\quad 0\le y<.00000049,\quad
 0\le y''<6.2,\quad \int_0^{v_*}y''\,dv=y'(v_*)<.00108,
 \qquad y''(v_*)>6 .                                               \tag{2}
\]
For example the last inequality uses \(k_c>15.65/(1+.00108^2)^{3/2}>15.64\) and \(\cos\alpha>(1+.00108^2)^{-1/2}\). The one-sided function \(y''\) is a positive analytic factor times \(v^4\) at the face; this follows from \(f''\) above and \(v'(h)=.002+O(h^4)>0\) there. The estimates concern the actual rounded surface, not the sharply turning core before its .10 offset.

As in R960 put \(p=P'=-.62E((x-.26)/.19)\); \(p\) is exactly linear on the full closed physical interval \([.275,.385]\). Let \(m=p'<0\) there. The integral of the unit-interval easing density is \(.995\) by its two symmetric transition intervals of width .005 and mean one half on each. Thus \(m=-.62/(.19\cdot.995)\), \(3.26<|m|<3.30\). On this fixed support define
\[
 c={m\over\sqrt{1-p^2}},\qquad c_a={a m\over\sqrt{1-a^2p^2}},\quad a=.08,\qquad
                        H(x,v)=1-c(x)y(v) .
\]
The original immersion is \((\gamma_1(x)+y(v)n_1(x),z(v))\), where \(x\) is true unit-speed spine arclength, \(n_1\) is the upward profile normal and \(c\) the signed spine curvature. Its fixed first form is exactly
\[
                      g=H(x,v)^2dx^2+dv^2,\quad K=-H_{vv}/H
                             =c\,y''/H<0\quad (v>0).
\]
On the actual lower face the prescribed terminal field is \((\gamma_a(x),z)\). At \(v=0\) orient the normal upward in the spine plane, giving its actual longitudinal curvature \(c_a\), zero mixed curvature and zero transverse curvature. No remote upper or lateral boundary condition is used.

## A bounded analytic solution on the entire real target strip

For the second form write \(A=II_{xx}/H,\ B=II_{xv}/H,\ k=II_{vv}\). Gauss and Codazzi for the actual \(x\)-dependent \(H\) are
\[
 A_v=B_x-c y' k,\qquad
 B_v=k_x/H+2cy'B/H,\qquad
 k=(HB^2+c y'')/A,\qquad (A,B)|_{v=0}=(c_a,0).                    \tag{3}
\]
The angular Christoffel term involving \(H_x\) cancels in the first equation when \(II_{xx},II_{xv}\) are written with these normalizations. The \(x\) derivative of \(k\) in the second remains its full derivative. Existence without useful width would not give the material curvature at \(v_*\), so we bound the actual analytic evolution.

For a Taylor series about \(x_0=.33\) use \(\|f\|_r=\sum_{j\ge0}|f_j|r^j\). It is a product norm and \(\|f_x\|_r=\partial_r\|f\|_r\). Start at \(r_0=.055\); the real interval about \(x_0\) lies inside the same physical linear clock, giving its complex extension without crossing a splice. Since \(E(t)=(t-.0025)/.995\) on its central interval, \(\|p\|_{r_0}\le |p(.33)|+3.30(.055)<.42\). The elementary binomial series, with nonnegative majorant \((1-\|p\|^2)^{-1/2}\), give the following simultaneous bounds for every \(r\le r_0\):
\[
 \|c\|<3.65,\quad \|c_x\|<6.3,\quad
 \|c_a\|<.265,\quad \|(c_a)_x\|<.0025,\quad \|1/c_a\|<3.85 .
\]
For instance \(c_x=c\,pm/(1-p^2)\) and \((c_a)_x=c_a a^2 pm/(1-a^2p^2)\). For the inverse root use \(\| (1-a^2p^2)^{1/2}\|\le 2-\sqrt{1-a^2(.42)^2}<1.00057\) and \(|m|>.62/.19>3.263\). In fact \(\|1/c_a\|<3.84\) from the exact displayed value of \(m\). By (2), \(\|H\|,\|1/H\|<1.00001,\ \|H_x\|\le6.3y\).

Normalize \(U=(A-c_a)/.04,\ V=B/.70,\ \mathcal N=\|U\|+\|V\|\). Under the provisional bound \(\mathcal N\le1\), \(\|A^{-1}\|\le3.84/(1-.04(3.84))<4.55,\ \|B\|\le .70\). At fixed \(x,A,B\), the algebraic partial derivatives of \(k\) and its norm are bounded by
\[
 \|k\|\le16.7 y''+2.24,\quad
 \|k_A\|\le 76 y''+10.2,\quad
 \|k_B\|\le6.38.
\]
For clarity the first comes from \(4.55(3.65y''+1.00001(.70)^2)\); the second uses \(4.55^2(3.65y''+1.00001(.70)^2)\). In the full \(x\) derivative split the two unknown-derivative terms \(k_A(.04)U_x+k_B(.70)V_x\) from the known coefficient term
\[
 Z={(H_x B^2+c_x y'')\over A}+k_A(c_a)_x .
\]
It obeys \(\|Z\|\le4.55(6.3y(.70)^2+6.3y'')+.0025(76y''+10.2)\). This keeps the \(x\) variation of the true incoming curvature; it is not replaced by a constant-ratio fan.

In the sum of the two normalized norms the coefficients on \(\|U_x\|\) cost at most \(.04(76y''+10.2)1.00001/.70\), and those on \(\|V_x\|\) cost at most \(.70/.04+6.38(1.00001)\). A common upper bound is \(25+4.5y''\). The sum of the remaining sources is at most
\[
 S(v)= 92y'(16.7y''+2.25) +42 y''+.05+8y' .
\]
Indeed the first term pays \(|c|y' k/.04\), and the others pay \(\|Z/H\|/.70+2\|c/H\|y'\|V\|\) using (2). Consequently take
\[
                 r(v)=.055-25v-4.5y'(v)>.038 .
\]
The upper derivative of \(\mathcal N(r(v),v)\) is at most \(S(v)\) as long as the provisional bound holds. Here differentiation in the decreasing radius cancels the entire coefficient bound times \(\partial_r\mathcal N\); absolute values at a zero coefficient use the upper one-sided derivative. Integrating (2), in particular \(\int y'y''=(y'(v_*))^2/2\), gives \(\int_0^{v_*}S(v)\,dv<.048\). This closes the bootstrap with a large margin.

One precise existence justification is to truncate each right side for \(U,V\) after degree \(n\) in \(x-x_0\) and solve the ordinary differential system for its Taylor coefficients with all initial coefficients zero. While the provisional bound holds, all analytic inverses above exist on the current disk, projection onto these coefficients does not enlarge the norms, and the same decreasing-radius estimate holds for the polynomial solutions. The uniform bound and local finite-dimensional continuation give the whole \(v\) interval for every truncation. On every smaller fixed disk than .038, Cauchy estimates control the \(x\) derivatives uniformly, and (3) controls the \(v\) derivatives uniformly; all coefficients in \(v\) are smooth on the one-sided interval. Taking a uniformly convergent subsequence on smaller closed disks, their \(x\) derivatives converge there as well. The projected tails of the analytic right sides tend to zero by choosing an intermediate disk radius and using the bound there. The integral equation in \(v\) passes to the limit and gives a real solution of (3) analytic in \(x\) throughout the stated open disk, with continuous \(v\) derivatives. Repeated differentiation of (3) on smaller disks gives the needed smooth one-sided physical frame and height. Real coefficients can be used in every truncation. These are analytic estimates, with no numerical evolution.

Gauss-Codazzi compatibility on this simply connected strip reconstructs the actual orthonormal frame and position from their prescribed common values along the mouth. Specifically integrate the \(v\) frame equation and \(F_v\) from the prescribed point at each \(x\); the closed connection and zero torsion propagate the true \(x\) identities. The normal orientation and Cauchy jets match the supplied lower-face collar. We have constructed the comparison used below, rather than presuming that a candidate immersion is itself analytic.

## Strong spatial uniqueness to the material mark

The incoming Cauchy curve has \(II_{xx}=c_a\ne0\) on the whole starting interval, even though \(K\) vanishes at the edge. By (1) the initial one-sided \(K\) is \(-v^4\) times a strictly positive analytic factor, and \(v\) is the true geodesic distance from the edge in these orthogonal arclength coordinates. R944/R948's noncharacteristic, one-sided hyperbolic comparison for \(C^2\) immersions applies for this finite order. To recall the relevant regularity, one develops the osculating flat metric at the seam, uses its true curved-boundary normal coordinates, and performs the partial Legendre transform in a height direction with nonzero tangential Hessian. The coefficients of the difference's principal part are \(C^1\) at \(C^2\) immersion regularity. The hyperbolic energy at order \(\nu\) loses \(\nu/v\) in its logarithmic coefficient; equality of the two-jets and the normal-form integral estimate give the higher vanishing order required in R948. The order here is \(\nu=4\); no analyticity of the competing field or infinite-order equality is being used. In the present coordinates \(H(x,0)=1,\ H_v(x,0)=0,\ H-1=O(v^6)\); the osculating metric is exactly \(dx^2+dv^2\), so the boundary itself creates no angular endpoint correction. The comparison gives equality of the actual reconstructed frame and position on an open band about each strictly interior starting mark. By compactness it gives a common positive initial width across any smaller closed real interval.

We also check the finite domain of influence rather than using a local germ at \(v=0\) to assert equality at \(v_*\). On the analytic reference, for \(v>0\) the two material asymptotic slopes obey
\[
        {dx\over dv}={-B\ \pm\sqrt{-c y''/H}\over A}.
\]
This is the quadratic \(HA(dx/dv)^2+2HB(dx/dv)+k=0\) for the true second form and is also the characteristic quadratic for the height equation. At real marks \(H\ge1,\ |A|\ge|c_a|-.04>.22,\ |B|\le .70,\ |c|<3.65,\ y''<6.2\). Therefore both speeds are below \(25\) in absolute value. For \(v>0\) this is a strictly hyperbolic region. Start with the closed interval \(|x-x_0|\le .031\) inside the available .038 spatial disk. The contracting cone
\[
                |x-x_0|\le .031-26v,\qquad 0\le v\le v_*
\]
has endpoint slopes of strictly greater magnitude than the reference characteristics, and positive final half-width greater than .019. Standard strict-hyperbolic local uniqueness in the same partial Legendre graph charts continues equality up this cone. More explicitly, from the common positive initial subband take a hypothetical first stopping slice. The two-jets of both fields agree by continuity on its compact cross section. On a neighborhood of each mark of that slice their principal coefficients are then close to the reference ones; for slices bounded away from zero strict hyperbolicity and the strict cone margin persist there. The local one-sided energy propagates equality upwards, using the two inward-moving sides as outflow boundaries. At the sides slightly enlarge the local neighborhoods and use the strict speed gap; finitely many such neighborhoods give a forward extension on the entire contracting section. This excludes a positive stopping slice before \(v_*\), and continuity gives its terminal section. The argument is conditional only on the purported \(C^2\) exact immersion existing there; failure to extend at all would already preclude a full completion.

At \(x=x_0,\ v=v_*\), the previous real bounds give
\[
        |k|\ \ge\ {3.26\cdot6-1.00001(.70)^2\over .265+.04}>62.
\]
There is no replacement of a coordinate coefficient by an eigenvalue here. The material \(v\)-tangent is a true unit vector, since \(g_{vv}=1\). Thus \(k=II(\partial_v,\partial_v)\) is its signed physical normal curvature. The maximum absolute principal curvature of this immersion is at least \(|k|\).

Finally the original diameter \(D_0>.84\). For \(z=0,y_0=0\), the original core extends at least to \(x=.10\) and \(x=.90\), and its actual \(x\) extrema occur just beyond those marks along the same horizontal line, where the two oblique inequalities have slack. The extreme normals are horizontal there. After the real .10 outer offset the original material sphere has corresponding marks \(x\le0\) and \(x\ge1\), both at \(z=0\). In the initial physical field the left abscissa is the same \(x\); the right abscissa is at least \(f_1(1)\), since \(y\ge0\) and that normal's spinal \(X\) component is nonnegative. As \(p=0\) up to .26 and \(|p|\le.62\), \(f_1(1)\ge.26+.74\sqrt{1-.62^2}>.84\). A \(C^2\) embedded surface of reach at least \(.03D_0\) has every absolute normal curvature at most \(1/(.03D_0)<40\); this follows for example by expanding its two signed tangent-ball inequalities along a unit tangent. The computed unit normal curvature violates this bound. The whole fixed original lower face and an arbitrarily small adjoining material neighborhood already force the violation at the specified finite depth. Shrinking that neighborhood to a width less than \(v_*\) would not establish anything about the whole shoulder.

The R960 pointwise short comparison, its transverse length correction and the R962 developments at the two ends remain valid in their respective domains. Releasing their upper and cap poses does not change the face-only argument above. A quantitative version for a fixed positive relative metric tolerance would need additional control of the induced curvature or a separate distance argument: a uniform \(C^0\) bound on the three Grams does not imply the curvature and coefficient bounds in (3). No exact nonexistence claim without the thickness requirement, and no fixed \(10^{-6}\) exclusion, is deduced here.
