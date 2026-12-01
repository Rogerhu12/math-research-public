# Finite positive angular changes that flatten a spherical polynomial area density while fixing material marks

Let $\omega$ be round area on an oriented unit sphere, let $\rho>0$ be a real spherical polynomial of degree at most $d$, and let $E$ be any finite set of distinct marked material points. There are at most $d+1$ smooth angular changes, each fixing every point of $E$, whose composition takes $\rho\omega$ to its constant mean times $\omega$. Every change fixes the height about its own axis. A subsequent family of such maps can assign arbitrary area-preserving first jets at the marks along a path from the identity. This gives a finite realization of the polynomial-density part of [the area-coordinate construction](R938-a-smooth-whole-sphere-area-coordinate-with-prescribed-material-points-and-tangent-frames.md).

## A whole-sphere diffeomorphism realizes one angular average

For a unit axis $a$, let $\Pi_a$ average a function around rotations $R_{a,\theta}$, let $z=a\cdot p$, and let $L_a$ differentiate along rotation. The average $\Pi_a\rho$ is strictly positive and depends only on $z$. Take the smooth primitive with zero mean 
$$
u(p)=\frac1{2\pi}\int_0^{2\pi}(\theta-\pi)
   \left(\frac{\rho}{\Pi_a\rho}-1\right)(R_{a,\theta}p)\,d\theta.
$$
The preceding result proves smoothness at the poles and $1+L_a u=\rho/\Pi_a\rho$. For any smooth $c$ on $[-1,1]$, the map
$$
B_{a,\rho,c}(p)=R_{a,u(p)+c(z)}p
$$
is a global smooth diffeomorphism. In height and longitude its positive Jacobian is $\rho/\Pi_a\rho$. It preserves $z$, so its pushforward of $\rho\omega$ is exactly $(\Pi_a\rho)\omega$. When the heights $z_j=a\cdot p_j$ of the marks are distinct, smooth one-dimensional interpolation assigns $c(z_j)=-u(p_j)$. The angular change then fixes all the marks. For example, sum the required values times smooth bumps with disjoint supports, each equal to one near its node. Distinct fixed axes and marks permit these interpolating bumps to be fixed for the whole density family. Taking zero input values gives $c=0$ at constant density.

## Annihilating all nonconstant harmonic degrees

