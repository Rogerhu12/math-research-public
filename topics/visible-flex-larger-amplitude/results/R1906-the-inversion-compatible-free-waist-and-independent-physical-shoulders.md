# R1906. Freeing the waist without losing the actual second-order inversion seam

**Proved reconstruction, numerical test.** Retain the whole numerical metric of [R1894](R1894-joint-frame-and-free-height-solve-with-physical-position-readback.md) on the material cylinder. One may release two entire families of waist functions, keep exact angular period there and reconstruct a $C^2$ shoulder across the waist, even when the frame equations are not solved. The independent-phase test does not give a path.

## Seam calculation

Write $j(x,q)=(-x,q+\pi)$. The mother has $V_0=(P_0)_q$ odd and $U_0=(P_0)_x$ even under $j$, directly from the even radius and height-difference factor $h$, odd axial height and odd vertical coefficient $h(u+p/2)$. Thus $v=|V_0|$, $h_\perp=\sqrt{g_{xx}-a^2}$ are even, $a=g_{xq}/v$ odd. Require the following parity to **first jet** at the waist for the R1886 angles, with the lifted interpretation for $\theta$.
$$
 \alpha\circ j=-\alpha,\qquad
 \theta\circ j=\theta+\pi,\qquad
 \omega\circ j=-\omega .
$$
Both actual endpoint frames satisfy these identities. The angle differences have continuous small lifts near the waist. Indeed at the waist the common longitudinal vector is vertical, $D=W$, and the two horizontal angular velocities lie in the same quadrant. The unboosted first components are $-\sin q(1\pm3e\cos^2q)$ and the second are $\cos q(1\mp3e\sin^2q)$, with $3e=.996$. The boost mixes the two first components with positive coefficients and leaves the second components unchanged. Thus the affine interpolation of the lifted differences preserves the required waist jets.

For a harmonic of number $m$, let $\sigma$ be $(-1)^m$ for the azimuthal correction and $-(-1)^m$ for elevation or conormal angle. If $\sigma=-1$ impose zero value. If $\sigma=+1$ impose zero $x$ derivative. With $w=2x/3.2-1$ and Legendre polynomials $P_k$ one possible choice for the latter basis is
$$
 P_k(w)-(-1)^{k+N}\frac{k(k+1)}{N(N+1)}P_N(w),\qquad 0\le k<N .
$$
For the former use $(1+w)P_k(w)/2$. The first family spans all polynomials of degree at most $N$ with zero derivative at $-1$, as is seen from the lower coefficients. In particular an odd angular elevation or conormal correction need no longer vanish at the waist. This permits nonplanar waists.

Now $T$ is odd, $W$ even and the horizontal perpendicular odd, so $D$ is even under $j$. Set $V=vT$, $H=aT+h_\perp D$. The actual northern position is
$$
 c(q)=-\tfrac12\int_q^{q+\pi} V(0,\varphi)\,d\varphi,\qquad
 F(x,q)=c(q)+\int_0^x H(s,q)\,ds .
$$
The waist period vanishes, $c_q=V(0,q)$, and $c$ is odd under a half-turn. Extend by inversion $F\circ j=-F$. On the waist $H$ and $H_q$ are even, $H_x$ odd. Together with the three angular jets of $c$ these are exactly the six conditions for a $C^2$ seam. In particular it is unnecessary to identify $V_x$ with $H_q$ to secure this seam. Also $|F_x|^2=g_{xx}$ exactly. If $Q=\int_0^x(H_q-V_x)\,ds/v(x,q)$, the other two normalized Gram errors, with signs, are
$$
 (H\cdot Q)/\sqrt{g_{xx}},\qquad 2T\cdot Q+|Q|^2.
$$
These give objective functions in the true spatial positions. They do not assume that $V$ is an exact derivative away from the waist.

## Four independent phase solves

Run 48759967426 used [this program](../scripts/r1906/independent.py) with the R1902 section 0 archive, fixed numerical shear and original dependencies. Evaluate its time polynomial, prolong the angular and radial coefficients, re-expand former vanishing modes where necessary, then project the derivative condition by the displayed $P_N$ term. This changes the starting field. The initial state of each job comes from the same accepted 20-step parent. Each new fit has a single independent time, the same integrated closure weight 1.75, a free disk and the two rim conditions. The two normalized directional differential errors were below $1.3\cdot10^{-10}$ at the smallest increment.

| SECTION | Time | Orders $(m,N,m_c,N_c)$ | Accepted / requested | Physical mixed | Physical angular | Disk equation |
|---|---|---|---|---|---|---|
| 0 | 1/2 | 19,18,17,9 | 24/24 | .001959 | .003133 | .003630 |
| 1 | 1/8 | 19,18,17,9 | 22/24 | .000002594 | .000001272 | .00020381 |
| 2 | 1/24 | 19,18,17,9 | 16/24 | .000000864 | .000000424 | .00006793 |
| 3 | 1/2 | 27,24,21,11 | 23/23 | .000828 | .002088 | .001219 |

Sections 1 and 2 each exhausted all 18 trial dampings on their next step. The unresolved steps are not counted. The first three sections fit on $36\times49$ shoulder and $23\times49$ disk nodes, tested the field on distinct $51\times81$ and $29\times81$ nodes and developed actual shoulders on $101\times320$. The last used $44\times65,29\times65$ for fitting, $65\times97,37\times97$ for independent fields and $129\times384$ for positions. The worst measured discrepancy across the six waist jets in these four intermediate shapes was below $8\cdot10^{-12}$. The half-time spatial order increase improves both physical errors. The tiny early-time shoulder errors alone are not evidence for progress along a material stroke. An independent solve can move back toward the original endpoint, and even the early disk equation errors remain nonzero.

For output recovery the four original uncommitted archive identifiers and SHA256 values are listed below, in section order.

- 16509371425  4f5b1860271276611a0f8b4b1ce8e79b0a9edae14eb0f20377f9b2d710c7078c
- 16509761228  03ebc330ddcf3928cd18cfb7ae2423804b3f46b2dcbd79f7ecf44c720ed887bc
- 16509526188  00bc2eb90de80b099ff39e73f07424da01fcdbc672c570c20adbca0eac139748
- 16509351435  b9437eb1b3ac9fb9ba25aefe183d60ab021fc261b8c64ec5a74ae6ef58eb556c
