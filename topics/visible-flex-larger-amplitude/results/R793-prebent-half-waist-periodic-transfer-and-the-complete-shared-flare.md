# R793. A half-turn transfer, a complete thick lever, and the single remaining flare

Fix the R791 sphere, its phase-zero metric, its material labels and $0\le t\le\pi/2$. There is a complete closed reference with the entire waist, both actual rounded outer edges, both filled disks and the extra left cylinder exactly at that metric. Both full flares have the same remaining longitudinal Gram error under an explicit half-turn. The reference still has reach at least $.104$, held displacement $>.652$, a pointwise fixed grip of diameter $\ge.648$, and positive Euclidean quotient distance between its endpoint shapes. The unknown is now a full physical flare with two prescribed material circles. Its angular and mixed metric rows already agree in the reference.

There is also a whole-waist noncircular branch at this same metric. Its independent Cauchy input is a closed space ring at the middle of the waist. A real two-mode input has a finite signed longitudinal bending contribution that is absent at linear order. An explicit signed normal tube is proved for the round-waist carrier below. Sufficiently small nonplanar solutions preserve a strict tube margin on the completed sphere. Neither the transfer nor the closure by itself proves the remaining flare equation. Numerical finite inputs must pay their own complete physical errors.

## One closed carrier with true finite head poses

Use the R791 constants $B=1.4,\ R=.43,\ r_*=.11,\ f=.55$, $s\in[-.85,1.95]$, the true R791 radius function $r(s)$, caps and rounded meridians. Keep $T=(\sin\psi,\cos\psi,0)$ and $N_a=(\cos\psi,-\sin\psi,0)$. Set
$$
 d=.275\sin^2t,\qquad
 \psi_t(s)=\psi_0(s)+d[1+S_5(-s/f)-S_5((s-B)/f)],\qquad
 C_t(s)=(0,1.95,0)-\int_s^{1.95}T(u)\,du.
$$
Here $\psi_0=.10[1-P_c(s/B)]$ as in R791. Use the complete original material maps, after replacing the original spine and frame by this spine and frame. In particular use $C_t+r(\cos\theta N_a+\sin\theta e_Z)$ on the central chart, the actual softened $.105$-radius turns, and the same polar, normal and Cartesian filled-disk coordinates. All joins have the original matching material two-jets: the cutoffs have zero first and second derivatives at both ends, and the outer heads lie on straight extensions. The phase-zero map is exactly R791.

