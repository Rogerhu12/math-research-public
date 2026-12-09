# Rolling an open cap on both sides in one material chart

Let $F:U\longrightarrow\mathbb R^3$ be a regular $C^2$ immersion on a convex planar material chart, including a one-sided chart at a boundary. Choose its unit normal $N$ continuously on the chart. The following finite tests certify every distinct pair whose material segment stays in the prescribed cell. They require no extension across the boundary. A common regular $C^2$ coordinate suffices across a patch seam.

For endpoints $p,q$, write $v=q-p$, $x_t=p+tv$, $E_t=DF(x_t)$, $B_t=DN(x_t)$, and $d=F(q)-F(p)=\bar E v$, where the bar denotes the average for $0\le t\le1$. Also $N(q)-N(p)=\bar B v$. Since $N(x_t)\cdot E_tv=0$, the fundamental theorem on the segment gives
$$
 d\cdot N(p)=-\int_{0<s<t<1}(B_sv)\cdot(E_tv)\,ds\,dt,\quad
 d\cdot N(q)=\int_{0<s<t<1}(B_tv)\cdot(E_sv)\,ds\,dt .
$$
The two triangles have equal area. The sum of the two normal terms is the integral of the antisymmetrized integrand $(E_sv)\cdot B_tv-(E_tv)\cdot B_sv$ on the same triangle.

Let $S(A)=(A+A^T)/2$. A sufficient interval test for the two ordinary signs at both feet is
$$
 \bar E^T\bar E\ \pm r S(E_t^TB_s)\succeq0
$$
for all $s,t$, including their exchange. For the two opposite open radius-$r$ balls it is sufficient to have
$$
 \bar E^T\bar E-r^2\bar B^T\bar B
 \ \pm r S(E_s^TB_t-E_t^TB_s)\succeq0 .
$$
Indeed integration against $2\,ds\,dt$ on the triangle, with $v$ on both sides of the matrices, gives the ordinary inequalities $|d|^2\ge2r|d\cdot N(p)|,2r|d\cdot N(q)|$. The second test gives $|d|^2-r^2|N(p)-N(q)|^2\ge2r|d\cdot(N(p)+N(q))|$. Expanding both squared distances of the opposite centers gives the claimed separation by $2r$.

Every interior or one-sided regular point with $r\|S_F\|_{op}<1$ has an open material neighborhood on which both interval tests succeed. At a point the ordinary limiting matrices are $G\pm r\,II$ up to the normal sign. The opposite limiting matrix is $G-r^2 III$ and the antisymmetric difference vanishes. These matrices are positive definite by the strict focal bound. All entries are continuous. One may therefore enclose $E$ and $B$ independently over a small rectangular hull and even allow their occurrences to vary separately. This works with a fixed invertible material basis chosen separately for each tested box. The normal derivative is obtained from the first and second derivatives only, by $DN=-DF\,G^{-1}II$ with the corresponding orientation convention. The flat regular pole uses ordinary Cartesian disk coordinates.

## Interior first-contact reduction

Let the entire compact material disk be an embedded $C^2$ cap with a continuous normal and strict focal margin throughout for $r$. The same argument proves a uniform neighborhood of the diagonal free of ordinary or opposite-ball violations for every radius $0<t\le r$. Use finitely many convex material neighborhoods and the limiting matrices uniformly in $t$; the least limiting focal eigenvalue over the compact product is positive. Compactness and embedding bound $|F(q)-F(p)|$ below away from the diagonal. Hence a first contact which would lead to any violation occurs at positive $t$ and at distinct feet. Pairs already touching at the final radius satisfy the closed inequalities.

In an interior first ordinary contact, the radius-$t$ center at $p$ is at distance $t$ from $F(q)$. The squared distance to the center is stationary in both variables. Its derivative in $p$ has the invertible tangential factor $I\pm t S_F$, so the joining vector is normal at $p$. The derivative in $q$ makes it normal at $q$. It follows that $d$ is normal to both tangent spaces. At an opposite-ball contact the two centers are $2t$ apart. Both tangential derivatives have invertible focal factors. The center difference is nonzero and normal to both planes, hence $N(p)$ and $N(q)$ are parallel and $d$ is also normal to both planes. The possibility $d=0$ has already been excluded by embedding. For a first contact at a boundary foot, these two full-plane stationarity conditions need not hold. Such pairs must receive their own boundary or direct distance test.

