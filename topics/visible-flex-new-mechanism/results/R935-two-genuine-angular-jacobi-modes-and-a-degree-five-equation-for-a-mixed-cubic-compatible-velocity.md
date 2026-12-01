# Two genuine angular Jacobi modes and a degree-five equation for a mixed cubic-compatible velocity

Take a new circular meridian \(X=(\rho(z)\cos p,\rho(z)\sin p,z)\), with \(\rho=\sqrt{1-z^2}R(z)\), \(R>0\), regular analytic polar disks and horizontal sections. For the present octic choice \(R^2=b+(1-b)x+a x(1-x)+d x(1-x)(2x-1)\), \(x=z^2\). For each \(k\ge2\) the two real phases of a first velocity come from a nonzero pole-regular solution of \(f_k''+(k^2-1)(\rho''/\rho) f_k=0\). These are the registered meridian equations and Cartesian reconstructions. Here we impose this equation at **both** \(k=3\) and \(k=13\), on one static pair \(b,d\). The earlier one-sided rectangle had a strictly positive indexed thirteenth eigenvalue and the earlier finite spatial continuation used its approximate thirteenth direction. Neither supplies the double zero postulated in the first two sections. Section 3 gives a way to certify a different static input.

## 1. The quartic potential with two independent velocities

Write \(w,v\in\mathbb C\) for their complex amplitudes, each normalized by its own real even radial coefficient \(u_k(0)=1\), \(f_k=(1-z^2)^{(k+1)/2}u_k\). Use the genuine affine image \(LX\), the first velocities \(L^{-T}V(w,v)\), and \(P=L^{-1}L^{-T}\) with horizontal part \(\sigma I+\left(\begin{smallmatrix}\Re q&\Im q\\\Im q&-\Re q\end{smallmatrix}\right)\), vertical entry one, and \(\sigma>|q|\). Use complex phases for which a rotation gives weights \(3,13,2\) to \(w,v,q\), respectively. Choose reflection to be simultaneous conjugation. For every parameter choice the space, profile, \(L\), and induced metric are thereafter fixed for the entire physical motion.

Suppose the smooth second-order metric equations for all amplitudes admit a common real, equivariant, polarized solution \(W_2(w,v)\), linear in \(P\), in the circular frame with the same fixed rigid-motion gauge. The required nonzero even channels of these equations lie in
\[
 \{2,4,6,8,10,12,14,16,18,24,26,28\}.
\]
Indeed two threes give \(0,6\), three and thirteen give \(10,16\), and two thirteens give \(0,26\). The first metric product contains one copy of \(P\), of spin zero or two, which shifts each load by zero or two. The zero channel uses the pole-regular primitive. If any additional range condition intervenes it must be addressed before claiming a solution of these equations.

Put \(F=LX+L^{-T}[V+W_2]\) with the angular fields interpreted on the same material sphere. Let \(G_F=dF^T dF\), \(g=G_{LX}\), and \(C_F=(H_F G_F^{-1}-II_F^{\sharp\sharp})\,dA_F\) with \(H_F=\operatorname{tr}_{G_F}II_F\). With a consistent sign for \(II\), set \(K(F)=2\int H_F\,dA_F-\langle C_F,G_F-g\rangle\). The closed total-mean-curvature identity of Rivin and Schlenker gives \(D_eK=-\langle D_e C_F,G_F-g\rangle\). This is the same closed-sphere identity used in the registered single-mode fifth-work gradient result. Here the quadratic strain has been removed in every direction by \(W_2\), so \(G_F-g=E_3+O(|w,v|^4)\) and
\[
 -D_e [K]_4=\langle D_e C_{LX},E_3\rangle,\qquad
 E_3=dV^TP\,dW_2+dW_2^TP\,dV .
\]
Thus all four real projected cubic equations are the four partial derivatives of one homogeneous quartic. Use the cofactor variations of the **actual** velocities in these equations. The circular-coordinate cofactor stress for \(e_k\) has components \((k^2-1)(f_k/\rho)\cos kp,\,-(k^2-1)(f_k'/\rho-f_k\rho'/\rho^2)\sin(kp)/k,\,(k^2-1)\rho''f_k\cos(kp)/\rho^2\) in the order \(zz,zp,pp\), up to the same overall normal sign and affine density factor for both modes. The affine cofactor identity follows by carrying \(dV=\omega\times dX\) to the physical chart, where the rotation vector becomes \(L\omega/\det L\), and using the stress pairing through the common coordinates as in the reported single-mode formula. Equivalently, the standard normalized meridian work for mode \(k\) is \(-k^2\det L/[2(k^2-1)]\) times the actual paired density with its fixed angular integration convention. These factors differ for \(k=3,13\). A potential built by simply adding the two separately normalized meridian reports need not have these partial derivatives. Multiplying the **entire** cofactor expression by a common nonzero constant, including \(\det L\) and a common integration constant, leaves its stationary points unchanged and makes the coefficients quadratic polynomials in the entries of \(P\).

