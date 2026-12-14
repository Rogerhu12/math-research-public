# A three-variable period correction for complete sphere movies with no symmetry

**Proved.** On $S^2$ take the usual colatitude $t$, angle $q$ and an arbitrary compact interval of time $a$ containing $0$. Let $F$ be any continuous family in spatial $C^2$ of immersions with one common metric. There is an explicit continuous map in a neighborhood of this family, in the uniform spatial $C^2$ norm, with the following properties.

* It fixes every common-metric family there and keeps the actual pose at $a=0$ unchanged on every input.
* It gives all times the **exact angular speed of that pose**, with two regular poles and with the metric and its first Cartesian derivatives at the two poles also common.
* It needs no mirror, half turn, cylindrical chart in space or curvature sign. The only nonlinear closure problem at each parallel consists of three real scalar equations with an explicit contraction test.

Consequently a sequence of finite Cartesian space-time polynomials followed by this construction suffices for approximation to any such exact family, through two spatial derivatives on the whole sphere. This extends the [mirror normalization](./R940-exact-common-angular-speed-by-a-C2-retraction-on-the-entire-sphere-movie.md) to a local retraction without symmetry. The angular entry is only one of the three metric entries, and the result does not imply a large flex exists.

## Matching the pole data

For an input $Y$ work at either material pole separately in coordinates $(x,y)$ given by the first two components of the material unit sphere $(x,y,z)$. Write $D_a$ for the differential of the position there, $H_a$ for its Cartesian Hessian, and $T_a$ for the orthogonal matrix obtained by orthonormalizing the two columns of $D_a$ in order and appending their cross product. Write $\Pi_a$ for projection onto the image plane. Keep the pole position and replace the two derivatives by
$$
 \widetilde D_a=T_aT_0^\top D_0,\qquad
 \widetilde H_a=T_aT_0^\top\Pi_0 H_0+(I-\Pi_a)H_a .                      \tag{1}
$$
Implement the difference of Taylor polynomials through degree two by multiplying it by $((1\pm z)/2)^2$, with the sign of the pole, and adding both corrections. At its own pole each multiplier is $1+O(x^2+y^2)$ and the difference has zero constant term. At the other pole the multiplier vanishes to order four. The middle pose is unchanged.

The corrected fields have common Cartesian metric jets through degree one at the two poles. Indeed $D^\top D$ and all the scalar products $D_i\cdot H_{jk}$ are now fixed. Conversely these data are determined by the metric and its first derivatives by polarization of the metric derivative, namely
$$
 D_i\cdot H_{jk}=(\partial_jg_{ik}+\partial_kg_{ij}-\partial_i g_{jk})/2.
$$
A family with such common metric jets is unchanged by (1). The operation is continuous while the two differential columns are independent.

## Closing each parallel

Continue to call the corrected map $Y$. Use the angular mean denoted by brackets and put
$$
 U=Y_{0,q},\quad V=Y_{a,q},\quad v=V/|V|,\quad
                 w=|U|/\langle |U|\rangle.
$$
Set $M=\langle w(I-vv^\top)\rangle$, $\lambda=\lambda_{\min}(M)$ and $m=\langle wv\rangle$. The unit tangent of a closed regular curve cannot lie in one line, since continuity would make it a single oriented direction and violate closure. Thus $\lambda>0$. On the fixed exact family it is bounded below uniformly through the ends, because division of $U,V$ by $\sin t$ extends continuously to the polar differential applied to the unit angular direction. There the limiting tangent of each ellipse also cannot be in one line. For the exact family $m=0$. The following strict test therefore holds on a neighborhood:
$$
                             |m|<\lambda^2/32 .
$$
In this neighborhood take the unique small $c\in\mathbb R^3$ solving
$$
                G(c)=\left\langle w\,\frac{v-c}{|v-c|}\right\rangle=0,
                      \qquad |c|\le\lambda/16 .                          \tag{2}
$$
Indeed $G'(0)=-M$. The first derivative of $d\mapsto d/|d|$ is $(I-\widehat d\widehat d^\top)/|d|$, so its second derivative has norm at most $3/|d|^2$. As $\lambda\le1$, throughout the ball $|G'(c)+M|\le4|c|$. The iteration $c\mapsto c+M^{-1}G(c)$ has Lipschitz constant at most $1/4$ and maps zero into the half-radius ball. Thus it converges and $|c|\le2|m|/\lambda$.

Define $A=(U,V)$, $P(A,c)=|U|(v-c)/|v-c|$, $K=P-V$. The output is
$$
             X_a=Y_a+\mathcal I K(A,c),                                  \tag{3}
$$
with the periodic mean-zero angular primitive of the mean-subtracted input. The integrand has zero mean by (2) and closure of $Y_a$. It follows that $X_{a,q}=P$ and $|X_{a,q}|=|Y_{0,q}|$ exactly. At the middle pose $c=0$ and the correction vanishes. The same holds at every time when the angular speed is already common.

