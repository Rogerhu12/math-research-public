# An exactly closed spatial middle on the original two-turn nonlinear physical graph

**Proved.** At the locked R607 metric there are genuine analytic Cauchy data in the original physical two-turn open tube whose developed position and moving frame have exact spatial period. Their zero-Gauss development is a single-valued threefold reflection-symmetric isometric immersion of the full annulus, including a collar beyond each true turning circle. The middle curvature correction uses one explicit real direction with coefficient of magnitude below $10^{-8}$. The same spatial-period equation is a submersion on nearby variable middle data. This result is independent of whether the two remaining positive wings match.

**A weak test for sector holonomy.** Write $b=2\pi/3$, $\sigma=-\sqrt W$, $z=(v_\tau/w,v_\theta/w,\sigma)$ and let the real orthogonal connection be that of the scalar second form $(\nabla^2v-g)/\sigma$ at the original approximate scalar. In the angular frame its axials for the two derivatives are $(P,-S,0)$ and $(Q,-P,u)$, where $S,P,Q$ are $w$ times the orthonormal second form entries. With $D$ denoting the covariant derivative, $D_\tau z=w e_1$ and $D_\theta z=w e_2$ follow from the defining squared support. The two covariant derivatives on the right commute in the torsion identity. Hence the skew curvature annihilates $z$. Its third axial component is $u'+SQ-P^2=w^2F/W$, so the entire curvature matrix is $-N[z]_\times$, $N=w^2F/W^{3/2}$. All these identities hold on each smooth element and weakly across its matched $C^2$ scalar faces.

Let $M_\theta$ be the positive-sector angular propagator based at $\theta$, expressed in the local frame, $J=\operatorname{tr}M_\theta$, independent of the starting angle. The differentiated transport ODE gives
$$
 J'=\pm\int_{\rm sector}N f\,d\theta,\qquad
 f=\operatorname{tr}(M_\theta[z]_\times).
$$
Indeed the covariant radial derivative of the open angular propagator is the integral of its curvature inserted between the two real propagators, and the end connection term on this periodic sector is a commutator for the trace. Cyclically permuting the factors gives $M_\theta$ at the insertion point. The estimate $|\operatorname{tr}(R[a]_\times)|\le2|a|$ holds for every real rotation. Angular covariant constancy of $M_\theta$ and the same radial insertion formula imply
$$
 |f|\le2r,\quad |f_\theta|\le2w,\quad
 |f_\tau|\le2w+3r\int_{\rm sector}|N|r\,d\theta,\qquad r=|z|.
$$
These bounds involve no third derivative of the approximate scalar. The function is periodic on the sector. One may average the test over material reflections when evaluating the even raw source.

On the south pole to the middle plus $4\,10^{-9}$, use $r<4,\ w<2,\ W>.6,\ |F|<.000763$ on the annulus. The real positive-wing bounds are smaller and the genuine polar disk has $N=0$. The annular height bound follows from $W<7.279$ and normalized gradient entries below $1.602,.75$; the regular disk has all scalar slots below 3.3. The normalized area integral $\int w^2d\tau<100$: the positive annular wing has time length below six, the negative part below one, and at the small cut the polar tail has $w_c<.02,\ u>.9997$. Thus $|N|<.00165w^2$, $|f_\tau|<3w$ and restricting the $H^1_g$ integration to this region costs less than 100 in norm for the uncut integrand $f$. For an unweighted material $H^1$ test on the finite annular interval the same bound follows directly from $(8^2+4^2+6^2)\cdot7<100^2$ up to this middle window. Its southern endpoint is already on the true disk, so no pole extension of such a test is needed. Take $\chi=1$ until the middle $m$, linear down to zero at $m+h$, $h=4\,10^{-9}$, then zero. The complete test has norm below $100+8/\sqrt h$. On the genuine southern disk the sector trace is zero. The weak pairing gives the average of $J$ over the length-$h$ interval, and replacing that average by $J(m)$ costs at most $hb(.00165)(4)(8)/2$. With the normalized original material angular measure,
$$
 |J(m)|\le b\{1.220\,10^{-15}(100+8/\sqrt h)+h(.00165)(4)(8)/2\}
 <6\,10^{-10}.
$$
[Original complete raw bound and cap matches](R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md) · [Positive real bounds](R614-complete-positive-cap-coercivity-at-the-explicit-rotation-lock.md) · [Original complete physical source density](../notes/2026-12-09-e68bc6c3-R628-actual-raw-to-type-linear-response.md)