For this scaling, let \(\Phi=-[K]_4\) up to that common factor. Rotation and reflection give exactly the following allowed form
\[
 \Phi=(a_0+s a_2)|w|^4+(b_0+s b_2)|w|^2|v|^2
       +(c_0+s c_2)|v|^4+D\,\Re(q^2 w^3\bar v),\quad s=|q|^2 .
\]
To see exhaustiveness, the four \(w\) factors have angular weights \(0,\pm6,\pm12\), of which only zero can be matched by two copies of \(P\) of total spin at most four. Four \(v\) factors give only the zero-weight term. With two of each, cancellation is possible only with zero net weight from each group separately. Three \(w\)'s and one \(v\) can leave \(\pm4\) precisely in \(w^3\bar v\) and its conjugate, and one \(w\) with three \(v\)'s cannot leave a weight of absolute value at most four. Reflection makes every displayed coefficient real. The spin-four contribution \(q^2\) already exhausts the two copies of \(P\), so \(D\) is independent of \(\sigma\) for this common polynomial normalization; the other zero-weight coefficients can depend on the profile, and \(a_0,b_0,c_0\) on \(\sigma\). Using the opposite convention for material rotations replaces all three complex variables by their conjugates and gives the same real equations.

## 2. One mixed ray and an actual root condition

Orient the axes so that \(q>0\) is real. If \(Dq^2wv\ne0\), differentiating the relative phase gives \(\Im(w^3\bar v)=0\). Every such stationary ray can be written \(w=r e^{i\alpha}, v=r x e^{3i\alpha}\), \(r>0\), \(x\) real and nonzero. On it \(\Phi=r^4(A(x)+sB(x))\), where
\[
 A=a_0+b_0x^2+c_0x^4,\qquad B=a_2+Dx+b_2x^2+c_2x^4 .
\]
The two radial derivatives are simultaneously zero exactly when \(A+sB=A'+sB'=0\). If \(B(x)\ne0\), these are equivalent to \(s=-A/B\) and
\[
 0=A'B-AB'=-a_0D+2(b_0a_2-a_0b_2)x+b_0D x^2
       +4(c_0a_2-a_0c_2)x^3+3c_0D x^4+2(c_0b_2-b_0c_2)x^5 .
\]
Use the unsquared equations and \(0<s<\sigma^2\). For \(B(x)=0\), first require \(A(x)=0\), then solve \(A'(x)+sB'(x)=0\). When \(Dq^2=0\) the relative phases are free and both radial conditions still apply without an imposed phase relation. The pure thirteenth mode requires \(c_0+s c_2=0\); the pure third additionally requires \(Dq^2=0\) as well as \(a_0+s a_2=0\), since the derivative in the \(v\)-direction sees the resonant forcing. In particular the forced thirteenth equation at a true double root belongs to the leading kernel. Dividing a cubic source by a nearby thirteenth eigenvalue would discard this possibility.

A strict real sign crossing of the degree-at-most-five polynomial, on an interval avoiding \(x=0\) and \(B=0\) with \(0<-A/B<\sigma^2\) throughout, supplies a mixed stationary ray. That is a statement about the two full primary projected equations, including their sine phases. To infer a smooth \(W_3\) one must also solve the remaining third-order harmonics or prove their range. A finite motion, its material discrepancy, its unlabelled image discrepancy and both sides of its reach require further evidence on the same metric. The common \(\alpha\) in this quartic statement makes no assertion of rotational symmetry of the elliptically stretched physical body at higher order.

## 3. Certifying the new double root with the two old norm bounds

