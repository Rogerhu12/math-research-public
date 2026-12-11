# Two-sided reach on four pairs of closed isometric Jacobi spheres

**Status: proved with directed enclosures.** Each of the four exact endpoint pairs selected in [R1739](R1739-preserving-two-low-modes-while-changing-the-closed-reference.md) consists of noncongruent closed $C^2$ embedded spheres, both of diameter $<3.2$ and reach $\ge.32$. Their material displacement modulo the full Euclidean group is at least $.64607$ or $.66007$ according to the chosen amplitude. Thus each pair pays the two geometric thresholds with the same physical initial diameter and the same complete metric on both ends. Existence of a continuous isometric path, its intermediate tubes and the convergent whole-movie discretization remain open.

## A complete test on the actual position

Use exactly the four words of R1739, $L=.78$, $e_8=.000035$, $s=.12,.32$ and $e_2=.323,.330$. On the common material sphere let $P$ be either endpoint, set $M=\operatorname{diag}(1,1,\eta)$, and put $\tau=8/25$. The certificate verifies
$$
 |P|^2<64/25,\quad |\kappa_i|<25/8,\qquad N\cdot MP>\tau N\cdot MN
$$
with the same $\eta=1/2$ on both ends of every word. The choices $1/4$ and $3/8$ also work. Here $N=(P_q\times P_y)/|P_q\times P_y|$ and the limiting normal is used at the poles.

For $|t|\le\tau$ the parallel immersion $P_t=P+tN$ has the same oriented normal, and $N\cdot MP_t>0$. Its projection along the flow $z\mapsto e^{uM}z$ onto the ordinary unit sphere is a local diffeomorphism: the only kernel direction of that projection is $MP_t$. A compact connected local covering of the simply connected sphere is a diffeomorphism. Fixing $\omega$ in the target sphere, write $P_t=e^{u(t,\omega)M}\omega$ using the uniquely determined material point. Dotting its $t$ derivative with $N$ kills the tangential velocity of that point and gives $\partial_tu=1/(N\cdot MP_t)>0$. Consequently different normal offsets are disjoint, and distinct material points on one offset are disjoint. Any nearest point at distance less than $\tau$ gives a normal vector in this embedded tube, so it is unique. This includes both sides of the entire sphere. Central symmetry identifies its diameter with $2\max|P|$.

At the equatorial marks $q=0,\pi$ the exact chord difference between the two ends gives the lower bound $2(e_2+e_8)$ of [R1743](R1743-integrated-three-component-rotation-fields-on-the-deformed-spheres.md). The smaller value $.64607$ exceeds $.2D_0$, and $.32>.1D_0$ in all four pairs.

## Enclosing the meridian and the angle

The literal producer [endpoint_normal_tubes.py](../scripts/r1751/endpoint_normal_tubes.py) starts from $H=G=1$, $H'=G'=I=0$, $I'=G^{-2}$. It encloses $H,H',G,G',I$ using 160-bit Arb arithmetic. For either potential $U$ the Taylor coefficients $c_j$ of $f''=Uf$ satisfy
$$
 (j+1)(j+2)c_{j+2}=\sum_{i=0}^j U_i c_{j-i}.
