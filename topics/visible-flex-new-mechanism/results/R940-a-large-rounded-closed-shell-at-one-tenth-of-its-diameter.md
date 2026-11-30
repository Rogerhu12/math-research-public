# R940. A large rounded closed shell for the one-tenth-diameter reach threshold

The entire family below has reach at least $67/200$, diameter at phase zero below $331/100$, and a fixed material witness whose displacement relative to the opposite image exceeds $109/100$. The construction specifies a single rotational metric on the free annuli and its exact continuation over the two hard openings and the stationary caps. An isometric free annulus with these two marked openings is still required. All terminating decimals in the construction denote rationals.

## A convex reference with a positive radius of rolling

In a horizontal plane use $e=(\cos\theta,\sin\theta)$, $t=e'$, and
$$
 v(\theta)=\tfrac12\cos(2\theta)+\tfrac14(\cos(3\theta)+\sin(3\theta)),
 \quad q(\theta)=.55\cos\theta+v(\theta)/80 .
$$
Between heights $-.20$ and $+.20$ take the cylinder whose planar support is $.99+q$. On the upper shoulder let $P^6+u^6=1,\ 0\le u\le1$, and set
$$
 z=.20+.615u,\qquad h=.35+.64P+q(\theta)A(P),\qquad
 A(0)=0,\quad A'(P)=\tfrac{33}{31}
 [1-(1-P)^{32}-32P(1-P)^{31}].
$$
Use the spatial point $(he+h_\theta t,z)$. At $P=0$ attach the planar disk of radius $.35$; reflect the upper half in the plane $z=0$. The endpoint height is $.815$. Both $P$ and $u$ have a regular common parameter, for example $P=(1-t)/d,\ u=t/d,\ d=((1-t)^6+t^6)^{1/6}$.

The bracket $V(P)=31 A'(P)/33$ increases from zero to one and has integral $31/33$, so $A(1)=1$. Its integral expression
$$
 V(P)=32\cdot31\int_0^P x(1-x)^{30}\,dx
$$
implies $PV'(P)/2\le V(P)$. For $0<u<1$, $P_u<0,\ P_{uu}<0,\ -P_u^2/P_{uu}=Pu^6/5$. Consequently $0\le A'-(Pu^6/5)A''\le 33/31$. Both $.64+q A'$ and $.64+q(A'-(Pu^6/5)A'')$ are positive, since $|q|<.563$ and $.563(33/31)<.64$. This proves $h_z\le0,\ h_{zz}\le0$. Each horizontal section is strictly convex since $h+h_{\theta\theta}\ge.35-|v+v''|/80>0$. Its planar support description and concavity in height express the entire solid as the intersection of the convex sets $x\cdot e\le h(z,\theta)$ and the two height half-spaces. Its horizontal projection is the central section, of diameter at most $1.98+1/80<1.993$, by the opposite supporting lines.

At the waist $P-1=O(u^6)$; at the terminal disk $1-u=O(P^6)$. Near the disk the positive radial projection gives a graph in its horizontal tangent plane; the varying angle in the $O(P^3)$ terms of $A$ does not lower the order of its height contact. Differentiating the smooth one-sided formulas in these respective coordinates gives a $C^{4,1}$ surface across both joins. Extend it outward by the closed ball of radius $r_0=.36$. At every new boundary point the old foot supplies an interior tangent $r_0$-ball and its supporting plane supplies the exterior ball. Thus the full new boundary has reach at least $r_0$. The parallel map $X_0=X_b+r_0 n_b$ is regular, with unchanged Gauss normal and principal curvature magnitudes at most $1/r_0$. Its diameter is at most $\sqrt{1.993^2+1.63^2}+.72$. The hard waist support is now $1.35+q$, the hard terminal radius is still $.35$, and the two horizontal end planes are $z=\pm47/40$.