Normalize the Legendre polynomials by $P_\ell(1)=1$. On spherical harmonics of degree $\ell$ the operator $\Pi_a$ is the orthogonal projection onto the line spanned by $P_\ell(a\cdot p)$. The addition formula, or rotational invariance followed by evaluation at $p=b$, gives
$$
\Pi_b[P_\ell(a\cdot p)]=P_\ell(a\cdot b)P_\ell(b\cdot p).
$$
Each $P_\ell$ for $\ell\ge1$ has a root $r_\ell$ strictly between $-1$ and $1$. These are classical harmonic and orthogonal polynomial identities. [NIST DLMF, (14.30.9)](https://dlmf.nist.gov/14.30.E9) and [§18.2(vi)](https://dlmf.nist.gov/18.2.vi).

Choose axes $a_0,\ldots,a_d$ with $a_{j-1}\cdot a_j=r_j$. They may all have distinct heights on the prescribed marks, with no mark at a pole. Indeed initially choose a generic axis. At every stage additionally exclude the finitely many axes parallel to a difference of distinct marks. The next admissible axes form a nondegenerate circle. Its intersection with an equality $b\cdot(p_i-p_j)=0$ is finite, since the whole circle could be in that plane only when the prescribed dot product is zero and the previous axis is parallel to $p_i-p_j$. The additional finitely many excluded directions and poles leave an available point.

Start at $\rho$, and apply the first section to the current density and the next axis each time. After step zero every harmonic degree is zonal about $a_0$. Each further step multiplies each degree by the indicated Legendre value. Once degree $j$ has vanished at step $j$, no averaging can recreate it. The constant mode survives unchanged. This proves the statement for positive polynomial densities. All intermediate densities remain positive and smooth, and every constituent map fixes all the marks. The same axes serve a whole family of such densities, independently of their coefficients. For $\rho=(1-s)m+sS$ with $m$ the true mean of $S$, $0\le s\le1$, the maps give a continuous smooth-in-space material path starting at the identity. Algebraic axis choices in the exact construction and their numerical approximations need separate error control. With arbitrary axes a finite polynomial's residual zonal coefficients are given by the actual products of Legendre values.

For a smooth density one can instead alternate two perpendicular generic axes with distinct marked heights on each. The odd degrees vanish on the first switch. For $\ell=2j>0$, $|P_{2j}(0)|=\binom{2j}{j}/4^j\le1/2$. After $N$ maps, $N\ge1$, every nonconstant degree has been contracted in round $L^2$ by at least the factor $2^{-(N-1)}$ in the sense of an upper norm bound. Applying the same estimate to the spectral definition of $H^s$ gives
$$
\|\rho_N-\langle\rho\rangle\|_{H^s}\le2^{-(N-1)}\|\rho-\langle\rho\rangle\|_{H^s}.
$$
For $s>1$ Sobolev embedding bounds the corresponding uniform density error. This is a bound on the pushed-forward density after the specified finite composition. It makes no convergence claim for unbounded derivatives of mark interpolants or for the sequence of diffeomorphisms.

## Independent tangent frames and the original material metric

After the density has been flattened, additional angular maps $p\mapsto R_{a,c(a\cdot p)}p$ preserve round area. Choose $c(z_j)=0$, so each mark stays fixed, and prescribe $c'(z_j)$ independently by smooth Hermite interpolation. At $p_j$ the derivative on the tangent plane is
$$
I+c'(z_j)(a\times p_j)\otimes a_T,\qquad
a_T=a-(a\cdot p_j)p_j .
$$
It is a determinant-one shear. Choose three axes so their tangent projections at each marked point represent three distinct nonzero lines, and each axis has distinct marked heights. These are finitely many generic conditions. On an oriented plane the corresponding three infinitesimal shears span $\mathfrak{sl}_2$: multiplication by the fixed quarter-turn maps the three rank-one symmetric matrices $v_iv_i^T$ to these generators up to sign. Three distinct projective lines give three independent symmetric matrices, as follows in a slope chart from the Vandermonde determinant. The product map from the three shear strengths to $SL_2$ has invertible derivative at zero. Using the independent Hermite data at the marks, three sphere maps give any sufficiently small list of prescribed area-preserving tangent corrections simultaneously. A smooth path of prescribed frames starting with the identity can be subdivided into finitely many increments in this neighborhood. Continuous dependence inside each subinterval, with the earlier increments retained, gives a continuous family in the smooth spatial topology.

To compare two densities, let $A_0,A_t$ be the mark-preserving products for the chosen positive polynomials $S_0,S_t$. Then $\Phi=A_t^{-1}H A_0$ fixes every mark and equalizes the polynomial area forms up to their total-area ratio, for any additional mark-fixing area-preserving $H$. If $S_0=S_t$ and $H=I$ the composition is exactly the identity. For physical initial metric $h_0$ different from the fixed target $g$, the relative area at a material point after matching the true $h_t$ densities is
$$
\frac{dA_{\Phi^*h_t}}{dA_g}(p)
=\frac{\operatorname{area}(h_t)}{\operatorname{area}(h_0)}
 \frac{dA_{h_0}}{dA_g}(p).
$$
Positive polynomial surrogates add the two explicit density ratios in the preceding area-coordinate result. The relative metric eigenvalues multiply to the square of this actual ratio. Even exact area normalization keeps the maximum stretch as an independent spatial condition. All unlabelled shape observables of an image are unchanged by these material maps. A physical trial that moves its image must still check curvature, both ordered balls, the diameter and its two amplitudes on the same position field.
