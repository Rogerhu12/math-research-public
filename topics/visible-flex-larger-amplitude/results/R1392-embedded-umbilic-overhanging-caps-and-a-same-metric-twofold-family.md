# R1392 — An embedded positive overhanging disk with an umbilic pole and prescribed rim metric

Let $k\ge4$ be even. Specify circumference radius $P>0$, derivative $p_R\in(-1,1)$ in the **outward** intrinsic meridian direction, and rim Gaussian curvature $K_R$ with $0<E=K_RP^2<A=1-p_R^2$. There is a complete analytic immersed positively curved closed polar disk with precisely those three boundary metric data. Its pole is umbilic. Its complete boundary second form in the unit angular, outward-meridian frame is
$$
 n=c+D\cos(kq),\qquad m_{\rm out}=D\sin(kq),\qquad
 \ell=c-D\cos(kq),\qquad D=cJ_*>0 .
$$
One may register the angular origin freely. This prescribes a new disk metric and its true exterior data. A developing annulus must supply both full circle functions in the correct orientation. The full disk curvature and its position relative to one fixed center obey
$$
 \|S\|_\infty=c(1+J_*)\le{1\over P}
 \sqrt{E{1+B\over1-B}},\quad
 B^2={A-E\over A-E/(k-1)},\qquad
 (F-O_0)\cdot(-\nu)\ge {1-y_*J_* /(k-1)\over c}.
$$
Here $\nu$ points to the center on the unit sphere comparison. The proof also gives a disk at $E=0$ with positive open interior, parabolic rim and $\|S\|_\infty\le2\sqrt{(k-1)A/(k-2)}/P$.

For the whole box $k=4$, $1.17\le P\le1.19$, $-.44\le p_R\le-.42$, $.45\le K_R\le.46$, every disk selected by the proof is embedded, $\|S\|_\infty<1.31$ and $(F-O_0)\cdot(-\nu)>.96$. These estimates apply to a single registered disk. The tube and diameter of a closed receiver require its full weld and actual common pose.

## Continuation to an arbitrary positive rim

Use the $d=0$ monomial Hopf disk of the sister result [Exact polar caps](../../visible-flex-new-mechanism/results/an-exact-even-single-harmonic-polar-cap-with-variable-gaussian-curvature-and-both-normal-balls.md). Its analytic center, Gauss–Codazzi equations and actual simply connected development are proved there. The earlier [expanding-rim disk](../../visible-flex-new-mechanism/results/a-complete-even-polar-disk-can-receive-any-expanding-rim-and-both-small-curvature-signs.md) used harmonic two and curvature close to zero. The following continuation and bounds concern the umbilic higher modes and the whole indicated interval of positive curvatures.

Normalize mean curvature to one. In conformal polar radius $x$ set $H(0)=H'(0)=0$ and
$$
 H''+H'/x=-e^{2H}+\mu^2x^{2k-4}e^{-2H},\qquad \mu>0 .
$$
The forms are $e^{2H}|dz|^2$ and $e^{2H}|dz|^2-\mu\operatorname{Re}(z^{k-2}dz^2)$. Set $t=\log x$, $y=xe^H$, $p=1+xH'$, $J=\mu x^{k-2}e^{-2H}$. Then
$$
 y_t=py,\quad p_t=-y^2(1-J^2),\quad J_t=(k-2p)J,\quad
 (yJ)_t=(k-p)yJ.
$$
Initially $p\to1,\ y/x\to1,\ J/(\mu x^{k-2})\to1$. Until the first $J=1$, $p$ is strictly decreasing, $H\le0$, and
$$
 0\le -xH'=\int_0^x u e^{2H(u)}(1-J(u)^2)\,du\le x^2/2 .
$$
The resulting lower bound $H\ge-x^2/4$ prevents a finite regular ODE endpoint. Since $J\ge\mu x^{k-2}$, the first $J=1$ exists at finite $x_0\le\mu^{-1/(k-2)}$. It is transverse, $xJ_x=(k-2p)J>0$. Thus $x_0$ and $p_0=p(x_0)$ depend continuously on $\mu>0$. Continuous dependence starting at the regular center follows from the local even power series, or its uniform Volterra contraction on compact $\mu$ sets.

For any point up to this event, $(p^2+y^2)_t=2p(yJ)^2$, and $(yJ)_t\ge(k-1)yJ$. Integrating from $-\infty$ and using $p\le1$ gives
$$
 p^2+y^2-1\le{(yJ)^2\over k-1}.
 \tag{1}