$$
The Taylor polynomials of degree nine use the left endpoint. An interval jet of order ten on the whole slab bounds the Lagrange remainder. For the derivative the code expands $f'$ itself, carrying the required extra coefficient. For the integral it expands $G^{-2}$ and integrates its coefficients. The preliminary enclosure of the value and derivative follows from $\| (f,f')\|_\infty\le e^{Mh}\|(f,f')(0)\|_\infty$ with $M=\max(1,\sup|U|)$: each component moves by at most $(e^{Mh}-1)$ times the initial vector bound. Every reciprocal used in the primitive has verified positive denominator. The same polynomial evaluated on $[0,h]$ encloses the entire slab. Decimal parameter values and their binary64 approximations are jointly enclosed.

To avoid loss of accuracy at a pole, write the scaled tangents as $P_y/r=(u_x,u_y,r u_z)$ and $P_q/r=(v_x,v_y,r v_z)$, and write $P_{ij}/r=(b_x,b_y,r b_z)$ for each second derivative. If their ordered cross product is $(r c_x,r c_y,c_z)$ with length $n$, then
$$
 \mathrm{II}_{ij}/r^2=(c_x b_x+c_y b_y+c_z b_z)/n .
$$
The radial coefficients use $f_jG^2$, $f'_jG^2$, $f''_jG^2$, $H^{-1}$ and $G^{-1}$ so that the limiting expressions remain bounded. Both matrices $(25/8)n g/r^2\pm n\mathrm{II}/r^2$ have rigorously positive first minor and determinant. Their positivity gives the desired two-sided bounds on the actual principal curvatures. The position and normal yield the weighted support inequality directly. Each radial enclosure is converted outwards to binary64. The vectorized angle operations round both interval endpoints outwards with nextafter, including the separate nonnegative-square operation. The $q$ boxes are Arb enclosures of the actual sines and cosines for $q\in[0,\pi/2]$. Both vertical reflections extend this to the whole angle. Equatorial reflection extends $y\ge0$ to the lower hemisphere. An unverified slab must subdivide or stop with its failure. The finite part includes every $0\le y\le96$.

## The infinite polar tail

Write $k=1/\sqrt{s}$, $h=\operatorname{sech}^2(\sqrt{s}\,y)$ and $d=(16+12s)/30$. On $y\ge96$ the two Gaussian terms in $\phi$ have widths between $.69$ and $2.60$ and absolute amplitudes below $.68$. In particular
$$
 |\phi'|\le6y e^{-y^2/7},\qquad |\phi''|\le 40(1+y^2)e^{-y^2/7}.
$$
As $k<3$, $h\ge e^{-2\sqrt{s}y}$ and $2\sqrt{s}<1.14$, these bounds give $|\Delta|<.001h$ and $|\phi-(a+b)|<.0001$. For example $y^2/7>13y$ on this half-line, and the resulting polynomial times $e^{-11y}$ decreases there. Thus the deformed potentials satisfy
$$
 0<\widehat D\le(d+.002)h,\qquad
 k^2-(k^2+2)h\le\widehat D-\widehat B\le k^2 .
$$
With $Y=96$ positive verified $H_Y,H'_Y,G_Y,G'_Y$ persist. The Riccati equations keep $u=G'/G$ between $\min(u_Y,\sqrt{k^2-(k^2+2)h_{\max}})$ and $\max(u_Y,k)$, where $h_{\max}=4e^{-2\sqrt{s}Y}$. They keep $v=H'/H$ between zero and $\max(v_Y,\sqrt{(d+.002)h_{\max}})$. The lower bound on $u$ dominates the upper bound on $v$. Hence $r\le r_Y$, and $I-I_Y\le(2u_{\min}G_Y^2)^{-1}$.

Scalar comparison with $G''=k^2G$ gives $G(y)e^{-ky}\le c_G=\max(G_Y,G'_Y/k)e^{-kY}$. Therefore
$$
 G^2|\widehat f_2|\le e^{a+b+.0001}2^{2/s}c_G^2,\qquad
 G^2| f_8|\le(4+16/s)2^{8/s}c_G^2e^{-6kY}.
$$
The explicit first derivatives and the second-order field equations bound the next two derivatives after multiplication by $G^2$, as evaluated in the source. The resulting one tail interval, with the full continuum of angles, passes the same three geometric tests. This also supplies the positivity and outgoing behavior required in R1739: $\widehat D$ is integrable with a finite first moment, $H\sim a_0 y$ with $a_0>0$, and $G\sim c e^{ky}$ with $c>0$ by scalar variation of constants. The pole estimates and the proof distinguishing the two images in R1735 carry over verbatim after multiplying $f_2$ by its nonzero limiting factor. In particular the nonzero leading second harmonic identifies the possible quarter turns at a pole and the leading eighth harmonic distinguishes the images.

## Original enclosures

Workflow trigger 08b693df8dde981e50cd059f3631307bec4e3dd2, run 48706165361. The exact producer has Git blob f7a100b412e9186d804595d18d5b91c01c4d3337. Every word naturally completed with the infinite-tail flag true, and the weights $1/4,3/8,1/2$ survived across every signed end, compact slab, angular interval and polar tail.

| TWO_EIGHT_TUBE | Job | Accepted compact slabs | Maximum subdivision | SHA-256 of endpoint_tube.json |
|---|---:|---:|---:|---|
| narrow323 | 149717812513 | 3599 | 4 | 094a19874817c9830f5a03a7754c82bb6109180b32a94adeff20b020f85c1d8e |
| narrow330 | 149717812976 | 3621 | 4 | ddf56688c05a4ed2474843850066e07cde128ed9c69e813595139eb51bcebdf2 |
| middle323 | 149717812856 | 2420 | 6 | 099a81dcba6cabfc17cbeec4ff7bde202911debcb7daba3f4ce5c7a3e172695e |
| middle330 | 149717812827 | 2472 | 6 | 9fbd14bee6e64109b0f5ff796a3f70040f9923d9e16d17cbda7d7182e44ae924 |