Consequently, after proving embedding, a cap can be certified by the direct ordinary and opposite-ball inequalities for all pairs with at least one boundary foot and all distinct interior chords normal to both tangent spaces. For a specified pair the tests at $r$ imply all earlier radii. Ordinary clearance is affine after the constant $|d|^2$ term, and the smaller of the opposite clearances is $|d|^2-2t|d\cdot(N(p)+N(q))|-t^2|N(p)-N(q)|^2$. A stationary pair touching sooner and then failing therefore cannot escape detection. The assertion concerns this cap, its boundary and the selected orientation. Mixed feet with a different attached surface require their own check.

The canonical soft cap in the [physical return](./R940-a-finite-physical-cap-update-can-bound-both-relative-gram-eigenvalues-on-its-fixed-curvature-target.md) has the required strict focal bound on every material cell. Its two-jet proof, the already separated cross-reflection contacts, and this algebraic reduction are distinct from a completed same-side rolling or embedding certificate. The fixed-radius negative shoulder remains separate.


## Global embedding and the complete interior first-contact test on the canonical soft disk

Run 48309692909 applied the new stationary-chord predicate to all 8,256 unordered initial pairs of parameter rectangles, including an exact planar region with twelve radial bands. Across its four jobs, 60,672 parameter-pair rectangles were visited. Direct rolling inequalities finished 2,012, interval tangents or nonparallel normals excluded 26,764 potential stationary pairs of distinct world points, the segment-mean tangential bilinear form certified 5,702 compact convex neighborhoods, and 136 pairs lay in the actual planar disk. No material rectangle remained. The jobs were 148323255227, 148323255563, 148323255294 and 148323255674. The respective artifacts are 16286837696, 16286348379, 16287262731 and 16286373176. Source b726de44 and trigger 3f292ade fix the inputs.

For the segment tests, enclose the two columns of $DF$ over the entire convex material hull, allowing the periodic angular lift to cross its seam. After one constant invertible change of material basis, check that $S(E_p^T\bar E)$ is positive definite for all independent choices within the enclosure. Then $v^TE_p^Td>0$ whenever $v\ne0$: the feet are distinct in space and their chord cannot be normal at $p$. A direct rolling success also includes $|d|^2>0$ for distinct feet. A test using the tangents or the cross product of the normals first establishes nonzero world separation. Polar duplicates are identified in the regular planar disk. These facts prove global injectivity. Compactness and regularity give an embedding. With the already continuous strict focal bound, every possible interior first contact that could violate any prescribed sign is excluded. Boundary-to-surface first contacts remain a separate three-dimensional problem. The signs of the vertical unit normal enclosures extend from $-1$ to $0.734399$ in the printed rounded report, so the proof uses the material disk itself rather than presupposing that it is a horizontal graph.


The boundary-only search in run 48310472630 covered the full entrance Fourier circle against the entire disk and separately against itself. It certified 5,658 direct rolling boxes and excluded 34,842 boundary stationary-contact boxes. It retained 39,276 elementary material pairs in artifacts 16287203480, 16288945699, 16288127537 and 16288750833. Every verified interior and cross-reflection result stands independently. The retained test uses signed local Taylor data on the actual Fourier circle and compares two formulas for $DN$: the differentiated unit cross product and the Weingarten formula with the true reciprocal tangent basis. For an interior second foot, $E_q^T(d\pm tN_p)=E_q^T(\bar E\mp t\bar B)v$. Positive definiteness of the symmetric part for both $t=r$ endpoints also excludes the associated interior-foot stationary conditions for the full interval $0\le t\le r$.

### Signed Fourier continuation of the actual boundary pairs