$$
In particular $|p|<1$ off the pole. As $\mu\to\infty$, $1-x_0^2/2\le p_0<1$, so $p_0\to1$. As $\mu\downarrow0$, on each finite $x$ interval the solution tends to $H_{\rm rot}=-\log(1+x^2/4)$ and $J\to0$. Hence $x_0\to\infty$. Monotonicity gives $\limsup p_0\le p_{\rm rot}(x)$ for every finite $x$; its limit at infinity is $-1$. Inequality (1) supplies the reverse bound. These arguments need no monotonicity of $p_0$ in the shooting parameter.

Use the component $(0,\mu_*)$ adjacent to zero where $p_0(\mu)<p_R$. It has finite right endpoint with $p_0(\mu_*)=p_R$. In this component there is a unique interior point $x(\mu)$ with $p=p_R$. It is continuous by strict negativity of $p_t$. As $\mu\downarrow0$, two finite radii bracketing the rotational solution at slope $p_R$ prove $x(\mu)\to x_{\rm rot}$. As $\mu\uparrow\mu_*$, compactness from $x(\mu)\le x_0(\mu)$ and strict decrease up to the end force $x(\mu)\to x_0(\mu_*)$; a limit of zero would have slope one. Thus $y^2(1-J^2)$ at these points continuously tends to $A$ and to zero at the two ends. Select a point realizing $E$ by the intermediate value theorem. For $E=0$ use the first-zero endpoint itself. Rescale the developed disk by $1/c$, $c=y_*/P$. Its physical principal values are $c(1\pm J)$; the boundary metric triple and the displayed traces follow. Inequality (1) with $y_*^2=E/(1-J_*^2)$ gives $J_*\le B$ and the claimed curvature bounds. For $E=0$ use (1) directly with $J_*=1$.

Write $O=F+\nu/c$. Then $dO=dF\circ(I-S/c)$, of operator norm $J$ in the physical surface metric. If $\sigma$ denotes unit-mean-curvature meridian length, $d\sigma=y\,dt$. Accordingly $c|O-O_0|\le\int J\,d\sigma\le yJ/(k-1)$ straight along each meridian, where $O_0=O(0)$ is common to the whole disk. This proves the support assertion.

## Embeddedness on the overhanging receiver box

Work in unit-mean-curvature length with $F(0)=0$, $\nu(0)=e_z$. Choose the pole registration in which the outward material radial direction is $e_r(q)=(\cos q,\sin q,0)$. Write $e_q=(-\sin q,\cos q,0)$ and $E_q$ for the developed angular unit tangent. Since $A\le.8236$, $E\ge.616005$ and $B^2$ increases in $A$ and decreases in $E$, the formulas above give $J\le J_*<.58$, $y_*<.965$ and, by (1), $y<1.062$ throughout. Consequently $c<.965/1.17$, $\|S\|_\infty<1.31$ and the support exceeds $(1-.965(.58)/3)1.17/.965>.96$. All these inequalities follow by rational multiplication or squaring.

In the $\sigma$ variable $y'=p$ and $p'=-y(1-J^2)$. Variation of constants for $p+iy$ therefore gives
$$
 |p+iy-e^{i\sigma}|\le\int_0^\sigma yJ^2\,du
 \le (yJ)^2/6 .
$$
The last bound uses $(yJ)_t\ge3yJ$. Let $\vartheta=\arg(p+iy)$ be continuous from zero. Since $y>0$, $\vartheta\in(0,\pi)$; its derivative is $1-y^2J^2/(p^2+y^2)$. Thus $\sigma_*\le\vartheta_*+\int J^2d\sigma\le\pi/2+.44/.78+y_*(.58)^2/3<2.25$, using $\sqrt E>.78$. In particular $\sin\sigma>.94y$ for $s>0$ on the whole disk, by the preceding variation bound.

Along each fixed material meridian the Darboux rotation generator differs from the unit sphere one by norm $J$, since its two varying entries are $\ell-1$ and $m$. The intrinsic angular unit tangent is parallel along a radial geodesic. The relative rotation angle at $\sigma$ is therefore at most $\eta=\int_0^\sigma J\,du\le yJ/3<.206$. In Euclidean norm $|E_q-e_q|\le\eta$ and $|F_\perp-\sin\sigma\,e_r(q)|\le\sigma\eta$, by integrating the radial tangent error. The latter integral bound uses the increasing bound $yJ/3$ at the endpoint (equivalently, use the monotone integral defining $\eta$). For the determinant in the horizontal plane this yields
$$
 \det(F_\perp,E_{q,\perp})\ge
 \sin\sigma(1-.206)-2.25\,y(.58)/3>.30y .
