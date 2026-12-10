# Smooth regular polar completions with prescribed finitely many rotation-surface Jacobi lines

Let an outer surface of revolution be given as a smooth graph of its height over the horizontal radius r in an open neighborhood of a fixed physical circle r=R>0. Write w=z'(r), and assume w_R=w(R)>0. Fix finitely many distinct integers j>=2 and, for each, any nonzero real Cauchy vector for its azimuthal Jacobi mode at R. There exists a single smooth positive-slope continuation to 0<r<=R, with a true open paraboloid around the pole, agreeing with the entire supplied height germ near R. All prescribed vectors are attained by Jacobi fields extending smoothly to that pole, with the specified amplitudes. No shortness condition on the original germ beyond its availability in some neighborhood is required.

For every eps>0 the continuation can be chosen with its slope uniformly within eps of w_R r/R and its height uniformly within eps of the paraboloid anchored at z(R). Its two reference principal curvatures in absolute value are at most
$$
 C_{\rm ref}+\varepsilon,\qquad
 C_{\rm ref}=\max\{w_R/R,\ |w'(R)|/(1+w_R^2)^{3/2}\}.
$$
The curvature bound is for this particular reference cap. The size of the Jacobi fields and of their second physical derivatives has no corresponding uniform bound.

## Mode equation and regularity at the pole

For X=(r cos q,r sin q,z(r)) use e_r,e_q,e_z in physical space and the displacement
$$
 Y_j=a_j(r)\cos(jq)e_r-a_j(r)\sin(jq)e_q/j+ f_j(r)\cos(jq)e_z.
$$
Direct differentiation gives the three linearized isometry equations when
$$
 w f_j''+w'(f_j'-j^2f_j/r)=0,\qquad
 a_j= w(rf_j'-j^2f_j)/(j^2-1),\qquad a_j'=-w f_j'.
$$
Other angular phases follow by rotation and linearity. Set x=log(r/R) and k=(log w)_x. The state v=(f,f_x) satisfies v_x=A_j(k)v, where
$$
 A_j(k)=\begin{pmatrix}0&1\\j^2 k&1-k\end{pmatrix}.
$$
It suffices to steer directions in the real projective line RP^1, for this family. Each nonzero solution then has a separate nonzero constant available to match its complete prescribed state. Convert f_r at R to f_x by multiplication by R.

On an interval extending to x=-infinity choose k=1, so w=cr and the regular solution is a nonzero multiple of r^j. Its height is a Cartesian harmonic polynomial. The horizontal components of Y_j are sums of r^(j+1) times harmonics of orders j-1 and j+1, which are smooth Cartesian polynomials as well. The underlying reference height is exactly quadratic there. The pole values and second derivatives are genuine surface jets.

## Mixing and controllability

Choose a negative constant K near -1 so every selected matrix is elliptic after subtraction of half its trace. Its projective line completes one turn in time pi/omega_j with
$$
 \omega_j(K)=\tfrac12\sqrt{-(1-K)^2-4j^2 K}.
$$
K can be chosen so the selected frequencies are rationally independent. Each squared radicand has its two simple zeros at -(j+sqrt(j²-1))² and -(j-sqrt(j²-1))². No two distinct modes share a zero. In an alleged identically vanishing integer combination of the analytic positive branches, analytic continuation around a simple zero belonging to one term changes only the sign of that term. Subtraction forces its coefficient to vanish. Nonzero integer combinations have discrete zero sets on a common real elliptic interval. Their countable union cannot cover that interval. For j=2,3 one may take K=-1, which gives sqrt(3) and sqrt(8).

A fixed smooth step from 1 to K carries the regular pole lines to some tuple of lines. Each elliptic one-parameter projective action is conjugate to constant angular rotation, with orientation sign immaterial. The common forward time T in the constant K layer has dense orbit through every such tuple by the torus rotation criterion. A fixed smooth transition from K to p>1 maps the resulting set to another dense set by a product of projective diffeomorphisms.

Reserve now a short interval of length L in a constant p layer just after this transition. For y=f_x/f the projective equation in its finite slope chart is
$$
 y_x=k(j^2-y)+y-y^2.
$$
The two constant-p eigenlines have finite y, and at either eigenline j²-y is nonzero for j>=2. For any choice of one eigenline for each mode set
$$
 \gamma_j=1-p-2y_j=\pm\sqrt{(p-1)^2+4p j^2}.
$$
The real numbers gamma_j are pairwise distinct. Vary k on the short interval by a linear combination of m smooth disjointly supported bumps, where m is the number of modes. At the eigenline tuple the derivative of the exit y_j with respect to a bump d is
$$
 (j^2-y_j)\int_0^L e^{\gamma_j(L-x)}d(x)\,dx .
$$
Take bumps translated from one common nonnegative smooth function with positive integral, with their centers in arithmetic progression inside (0,L). After row and column multiplications by nonzero constants the Jacobian has entries (exp(-gamma_j h))^i, i=0,...,m-1. Its determinant is nonzero. By the parameter-dependent inverse function theorem all entrance and exit tuples sufficiently close to this eigenline tuple can be joined across this interval. Coefficients stay in one fixed small bounded neighborhood of zero. The logarithmic-slope control here need not have zero integral because the pole coefficient c was free.

## Matching, height, and a signed tube on this cap

Finish at the prescribed germ. Choose an arbitrarily short interval [-d,0] in log radius on which the original slope remains positive. Interpolate k smoothly from p to its given value r w'(r)/w(r), and use the original k on an open neighborhood of 0. Run the requested projective terminal lines backwards through this fixed last interval. Immediately before it reserve a constant-p interval of length P. As P tends to infinity the backwards image of each line approaches one of its two eigenlines, including the case when that line is exactly the forward-attracting eigenline. The eigenline tuple so selected specifies the short correction interval above. First fix a finite mixing time T that brings the state entering the correction interval sufficiently near that tuple. Then take P arbitrarily large, selecting bounded bump coefficients to hit the exact backwards target. Finally place all these finite log-radius intervals consecutively ending at x=0. Normalize w by w(0)=w_R and the height by z(R). This yields the required positive function and exact germ.

Write B=w/r. On the fixed-width final transition, w tends to w_R and r tends to R uniformly as d decreases. Its meridian curvature is |k| B/(1+w²)^(3/2); its parallel curvature is B/sqrt(1+w²). A convex interpolation for k bounds the former by the larger of the endpoint curvature and p(w_R/R)/(1+w_R²)^(3/2), plus an arbitrarily small error. On the long p interval B increases outward as r^(p-1); its upper bound tends to w_R/R as d decreases. On the entire inner regular disk and both finite mixing and correction pieces, B is bounded by a fixed constant times exp(-(p-1)P), because T is fixed and the correction coefficients remain bounded. The same holds for |k|B there. First choose p sufficiently close to 1, then d small, then T as above and P sufficiently large. This proves the claimed curvature bound. On the long interval w is a power of the radius and approaches the anchored linear slope uniformly as p tends to 1 and d to 0. On the inner pieces both r and w tend uniformly to zero at fixed T when P grows. Integrating the uniform slope estimate gives the height estimate.

For tau(C_ref+eps)<1 the signed normal map of this reference disk is also injective, including points over its boundary circle. With upward unit normal define nu=w/sqrt(1+w²). Offset t has horizontal radius r-t nu. For |t|<=tau this radius increases strictly from zero because its r derivative is 1-t nu_r and nu_r is the signed meridian curvature. At a fixed horizontal radius the admissible offset parameters form one interval, since the maximal radius is R-t nu(R). At fixed horizontal position the offset height has t derivative sqrt(1+w²)>0. These statements include the regular center by continuity. Cap-only separation is asserted here; attaching a receiver requires its own cross-piece and whole-body checks.

This is a finite linear-mode result. The selectable mixing scales may be very small. It supplies no common nonlinear metric movie, no uniform inverse for all angular frequencies, no finite-amplitude estimate and no right-tail compatibility. For the locked R1511 core the specified two vectors are its actual f2,f3 values and r-scaled derivatives at the left circle. Any nonzero physical derivatives and heights of the given right side stay exactly as provided there.