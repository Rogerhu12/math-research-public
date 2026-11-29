# R902. Retaining physical weight at all four actual tangent anchors gives a uniform unscaled covariance bound

The first frozen short-collar word in Run99 separately returned both endpoint moment diagnostics at all 69 requested phases. On the outer lip the smallest reported final four-window coefficient was \(7.91414862075816\,10^{-33}\), and the minimum unscaled covariance eigenvalue reported by its density solver was \(4.7281218201661374\,10^{-20}\). The terminal moment file had 3362 bytes, SHA-256 9dec3b58e5525cb6010a8a379f9cda35d08f40174f60009badb8da6373b4ce3b. Its maximum outer physical moment residual was \(2.9901721968504993\,10^{-16}\). These are endpoint returns of that original word. Its separate whole-surface terminal did not thereby acquire any validated phase or mesh.

R901 protects the genuine four-corner masses before a freely specified positive density is mixed in. This result protects the actual physical mass remaining at four directions **after** that mixture. It changes the scalar density, the cumulative material arclength, the central Cartesian position and the registered initial metric. The common field must be constructed and evaluated again for this input.

## 1. The new density and all four exact moments

Use the true R895 polynomial director and the two matching Cauchy rims of Run108. Fix one material angle and physical phase and one actual central five-arc word. Let \(T_j\) be the unit tangent at an original angular-trace quadrature node, \(w_j>0\) its positive quadrature weight, and \(a_j=(1,T_j)\). The analytic allocation of radius \(r=.17\) is made before the following residual calculation and is unchanged. The target residual vector \(b=(M,G)\) records the remaining physical length and displacement. Let \(k_{ji}\ge0\) be the four original broadened kernels, normalized by \(\sum_j w_jk_{ji}=1\). Use the actually integrated matrix and its four coefficients
\[
 B_i=\sum_jw_j k_{ji}a_j,\qquad u=B^{-1}b .
\]
Under the hypotheses of R901 the actual initial four-corner masses exceed .0032, the deformed four-corner masses exceed .0008, and their broadened coefficients \(u_i\) exceed \(1/3750\). More generally the following construction applies to every genuinely positive four-corner case with the corresponding local values \(u_i>0\). Other material points keep the genuine original six-direction solve and its own success or failure.

Let \(h_j=M\exp(24\tanh(W_j/24))/\sum w\exp(24\tanh(W/24))>0\) be the original free positive density, \(v=B^{-1}\sum_j w_jh_ja_j\), \(r_i=v_i/u_i\) and \(s(x)=(x+\sqrt{x^2+.01^2})/2\). The original safe free coefficient is \(\alpha=(1+\sum_i s(r_i-1))^{-1}\). Since \(s(x)-s(-x)=x\), its original remaining window coefficients admit the cancellation-free positive expression
\[
 c_i=u_i-\alpha v_i
     =u_i\alpha\Big(s(1-r_i)+\sum_{k\ne i}s(r_k-1)\Big)>0.
\]
Choose \(\beta=3/4\) once. Use the physical mixture
\[
 \widehat\alpha=\beta\alpha,\quad
 \widehat c_i=(1-\beta)u_i+\beta c_i,\quad
 \widehat p_j=\widehat\alpha h_j+\sum_i k_{ji}\widehat c_i.        \tag{1}
\]
Every summand in this expression is positive or zero. Its four moments are exactly \(b\), since \(B\widehat c+\widehat\alpha Bv=b\). Equivalently, \(\widehat p\) is the convex combination of the actual broadened solution \(ku\) and the complete original free-density solution. This keeps every angular, phase and spline coefficient of \(W\) as a physical input. There is no substitution of a coordinate hash for any coefficient or position.

Under R901, \(\widehat c_i>u_i/4>1/15000\). The broader kernels have the actual nodal anchor share \(1-\eta\), with \(\eta=.8/(1+2n)<.8\). Thus the unnormalized actual physical mass at each distinct anchor node \(j_i\) obeys
\[
 w_{j_i}\widehat p_{j_i}\ \ge (1-\eta)\widehat c_i>1/75000.       \tag{2}
\]
There is no factor of the spatial mesh width on the right. The point mass column initially takes the value \(1/w_{j_i}\) at its anchor and has total quadrature mass one. This is a bound for the finite residual-density measure. Its extension between adjacent trace nodes for actual curve integration is the original positive piecewise linear interpolant. Formula (2) concerns the nodal measure used by the physical moment solver and does not assign atoms to the continuous final surface.

## 2. Unscaled physical covariance