$$
Thus on every positive-radius latitude the horizontal longitude increases strictly in $q$ and winds once. Winding follows either from the polar limit or from $|F_\perp-\sin\sigma e_r|<\sin\sigma$. $O_0$ lies on the vertical axis. Directional projection from $O_0$ is a local diffeomorphism, since its signed Jacobian is nonzero by the support bound. At fixed longitude its polar colatitude measured from the downward ray has nonzero derivative in $\sigma$ by the preceding longitude inequality. Its derivative is positive near the pole and has constant sign. Each direction therefore has at most one preimage. The regular center and the rim are included, proving whole-disk embeddedness.

## A real twofold family on the same disk metric with its pole exactly umbilic

Fix any of the $k=4$ boxes above and any actual disk given there. There is a smooth family of whole embedded disks on its **fixed** metric through this disk. Every pole is umbilic. For small $v\ne0$ the actual angular normal curvature on the rim has projected value
$
 n-\overline n=D\cos(4q)+u(v)\cos(2q)+v\cos(6q),\qquad u(0)=0 .
$
Here $u$ is smooth, and the normal curvature mean and the whole mixed row follow from the disk. These disks have two coordinate reflections and a half turn. Their images for $v\ne0$ are incongruent to the center member. In a possibly smaller neighborhood the strict curvature and support bounds persist after common registration.

We detail why the local projected-$n$ chart applies at a negative outward rim slope. Use [R371, Part I, “A comparison and a linear inverse”](../../visible-flex-exact-nearby/results/R371-global-full-curvature-charts-on-positive-rotational-disks.md). In a pole-regular conformal Cartesian frame put $w_{\rm pol}=e^{2iq}w=(\ell-n)/2-im_{\rm out}$, $H_1=(\ell+n)/2=\sqrt{K+|w|^2}$ and $Q=e^{2\omega}w$ for the conformal metric factor $e^{2\omega}$. The notation $H_1$ distinguishes this trace from the logarithmic conformal factor above. The disk equation is $Q_{\bar z}=e^{2\omega}\partial_z H_1$. At a strictly positive solution its linearization $L$ is uniformly real-elliptic and its homogeneous solutions satisfy the generalized-analytic similarity inequality of R371. Each interior zero of a nonzero solution is isolated of positive index. The boundary derivative is
$
 \delta n=\Re(Ue^{2iq}e^{-2\omega}\delta Q),\qquad
 U=\bar w_{\rm pol}/H_1-1,\qquad \Re U<0 .
$
Let $P_0$ subtract the rim mean. The bulk and boundary operator is $(L\delta Q,P_0\delta n)$ on the two-reflection and half-turn invariant $C^{m,\alpha}$ sections, $m\ge2$, with bulk output $C^{m-1,\alpha}$. Its elliptic real-line boundary condition is complementing. Contract the principal coefficients to $\partial_{\bar z}$, the lower terms to zero and $U$ to $-1$ in its left half-plane. Ellipticity, boundary complementarity and the symmetries persist; subtracting the one scalar is finite-rank. At the model problem one first solves the bulk with a symmetry-averaged Cauchy transform. For the remaining even, $\pi$-periodic, mean-zero real rim datum $g$, take the holomorphic $G$ with real boundary value $g$ and $G(0)=0$, choosing the sign according to $U=-1$. Symmetry forces a double zero at the center. Division by $z^2$ gives the unique holomorphic correction. This gives index zero in the indicated symmetry class. In the kernel $\delta n$ is constant. A nonzero constant confines $Ue^{2iq}e^{-2\omega}\delta Q$ to a half-plane, forcing boundary winding $-2$ for $\delta Q$, impossible. For constant zero the line direction for $\delta Q$ has winding $-2$. The boundary-reflection zero count of that same R371 paragraph gives $2\sum_{\rm int}\mathrm{ind}+\sum_{\rm rim}\mathrm{ind}=-4$ for any nonzero kernel element, again impossible. The bounded linear inverse and the nonlinear implicit function theorem give the local smooth chart at the actual square-symmetric disk. This uses positivity, regularity and the genuine solution at the base. The condition on the sign of the rim slope in the global Part I theorem enters the subsequent global curvature estimate for continuation to arbitrary amplitudes. We stay inside a local chart here.