## One transverse physical curvature direction

At the middle develop the original angular frame $(U,V,N_0)$, using $N_0$ for the geometric unit normal and $N$ for the raw scalar density above. Its angular columns satisfy $U'=uV+PN_0,\ V'=-uU+QN_0,\ N_0'=-PU-QV$. The measured curvature coordinates are $Q=1/d$, $P/Q=-c$ with the current negative signed support. In one period of the threefold coefficients $b=2\pi/3$, the spatial frame rotates by angle $\beta$ about a fixed unit axis $a$. Take $0<\beta<\pi$ with $J=1+2\cos\beta$. Then $2\sin\beta>1.7320$ by the bound on $J$. The invariants $a_U=a\cdot U$, $a_V=a\cdot V$, $a_N=a\cdot N_0$ are sector-periodic. Angular reflection acts on the spatial frame by a plane reflection fixing $U,N_0$ and reversing $V$ at its symmetry meridian. The two planes contain the axis of their rotational product (their linear parts suffice here). Thus $a_U,a_N$ are even and $a_V$ is odd.

For a physical variation of the complete middle curvature data, cyclic permutation under the differentiated sector trace gives
$$
 DJ[\dot Q,\dot P]=-2\sin\beta\int_0^b (a_U\dot Q-a_V\dot P)\,d\theta .
$$
Here the skew insertion in the spatial frame is the axial vector $U\dot Q-V\dot P$. Choose the *fixed* direction $(\dot Q,\dot P)=(a_U,-a_V)$ computed on the original data. Its pointwise Euclidean pair norm is at most one and the integral becomes $\int_0^b(1-a_N^2)d\theta$. This integral exceeds $.03645$. Indeed on the real middle $Q>.50$, $Q<5.227$, $|P/Q|<.516$, $u<.391$ and $|a_N'|\le\sqrt{P^2+Q^2}<6$. If $|a_N|\le .5$ at any point, on the sector arc of radius $1/24$ about that point it is at most .75. This gives an integral at least $7/192$. Otherwise $a_N$ has a constant sign and
$$
 \left|\int Q a_N\,d\theta\right|=\left|u\int a_U\,d\theta\right|
$$
by periodicity of $a_V$. Cauchy--Schwarz gives $\int a_U^2\ge b(.50/(2|u|))^2>.85$; when $u=0$ this second case is impossible.

The initial derivative in this direction is strictly below $-.063$. At $(Q_\eta,P_\eta)=(Q+\eta a_U,P-\eta a_V)$ its change has absolute value at most $3b^2|\eta|$. To see this, keep the insertion fixed in body coordinates and compare the real propagators on either side of it in the trace integral. Their operator discrepancies are at most their lengths times $|\eta|$ by orthogonality. The two lengths sum to $b$; the trace costs at most three times operator norm. Since $|J(0)|<6\,10^{-10}$, the faces $\eta=\pm10^{-8}$ have opposite signs and there is a unique $\eta$ on this segment for which $J=0$. The rotation then has order three. The implicit function theorem with the same fixed direction also corrects arbitrary sufficiently small changes in the even/odd analytic middle shape data. For example in a fixed-width Wiener algebra the sector ODE and its trace depend analytically on the coefficients; use a strictly smaller width on which the original axis coordinates are analytic. The resulting period condition has codimension one there.

## The same position, scalar data, and open-data inequalities

Start the new real angular frame with the old initial frame and start its spatial curve $\Gamma_\eta' =w V_\eta$ at the original $\Gamma(0)$. Here $\Gamma=F_{\rm frame}z$ is the unrolled original circle, so $|\Gamma|<2.70$ throughout, with $\Gamma'=wV$. Between corresponding points $0\le\theta\le2\pi$, Duhamel gives $|F_\eta-F_{\rm frame}|_{\rm op}\le\theta|\eta|$ and $|\Gamma_\eta-\Gamma|\le w\theta^2|\eta|/2$. The reflection planes at the two consecutive symmetry meridians are now the *affine* planes through $\Gamma_\eta(0),\Gamma_\eta(b/2)$ perpendicular to $V_\eta(0),V_\eta(b/2)$. Reflection of the angular frame ODE and of $\Gamma_\eta'=wV_\eta$ shows that their product is exactly the spatial sector isometry. Its rotational part has angle $2\pi/3$, so these planes meet along a line and their product is a pure rotation around that line. This proves both the full frame period and the full position period.