For the material coordinates on the cylinder use its marked arclength $\phi$, normalized to $2\pi$ and anchored at $\theta=0$; the positive speed is $(1.35+(v+v'')/80)/1.35$. On the shoulder interpolate the lifted normal angle from this inverse $\theta_0(\phi)$ to $\phi$ using the fixed cutoff $S_5(2u-1/2)$, equal to zero through $u=1/4$ and one from $u=3/4$. This interpolation has positive angular derivative. Near the terminal rim a completely specified $C^2$ surface chart can use signed $P$ and $\phi$ on both sides. Continue the planar disk with radius $.35+.64P$ for $P<0$. The $qA(P)$ and $q' A(P)$ terms vanish through order two; the normal offset has horizontal component $O(P^5)$. The same two jets therefore glue to the planar disk in this material chart.

## Two hard ports, a shallow stationary cap and a nonconvex latitude

On $.07<|z|<.17$ put $\chi=(1-((|z|-.12)/.05)^2)_+^4$. On this band make the horizontal homothety of ratio $1-10^{-6}\chi$ about $(.55,0)$, leaving $z$ fixed. Outside it continue by the identity. At its central latitude the vertical second derivative has positive outward normal component, since $-\chi''>0$ there and the center lies strictly inside the horizontal section. The angular second derivative has negative outward normal component and the mixed normal component vanishes. Thus the physical Gaussian curvature is strictly negative on the entire latitude; this surface does not have an everywhere convex completion by simply filling the marked disks flat.

For $x>0$ take $\alpha(x)=-.001S_5((x-.31)/.22)$, where $S_5$ is the clipped $10t^3-15t^4+6t^5$. For $x<0$ use $+.00075S_5((-x-.31)/.22)$. Write $C(x)=\int_0^x(\cos\alpha-1)$, $G(x)=\int_0^x\sin\alpha$. Apply the ambient displacement
$$
  S_5((|z|-.25)/.60)\,(C(x),0,\operatorname{sgn}(z)\,G(x)).
$$
On the whole terminal disk this is a generalized cylindrical isometry of the original planar sheet. It is the identity on the open $|x|<.31$ strip. In each terminal disk $\rho\le.305$ insert the common stationary relief of height $1/1024$, radius $23/200$ and center $(3/20,0)$, with the four original distinct Hölder marks, as in the shared R935 shallow-cap source. More explicitly the relief is
$$
 (1/1024)[1-((x-.15)^2+y^2)/.115^2]_+^4(1+(x-.15)/(.46)).
$$
Use the indicated upper/lower signs for outward height, and keep the source's four marked circles at their original positions. There is a positive-width common planar ring, since every relief and microscopic mark has support in $\rho<.27$.

At phase $\beta$ on each moving annulus take its physical upper or reflected lower surface $Q_{-\beta}X(t,\phi+\beta)$; $Q$ rotates about the vertical axis. Keep both central relief disks fixed pointwise. The open planar polar ring joins these by exact equality of the charts through second order, at every phase. The family is continuous in $C^2$. The two marked ports themselves are nonambient. The arclength shift on the waist has no continuous ambient rotational generator because the support has both the second and third harmonics. On the folded terminal annulus the planar open part would force that generator to be the vertical-axis rotation; away from the planar strip its vertical velocity under the material rotation is $-y\sin\alpha(x)$, nonzero at suitable points with $.31<|x|<.35$.

## Direct bounds at every phase

Compare each phase with the corresponding rotated convex parallel body. The stationary cap is compared in fixed planar coordinates on its disk, which agree at the seam with the moving chart. The following differential bounds refer to displacement in ambient Euclidean coordinates on the free part. For the high fold $|x|<2$, $|(C,G)|\le.002$, $|(C',G')|\le.001$, and $|(C'',G'')|\le .001(15/8)/.22<.009$. The cutoff's first and second derivative bounds are $(15/8)/.60$ and $6/.60^2$. Thus the displacement has derivative norm $<.008$ and its second derivative on unit directions has norm $<.049$. The waist perturbation is disjoint. Its horizontal radius about its center is $<1.40$ using the stated support and its angular derivative. From $|\chi'|\le8/.05,\ |\chi''|\le56/.05^2$, its displacement has first derivative $<.001$ and second derivative $<.032$.