On the even analytic coefficient space use the same normalized Green operator as in the octic primary graph. For each \(k=3,13\) let \(A_k=I-T_k[(k^2-1)V]\), where \(V\) is the regular part computed from \(R\), and take the equatorial functional \(\phi u=u(0)\). Use the original constant borders \(B_k=A_k+1\phi\) on their respective radii. Whenever \(B_k\) is invertible, set \(u_k=B_k^{-1}1\) and \(\gamma_k=1-\phi u_k\). The equality \(A_ku_k=\gamma_k1\) shows that \(\gamma_k=0\) is exactly the existence of a normalized even, pole-regular homogeneous mode. Conversely, at a zero every homogeneous element is proportional to \(u_k\) as an immediate consequence of invertibility of \(B_k\). No eigenvalue index is needed for this equivalence. Positive \(u_3\) on the real interval separately identifies the ground; an asserted index for \(k=13\) needs its own node count or spectral argument.

Use a new parameter box crossing the earlier one-sided boundary. An old upper bound \(M_k\) for \(B_k^{-1}\) at an old genuine center extends to the new box if
\[
 \epsilon_k=(k^2-1) M_k\|T_k\|\sup\|V_\mathrm{new}-V_\mathrm{old}\|<1.
\]
The new norm bound is \(M_k/(1-\epsilon_k)\). The comparison uses the same complex radius, border and normalization. Old preparations can also serve as trial inverses with a new full residual estimate if perturbation fails. The old nonzero spectral signs do not transfer a vanishing eigenvalue. The parameter derivatives are
\[
 \partial_\xi\gamma_k=-\phi B_k^{-1} T_k[(k^2-1)(\partial_\xi V)u_k],
 \qquad \xi=b,d .
\]
For \(\Gamma=(\gamma_3,\gamma_{13})\), a rational matrix \(C\), center \(y\), and radii \(r_b,r_d>0\), let \(K_{ij}\) bound \(|\delta_{ij}-(C D\Gamma)_{ij}|\) on the whole box. If \(|(C\Gamma(y))_i|+\sum_j K_{ij}r_j<r_i\) for both rows, the iteration \(z\mapsto z-C\Gamma(z)\) is a strict self-contraction in the weighted maximum norm. With \(C\) nonsingular this proves a unique common zero there. It identifies a **new** fixed circular input; taking the independent elliptic stretch after a certified quartic root specifies its fixed material metric. Approximate simultaneous zeros without these conclusions can initialize an explicitly binary physical continuation with their actual first-order residuals.

