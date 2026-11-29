# R848. A compulsory positive-curvature belt excludes the short, screw-buffer outer lip

The side buffer imposed by the static travelling-cell representation of R844 has a global consequence even for unrestricted spatial bending *inside* the cell. An exactly isometric short outer lip would have to contain one complete angular arc agreeing in world position with the continuation of its genuine background screw. Each of the two real outer rims at the broad crest is too high above its corresponding background continuation to reach this arc in the prescribed transverse length. This excludes exact solutions in this representation, including R847's short analytic input. Its positive-width interior solutions remain local. The result allows general \(C^2\) candidates with no bounds on third derivatives.

## 1. The intrinsic belt

Use physical transverse arclength \(l\in[0,L]\), increasing from the actual upper outer rim to its vertical translate by \(-.40e_z\). On the material interval from a nonempty open background side buffer through the broad crest, suppose the *whole* target is the genuine background metric
\[
 g=dl^2+2 f(l)\,dl\,d\psi+q(l)\,d\psi^2,\qquad
 w(l)=\sqrt{q-f^2}>0,\quad \rho(l)=\sqrt q .
 \tag{1}
\]
Suppose on that common open angular buffer, for all interior transverse coordinates, the field agrees with the actual background field. The latter continues along the angular cover by a fixed Euclidean screw of angular rate \(k=\lambda/\cos(.10)\) and vertical rate \(v=h\sin(.10)+d\cos(.10)\). Indeed there \(u_\psi=k\,e_z\times u\) and \(P'=hu+dN\) has constant radial and vertical components in the rotating frame. Integrating its radial component adds a rotating azimuthal vector and a fixed horizontal translation, and integrating its vertical component adds \(v\psi\). R844 uses precisely this ambient continuation on the buffer. A background spatial word may have arbitrary three components depending on \(l\) in the rotating frame. Denote the continued immersion by \(F^B\), and the candidate by \(F\). The open side buffer of a *lip* is an additional hypothesis, separate from a fixed open grip on the upper core.

Straighten the common metric by \(dt=(w/\rho)dl\), \(d\varphi=d\psi+(f/q)dl\). This is an ordinary \(C^2\) change when the immersion on the buffer is \(C^2\): the true screw gives \(q=k^2 R(l)^2+v^2\), with \(R^2\) the squared horizontal radius about its screw axis, hence \(q\) is \(C^2\), and \(f\) is \(C^1\). The transformed metric is \(dt^2+\rho(t)^2d\varphi^2\), of class \(C^2\), with
\[
 K(t)=-{\rho_{tt}\over\rho}.
\]
At the real outer rims (\(a=2\)) the core trace gives \(q=h^2+d^2+a^2\lambda^2,\ f=\pm h\), and \(q_l=\pm2a\lambda^2\). These follow by differentiating \(P_\psi+a u_\psi\) along the entering and exiting straight ruling tangents \(u,-u\), including their \(\psi\) derivatives. Thus
\[
 \rho_t(0)={a\lambda^2\over\sqrt{d^2+a^2\lambda^2}}>0,\qquad
 \rho_t(t(L))=-{a\lambda^2\over\sqrt{d^2+a^2\lambda^2}}<0 .
\]
The mean value theorem and continuity give a nonempty open transverse interval on which \(K>0\). Its product with the entire angular interval, in the original coordinates, is a connected positively curved strip. No angularly homogeneous *second form*, planarity of transverse curves, or positive curvature at a rim was assumed.

## 2. Open-set uniqueness on this strip for \(C^2\) immersions

We include the regularity argument. Ghomi and Spruck, *Rigidity of nonnegatively curved surfaces relative to a curve*, Theorem 1.1 and Section 4, prove a stronger curve-data theorem under \(C^{2,1}\) regularity and use a height Darboux equation. Here the two immersions already agree on an open set, and the two-dimensional covariant cofactor identity permits the required open-set continuation for \(C^2\). For the analytic PDE input use Giovanni Alessandrini, *Strong unique continuation for general elliptic equations in 2D*, Theorem 1.1, arXiv:1004.4527, published in J. Math. Anal. Appl. 386 (2012), 669–676. Its principal part is in divergence form, with bounded measurable uniformly elliptic coefficients; its first-order terms may be \(L^p,\ p>2\). The argument below supplies this actual divergence structure. Sources: https://ghomi.math.gatech.edu/Papers/rigidity.pdf and https://arxiv.org/pdf/1004.4527 .

Let \(S\) be any connected strictly positively curved strip with a \(C^2\) metric as above. Assume two \(C^2\) isometric immersions \(F,\widetilde F\) coincide on a nonempty open set. At a limit point of their open coincidence set their two-jets agree. Take a constant world direction \(e\) close to the common oriented normal there, choosing its sign to make the height covariant Hessian positive definite. For heights \(u=e\cdot F,\ v_1=e\cdot\widetilde F\), each has \(H_u=\nabla^2u=(e\cdot n)b\), hence on a small disk each covariant Hessian is uniformly positive definite. Their Darboux equations are
\[
 \det(g^{-1}H_u)=K(1-|du|_g^2),\qquad
 \det(g^{-1}H_{v_1})=K(1-|dv_1|_g^2).
\]
In two dimensions the difference of determinants is one half the cofactor of the sum applied to the difference. Put \(z=u-v_1,\ s=u+v_1\) and \(C^{ij}=(\Delta_g s)g^{ij}-\nabla^i\nabla^j s\). Subtraction gives
\[
 C^{ij}\nabla_{ij} z+2K\,\langle ds,dz\rangle_g=0 .
\]
The commutation identity \(\nabla_i C^{ij}=-\operatorname{Ric}^{j}{}_{k}\nabla^k s=-K\nabla^j s\) holds in distributions. It follows first for smooth scalar functions, then by local \(C^2\) approximation; the \(C^2\) metric has continuous curvature. The resulting weak divergence equation in local coordinates is
\[
 \partial_i\!\left(\sqrt{\det g}\,C^{ij}\,\partial_jz\right)
 +3\sqrt{\det g}\,K\,g^{ij}\partial_i s\,\partial_j z=0 .               \tag{2}
\]
On a smaller disk the coefficient matrix is bounded and uniformly elliptic because the two covariant Hessians have the same definite sign. The drift is bounded, the potential and the lower-order divergence vector are zero, and \(z\in W^{1,2}\). These satisfy the planar theorem just cited. Since \(z\) vanishes on an open subdisk, it vanishes throughout the disk. Three linearly independent nearby world directions can be chosen in the same normal cone; the corresponding height equalities give \(F=\widetilde F\). The set of points with an open coincidence neighborhood is therefore closed as well as open in \(S\). Applying this argument to (1) with \(\widetilde F=F^B\) proves actual world equality on the entire positive strip, including its broad-crest meridian. This step never assumes a global embedding or a differentiable time path.

## 3. Both real endpoints contradict the compulsory trace

Choose \(\psi_*\) at the moving crest, and a material angle \(\psi_b\) on the left background buffer of that cell. They can be chosen with \(|\psi_*-\psi_b|<1.23\) by R834's half-packet spherical length estimate and \(\lambda>.825\). At the buffer both descriptions have exactly the same position. The difference of the vertical primitives at the crest, between the actual ruled core and the background continuation anchored at the buffer, has magnitude at most \(2m_P|\psi_*-\psi_b|<.000003\); both angular vertical speeds are bounded by \(m_P<1.01\,10^{-6}\). In the upper outer rim the remaining height difference is precisely \(2(\sin(.60)-\sin(.10))\). The actual and continued lower rims are each the vertical translate of their own upper rim. Hence **each** pair of corresponding rim heights at this *same material angle* differs by more than .929. No relabeling, best global alignment, or claim about the interior meridian plane occurs here.

Fix \(l_*\) at any point of the positive transverse interval. Its actual and continued points at the crest are equal by Section 2. The two paths from this one point to the two corresponding upper rim points have total length \(2l_*\); those to the two lower points have total length \(2(L-l_*)\). The unit-speed constraint is exact for both fields. The Euclidean endpoint height differences then require
\[
 .929 < 2\min(l_*,L-l_*)\ \le L .
 \tag{3}
\]
Thus *no* \(L\le.929\) outer lip satisfying the hypotheses can solve the real full static problem, even allowing fully three-dimensional nonplanar corrections. This rules out the original short R843/R844 outer clock, \(L=2(.012)+\pi(.145)+\sqrt{.40^2+4(.145)^2-4(.40)(.145)\cos(.60)}<.72\), and the \(L=.72\) real Cauchy-patch clock of R847. The R847 interior development can meet the background metric on the crest and on its local neighborhood while its spatial trace on the compulsory belt differs from the background continuation there. The two local descriptions cannot give one globally exact attachment with a shared open screw buffer.

The divergence step concerns two *exact* immersions of the same metric. A uniform \(10^{-6}\) bound on Gram values alone does not control the derivatives entering \(K\) or (2). No numerical lower bound for the best general three-dimensional approximate metric error is asserted. Run80's finite tolerance experiment and full frozen-field refinements remain measurements on their original inputs. A distinct construction may keep the fixed grip wholly on the original upper core but allow the two lip fields to vary throughout the angular circle, even wherever the incident rims happen to be on their unchanged background. Such a field has no prescribed open screw buffer on either lip. Its actual initial metric can also vary with material angle. Both hypotheses used in the exact obstruction then require fresh verification; the missing metric and reach conditions remain to be paid on the actual new family.
