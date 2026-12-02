# An exact angular obstruction and a uniform Gauss error in the first static near-stadium trial space

This result is about the *specified angular trial space*. Its Codazzi equations incorporate the true nonpolynomial waist curvature in one component. The Gauss determinant necessarily couples it to the other components. At the real spherical join of the [static near-stadium material](R938-one-near-stadium-carrier-with-five-phase-marks-and-a-static-rotational-cap-equation.md), every member of this trial space of angular degree at most 32 with prescribed principal curvatures bounded by 4 has **uniform absolute Gauss error greater than .23**. The previously drafted finite solve on this space need not run to establish that obstruction. The conclusion does not exclude a static embedding of the material, an alternative spatial representation, or the circle-action mechanism.

## True data and the exact obstruction

The waist has the arclength curvature \(\kappa=(1-\alpha)\eta_\epsilon*\kappa_0+\alpha\), \(\alpha=10^{-4},\epsilon=10^{-5}\). Its two plateau values are \(\alpha\) and \(\alpha+(1-\alpha)/.36\). Across each smoothed jump, there are two points separated by \(2\epsilon\) with exactly these values. Write \(p>0\) for the material parallel radius and use an orthonormal material frame. In the [original static source, Git blob \(\texttt{c890dc1d}\)](https://github.com/Rogerhu12/math-research-public/blob/38696e0b3d3a2ed005baecb513a81b8552e21a73/topics/visible-flex-new-mechanism/scripts/r938_one_static_near_stadium_cap_with_exact_Codazzi_and_true_disk.py) the annular trial space at each fixed depth, including the annular trace at the true sphere join, has exactly the structure
\[
 l(u)=(\kappa(u)-1)/p+L(u),\qquad m(u)=M(u),\qquad n(u)=N(u).
\]
Here \(L,M,N\) are real trigonometric polynomials. Their coordinates include angularly constant terms and arbitrary allowed radial coefficients. Every finite degree obeys the following exact result. If \(ln-m^2=K>0\) around that latitude, \(\kappa N=p(K+M^2-LN)+N\) is a trigonometric polynomial. On the first open plateau it equals \(\alpha N\); by analytic uniqueness the two polynomials agree on the entire circle. On the other open plateau the difference is \((1-\alpha)N/.36\), so \(N\) vanishes there, hence everywhere. Gauss now gives \(K=-M^2\le0\), a contradiction. A single positive \(K\) latitude already suffices. This exact mismatch does not require a curvature budget.

## A pointwise lower bound before invoking any optimizer

Use \(t_*=7/5,\ \theta_*=181/400,\ p_*=\cos\theta_*,\ K_*=1\) at the unit-sphere seam. Suppose \(\|(l,m;m,n)\|_{\rm op}\le B=4\) there and that all three polynomial parts have degree at most \(k\). This is a generous budget for an exact thick solution with that waist: its own diameter is at least \(2A>2.72\), so the requested reach would force actual principal curvatures \(<4\). For a nonintegrable candidate the budget here is on its *prescribed* symmetric form; it does not identify it with the reconstructed position's second form.

The coefficient magnitudes \(|l|,|m|,|n|\) are at most \(B\). Moreover \(p_*>1-\theta_*^2/2>.897\), so \(|(\kappa-1)/p_*|<2\) on the full circle and \(\|L\|_\infty<B+2\). The real trigonometric Bernstein inequality gives
\[
 \|L'\|_\infty\le k(B+2),\qquad \|M'\|_\infty,\|N'\|_\infty\le kB .
\]
For completeness, if a real polynomial \(f\) of trigonometric degree \(k\ge1\), normalized by \(\|f\|_\infty\le1\), had derivative \(>k\) at some point, scale it down slightly so it still has derivative \(>k\) but norm strictly below 1. Match its value there by an increasing branch of \(\cos(ku+\delta)\). The difference crosses zero with positive derivative, and its signs at the preceding minimum and following maximum of the cosine are respectively positive and negative. This gives three distinct roots between those extrema. Each of the other \(2k-1\) alternating extremum intervals gives another distinct root. Multiplication by \(e^{iku}\) turns a nonzero degree-\(k\) trigonometric polynomial into an ordinary polynomial of degree at most \(2k\) on the circle, giving a contradiction. Changing sign covers negative derivatives. Degree zero is immediate.

Let \(e=\sup_u|ln-m^2-1|\); it suffices to consider \(e<1\). Gauss with error gives \(|n|\ge(1-e)/B\) at every point since \(ln\ge1-e+m^2\). Choose shoulders \(u_+,u_-\) as above and set \(\Delta\kappa=(1-\alpha)/.36>2.77\). In the endpoint difference of \(ln\) use \(n_+(l_+-l_-)+l_-(n_+-n_-)\). The first factor of the curvature jump is \(n_+\Delta\kappa/p_*\); the other terms are bounded by the derivative estimates and the arc gap. Including the difference of \(m^2\), this proves
\[
 2e\ \ge\ {\Delta\kappa\over p_*}\,{1-e\over B}
                 -2\epsilon k B(4B+2).
\]
Indeed the three error bounds are \(2\epsilon k B(B+2),2\epsilon k B^2,4\epsilon k B^2\). At \(k\le32\) their sum is at most \(.04608\). If \(e\le.23\), the left side is at most \(.46\), whereas the right side exceeds \(2.77(.77)/4-.04608>.487\). This proves the stated strict lower bound uniformly in every radial coefficient and throughout the angular continuum. Only these two actual points are needed for the contradiction once the global spectral budget has been established.

## A compatible angular enlargement

A true nontrigonometric angular column can enter the other components while still satisfying both Codazzi equations. For a smooth periodic \(H(u)\) and smooth radial \(D(t)\) with \(D(0)=D'(0)=0\), set
\[
 \delta n=-D'H/p,\quad \delta m=-D H'/p^2,\quad
 p\,\delta l=-I H''-J H,\qquad
 I(t)=\int_0^t D/p^2,\quad J(t)=\int_0^t(p'/p)D'.
\]
Differentiation gives \((p^2\delta m)_t=p\,\partial_u\delta n,\ (p\,\delta l)_t=\partial_u\delta m+p'\delta n\), and all inlet traces vanish. For example if \(H=\beta\) is the true \(\pi\)-periodic solution of \(\beta''+\beta=\kappa-1\), then \(p\,\delta l=-I(\kappa-1)+(I-J)\beta\). Varying such genuine angular functions changes the type of representation in the obstruction.

On the unit-sphere side any even-periodic (period \(\pi\)) smooth triple \(L,M,N\) at this seam with \(\int M=0\) can be extended by a genuine rotational-chart Codazzi tensor. Set \(g_1' =p_* M\) in \(u\), with any constant of integration. The spherical potential tensor is \(b=\nabla^2\Phi+\Phi g\). With \(p_*^2+(p'_*)^2=1\), its boundary data are obtained from
\[
 \Phi_0=(1+\partial_u^2)^{-1}(p_*^2L-p_*p'_*g_1),\quad
 \Phi_1=(p'_*/p_*)\Phi_0+g_1,\quad \Phi_2=N-\Phi_0 .
\]
Indeed the hoop component is \(\Phi_{uu}/p_*^2+(p'_*/p_*)\Phi_t+\Phi\), the mixed component is \((\Phi_{tu}-(p'_*/p_*)\Phi_u)/p_*\), and the meridional component is \(\Phi_{tt}+\Phi\). The true periodic inverse is
\[
 (1+\partial_u^2)^{-1}f(u)=\tfrac12\int_0^\pi\sin v\, f(u+v)\,dv .
\]
Integrating twice by parts verifies the equation, and the kernel of \(1+\partial_u^2\) on period \(\pi\) is zero. Multiply \(\Phi_0+(t-t_*)\Phi_1+\tfrac12(t-t_*)^2\Phi_2\) by a smooth radial cutoff equal to 1 near the seam and zero on a neighborhood of the Cartesian pole. Its three tensor traces are exactly the desired ones, the extension is regular on the whole disk, and it takes no angular truncation of the nonanalytic plateaus. More interior disk fields can be added. This enlarges the actual Codazzi space; full Gauss, spatial development, reach, and macroscopic displacement for a resulting single closed embedding still require an independent solution.
