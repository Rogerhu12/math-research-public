# A single refinable Cartesian position field for the free disk of R940C

This construction uses the original R940C material. Its input can be any existing free-disk position, including a surface produced by several spatial or material changes. Selecting a spline from that input produces a new candidate. Its metric, curvatures, diameter and motion must be measured on that candidate.

## One exact coordinate from the pole to the held circle

Write $D_-=2.37$, $D_+=2.87$, $L=6.5$, $b=1.24$, and $a=1.13$. In the original reference write $\rho$ for cylindrical radius and $Z$ for height, with $Z_L$ the height of the lower end of the central tube. Take the following unnormalized coordinate, going from the lower pole to the held disk:
$$
s=\begin{cases}
t &\text{on the lower plane},\\
\rho+Z-Z_L+b &\text{on the lower curved shoulder},\\
D_-+b+L-t &\text{on the tube},\\
D_-+b+L+D_++Z-\rho &\text{on the upper curved shoulder},\\
D_-+2b+L+D_+-t &\text{on the upper plane}.
\end{cases}
$$
Here $t$ is the original coordinate of the indicated piece. The values coincide at all four interfaces. Traversing the lower shoulder, both $\rho$ and $Z$ increase. Traversing the upper shoulder, $\rho$ decreases and $Z$ increases. Their meridian is regular, so each indicated signed combination has positive arclength derivative. On both planes and the tube the displayed scalar coordinate is monotone. At each interface the reference meridian has either a vertical or horizontal unit tangent and zero plane curvature, as in the [exact reference](R940C-an-exact-reference-with-a-broad-cap-and-a-constricted-sleeve.md). In meridian arclength each first derivative of $s$ there is one and each second derivative is zero. Thus $s$ and its inverse define one $C^2$ coordinate through the four interfaces. The total is
$$
T=D_-+2b+L+D_+-a=13.09.
$$

Let $x=s/T$ and write $x=H(u)$ for $0\le u\le1$. Choose a nondecreasing $C^4$ cutoff $\chi$, equal to zero up to $u_0=1-3/128$ and one from $1-2/128$ onward. Set
$$
d(u)=\frac{1+a/T}{8}(1-u)^3(3u^2+9u+8),\qquad H(u)=u+\chi(u)d(u).
$$
Both ends are fixed, $d\ge0$, and $d'=-15(1+a/T)(1-u^2)^2/8$. Consequently $H'\ge1-15(1+a/T)(1-u_0^2)^2/8>0$ on the active interval. Near the lower pole the material coordinates $z=u(\cos p,\sin p)$ are exactly its physical planar material coordinates divided by $T$.

On the last open collar of the upper plane the material radius is $a+T(1-H(u))$. Since $\chi=1$ there, its value is
$$
u\left[(T+a)(15-10u^2+3u^4)/8-T\right].
$$
Defining
$$
P(z)=\big(((T+a)(15-10|z|^2+3|z|^4)/8-T)z,\ b\big)
$$
therefore reproduces the whole given flat upper collar in Cartesian coordinates. The marked held disk is attached using its original position. All spatial or material corrections in what follows vanish on an open collar.

## The finite surface and its exact refinement

Choose a fixed $C^4$ cutoff $w(|z|^2)$ equal to one on $|z|\le1-1/128$ and zero on $|z|\ge1-1/512$. For an integer resolution $n$ and real world vectors $c_{ij}$ use
$$
X(z)=P(z)+w(|z|^2)\sum_{i,j}c_{ij} B_5(nz_1-i)B_5(nz_2-j),
$$
where $B_5$ is the centered cardinal quintic B-spline with support $[-3,3]$. The free-disk field is $C^4$ in ordinary Cartesian coordinates, including the material pole. Composing it with the original charts through $H^{-1}$ yields all physical first and second derivatives of one position. No independent fit of the derivatives enters this representation. A field at the next resolution can inherit the entire surface at step zero:
$$
B_5(t)=2^{-5}\sum_{j=-3}^{3}\binom6{j+3}B_5(2t-j).
$$
For example, write $B_5$ as the convolution of six centered unit-interval indicators and apply the two-half decomposition of each indicator. The five integration scalings supply $2^{-5}$ and the six binary shifts give the displayed coefficients. Applying the relation on both axes gives the fine-grid array by two finite rational convolutions. The same $P,w,H$, the original target tensor, hard disk and full phase interval are retained. If the coefficients are stored in binary floating point, the rounding in a numerical refinement can be measured separately or avoided by exact dyadic accumulation. Refining a basis preserves the old position in exact arithmetic. Fixed-metric convergence additionally requires improving coefficient choices on that sequence.

On the cell $nz_1=i+\xi$, $0\le\xi\le1$, the coefficients of $B_5(\xi-k)$ in powers of $\xi$ for $k=-2,\ldots,3$ are
$$
a_j=\frac{\binom5j}{120}\sum_{l=0}^{3-k}(-1)^l\binom6l(3-k-l)^{5-j}.
$$
This follows by expanding the finite truncated-power formula. The degree-five Bernstein coefficients are $\sum_{j=0}^h\binom h j a_j/\binom5j$. The Cartesian field on each square thus has an exact tensor Bernstein representation from its stored controls before multiplication by the fixed cutoff. In the transition region $w$ is a fixed polynomial of $|z|^2$; squares crossing a cutoff circle may bound both neighboring formulas on their proper subsets. These facts permit bounds on two actual Cartesian derivatives. They do not themselves establish a bound for every square, a sufficient star-center separation, or the required metric error.