For an ambient map $I+B$ on a surface with all unsigned normal curvatures at most $1/.36$, use an original unit-speed geodesic. Its new normal acceleration divided by the squared speed is at most $((1+\|dB\|)/.36+\|d^2B\|)/(1-\|dB\|)^2$. This is $<2.91$ for both perturbations. The two relief disks are flat at reference. Their actual slope is $<.05$, and their Hessian norm is $<.82$ including the microscopic marks, by the explicit shallow-cap bounds (or by differentiating the displayed radial polynomial). Thus on the whole material sphere at every phase the position error is $<.003$, the upper length ratio is $<1.01$, and the maximum unsigned normal curvature is $<2.91$.

Apply R919 §1 with $r=.335,\ \tau_0=.36,\ e=.003,\ L=1.01,\ K=2.91$. Here $rK<1$, $r+e<.36$, $(r+e)/.36<\sin(5\pi/12)$, and $2L(.36)(5\pi/12)<\pi/K$. This proves embeddedness and reach at least $.335$ for the **complete** sphere at every phase. The actual diameter at phase zero is
$$
 D\le\sqrt{1.993^2+1.63^2}+.72+.006<3.31.
$$
Hence the reach exceeds $.1D$. At the marked positive $x$ waist support point $z=0$, the opposite phase of the entire convex reference lies behind the vertical plane with $x$-coordinate $1.35+q(\pi)$. The actual support point stays fixed in the initial phase. The opposite-phase displacement costs $<.003$, giving held separation at least $q(0)-q(\pi)-.003>1.09>.30D$. The two pointwise stationary disks contain $(0,.1,\pm47/40)$, so their union has diameter at least $47/20>.2D$. The four distinct optimal transverse Hölder exponents along four Euclidean circles identify the same four noncoplanar centers under any rigid congruence, as in the R937 four-mark argument. Away from the four circles the surface is locally $C^{2,1}$; on each such circle the new relief is zero. A rigid congruence between phase zero and $\pi$ would fix each center and hence be the identity, contradicting the waist support separation. Compactness of possible minimizing rigid motions gives strictly positive rigid-registration distance.

## A separate frozen metric and the remaining spatial equation

For the core use the pullback of the **centered** surface of revolution with meridian generated by the same $P^6+u^6=1$ but radius $.35+.64P$ and axial coordinate $.20+1.05u$, followed by its outward $.36$ parallel. At a physical shoulder label $u$, evaluate this auxiliary meridian at $\widetilde u=u[k+(1-k)S_5(2u-1/2)]$, $k=.615/1.05$, and $\widetilde P^6+\widetilde u^6=1$. This is strictly increasing. Near the waist it matches the actual axial coordinate exactly and both radial deviations from the cylinder are $O(u^6)$; near the disk it is the identity. This fixes the same material seams through two derivatives, including at the incoming cylinder where the auxiliary shoulder has a different total height. Its metric is $m(t)^2dt^2+D_g(t)^2d\phi^2$ with $m$ its full parallel meridian speed and $D_g$ its parallel radius. On the cylindrical part use the round radius $1.35(1-10^{-6}\chi(z))$ and the axial coordinate $z$, with its induced metric. On the upper flat wing the metric is exactly planar polar, and on each stationary disk use its actual fixed graph metric. Reflection supplies the lower sphere. The metric is fixed before all spatial steps. Its exact protected initial waist agrees in the arclength registration above; the entire flat wing agrees because the cylindrical fold preserves its planar metric. The graph metric of the caps agrees on a planar open overlap. Heights of the auxiliary revolution model do not enter the metric on the flat disk.

The auxiliary metric has strictly negative curvature at the middle of the perturbed waist latitude, since $D_g'=0$, $D_g''>0$ in the axial coordinate there. Away from this perturbation its reference meridian lies on a convex parallel surface of radius $.36$. In particular the high shoulder has an actual auxiliary realization with vertical normal at the terminal rim and true rolling radius $.36$. A closed-latitude obstruction based solely on that metric, an *upper* bound for the tilt of the terminal normal, and a required radius $\le.335$ cannot contradict this auxiliary example. Its circular waist and unbent terminal data differ in Cartesian space from the two prescribed hard ports. The constructed moving seed is not established isometric to this metric. The three Gram equations on the complete free annuli, verification with the metric held fixed under refinement, and preservation of the demonstrated reach and displacement after any spatial update are still required.