On the waist the change is one common rigid motion. On the outer constant-radius cylinder, rounded edges and both filled caps each side also moves rigidly. On a flare the full metric is
$$
 Q^2 ds^2+r^2d\theta^2,\qquad W=1-rk\cos\theta,\quad
 Q^2=W^2+(r')^2,\quad k=\psi_t'.
$$
Its target replaces $W$ by 1. The two flares, reflected in material by $(s,\theta)\mapsto(B-s,-\theta)$, have identical $Q^2,r^2$. In space their maps are related by the half-turn $J_t$ through $C_t(B/2)$ about the line with direction $N_a(B/2)$. This follows directly from $\psi_t(B-s)=\Phi-\psi_t(s)$ with $\Phi=.10+2d$. The derivative in $s$ changes sign, the derivative in $\theta$ changes sign, and every second derivative receives the product of the relevant signs. At the outer right seam $s=1.95$, $r=.43$ and $r'=r''=k=k'=0$. The half-turn copies its complete flare to the left seam at $s=-.55$. The actual extra $.30$ of the left material is the straight circular tube there, followed by the translated half-turn copy of the entire right roll and filled disk. Both outer ends have their correct original material lengths.

The right grip stays fixed. Its diameter, the initial diameter $D$, and the entire initial $X$ support are precisely those of R791. The final far left cap has its original outgoing tilt $\Phi=.65$. Its center lies at least as far toward negative $X$ as in R791. Indeed on paired waist points the sum of their transverse sine velocities is $2\sin(\Phi/2)\cos(\psi-\Phi/2)$. The new absolute deviation from $\Phi/2$ is $.10|1/2-P_c|$ in place of $\Phi|1/2-P_c|$. On the two flares the original paired angles $(0,\Phi)$ become $(w,\Phi-w)$ with $0\le w\le d$, again increasing the same sum. Elsewhere the two spines have the same tangent. Thus the earlier whole-image support comparison still gives held displacement $>.652>.2D$. The only maximal open planar subsets are the cap interiors, since the angular normal curvature is nonzero on the complete central wall and on the interior of either outer turn. The angle between their unoriented normals changes from $.10$ to $.65$. Compactness of the Euclidean motions that can bring the two compact images within bounded distance gives $\delta_{\rm E}>0$.

## Tube on the varying-radius bent flares

On the two flares $k=\pm c r'$ with $0\le c=d/.32\le .86$. Put $q=r'$, $e_r=\cos\theta N_a+\sin\theta e_Z$ and $e_\theta=-\sin\theta N_a+\cos\theta e_Z$. The outward normal is $(W e_r-qT)/Q$. In the orthonormal material frame the two diagonal and mixed entries of the second form are
$$
 L_1={r''+k\cos\theta(W^2+2q^2)\over Q^3},\qquad
 L_{12}=-{qk\sin\theta\over Q^2},\qquad L_2=-{W\over rQ}.
$$
The first numerator before simplification is $Wr''+k\cos\theta(W^2+2q^2)+r q k'\cos\theta$. Its last term equals $(1-W)r''$. One has $|q|<1.092$, $|r''|<6.12$ and $|k|<.94$. On the waist the angular curvature is $1/.11$ and the axial curvature is below $.08$. The full outer turns have curvature at most $1/.105$.

On a flare $Q^2\ge1/[1+(rc)^2]$ by minimizing $(1\pm rcq\cos\theta)^2+q^2$ in $q$. Also $|k|(W^2+2q^2)/Q^3\le2c$ and $|L_{12}|\le c$. If $W\ge1$ the first absolute row sum is $<6.12+3(.86)$. If $W<1$ and $r''\le0$, the two terms of the first numerator have opposite signs, giving $|L_1|\le\max(6.12[1+(.43c)^2]^{3/2},2c)<7.43$. If $W<1$ and $r''>0$, the quintic flare is in its inner half with $r\le.27$ and its first row sum is $<6.12[1+(.27c)^2]^{3/2}+3(.86)<9.24$. The second row sum is $<1/.12+.86<9.20$ for $r\ge.12$. If $r<.12$, the normalized flare parameter is below $.2$, so $|q|\le(.32/.55)30(.2)^2(.8)^2<.448$, $W>.953$, and $|L_{12}|<.20$. This proves $|\kappa_i|<9.30$ on both full flares.

For the global assertion extend the spinal coordinates $\Psi(s,\xi,\zeta)=C(s)+\xi N_a+\zeta e_Z$ onto both infinite straight rays. For $|\xi|\le.55$ the derivative $(1-\xi k)\cos\psi$ of actual $Y$ in $s$ is positive. At fixed actual $Y$ the actual $X$ increases in $\xi$ at rate $1/\cos\psi$. This gives a single inverse on the entire spinal strip without any assumption on surface offsets. An offset point on the flared central body with signed distance $|z|<.104$ is reached first at $(s,r_z e_r)$ in these coordinates, $r_z=r+zW/Q>.006$, then by a displacement $\delta T(s)$ with $|\delta|=|zq/Q|\le.104$. Along the final straight displacement the change in inverse axial coordinate is at most $|\delta|/(1-.55(.94))$. The inverse $\xi$ changes by at most $.94\delta^2/[2(1-.55(.94))]$, since its rate is $\langle N_a(s'),T(s)\rangle$. The strip is valid by first exit: the starting $|\xi|\le.534$ and the bound is $<.0106$. The new radial angle $\theta'$ is the direction of $r_z(\cos\theta,\sin\theta)$ after changing its first component only. For $r\ge.13$, the change is $<.0106$ compared to $r_z>.026$. If $r<.13$ on a flare, $S_5(.21)>.0625$ gives $|q|<.482$ and $W>.946$, hence $|\delta|<.0531$ and the change is $<.0028$ compared to $r_z>.006$. On the waist and straight parts $q=0$. Thus $\cos(\theta-\theta')>.87$ and $|\psi(s)-\psi(s')|<.204$. Since $W>1-.43(.94)>.595$ and $|q|<1.092$,
$$
 Q n\cdot e_r(s',\theta')\ge W[\cos(\theta-\theta')-(1-\cos(.204))]-|q|\sin(.204)>0 .
$$

For each fixed $z$ the offset is an immersion by the curvature bounds. Its projection to $(s',\theta')$ is a local diffeomorphism by the strict dot product. Extend the material cylinder by round straight rays. The projection is proper and identical to the identity sufficiently far on both ends, hence is a covering of degree one (one far-out value has one preimage). This proves global bijectivity before comparing different layers. The two end rings map to themselves, so the finite central portion covers exactly the intervening material region. At fixed inverse $(s',\theta')$ differentiating the normal-layer equation gives $\partial_z\rho=1/[n\cdot e_r(s',\theta')]>0$. This proves different signed layers disjoint as well. Both rounded ends and filled caps have outward normal layers directly outside their respective end planes, with radial/axial monotonicity on the same straight turns as in R791. They meet central layers only at their shared rims. The offsets at the two disk centers are regular. Thus the closed sphere has reach at least $.104$ uniformly in phase.

## Middle-circle evolution at the fixed metric

On $0\le s\le B$ write $r=r_*=.11$, $k=\psi_0'$, $W=1-rk\cos\theta$. Each fixed-$s$ latitude is a geodesic with arclength $r\,d\theta$. Where its spatial curvature $\kappa$ is positive, its inward surface normal is its principal normal $n$ (on the branch starting at R791). Write $G=F_\theta/r$, $E=F_s/W=-G\times n$. Conversely this oriented binormal evolution gives the longitudinal and mixed entries exactly and preserves the angular length since $G\cdot\partial_\theta(WE)=0$.

Let $T=h(E,G),N=h(G,G),L=h(E,E)$. The Gauss curvature $K=-k\cos\theta/(rW)$ gives $L=(K+T^2)/N$. As $\nabla_E E=-W_\theta G/(rW)$, $\nabla_E G=W_\theta E/(rW)$ and $\nabla_G E=\nabla_G G=0$, Codazzi reads
$$
 T_s=[(WL)_\theta-W_\theta N]/r,\qquad N_s=[W T_\theta+2W_\theta T]/r .
$$
Set $p=T/N$, $Y=1/(rN)-1$, $A=1/r-k\cos\theta$. Using $r^2(WK)_\theta=W_\theta$, the complete equations become
$$
 \begin{aligned}
 p_s&=A p p_\theta-k\cos\theta(1+Y)Y_\theta+k\sin\theta(2Y+Y^2-p^2),\\
 Y_s&=A[pY_\theta-(1+Y)p_\theta]-2k\sin\theta\,p(1+Y).
 \end{aligned}
$$
Only first angular harmonics occur in the coefficients. There is no division by $K$ on either full parabolic generator. Reconstruct the frame and actual position by
$$
 E_s=-k\sin\theta\,G+WL n,\quad G_s=k\sin\theta\,E+WT n,\quad
 n_s=-WL E-WT G,\quad F_s=WE.
$$
The skew system preserves orthonormality. The angular equations are $E_\theta=rT n,\ G_\theta=rN n,\ n_\theta=-rT E-rN G$. Mixed compatibility of these two frame systems is exactly the Gauss identity and the two displayed Codazzi equations. Differentiating the angular residuals in $s$ consequently gives a homogeneous linear system with zero starting values. Moreover $(F_\theta-rG)_s=W_\theta E+WrTn-rG_s=0$. The frame and position start periodically on an actual closed ring and evolve by periodic coefficients. This proves trivial angular holonomy of both actual position and frame on the interval of existence.

## Finite space rings, symmetry and a signed bending contribution

Let $f=a\cos(2\theta)+b\cos(3\theta)$ with $|a|+|b|\le.18$, $q=\sqrt{1-f^2}$, $\lambda=\theta+d_0\sin\theta$. In the local axes $X=N_a(B/2),Y=T(B/2),Z=e_Z$ prescribe
$$
 G=q(-\sin\lambda,0,\cos\lambda)+f e_Y,\qquad I(d_0)=\langle q\cos(\theta+d_0\sin\theta)\rangle=0,
$$
where brackets denote angular mean. Its $X,Y$ means vanish by oddness and zero mean of $f$. On $|d_0|\le.08$ one has $-I'\ge\sqrt{1-.18^2}/2-.08>.41$ by comparison with $\sin^2\theta$; $|I(0)|\le1-\sqrt{1-.18^2}<.0164$. Thus there is a unique root with $|d_0|<.04$. Integrating $rG$ with zero mean gives an actual closed space ring. Its tangent derivative satisfies $\nu=|G_\theta|\ge q(1-|d_0|)>.94$. The horizontal projection has strictly increasing tangent angle $\lambda$ of total turn $2\pi$ and positive speed. Its projection on the outward normal at each given point has a unique global maximum there, which proves simplicity. The initial variables are
$$
 p={\det(G,G_\theta,G_{\theta\theta})\over\nu^3},\qquad Y=1/\nu-1 .
$$
At phase zero $a=b=0$ is the initial middle circle.

The middle curve obeys $\Gamma(-\theta)=J\Gamma(\theta)$ for the local proper half-turn $J=\operatorname{diag}(1,-1,-1)$. Use $F(s,\theta)=J_t F(B-s,-\theta)$ to recover the other half, including the translation about the physical middle center. The signs on both first derivatives make its binormal equation agree. At the middle the position and both first and second derivatives coincide from either side by the frame equations, parity of $G,n,E$, symmetry of $k$, and $k'(B/2)=0$. Thus a one-sided solution gives the whole waist, with both full port two-jets related by a single actual half-turn at that phase.

At the middle the actual acceleration of the spatial ring centroid has the contribution
$$
 \mathcal T(a,b)=r^{-1}\langle W^2 p^2\nu n_X\rangle
$$
in its transverse $X$ component. It comes from the mixed-curvature square in Gauss' equation. The rest of this component is $\langle-Wk\sin\theta G_X-Wk\cos\theta n_X/\nu\rangle$, since $W_s=0$ at the middle. The exact input gives $d_0=O((|a|+|b|)^2)$, $p=3a\cos2\theta+8b\cos3\theta+O((|a|+|b|)^3)$ and $\nu n_X=-\cos\theta+O((|a|+|b|)^2)$. Indeed the horizontal components are even under simultaneous sign reversal of $f$, while torsion is odd; implicit differentiation is regular by the closure derivative bound. The mixed quadratic coefficient of $\mathcal T$ is therefore
$$
 -{12\over r}\big[1+3(rk)^2/4\big]\,ab .
$$
Here $\langle\cos\theta\cos2\theta\cos3\theta\rangle=1/4$ and $\langle\cos^3\theta\cos2\theta\cos3\theta\rangle=3/16$. This signed input genuinely changes longitudinal bending at the same metric. Its quadratic coefficient does not itself give a finite-amplitude integrated end angle or a principal-curvature bound.

## Quantitative transfer across the full waist and completion at the heads

For a periodic series use the Wiener norm $\|f\|_\rho=\sum|\widehat f_m|e^{\rho |m|}$, with the derivative norm given by an additional factor $|m|$. Let $k_*=.076$, $b_\rho=k_*e^\rho$, $a_\rho=r^{-1}+b_\rho$, $V_\rho=\sqrt{a_\rho b_\rho}$ and $\mu_\rho=\sqrt{b_\rho/a_\rho}$. Start at the middle with $\rho=1.4$ and evolve $\rho'=-1.1 V_\rho$ as distance increases on a half waist. The available length until $\rho=.25$ is exactly
$$
 {2r\over1.1}\left[\sqrt{1+1/(rk_*e^{.25})}-\sqrt{1+1/(rk_*e^{1.4})}\right]>.8>.7.
$$
Use $D=\mu_\rho Y$, $H=\|p\|_\rho+\|D\|_\rho$. The linear principal columns each have norm at most $V_\rho$. The nonlinear principal column bounds add at most $a_\rho H$, using $b_\rho/\mu_\rho^2=a_\rho$. The zeroth-order contribution to the growth of $H$ is at most $(2V_\rho+3a_\rho H)H$ by the algebra norm. The varying multiplier contributes $(\mu_\rho'/\mu_\rho)\|D\|_\rho\le0$. For $H\le.006$ one has $a_\rho H<.1V_\rho$ and $2V_\rho+3a_\rho H<3.7$ throughout the stated strips. The negative strip derivative therefore absorbs the full positive derivative norm.

For explicit starting data take $|a|+|b|\le2\,10^{-7}$. Then $U=\|f\|_{1.4}\le e^{4.2}(|a|+|b|)<.0000134$, $\|f'\|\le3U$, $\|f''\|\le9U$. The real closure bound above sharpens to $|d_0|\le (|a|+|b|)^2/.41$ using $|I(0)|\le(|a|+|b|)^2$. Thus $\|\lambda'-1\|+\|\lambda''\|\le 2e^{1.4}|d_0|$. To detail the regular substitutions, in the rotating frame $(t_\lambda,n_\lambda,e_Y)$, $t_\lambda=(-\sin\lambda,0,\cos\lambda)$, $n_\lambda=(\cos\lambda,0,\sin\lambda)$, the three columns for $G,G',G''$ are
$$
 (q,0,f),\quad(q',-q\lambda',f'),\quad
 (q''-q\lambda'^2,-2q'\lambda'-q\lambda'',f'').
$$
The binomial series gives $\|q-1\|\le U^2$, $\|1/q\|\le1.001$, $\|q'\|\le3.01U^2$, $\|q''\|\le19U^2$. Consequently $\|\nu^2-1\|=\|q'^2+q^2\lambda'^2+f'^2-1\|<12U^2+3e^{1.4}|d_0|$, and expansion of the three displayed columns gives $\|\det(G,G',G'')\|<11U$. With $\|1/\nu^3\|<1.001$, $H(0)<.00020$. The bootstrap gives $H<.00020e^{3.7(.7)}<.0027$. In particular $1+Y$ stays strictly positive.

For existence take symmetric Fourier Galerkin projections in the two polynomial equations. Projections do not increase either norm. The same estimate gives a common interval of existence and angular tails uniformly summable on every smaller strip. The equations bound the $s$ derivatives on any smaller strip, so diagonal compactness there gives an actual classical periodic solution up to both closed ends. For uniqueness subtract two solutions on a smaller strip. Terms containing a derivative of their difference have the same strict principal bound, terms containing a derivative of a known solution are bounded on a narrower strip, and the algebra estimate followed by Gronwall gives zero if the middle data agree. Finite subintervals cover the two halves. The same argument, or compactness plus uniqueness on smaller strips, gives continuous dependence in all fixed angular derivatives, and then of the required $s$ derivatives by the equations. This supplies actual port two-jets on both ends as phase-dependent two-mode inputs vary continuously. Larger amplitudes in the closed ring formula have definite initial curvature, torsion and pose but do not inherit this whole-interval estimate.

Subtract the round carrier in the middle frame. Write $U_i(\theta)=\partial_s^i(F-F_{\rm carrier})(B,\theta)$, $i=0,1,2$, for the right port. On the right flare at $s=B+h$ extend the physical displacement by
$$
 [1-S_5(h/.55)] [U_0+hU_1+h^2U_2/2] ,\qquad 0\le h\le .55.
$$
The three traces are angular functions, so differentiating this displayed position also gives the simultaneous angular and mixed jets. It clamps all three axial jets to zero at the large outer ring. Copy this physical field by the stated half-turn to the other flare. The true complete heads and the extra $.30$ of the left arm have unchanged carrier poses. This produces an all-material closed family with the entire waist at the exact fixed metric. The additional flare strain is the actual pullback of this position formula and remains to be corrected. At $a=b=0$ the extension vanishes, giving the full normal tube already proved. As the input size tends to zero, the full family approaches the carrier in $C^2$ uniformly over phase, by the preceding transfer estimate and the compact extension. To see persistence of the required tube, fix $z_* = .099 < .104$. The normal map of the carrier on the compact material sphere times $[-z_*,z_*]$ is an injective immersion, uniformly over the compact phase interval. A $C^2$ perturbation gives a uniformly $C^1$-close normal map. Local inverse bounds on finitely many charts exclude collisions of close material/offset inputs (in each chart use a fixed nonsingular linear minor in a smaller convex parameter box); compactness gives a positive image separation for pairs outside these boxes. Thus all sufficiently small inputs retain the signed tube of radius $.099>.03D$. The same smallness preserves the nonzero angular normal curvature wherever the perturbation is supported. The two cap planes still have their exact poses. This use of openness does not assign a certified radius to any of the moderate numerical branches.

Numerically, [the periodic transfer](../scripts/resume_20261126/r793_prebent_periodic_half_transfer.py) evolves the actual two fields, the orthonormal frame perturbation and the position with dealiased Fourier projection, and differentiates one Fourier/quintic position for every six-jet it returns. Its finite-mode reciprocal continuation and growth controls are explicitly tracked when active. [The full nine-chart sphere](../scripts/resume_20261126/r793_prebent_transfer_and_shared_heads.py) realizes the finite carrier, source point, two actual waist ports, shared flares, both filled heads and all joins. [The directed launch enclosure](../scripts/resume_20261126/r793_finite_midring_intervals.py) uses integer endpoints with denominator $2^{56}$, covers all $2\pi$ by 2048 closed arcs and propagates the scalar label, both true acceleration means and largest principal curvature. Numerical outputs require an actual public return. The shared right-flare search has three true displacement coordinates with the exact left half-turn copy. Two additional searches release the large rim and complete physical heads, and one of them also releases the waist. Fixed circular terminal jets are a genuine restriction on analytic isometries of the flare; the free cases must be assessed independently. No full-sphere exact-metric correction, terminal pose prediction for an arbitrary free trial, or new numerical success is claimed here.

## Transfer through the actual complete flare and the extra sleeve

The two numerical release families additionally include true flare and sleeve propagation. For sufficiently small nonzero middle data the actual nonlinear transfer also exists over this entire interval, as quantified by the angular-width estimates below. On the right let $s$ continue from $B$ to $B+.55$, then along $.30$ of constant radius. This last interval supplies the true left material under reflection, while the right head starts at $B+.55$. In the actual fixed metric let $A=\sqrt{1+r'^2}, B_0=rA, b_0=r'/(Ar), C_0=K B_0^2=-rr''/A^2$. The unperturbed inward normal gives $N_0=1/B_0$, $L_0=-r''/A^3$. For the same unknown $p=T/N$ rescale $Y=1/(B_0 N)-1$. The exact periodic equations over the complete flare are
$$
 \begin{aligned}
 p_s&={A\over r}[p p_\theta+C_0(1+Y)Y_\theta]
       -A b_0 p[1+p^2+C_0(1+Y)^2],\\
 Y_s&={A\over r}[pY_\theta-(1+Y)p_\theta]
       -A b_0(1+Y)[p^2+C_0(2Y+Y^2)].
 \end{aligned}
$$
Indeed the two Codazzi equations in orthonormal components are $T_s=A L_\theta/r-2A b_0 T$, $N_s=A T_\theta/r+A b_0(L-N)$, and $B_0'/B_0=A b_0(1-C_0)$. The frame equations are $E_s=ALn$, $G_s=ATn$, $n_s=-ALE-ATG$, $F_s=AE$. At $s=B$, all of $r',r'',k,W_\theta$ vanish, $A=1$, and the waist and flare states use the same frame, $p,Y$ and material first and second positions. At the large-ring join the same zero derivatives give precisely the flat constant-radius equations, without losing the incoming nonplanar labels. These equations are regular at every zero of $K$ as long as the chosen $N$ remains nonzero. The compatibility proof from the waist applies with the flare connection. At the true end rims incoming physical positions and all transverse and mixed derivatives enter a quadratic material extension on the softened turn, with the original phase-dependent physical cap stay and two-jet outer clamp. Thus the transfer pays all three metric rows on its propagated interval, with the complete outer poses and two-jets supplied by its own state. Its prescribed matching to the two physical cap disks and the reach of a modified pair of turns require separate verification. The two residual turn regions and the extra left sleeve have their own actual solver output, even when a common right-flare parameterization is used. In the finite calculation every returned jet is obtained from the corresponding Fourier/quintic position, not substituted from an independently evolved metric.

### Full interval for sufficiently small nonround data

Run the waist proof with starting strip $5.5$ and stop above $1.6$. The available length is
$$
 {2r\over1.1}\left[\sqrt{1+1/(rk_*e^{1.6})}-\sqrt{1+1/(rk_*e^{5.5})}\right]>.75>.70 .
$$
All coefficients are bounded on this finite strip and the initial fields tend to zero in its Wiener norm as $(a,b)\to0$, by the explicit analytic launch formulas. We may choose these two controls sufficiently small to absorb the quadratic derivative terms into $.1V_\rho$ and keep the final perturbation arbitrarily small on the strip $1.6$. This is an additional, smaller data range than the earlier explicit $2\,10^{-7}$ whole-waist result.

For the flare and sleeve put $c=C_0(s)$, $h=.008$, $w=(c^2+h^4)^{1/4}$. For each integer Fourier frequency $j$, use the Euclidean norm of the two-component complex vector $U_j=(\widehat p_j,w\widehat Y_j)$ and sum $e^{\rho|j|}|U_j|$. These weights are bounded above and below on the whole flare and straight extension. The symbol of the angular derivative in the linearized equations is
$$
 ij {A\over r}\begin{pmatrix}0&c/w\\-w&0\end{pmatrix}.
$$
The norm of its Hermitian part, divided by $|j|$, is $(A/r)|w+c/w|/2$. For $c\le0$ one has $0\le w+c/w=(w^2-|c|)/w\le h$, since $w^2-|c|\le h^2$ and $w\ge h$. For $c\ge0$, $w\le\sqrt c+h$, $c/w\le\sqrt c$. Hence at all $s$ the angular width lost to this linear part is bounded by $(A/r)(\sqrt{c_+}+h)$. This uses the actual oscillatory sign on the inner half and keeps the elliptic half's growth. On the additional flat sleeve $c=0$.

Use $\rho'(s)=-(A/r)(\sqrt{c_+}+h)-.04$. The part containing $\sqrt{c_+}$ integrates to $\int_{r''<0}\sqrt{|r''|/r}\,ds<.275\sqrt{6.12/.27}<1.31$. The remaining loss is at most $.008[.55(1.49)/.11+.30/.43]+.04(.85)<.100$. Thus the final strip is above $.19$. The coefficient $w$ is positive Lipschitz across the two changes of curvature sign and all joining endpoints: $r$ is piecewise polynomial with bounded third derivative and is $C^2$. Its logarithmic derivative is bounded almost everywhere. All linear zeroth-order terms, including $w'/w$, have a finite integrable norm.

For completeness, write $H=\sum e^{\rho|j|}|U_j|$ and $H_1=\sum |j|e^{\rho|j|}|U_j|$. By convolution the nonlinear terms containing an angular derivative have norm at most $C H H_1$, uniformly on this compact interval; the leading coefficients after weighting are bounded by a fixed multiple of $A/r$, because $|c|/w^2\le1$. The zeroth-order polynomial terms, including the linear ones, are bounded by $C'(1+H+H^2)H$, where $h=.008$ is fixed. Choose $H$ initially small enough that Gronwall keeps $CH<.04$. The negative strip derivative then absorbs the nonlinear derivative bound. Galerkin truncations commute with the scalar Fourier weights. Uniform existence, limit, uniqueness and continuous parameter dependence follow by the finite-system, smaller-strip argument already given above. In particular the initial middle data can be taken nonzero while $1+Y$ remains strictly positive throughout both actual complete flares and the material $.30$ sleeve. The frame and position agree on their common waist/flare rings by the already matched two-jets, and the reflected left solution preserves its actual material orientation.

This proves a nonplanar initial branch paying the same metric on the entire central chart, from the true left rounded-edge mouth all the way to the true right one. With both cap interiors held at their carrier poses, the only remaining metric charges of this *longer* completion are on the two actual rounded turns. The longer transfer is close to a rigidly oriented initial central chart when the middle data are small. Its cap-to-ring differences need not be small under the finite prescribed macro motion. The tube certificate for the shorter, shared-flare completion does not pass to this longer, turn-corrected one by smallness of the middle data. It is essential to evaluate both connections, the outer poses and all ordered normal pairs of that actual complete field.
