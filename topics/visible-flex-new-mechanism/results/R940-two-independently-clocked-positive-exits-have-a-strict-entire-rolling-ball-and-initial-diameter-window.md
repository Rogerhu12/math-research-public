# Two independently clocked positive exits in one physical window

Use the complete upper disk with $C=.20,d=.17,c(0)=2,P_b=2.05$, upper outward normal $-N$, and exterior rotation axis through $o=(0,1.8,-.2)$. The second disk is a nonrotational constant-mean-curvature disk with intrinsic arclength $0\le s\le .75$ and angular coordinate $u$ of period $2\pi$. Let $C=-1.05$, $c(0)=.35$, $P(0)=0$, $P'(0)=1$. The radial dynamics and the shape operator in the positive native frame $(T,E,N)$ are
$$
 P''=-P(C^2-c^2),\qquad c'=2c(1-P')/P,\qquad
 S=\begin{pmatrix}C-c\cos2u&c\sin2u\\c\sin2u&C+c\cos2u\end{pmatrix}.
$$
They give a regular polar immersion with $g=ds^2+P^2du^2$. In particular the trace-free polar tensor at the pole is the expression of a constant traceless Cartesian tensor. The compatible polar equations give $X_s=T$, $T_s=S_{11}N$, $E_s=S_{12}N$, $N_s=-S_{11}T-S_{12}E$. The six material traces in order are $X,T,PE,S_{11}N,P'E+PS_{12}N,-PP'T+P^2S_{22}N$.

Take the exact proper rotation $Q$ given by unit-normalizing the integer quaternion $(5363966,-8437649,-113545,-145128)$ in scalar-first convention, and $t=(7601,2170633,-1171403)/10^6$. The full family has receiver
$$
 o+R_z(-\tau)\big[t+QX(s,u+\gamma\tau)-o\big],\qquad
 N_{\rm out}=R_z(-\tau)QN(s,u+\gamma\tau).
$$
The real constant $\gamma$ is free; its value can differ from the material phase on the upper component. Each complete image depends on the common exterior rotation alone, so all two-component geometric prices apply to every phase in $[0,\pi/4]$. The joining annulus would meet the lower disk with its radial parameter running in the opposite direction. [Upper disk and its complete self-ball certificate](R940-a-sideways-stationary-polar-cap-meets-a-large-positive-exit-disk-without-the-short-changing-orbit-of-the-earlier-disk.md)

### Whole receiver

Directed integration gives $P(.75)\in[.684285,.684704]$, $P'(.75)\in[.747094,.747834]$, $c(.75)\in[.460874,.462198]$, and throughout the disk $K>.888873$ and $|S|<B=1.5121981$. Here $P'>0$ and $c$ increases. The northern component of every native normal exceeds $\cos(.75B)>.41$. The normal map has positive Jacobian. On the rim its signed spherical geodesic curvature, up to a strictly positive factor, is
$$
 P'(m^2+k^2)+m k_u-k m_u
 =P'(C^2+c^2+2Cc z)-2c(Cz+c),\quad
 m=c\sin2u,\ k=C+c\cos2u,\ z=\cos2u .