Write \(t_i=T_{j_i}\). These four genuine directions, in the local material orthonormal basis, are
\[
 (1,0,0),\ (-1,0,0),\ (0,\cos\theta,\sin\theta),\
 (0,\cos\theta,-\sin\theta).
\]
Every rotation of that basis preserves the physical eigenvalues. For \(\bar t=\sum_i t_i/4\),
\[
 S=\sum_i(t_i-\bar t)(t_i-\bar t)^T
    =\mathrm{diag}(2,\cos^2\theta,2\sin^2\theta).
\]
For the actual probability weights \(\mu_j=w_j\widehat p_j/M\) and their **own** mean \(g=\sum\mu_jT_j\), put \(C=\sum\mu_j(T_j-g)(T_j-g)^T\). For every vector \(\xi\),
\[
 \xi^TC\xi\ge (\min_i\mu_{j_i})\sum_i(\xi\cdot(t_i-g))^2
 \ge (\min_i\mu_{j_i})\,\xi^TS\xi.                              \tag{3}
\]
The second inequality follows by completing the square about the unweighted anchor mean. It also holds if the comparison center is the requested physical target mean, a distinct finite diagnostic when the computed moments have nonzero residual. The residual mass satisfies \(0<M<L_c\le .936<1\). The actual yaw is always in \([.020,.040]\). Since \(\sin(.02)>.02-.02^3/6>.01999\),
\[
 \lambda_{\min}(C)>
 \frac{2(.01999)^2}{75000}>
 1.06\,10^{-8}.                                                   \tag{4}
\]
This eigenvalue uses ordinary Euclidean physical coordinates in all three directions. The unused vertical scaling of the six-direction convex hull never enters (3) or (4).

For any actual positive four-corner case one can also use
\[
 \lambda_{\min}(C)\ge
 \frac{\min_i w_{j_i}\widehat p_{j_i}}{\sum_jw_j\widehat p_j}
 \lambda_{\min}\!\left[\sum_i (t_i-\bar t)(t_i-\bar t)^T\right].
\]
This last formula does not require a constant lower bound for the incoming horizontal tangent. The public implementation evaluates the anchor vectors from the actual sampled five-arc trace and the mean and total mass from the actual returned positive density. It records this pointwise finite estimate, the directly computed eigenvalue, their difference, and the independent mass and moment residual. Finite reported values use the original floating implementation. The mathematical strict bound (4) is conditional on the genuine R901 data over exactly the region to which it is applied.

## 3. The physical optimization derivative and its transpose

First keep the trace and its broadened matrix fixed and vary \(W\). Let \(P=h/M,\ \omega_j=w_jP_j,\ \ell_j=1-\tanh^2(W_j/24)\). The full directional derivative for this input is
\[
 dh_j=h_j(\ell_jdW_j-\sum_k\omega_k\ell_kdW_k),\quad
 dv=B^{-1}\sum_j w_ja_j dh_j,\quad
 d\widehat\alpha=-\frac{\widehat\alpha^2}{\beta}
             \sum_i \frac{s'(r_i-1)}{u_i}dv_i ,
\]
\[
 d\widehat p_j=\widehat\alpha dh_j+d\widehat\alpha h_j+
                 \sum_i k_{ji}(-\widehat\alpha dv_i-v_i d\widehat\alpha).
                                                               \tag{5}
\]
The factor \(1/\beta\) in (5) is necessary because the free coefficient was rescaled. For an arbitrary nodal force \(f_j\), define \(k^Tf\) without quadrature weights as the ordinary array transpose, \(H=f\cdot h-(k^Tf)\cdot v\), and
\[
 y=B^{-T}\left[\widehat\alpha k^Tf+
       (\widehat\alpha^2/\beta)H\,s'(r-1)/u\right],\quad
 z_j=\widehat\alpha f_j-w_j a_j^Ty .
\]
Then the exact array transpose of (5) is
\[
 (J^Tf)_j=\ell_j\big[z_jh_j-\omega_j\sum_k z_kh_k\big].
\]
This follows by contracting (5) with \(f\), moving the physical moment solve to \(B^{-T}\), then contracting the normalized exponent derivative.

For a moving waypoint, \(k,B,u,v\) all change. In particular \(du=B^{-1}(db-dB\,u)\). The physical Cartesian optimizer differentiates the *whole* positive expression (1) on its real branch, including the term \((1-\beta)d(ku)\). Its original small complex perturbation starts before the twelve retained-mass yaw steps and before building the broadened physical columns. For mixed perturbations the trace-column answers and (5) add by linearity. The original independent six-point branch keeps its own tangent and transpose. The finite checks include one full-density weight direction, its transpose contraction, and a separate directional comparison while holding the realized material input fixed. These diagnostics report their actual numerical differences; they do not change the physical field.

## 4. One closed physical field and the scope of the result

The same \(\widehat p\) sets the cumulative physical arclength, the inherited inverse material parameter, the real vector flow \(T\widehat p\), and the actual interpolated Cartesian positions on both lips. The physical shell and its analytic six-jet evaluator are reconstructed from that single representation. The two true end collars, both core annuli, all stages, three frozen words, their original independent refinements, the 69 material phases and seven complete meshes per physical family persist. Every one uses that entity's actual phase-zero metric. Altering the scalar mixture does not transport an old material Gram, curvature, radius, embedding, grip or shape-distance conclusion to this new pose.

The conditional numerical threshold in R901 requires the actual endpoint horizontal magnitude, angular range and central length simultaneously. A certified whole-angle bound at a returned phase can support (4) at that phase. No collection of finite phases alone proves the condition over every intermediate time. The conservative lower bound applies to the correctly measured covariance operator; it does not itself bound the operator norm of the inverse arclength or the entire physical all-surface metric.
