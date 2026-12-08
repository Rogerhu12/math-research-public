# A complete positive cap with a parabolic boundary circle

Let $(D,g)$ be a smooth oriented Riemannian disk, with $K_g>0$ in its interior and $K_g=0$ allowed on the rim. Use the normal convention $dN=dF\,B$ on the locally convex side, with $B$ positive semidefinite. Choose the orientation of the target tangent planes so the positive interior Gauss map preserves orientation. Independent boundary data are the actual position, oriented exterior unit normal, and the tangent and second fundamental forms. A merely position-matched circle does not specify these data.

Suppose $N:D\to S^2$ is smooth, has positive determinant inside, extends with rank at least one at the rim, and pulls the oriented sphere area back to $K_g\,dA_g$. Let $e_1,e_2$ be any local oriented orthonormal source frame and let $I_N$ be the positive quarter-turn on $N^*TS^2$. Set $A=dN(e_1)$, $B_2=dN(e_2)$ and define an oriented tangent-plane isometry $U$ by
$$
 Ue_1=\frac{A-I_N B_2}{|A-I_N B_2|},\qquad Ue_2=I_NUe_1 .
$$
The denominator is the sum of the singular values of $dN$. The formula is the orientation-preserving polar factor and is independent of the chosen source frame. It stays regular at a nonzero rank-one parabolic rim. The endomorphism $S=U^{-1}dN$ is symmetric and positive semidefinite, definite in the interior. The complete principal-curvature bound on a realized cap is exactly $\|dN\|_g\le1/r$. Global normal separation of an assembled surface is a separate condition.

The tangent-plane-isometry-valued one-form $\omega(X)=UX$ has zero normal component of $d\omega$, by symmetry of $S$. Compare the two oriented tangent connections by writing $U^{-1}\nabla^{N^*TS^2}U=\nabla^g+\theta I_g$. Its curvature difference vanishes by the assumed equality of the two area forms, so $\theta=d\psi$ for a single-valued real function on the disk. The tangential part of $d\omega(e_1,e_2)$ is $-U(\theta(e_1)e_1+\theta(e_2)e_2)$. It follows that $\psi$ is constant if and only if $d\omega=0$. In that case $F(p)=F(p_0)+\int_{p_0}^p\omega$ defines an immersion of the whole disk with first form $g$, normal $N$ and shape operator $S$. Matching $\omega$ on the boundary and fixing one boundary position restores the entire boundary curve. The normal-direction first and second jets must also match the actual shoulder. Conversely any such positive cap provides this $N$ and constant $\psi$. Injectivity of $F$, a global tube and compatibility across both physical seams must still be checked. Immersions with rank zero in $dN$ at a rim point require a separate choice of limiting frame. The connection computation as stated uses smooth data; its forward reconstruction only needs a $C^1$ coframe with a continuous second jet of $F$.