The original origin lies in the first plane since $v_\theta(0)=0$. Its distance to the second plane is less than $4\,10^{-8}$: on this half sector $|V_\eta-V|\le (b/2)10^{-8}$, $|\Gamma_\eta-\Gamma|\le w(b/2)^2 10^{-8}/2$, $w<2$, and $\Gamma(b/2)\cdot V(b/2)=0$. Choose the point $O_\eta$ on the intersection line nearest the original origin. The sine of the angle between the planes is $\sqrt3/2$, so $|O_\eta|<5\,10^{-8}$. Use this *same* center for the whole circle and set
$$
 \widehat v=\tfrac12|\Gamma_\eta-O_\eta|^2,\qquad
 \widehat v_\tau=w(\Gamma_\eta-O_\eta)\cdot U_\eta .
$$
These are even analytic functions of physical angle with period $b$. The corresponding angular first derivative is $w(\Gamma_\eta-O_\eta)\cdot V_\eta$. The three signed frame coordinates differ from the original coordinates by Euclidean norm less than $7\,10^{-7}$: bound the whole-period curve displacement by $4\,10^{-7}$, add $|O_\eta|$ and $2.70(2\pi)10^{-8}$. In particular the normal coordinate keeps its original negative sign; switching its sign on both inputs gives the positive square-root convention and exactly the same bound on $Z_m$. Differentiating the two scalar data in angle using the displayed frame equations shows that their angular and mixed orthonormal Hessians minus the metric entries are $\sigma_\eta Q_\eta/w,\ \sigma_\eta P_\eta/w$ with $\sigma_\eta=(\Gamma_\eta-O_\eta)\cdot N_{0,\eta}$. Thus the new physical curvature coordinates are exactly $\widehat d=1/Q_\eta$ and $\widehat c=-P_\eta/Q_\eta$.

Here are all the launch inequalities at equal physical angle. The real old data satisfy $d<1.976$, $|c|<.516$, $\max|s_i'|<2.569$, $.393<\sqrt k<.396$. Thus $|d'|<6.54$ and $|c'|<2.569$. With tildes for the corrected quantities,
$$
 \widetilde d=d/(1+\eta a_Ud),\qquad
 \widetilde d-d=-\eta a_Ud\widetilde d,\qquad
 \widetilde c-c=\eta(a_V-ca_U)\widetilde d .
$$
The last identity uses $c=-P/Q$. Since $|a_U'|,|a_V'|<6$, one has $\widetilde d<1.977$, $|\widetilde d'|<6.55$, $|\Delta d|<4\,10^{-8}$ and $|\Delta c|<3.1\,10^{-8}$. Differentiating the two differences gives $|(\Delta d)'|<5.0\,10^{-7}$ and $|(\Delta c)'|<3.5\,10^{-7}$: multiply out with the just stated bounds and $|a_U|,|a_V|\le1$. Therefore
$$
 E_m<5\,10^{-8},\qquad
 |\Delta d_m|<4\,10^{-8}<10^{-5}/.393,\qquad
 \max_i|\widetilde d\,\partial_\theta \widetilde s_i|<
 1.977(2.569001)<5.08,\qquad Z_m<7\,10^{-7}.
$$
These are estimates on one and the same consistent scalar input. Apply the [two-root physical open-data theorem](../notes/2026-12-10-e68bc6c3-R634-one-physical-zero-gauss-graph-between-the-two-actual-turns.md). Throughout the two actual halves it yields respectively $d>.188294,.191288$ and $\sqrt W>.78091,.78338$, with a two-sided analytic angular collar at each root. The true radial frame and position transport starts with the periodic data just constructed. Radial uniqueness preserves their exact angular and sector symmetries on the whole interval. Hence this is a single-valued spatial immersion on the entire material annulus. Self-intersection, exact prescribed *characteristic* rotation, remaining positive-cap matching and closed-family geometric gates have their own conditions.

[Actual launch slopes and frame](../notes/2026-12-10-e68bc6c3-R634-a-physical-zero-gauss-graph-from-the-middle-through-the-actual-northern-turn.md) · [Cauchy gate reduction](../notes/r508_physical_material_integral/r634_physical_cauchy_graph_gate.py) · [Full physical positive-disk receivers](R634-complete-threefold-positive-disks-for-the-nonlinear-middle-traces.md)