Run [48311646483](https://github.com/Rogerhu12/math-research-public/actions/runs/48311646483) read exactly the 39276 unresolved base-sector addresses of the preceding boundary proof. It used the stored Fourier boundary traces, signed Hermite differences and the projected second fundamental form to tighten the normal derivatives. The four groups began with 7549, 12126, 12276 and 7325 base addresses. The resulting numbers of retained dyadic pairs are 6270, 0, 22 and 6262. The exact 12554 addresses are in artifacts 16291265390, 16291530286, 16291210449 and 16289351086. These are boundary-to-disk pairs on the original canonical surface. The certified focal matrices, embedding and absence of an interior first collision continue to hold on that same surface. A complete one-sided boundary contact exclusion is still required.

### Oriented contact vectors for an actual boundary foot

Let $d=F(q)-F(p)$, where $p$ is on the boundary and $q$ is interior. Write $n,m$ for their unit normals and $s=\pm1$. At a first ordinary contact with centre $F(p)+s t n$, the centre-to-foot vector is $\pm t m$, so $d=t(sn\pm m)$. If the ordinary centre is $F(q)+s t m$, stationarity of the centre gives $d=-2s t m$ by the already certified embedding. At an opposite-sphere contact, the two centre separation vectors are parallel to $m$ by interior stationarity and have length $2t$. Thus $d=t(sn+km)$ with $k=-s$ or $3s$. For every case containing $sn$, stationarity along the first boundary requires $m\cdot(E_{p,u}+s t N_{p,u})=0$. The ordinary contact centred at $q$ instead requires $m\cdot E_{p,u}=0$. Strict focal regularity makes the two interior parallel tangent maps invertible at every $0\le t\le r$. Each equation is necessary for its own contact type. All of them are tested on the same candidate radius, including $|d|^2=t^2|sn+km|^2$. For a boundary-to-boundary pair, the unrestricted interior normal directions are unavailable and the two original boundary tangent conditions continue to apply.

The material segment identity can also use its actual direction, known from the two dyadic endpoint addresses. The segment mean and endpoint derivatives may each be enclosed first and then applied to that one direction. Division by any nonzero component rescales both entries by the same scalar and preserves the quadratic inequalities. Strictly negative squared-ball tests on an entire separate subbox provide an actual penetration witness if encountered.

### Every soft-cap ordered pair has now been certified

Run [48314433887](https://github.com/Rogerhu12/math-research-public/actions/runs/48314433887) consumed exactly the 12554 outstanding dyadic boundary addresses of canonical cap 48304160070. Its four native jobs returned:

| Group | Input | Tested | Direct | Earlier stationarity | Segment | Oriented vector | Negative witnesses | Pending |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 6270 | 30714 | 12702 | 5414 | 52 | 324 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 22 | 22 | 0 | 0 | 22 | 0 | 0 | 0 |
| 3 | 6262 | 30706 | 12702 | 5414 | 44 | 324 | 0 | 0 |

The retained-address and witness files are empty in all four outputs. The original residual inputs, exact source, directed tests, launch parameter and four native job identifiers (148339931598, 148339932214, 148339932234, 148339932179 in group order) identify the finite certification. Artifacts in the same order are 16291428759, 16289223228, 16291482676, 16289088581. The preceding run 48313876368 stopped before scientific execution because the retained-input artifact name was incorrect.

For this particular defined disk, at every pair of its points and both choices of centre sign the ordinary open tangent ball of radius $101/100$ excludes the other point. The open inner and opposite outer tangent balls have disjoint interiors for every ordered pair. The interior first-contact and embedding proof covers all interior possibilities, and the boundary computation above covers all remaining stationary events. Pairs involving one foot on the reflected copy were certified earlier by direct bounds, and reflection preserves the two signed conditions within the second copy. The two soft caps have point-set diameter at most 10.045003. A full closed-surface reach claim additionally requires all pairs involving the hard shoulder and an actual $C^2$ join to the same frozen edge. The normal cone of an isolated disk at its boundary is larger than the two surface normal rays tested here.