For a normalized meridian \(u_k\), put \(S=1-z^2\), \(T=-zR+SR'\), \(L=S^2\rho''/\rho\). In the real cosine gauge the component conventions of the inherited polar ring extract \(e_k,d_k,g_k\) from a positive strain tensor by removing \(S^{(k-4)/2},S^{(k-2)/2},S^{k/2}\), respectively. Apart from the single common angular/area normalization the actual work equals
\[
 \frac{k^2-1}{2}\operatorname{mean}_{dz/2}\!\left[
 S^{k-2}\left\{u_k R^{-1}(e_k+L g_k)-\frac{2}{k}
 \left((S u_k'-(k+1)zu_k)R^{-1}-u_k T R^{-2}\right)d_k\right\}\right].
\]
This follows by substituting \(f_k=S^{(k+1)/2}u_k\) in the three stress components above and integrating the sine or cosine square. A single common multiple is immaterial. The exact weighted Chebyshev moments already registered for the thirteenth response apply to both powers \(k-2\). One computes the polarized second field for \(V_3^2,2V_3V_{13},V_{13}^2\); when \(P\) is the horizontal mean or its traceless part, the four contractions against genuine normalized first velocities give the coefficients above. In particular the mixed resonance can be checked independently in the two stress components by equality of the two derivatives of the same potential. No actual coefficients, compulsory mixed root or qualification of a finite shell are inferred by this calculation on paper.

The single-mode cofactor/Schläfli gradient, the secondary-resonance formula and the high-mode finite pair construction in the R935 series are used here. The closed variation identity is Rivin and Schlenker, *On the Schläfli differential formula*, Theorem 1, equation (2), https://arxiv.org/abs/math/0001176.

## 4. A sufficient sign test for existence and transversality of a mixed ray

Orient the whole potential by one common overall sign. Suppose \(a_0>0,\ a_2<0,\ s_0=-a_0/a_2\in(0,\sigma^2)\) and \(D\ne0\). Put \(b(s)=b_0+s b_2,\ c(s)=c_0+s c_2\). If both are strictly positive on \([0,s_0]\), a unique \(s_*\in(0,s_0)\) and unique signed \(x_*\ne0\) solve the two mixed radial equations in this strip. Since \(b,c\) are affine in \(s\), their two endpoint signs suffice.

Indeed \(P(x,s)=a_0+s a_2+Ds x+b(s)x^2+c(s)x^4\) tends uniformly to \(+\infty\) as \(|x|\to\infty\). Its second \(x\) derivative \(2b(s)+12c(s)x^2\) is positive. Its unique minimizer \(x(s)\) depends smoothly on \(s\). The minimum \(m(s)=P(x(s),s)\) is concave, being the infimum of functions affine in \(s\); \(m'(s)=B(x(s))\). We have \(m(0)=a_0>0\), while \(P(0,s_0)=0\) and \(P_x(0,s_0)=Ds_0\ne0\), so \(m(s_0)<0\). At any root in the open interval the secant bound gives \(m'(s_*)\le -a_0/s_*<0\). Concavity therefore gives just one such root. The stationarity equation \(2b(s_*)x_*+4c(s_*)x_*^3=-Ds_*\) gives \(\operatorname{sign}x_*=-\operatorname{sign}D\). For the column order \((s,x)\), the determinant of the two radial equations is \(B(x_*)P_{xx}(x_*,s_*)<0\). The common phase and positive rescaling in §2 still parameterize the equivalent projected rays.

These signs apply to the coefficients of the new, actually doubly resonant static input. They permit a directed existence test from coefficient intervals, even before isolating a root of the quintic individually. Failure of a sufficient sign test leaves the other alternatives in §2 available.


## 5. Earlier existence results for several angular modes

D. A. Trotsenko, *Nonrigid analytic surfaces of revolution*, Siberian Mathematical Journal 21 (1980), 718–724, §1, Theorems 1 and 1*, constructs closed analytic surfaces of revolution with any prescribed finite count of distinct regular angular modes. In the equivalent Theorem 1* the meridian and the distinct integers \(k_1,\ldots,k_m\ge2\) are chosen together. Equation (1) is \(\rho f''+(k^2-1)\rho''f=0\), with regularity at both poles. The introduction credits Yu. G. Reshetnyak with the smooth closed case. Here the specified integers are 3 and 13, and the meridian belongs to the explicit two-parameter octic family. Its simultaneous zero, the projected mixed fourth-degree potential, and the finite displacement and thickness tests each require their own evidence. [Original paper and English edition](https://www.mathnet.ru/eng/smj3783).


The existence and transversality conclusion in §4 also holds with arbitrary \(b(s)\) away from zero. Retain \(a_0>0,\ a_2<0,\ s_0=-a_0/a_2\in(0,\sigma^2)\), \(D\ne0\), \(c(0)>0,\ c(s_0)>0\). Assume \(b_0>-2\sqrt{a_0c(0)}\). This last strict test is equivalent to \(b_0\ge0\) or \(b_0^2<4a_0c(0)\). It gives \(m(0)>0\) by minimizing \(a_0+b_0x^2+c(0)x^4\) over \(x^2\ge0\). For \(s>0\) a global minimizer must have the opposite sign to \(D\), by reflection and \(P_x(0,s)=Ds\ne0\). Put \(y=-\operatorname{sign}(D)x>0\). The stationarity equation is \(4c(s)y^3+2b(s)y=|D|s\). Positivity of the right side forces \(y^2>\max(0,-b(s)/(2c(s)))\). The left side is strictly increasing from zero to infinity on this region, so there is exactly one such minimizer and \(P_{xx}=12c(s)y^2+2b(s)>0\). The minimum is concave and continuous on the compact strip and differentiable for \(s>0\). Since \(m(s_0)<0\), it has a unique zero \(s_*\); there \(m'(s_*)\le-m(0)/s_*<0\). Thus \(\det D_{(s,x)}(P,P_x)=m'(s_*)P_{xx}<0\). Only the coefficients already appearing in the quartic potential enter this stronger sufficient condition.