For constant curvature one the positive Codazzi factor is also the local Gauss-map characterization of minimal Lagrangian maps between spherical metrics. The theorem for closed spherical cone surfaces concerns a different boundary problem. The commonly cited existence result for two strictly convex domains assumes a nonpositively curved ambient surface and does not prescribe this material boundary trace. [El Emam and Seppi, spherical cone metrics](https://jep.centre-mersenne.org/articles/10.5802/jep.190/) · [Brendle, domains of nonpositive constant curvature](https://arxiv.org/abs/0805.1897)

## An exact area-preserving variation in physical normal space

Let $W=I_N\nabla h$ on the target oriented sphere. Its Hamiltonian flow preserves the sphere area, so postcomposing $N$ with this flow preserves the entire signed Gauss-area equation. Take $h$ supported away from the true boundary normal curve to preserve the full hard jets there. In an orthonormal eigenframe for $\widehat S=USU^{-1}$ in the target, the instantaneous angular velocity of the polar factor in a parallel frame is
$$
 \dot\gamma=
 \frac{\widehat S:\nabla^2_{S^2}h}{\operatorname{tr}\widehat S}.
$$
Indeed the skew part of $\nabla W\,\widehat S$ has angular numerator $s_1h_{11}+s_2h_{22}$. The curvature of the sphere connection contributes $d(h\circ N)$ to the derivative of the connection difference. Up to a constant the material derivative of the connection potential is therefore
$$
 \dot\psi=
 \left(h+\frac{\widehat S:\nabla^2h}{\operatorname{tr}\widehat S}\right)\circ N .
$$
The coefficients give an elliptic operator in the positive interior and can degenerate at the parabolic rim. Ambient rotation Hamiltonians, the first sphere harmonics, give zero exactly. Matching a prescribed Gauss rim and its transverse derivative restricts the allowed boundary data for $h$. This derivative supplies no global surjectivity or a priori compactness statement.

For the standard outward target orientation take $v=a\cdot N$ with fixed unit axis $a$, and $h=h(v)$. The exact finite Hamiltonian action is the point-dependent rotation about $a$ through $\chi=-h'(v)$. If $\gamma$ is the continuous signed angle from the rigidly rotated old polar frame to the new polar frame, the change of connection potential is
$$
 \psi_{\rm new}-\psi_{\rm old}=\gamma+h(v)-v h'(v)
$$
up to a constant. During the twist the reference rotated frame has parallel angular velocity $\chi v$; the connection-curvature term integrates to $h(v)$. With the reversed target orientation, the physical rotation angle changes sign and angles in this identity are measured in the corresponding oriented frame. The normal map and polar factor must be recomputed at a finite step. The first-variation formula alone does not test global closure.

## One full metric and its signed boundary registration

At the saved end of the $.43$ genuine negative shoulder followed by its $.02$ decline, write $J_e$ and $j=J'_e$ for the circumference factor and its meridional derivative, and $R=P/(2\pi)$. In the positive disk let $t$ run from the pole $0$ to the rim $1$ in normalized meridional arclength, and take
$$
 c=1+Rj,\qquad f(t)=t-\tfrac23ct^3+\tfrac15ct^5,\qquad
 L=\frac{RJ_e}{1-7c/15},\qquad J=Lf(t)/R .
$$
Meridional distance from the rim toward the pole is $L(1-t)$. This gives $J=J_e$, $J'=j$, $K=0$ at the rim, regular unit polar circumference at the center, and
$$
 K(t)=\frac{4c(1-t^2)}{L^2(1-\tfrac23ct^2+\tfrac15ct^4)},\qquad
 \tau(t)=\frac{1+RJ'}{c}=2t^2-t^4 .
$$
Thus the complete Gauss measure is $2\pi c$ and the relative area enclosed from the pole is $\tau$. This is a different complete cap from the earlier metric with a fixed negative Enneper pole. The original rigid moving-panel seat is retained at the equator.

Let $\alpha$ denote oriented physical Gauss longitude at the rim, and let $w_b(\alpha)=1-N_y(\alpha)$. For a once-winding simple longitude trace the observed Gauss area fraction is $c_a=(2\pi)^{-1}\int w_b\,d\alpha$. Exact realized boundary jets require $c_a=c$ on the chosen sheet. In a trial chart express the material longitude as $u(\tau,\alpha)$, and impose $u_\alpha>0$ and
$$
 w(\tau,\alpha)=c_a\int_0^\tau u_\alpha(v,\alpha)\,dv,\qquad 0<w<2 .
$$
Then the actual map $N$ with longitude $\alpha$ and vertical component $1-w$ pulls spherical area back to $c_a\,d\tau\,du$. The rim value of $u$ is the original material angle. Its full $\tau$ integral is fixed by $\partial_\alpha\int_0^1u\,d\tau=w_b/c_a$. To match the parabolic shear $q=m/k$ one must also impose $u_l=-(q/J_e)/R$ at fixed physical longitude on the rim. The factor $\sqrt{1-\tau}=1-t^2$ gives this derivative despite $\tau_l=0$ at the rim. At the pole a pure angular gauge and regular Cartesian first jet are required. None of these trace conditions can be replaced by agreement of total area alone.

In the world orientation used by the upper cap, write $\gamma$ for the oriented angle of $Ue_1$ from the physical azimuthal unit vector and choose its continuous lift from the pole. With oriented longitude increasing as above, for $c_a=c$ the connection potential can also be recovered without spatial derivatives of $\gamma$,
$$
 \psi=\gamma-\gamma(0)+(c\tau-1)u+\alpha-c\int_0^\tau u(v,\alpha)\,dv .
$$
This follows from $d\psi=d\gamma+(1-w)d\alpha+(-1+c\tau)du$. When a finite boundary sample gives $c_a\ne c$, replacing $c$ by $c_a$ in this potential leaves the known connection defect $(c-c_a)\tau\,du$. The original intrinsic cap and its imposed rim curvature remain unchanged.

## Exact feasibility of the normal-area and boundary-trace conditions

On the known $.43$ shoulder, $p\le303$, $|m|\le.0516$, $|E_y|\le\int_0^{.43}.12l\,dl=.011094$, and $|V_v|\le .0144l^2 Z(l)$. Thus the turning of $V$ from the upward vertical is less than $.0144(303)(.43)^3/3<.116$. In particular $V_y>\cos(.116)$. The oriented horizontal Gauss longitude derivative has magnitude
$$
 \frac{J\,|kV_y-m E_y|}{|N_{\rm horizontal}|^2}>.00269
$$
where the denominator is nonzero by the frame-angle bounds on the same shoulder. The sign is the one inherited from the strictly convex waist. Continuity gives the same once-winding graph on sufficiently short true declining continuations to $K=0$ from the previously proved construction. This argument supplies no quantitative license for the specific numerical drop length $.02$.

The identity $c_a=c$ for the exact boundary also follows without an unknown cap. Write the actual angular unit tangent in the spherical azimuth frame along $N_b$. Its relative angle has winding zero, inherited from the waist through this collar. Integrating its connection around the true rim gives $\int(1-w_b)\,d\alpha=-2\pi Rj$, since the intrinsic angular unit frame has connection $-j\,ds$. This gives the claimed area equality.

There is a complete disk normal registration satisfying the area equation and both prescribed first-order normal traces for this class of edges. To see the positivity directly let $\beta$ be the material rim angle, $\alpha(\beta)$ its oriented normal longitude, $\bar u_\beta=\alpha_\beta w_b/c$, and $v=-Lq/(2RJ_e)$. Write
$$
 u=\alpha+a(\tau)(\beta-\alpha)+b(\tau)(\bar u-\alpha)+f(\tau)v,\qquad
 b=30\tau^2(1-\tau)^2 .
$$
Set $a=\tau^m-b/(m+1)$ and $f=(1-\tau)^{1/2}\tau^n-b\int_0^1(1-v)^{1/2}v^n\,dv$. The two zero integrals and $\int_0^1 b=1$ give precisely the required integrated boundary datum. At $\tau=1$ one has $u=\beta$. The square-root term gives $u_l=-q/(RJ_e)$ there. At the pole $u=\alpha+O(t^4)$ and the corresponding normal is regular in the material Cartesian polar chart. The base linear normal is isotropic in this particular choice.

Assume $\min w_b/c>7/15$, as holds on the genuine short collar by the displayed angle bounds. On each compact subinterval of $0\le\tau<1$, $u_\beta$ converges uniformly to $\alpha_\beta[1+b(w_b/c-1)]>0$ as $m,n$ grow, since $\max b=15/8$. In a fixed neighborhood of the rim the leading part is $(1-\tau^m)\alpha_\beta+\tau^m$ and the term $b\alpha_\beta(w_b/c-1)$ can be made smaller than half its uniform lower bound. The remaining corrections go uniformly to zero since $\sup(1-\tau)^{1/2}\tau^n=O(n^{-1/2})$ and $v_\beta$ is bounded. Some finite $m,n$ therefore give $u_\beta>0$ everywhere. The integrated height increases strictly from zero to $w_b<2$. This proves global feasibility of the normal-area registration with the actual first-order parabolic shear. It does not control the connection potential, which is the remaining cap equation. A cap satisfying that equation must still meet the second-order gluing and global physical tube requirements.

## One scalar equation on the whole Gauss disk

Where signed longitude is a valid chart, let $\mathcal U(\tau,\alpha)=\int_0^\tau u(v,\alpha)\,dv$ on the angular universal cover, with $\mathcal U-\tau\alpha$ periodic. Then $u=\mathcal U_\tau$, $w=c\,\mathcal U_\alpha$, and $\mathcal U_{\tau\alpha}>0$. The world polar angle $\gamma$ uses at most the two-jet of $\mathcal U$. Thus the exact residual to be made constant is the single function
$$
 \gamma-\gamma(0)+(c\tau-1)\mathcal U_\tau+\alpha-c\mathcal U .
$$
Keeping the two independent rim traces and their parabolic shear, and the regular Cartesian polar gauge, is essential. Interior perturbations $\mathcal U\mapsto\mathcal U+P$ of compact support retain the full area law whenever the new mixed derivative and height satisfy the strict chart inequalities. Infinitesimally the perturbation is the target Hamiltonian $cP(\tau(\alpha,w),\alpha)$ in canonical coordinates $d\alpha\wedge dw$. Indeed at fixed material $(\tau,u)$ one has $\delta\alpha=-P_\tau/u_\alpha$ and $\delta w=cP_\alpha+w_\alpha\delta\alpha$. This gives an elliptic scalar linearization in the positive interior via the operator above; it establishes no solvability for the prescribed rim data. Unlike a refinement of a finite normal chart alone, this equation tests the intrinsic metric on the entire cap without needing an inverse at the parabolic rim.

## Complete numerical evaluation at the previously registered rim

The native calculation recovered the archived final Cauchy data without recomputing its negative-curvature evolution. The normalized meridian length is $5.64059807$. The independent round control gives a maximal radius of the reconstructed pole cluster $6.28\times10^{-6}$, endpoint tangent discrepancy $9.6\times10^{-16}$, and interior measured Gram eigenvalues in $[.9999218,1.00000001]$. This includes the error of numerical radial integration and differentiation.

For the saved 2,048- and 4,096-point shoulder arrays, differentiating the literal stored normal longitude gives minima $-.140691$ and $-.065702$. Hence neither literal interpolated normal circle passed the chosen monotone longitude test. A separately identified reconstruction integrated the azimuth derivative obtained from the stored shape operator and tangent frame, normalized to one winding, retaining the stored vertical normal component. Its original mean winding on the fine input was $1.00042806$. It therefore represents an approximate, adjusted boundary trace; the two grids must not be treated as exact parametrizations of a single proved cap. On the fine grid the earlier independent spatial-jet discrepancy was $.034804$.

| Recorded shoulder nodes | Minimum $u_\beta$ | Relative normal-area calibration error | Maximum singular value of proposed $dN$ | Maximum scattered pole radius of the open primitive |
|---|---:|---:|---:|---:|
| 2,048 | .0146146 | $3.73\times10^{-6}$ | 140.74 | 11.1554 |
| 4,096 | .0145086 | $3.43\times10^{-6}$ | 275.37 | 11.2047 |

On the finer registration the Gauss-area identity after the explicit calibration has algebraic residual $1.27\times10^{-14}$, and the recovered rim frame still differs from the original world frame by $.09265$. Closing the pole by a single smooth radial cutoff gave Gram eigenvalues as small as $3.11\times10^{-7}$ and as large as $8.09\times10^{10}$ on the tested region. Thus this initial complete normal map does not supply a positive cap with the required physical boundary and metric. The exact reduction, boundary restrictions and necessary phase equation remain applicable to other registrations.

Source `bcf60f689785fbd644f4e5e4fe9d6fb885853f28`/`6864fa691bcb1ed5e3262a90c37a8480c5089e86`, trigger `0bf9c3bae7f7c1650efe5a6bf33d0fd1e8cd5524`, run `48116615956`, job `147655638341`, artifact `16191598503` (7,275,424 bytes, SHA-256 `b2556c780f40d21ee2896602edf67506c62317140e564232d9804fe441861cbd`). The archive holds the circle data used by each evaluated chart, its radial quadrature, world primitive and measured Gram spectra. The physical input was the original `16067485333` archive; no subsequent 35-step Green surface was substituted at the rim.

## Finite Hamiltonian changes of the two retained registrations

Run 48120005343, job 147667702703, applied twelve accepted area-preserving spherical Hamiltonian maps to each reconstructed boundary input. Each map was the exact rotation along latitudes around its own axis by the derivative of its one-variable Hamiltonian. Its support missed the hard rim. Centered phase norms use the full sampled disk with the source area weights.

| Angular samples | Phase RMS before and after | Peak centered phase before and after | Maximum Gauss singular value before and after | Final pole scatter | Final rim frame error |
| --- | --- | --- | --- | --- | --- |
| 2048 | 0.26468625 to 0.26465384 | 3.09655091 to 3.09659025 | 140.744925 | 11.15868 | 0.162722 |
| 4096 | 0.26434923 to 0.26431043 | 3.09747403 to 3.09754737 | 275.369096 | 11.20980 | 0.0926474 |

The RMS of the excess of the Gauss singular value over $1/0.941$ decreased from 1.302349 to 1.301411 on the first input and from 1.542629 to 1.540690 on the second. The peak and the direct period/primitive check leave substantial closing errors. The two corrected rim registrations have separate sampled normal areas. The discrepancy against the original radial curvature measure is 3.72818 ppm and 3.43225 ppm, respectively. These runs do not certify the exact parabolic Cauchy rim or a closed positive cap. Source `d8fcda42f558f7ff98a3e4282d62d4b02ac87804`, trigger `0c5e9327b3888c3dc74bbc3c673dc0432f204bcb`, artifact 16195600516, 22199594 bytes, SHA256 `89444ef119de9c98ccb07a18cecd3393b5d1ad1e9fedaeb071d4aa1e792fbb1d`.

## A direct generating map that preserves the parabolic endpoint shear

Write $u$ for material longitude, $\tau$ for normalized source Gauss area, and $\alpha,w=1-N_y$ for target longitude and height. Let $c_a$ be the actual normalized area of the chosen star-shaped normal domain, $\gamma'(\alpha)=w_b(\alpha)/c_a$, and $\eta(u)=\gamma(\alpha_b(u))$. These constructions require positive longitude derivatives. With an intermediate pair $(P,U)$, set
$$
 S(u,P)=uP+k(P)(\eta(u)-u)+h(P)s(u),\qquad
 {\cal V}(P,\alpha)=P\alpha+v(P)(\gamma(\alpha)-\alpha),
$$
and solve $\tau=S_u,\ U=S_P={\cal V}_P,\ w=c_a{\cal V}_\alpha$. On a lift the increments of the periodic terms agree after one turn. When $S_{uP},{\cal V}_{P\alpha}>0$ and the radial endpoints match, both scalar inverses exist on the whole cylinder. Subtracting the differentials gives the exact identity
$$
 \tau\,du-(w/c_a)\,d\alpha=d(S-{\cal V}) .
$$
Consequently the complete connection phase is $\gamma_{\rm frame}-u+\alpha+c_a(S-{\cal V})$ in the area-calibrated metric. An unmodified proposed $g$ still requires $c_a=c$. The trial uses $k=(P-1)P^m,\ h=-\frac23(1-P)^{3/2}P^n,\ v=P\chi(P)$, where $\chi$ rises smoothly from zero to one in the interior. The identity $\sqrt{1-\tau}=(1-t)(1+t)$ makes the shear regular in the radial physical coordinate $t$ at the parabolic boundary. There $1-\tau=\eta'(u)(1-P)+O((1-P)^{3/2})$. Setting $s(u)=\frac12\eta'(u)^{3/2}Lq/(RJ_e)$ realizes the incoming first-order angular shear. It does not prescribe the missing spatial primitive or enforce the full curvature bounds.

Two sampled direct trials used the same two distinct circle reconstructions as the preceding section. The first interpolated a previously integrated primitive. Twice differentiating this interpolant in very small Gauss-angle cells produced substantial frame errors. The second fixed the interpolation at its source. A periodic quintic Hermite normal height matches the stored values and first two material derivatives in the Gauss-angle chart before its exact integral defines $\gamma$. The same selected exponent $m=21$ was retained. At the fine-grid nodes the height and first-material-derivative discrepancies are at most $2.3\cdot10^{-16}$ and $5.3\cdot10^{-13}$.

| Actual angular nodes | Whole phase RMS and peak | Largest singular value and radial location | Maximum pole scatter | Maximum rim frame error |
| --- | --- | --- | --- | --- |
| 2048 | .4550391, 3.0056854 | 23.86888 at .95834 | 3.45881 | .162235 |
| 4096 | .4542252, 3.0306947 | 32.73175 at .95122 | 3.50115 | .092835 |

The independent round control on 2048 angles returns phase peak below $6.7\cdot10^{-13}$ and frame error below $1.9\cdot10^{-15}$. Integrating the corrected trace removes the additional interpolation error, while the earlier hard shoulder and area reconstruction errors persist. The concentrated distortion in these whole disk maps is far above the prescribed inverse radius. No control-independent obstruction follows.

First trials: source `de3ceb7fec2b84abd571d39deac24d8f4546f111`, trigger `e23b760aac48e4e49d8f308b0087db2776f56e2f`, run 48121770061, job 147673979958, artifact 16196185837 (4698179 bytes, SHA256 `d6d510098768cf44af55c52e72abc29018e142a51ba26108073c518c9a5bea79`). Corrected direct trials: source `8c826d751716231f3037ec1069a0dc30747bfc1d`, trigger `a44920201f616bbf42f9b14ef098a75cdb9bc994`, run 48122432083, job 147676348512, artifact 16196490456 (4869643 bytes, SHA256 `984d6683a3bb9be4680302f4a770199dbca36739fc5944219938a4cd9efadfc8`).