## Two continuous spatial derivatives

On a compact subcylinder write $B=(Y_0,Y_a)$ and use $r$ for a meridian coordinate equal to colatitude or its distance from $\pi$. All ordinary first derivatives are continuous by the implicit equation and the derivative bound. In the second derivative of $K$ along $r$ the only terms requiring care are
$$
  K_A\,\partial_q B_{rr}+K_c c_{rr}.
$$
Indeed the other terms are
$$
   J=K_{AA}[A_r,A_r]+2K_{Ac}[A_r,c_r]+K_{cc}[c_r,c_r].
$$
For angular means use $\langle K_A\partial_q B_{rr}\rangle=-\langle(\partial_q K_A)B_{rr}\rangle$. Thus $\langle K\rangle=0$ determines $c_{rr}$ by an invertible three-dimensional system with continuous entries. For the primitive use
$$
 \mathcal I(K_A\partial_q B_{rr})
   = K_A B_{rr}-\langle K_A B_{rr}\rangle
                       -\mathcal I((\partial_q K_A)B_{rr}).              \tag{4}
$$
The identities hold for $C^2$ inputs by smooth approximation on the subcylinder, since the displayed right sides and the first derivatives converge uniformly there. This proves continuity in the required topology away from the poles.

At either pole let $r$ be distance in $t$ from the pole. By the Cartesian two-jets,
$$
 \begin{aligned}
 A&=rA_0(q)+r^2 A_1(q)+o(r^2),&
 A_r&=A_0+2rA_1+o(r),\\
 A_q&=r A_0'+r^2 A_1'+o(r^2),&
 B_{rr}&=B_2(q)+o(1),\qquad B_2'=2A_1 .
 \end{aligned}
$$
Here $B_2$ is the pair of limiting radial second derivatives and the prime is angular. These expansions follow by substituting $(x,y)=\sin r(\cos q,\sin q)$ in the Cartesian Taylor formulas through two derivatives. Equality of the metric jets gives $|U|-|V|=o(r^2)$, since the squared speed difference is $o(r^3)$ and the speeds are bounded below by a positive multiple of $r$. Hence
$$
        K(A_0,0)=0,\qquad K_A(A_0,0)A_1=0.
$$
It follows that $m=o(r)$ by the mean of $V$, and $c=o(r)$ by (2). These relations imply
$$
             K=o(r^2),\qquad K_q=o(r^2)
$$
by degree-one homogeneity in $A$ and the angular derivatives of the last two identities. At fixed $c$ we have $K_A A_r=o(r)$, by writing $K=rK(A/r,c)$ and using $\partial_r(A/r)=A_1+o(1)$. Consequently the first derivative of the mean gives $c_r=o(1)$, since $\langle K_c\rangle/r$ tends to the invertible derivative of the limiting mean at zero. Therefore the total $K_r=o(r)$ as well.

By homogeneity $K_{AA}[A,\cdot]=0$. Replace $A_r$ by $A_r-A/r=O(r)$ in the first term of $J$. The coefficient bounds $O(1/r),O(1),O(r)$ in its three terms give $J=o(1)$. In the angular mean of $K_A\partial_q B_{rr}$, and also in (4), all right sides converge to the formulas formed with $K_A(A_0,0)$ and $B_2$. The resulting mean and primitive are zero because $K_A(A_0,0)B_2'=0$. Thus the second derivative of the mean gives $r c_{rr}=o(1)$ and the entire second radial derivative of the correction in (3) tends to zero. These estimates are uniform for a compact time family and for any converging sequence of such inputs together with its limit. As in the mirror normalization, they give continuity through two Cartesian derivatives, the correction having zero two-jet. This proves the claimed retraction onto families with common angular speed and common metric jets through degree one at the poles.

## Approximation consequence

For an exact family approximate the input uniformly in spatial $C^2$ by restrictions of finite polynomials in the three material Cartesian coordinates and time. For example use Bernstein approximation in time with values in the spatial $C^2$ space. For a finite list of spatial fields extend each by radial projection and a smooth cutoff to a cube containing the sphere, then use tensor-product Bernstein polynomials there. Convergence of derivatives through order two follows directly from the differentiated Bernstein formula, whose scaled finite differences are averages of the corresponding continuous derivatives on shrinking boxes. Apply (1)–(3) to each resulting family. The contraction test holds eventually, and continuity plus the fixed-point property give convergence to the exact family. In particular the metric comparison can use the single fixed original metric throughout. Every strict embedding, tube and marked margin persists by compactness and $C^2$ openness. This supplies a search space with no unresolved period condition, while still leaving the radial and mixed metric equations.