For the input $\delta f=\cos(2q)$, quarter rotation preserves the base and negates the input. Local uniqueness after rotating and re-registering the same polar axes therefore negates the linearized tensor and forces its mean angular curvature variation to vanish. Hence $\delta n=\cos(2q)$ on the rim. Write $W=Ue^{2iq}e^{-2\omega}\delta Q$. On all interior circles sufficiently close to the rim, $\Re W$ has exactly four simple zeros, by $C^1$ convergence. Select one such circle disjoint from the isolated zeros of $\delta Q$. A nonvanishing complex loop with four transverse intersections with the imaginary axis has absolute winding at most two (each complete turn crosses both imaginary rays). On the other hand $\operatorname{wind}W=2+\operatorname{wind}\delta Q$. A zero at the pole would yield winding at least three, by the strictly positive interior indices. Thus $\delta Q(0)\ne0$. The two reflection axes force $Q(0)$ real. The pole difference $d=(S_{xx}-S_{yy})/2$ in its registered orthonormal frame has nonzero derivative in this input direction.

Apply the scalar implicit function theorem with inputs $u\cos(2q)+v\cos(6q)$ to set $d=0$. All sufficiently small $v$ give unique small $u(v)$, and $v\ne0$ breaks quarter periodicity of the rim. Equivalently, on each sufficiently small coefficient circle the opposite coefficient pair is the quarter-shifted solution: its $n$ mean is the same and its pole $d$ is opposite; continuity gives an umbilic. The transverse derivative above furnishes the smooth branch and singles out the coefficient to tune. Gauss–Weingarten development depends continuously in $C^2$ after one polar pose. Compact embeddings are $C^1$ open, so embeddedness persists. The strict margins of the two uniform curvature and support estimates also persist. To see incongruence, $K=c^2(1-J^2)$ strictly decreases from the pole, which is intrinsic. Every isometry of this disk fixes that pole and acts as $q\mapsto\pm q+\alpha$ along the radial geodesics. An ambient congruence could therefore only shift or reflect the angular curvature trace. Its sixth Fourier mode changes from zero to nonzero. This proves genuine image change on this compact disk; there is no closed-surface weld in that assertion.

## Reproducible receiving data and remaining weld

At the literal example $P=1.17846,\ p_R=-.43265,\ K_R=.45422$, ordinary fourth-order numerical integration at two steps returned $\mu=.003276749804995,.003276749804955$, $c=.75879112702748,.75879112702833$, $D=.34863157409454,.34863157409639$. The finer run gave physical meridian length $2.68800746779$, maximal curvature $1.10742270112$ and the support lower estimate $1.13740199947$. The displayed interval-independent existence and box geometry are analytic. These floating values initialize a solve. The supplied calculator stops on the first occurrence of $p=p_R$ or $J=1$ and bisects the continuous, zero-extended energy in $\mu$; continuity, opposite signs and bracketing suffice.

A pure fourth-harmonic disk has a physical quarter-turn. Exact evolution on any adjoining region with unique rotational-metric Cauchy development inherits that symmetry. The exact twofold family above supplies nearby umbilic receiving data. The developing annulus must attain their actual full exterior traces. A prescribed square-symmetric trace is not evidence of a successful asymmetric weld. True full matching and the geometry and image motion of the closed body remain to be established.

## Cold calculator and independent check

The complete source is [r1392_umbilic_cap.js](../computations/reverse_6b811939/r1392_umbilic_cap.js), 2562 bytes, SHA-256 `3dff9e166f31922fd9e8cf469f4c93776928ae269de82660c94502bfb5093d0d`. Run from the repository root:

```sh
node topics/visible-flex-larger-amplitude/computations/reverse_6b811939/r1392_umbilic_cap.js 4 1.17846 -.43265 .45422 640
```

The root independently executed the exact published source in a second evaluator at refinements 320 and 640. The latter returned `pCalc=-.43265`, `KCalc=.45421999999999985`, `Cmax=1.107422701124718` and `supportLower=1.1374019994717646`. It computes the radial ODE and complete analytic rim tensor from literal parameters, not a saved array. The rigorous existence, box embedding and same-metric twofold umbilic family follow from the proofs above; these floating results provide initializing numbers only. The R371 source used for the local comparison/inverse is Git blob `cc97ff5031917d69c0025a26e9e8b4681ae7819c`, whose full Part I was independently read; its positive outward slope is used in the later global rim estimate, not in that local inverse.