$$
Its affine slope is $2Cc(P'-1)>0$. The lower endpoint gives $P'(C-c)^2+2c(C-c)>.307565$. Under gnomonic projection the normal disk is a planar local diffeomorphism on the whole disk. The projected boundary has positive curvature, since gnomonic projection preserves geodesic lines and orientation. Its rotation number is one: an oriented local diffeomorphism on a disk carries the boundary tangent to a field of the same winding, as its derivative extends into the disk in $\mathrm{GL}^+(2)$. A closed regular plane curve with positive curvature and turning number one bounds a strictly convex disk. The degree of the projected normal map on its interior is one and on its exterior zero, so the normal map is a diffeomorphism onto a geodesically convex spherical disk.

In Gauss coordinates $n$ define the support $h(n)=X(n)\cdot n$. Its curvature-radius tensor is $\nabla^2h+hI=-S^{-1}\succeq B^{-1}I$. For $0<r\le .375$, fix one normal $m$ and follow the shortest spherical geodesic $\omega$ from $m$ to any $n$ in the disk. Its length is less than $\pi$. The function
$$
 f=h(\omega)-r-(X(m)-rm)\cdot\omega
$$
starts with zero value and derivative and satisfies $f''+f\ge B^{-1}-r>0$. Sine-kernel integration gives $f\ge0$. Thus the entire collection of radius-$r$ balls centered at $X(m)-rm$ lies in the inner halfspace at each $X(n)$; an outward ball at $X(n)+rn$ consequently avoids them all. Taking $r=0$ gives support of the original disk. These inequalities give point-to-center and opposite-center separation for every pair. Ordinary reach of the trimmed disk also follows from the chord/arclength characterization: its rim is strictly intrinsically convex because $P'>0$. A minimizing geodesic between two points, apart from possible endpoints, lies in its interior. It has length at most $2(.75)$ by the pole, which is below $\pi/B$. Schur comparison then gives the required arcsine inequality for every chord below $2/B$.

### Cross-prices and reproducible fields

The threshold checks at $r=.375$ cover the complete upper and lower disks. The smallest bare cross-distance exceeds $1.18$. Each of the four point-to-signed-center distances exceeds $r+.04$, and each of the two opposite-center distances exceeds $2r+.04$. The greatest distance between upper and lower inward centers, plus $2r$, is below $3.70$. The upper-only bound is $3.523778$, and the lower-only bound is $2(.75)+4r=3$. Hence the entire initial convex hull of both disks' inward balls has diameter below $3.70$. Every upper/lower pair also satisfies $\max_{\sigma,\eta=\pm1}|X-Y+r(\sigma N_X+\eta N_Y)|>4r+.04$, the necessary two-end support test. It is a test of the hard data; it does not construct the connecting annulus.

The original upper enclosures came from run **47750499099**. For the lower component the enclosure uses 1,200 radial steps of size $1/1600$ and 512 angular nodes. With $J=1-P'$, $P\le s$, $P\ge s-C^2s^3/6$, $J\le C^2s^2/2$ control the removable polar equation $c'=2cJ/P$. A rounded skew-frame integration with outward local errors bounds the nominal end-node position error by $.000704$ and frame error by $.000906$. The integer sphere prices additionally pay the half-cell radial and angular displacements. All three jobs in run **47759105717** completed with zero unresolved cells. The entire lower enclosure is in artifact **16032543502**, 1,412,389 bytes, SHA256 **b2f38cde0ef03e6fdc7ea404950046d5a28a91280567a5e7640eaf0341294b30**. Native six traces are in run **47757582066**, artifact **16032992323**, 3,155,126 bytes, SHA256 **7225c73e22da07167b6270d49f615e3c07d6020ba832d7ebb8715ecfbbe9ad5c**. Its native table has 49 radial by 256 angular samples. Apply the exact quaternion above to its native arrays for the rigorous pose. [Directed source](../scripts/r940_certify_the_whole_second_positive_cap_and_all_independent_shared_phase_prices_against_the_complete_first_disk.py) · [Physical six traces](../scripts/r940_place_a_second_nonrotational_positive_disk_with_an_independent_material_clock_against_the_certified_eccentric_outlet.py)

The upper disk may include the existing nonradial positive-to-flat transition of width $5\cdot10^{-9}$ and a further true developable width $.0005$. In the proof there take $r_1=.371$. When the original upper feet have separation at least $.54$, the opposite-ball center margin from shrinking $.375$ to $.371$ exceeds $\sqrt{.742^2+(1-.371/.375)\,.54^2}-.742>.00209$. The combined displacement of two centers is below $.00195$. When separation is smaller, the same intrinsic shortest-path and local boundary estimates apply, with $r_1=.371$; the rim speed and curvature bound used in the squared short-edge estimate still has strict slack at this radius. The enlarged cross-prices lose less than $.001$ and the enlarged inward-ball diameter stays below $3.70195<10r_1$. The eight original marked points and their RMS lower bound remain unchanged. This gives a complete pair of prescribed moving pieces with a genuine nonradial shoulder available for a full common-metric completion. [Positive-to-flat transition and edge prices](R940-the-eccentric-positive-exit-admits-an-entire-nonradial-common-metric-shoulder-and-an-arbitrarily-long-regular-developable-annulus.md)
