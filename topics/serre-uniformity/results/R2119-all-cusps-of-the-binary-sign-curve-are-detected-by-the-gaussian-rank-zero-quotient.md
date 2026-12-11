# All cusps of the binary sign curve are detected by the Gaussian rank-zero quotient, and the two square classes with no true poles

**Proved.** Let $E/\mathbf Q$ be non-CM at an exceptional prime $p>37$, and put $J=j(E)$, $\delta=\chi_{\mathbf Q(\sqrt{J-1728})}$, allowing the trivial character. Then
$$
              J-1728\in \mathbf Q^{\times2}\ \cup\
                             -\mathbf Q^{\times2}
                     \quad\Longrightarrow\quad J\in\mathbf Z.       \tag{1}
$$
More generally, if $J$ has **any** pole, there is a trivial-character weight-two newform $f$ of exact conductor $4p^2$, binary sign type at two and nonsplit normalizer-invariant type at $p$, with
$$
       L(f,1)L(f\chi_{-4},1)\ne0,\qquad
       \operatorname{rank} A_f^{(\delta)}(\mathbf Q)>0,\qquad
                         L(f\delta,1)=0.                         \tag{2}
$$
In particular all three conclusions concern the **same** Hecke factor. In (2) one may use just factors in the support of holomorphic Gaussian squares and their dyadic determinant twists as below, taking their rational conjugacy closure. The quadratic field of the Cartan and the order of the pole are unrestricted.

## 1. The cusp calculation

Let $X$ be the modular curve with nonsplit normalizer at $p$ and the binary sign marking at two, and $b$ the sign involution. Let $B$ be the optimal quotient of the Jacobian attached to the simultaneous nonvanishing in (2) as in [the Gaussian immersion theorem](R2119-integral-gaussian-squares-and-formal-immersion-at-the-original-matched-1728-disk.md). Put $n=p-(-1/p)$. We prove that the Abel map to $B$ is a formal immersion at **every geometric cusp** in every residue characteristic $q\ge5$, $q\nmid pn$. This is a boundary assertion, so the interior Kodaira–Spencer evaluation must be replaced by a first Fourier coefficient.

Choose a full lift of a cusp and a homology basis putting the cusp at infinity. The Cartan algebra in this basis remains nonsplit. Take any nonscalar norm-minus-one element
$\alpha=\left(\begin{smallmatrix}a&b_0\\c&d\end{smallmatrix}\right)$ in it. Then $c\ne0$ since there is no invariant rational direction over $\mathbf F_p$. The graph formula gives
$$
        \Omega=(\tau I+D)/p,\qquad
        D\equiv c^{-1}\begin{pmatrix}-d&1\\1&a\end{pmatrix}
                      \pmod p,\qquad D\equiv0\pmod8 .
$$
This formula is valid in an arbitrary period basis by [the graph calculation](R2119-large-angular-order-and-nonzero-primitive-gaussian-weight-one-values-at-every-original-cartan-graph.md). In particular the original real normalization is not needed here. For the Cartan invariance in that calculation one may write the generator as $\left(\begin{smallmatrix}0&r\\1&s\end{smallmatrix}\right)$ by subtracting its upper-left entry and normalizing its lower-left entry. The relation $D^2+sD-rI=0$ then holds exactly as there, with arbitrary $s\in\mathbf F_p$. Thus the geometric Cartan calculation in [the three-center theorem](R2119-three-nonzero-central-values-on-the-original-normalizer-quotient-from-gaussian-weight-one.md) applies in these coordinates.

Write $Q=\exp(2\pi i\tau)$ and $u=Q^{1/(4p)}$. In the odd-odd even theta constant evaluated at $\Omega$, the lowest terms come from
$$
                         X=(\pm1/2,\pm1/2).
$$
Their common power is $u$, since $X^tX=1/2$. The two choices with equal signs have one characteristic multiplier and the opposite pair its negative. Their coefficient, up to a unit, is
$$
         2\exp\left(\frac{\pi i\,\operatorname{tr}D}{4p}\right)
             \left(\exp\left(\frac{\pi i D_{12}}{2p}\right)
                        -\exp\left(\frac{-\pi i D_{12}}{2p}\right)\right).
$$
The ratio of the two roots inside parentheses is a primitive $p$-th root, since $D_{12}$ is even and a unit modulo $p$. Hence the coefficient is a unit at $q$. There is no term of smaller exponent.

The integral argument of the Gaussian immersion theorem can now be run with the linear functional “coefficient of $u$ at this cusp” throughout its weight-one selection. More precisely:

* Extend by zero on the other determinant components and take the unnormalized Cartan transfer. On this component the series is unchanged. Project onto the two normalizer signs, keeping a unit coefficient.
* The odd-odd rotation by $i$ excludes the invariant angular character. All primitive systems in the transferred form are Gaussian cuspidal. Their simultaneous Artin quotient has order dividing $2^A n$ as in that theorem, so integral Hecke separation away from $2pq$ keeps a unit coefficient on some one system.
* The dyadic determinant normalization acts by a constant unit on the chosen connected component. Projection to a dyadic stabilizer eigenline has only powers of two in the denominators. Thus we obtain one self-dual system and one vector $g$ with unit coefficient of $u$. Throughout, the geometric dyadic character and principal level at $p$ imply Fourier exponents in integral powers of $u$ (translation by $4p$ acts trivially). Cuspidality excludes all powers below one. These properties also follow from the geometric dyadic translation character and are preserved by the good Hecke operations.

Consequently the coefficient of $u^2$ in $g^2$ is a unit. Its two dyadic projections have sum $g^2$, so one retains a unit there. Twist it by the determinant character $\chi_{-4}$ if necessary, again only changing the coefficient by a unit. By the holomorphic-square argument of that theorem the resulting form lies in the characteristic-zero cotangent space of $B$: its primitive constituents have both nonvanishings in (2), using the self-dual weight-one pair. The same argument allows the smaller optimal quotient generated just by these constituents and their coefficient conjugates.

At the chosen cusp the width on $X$ is $2p$, by the two unipotent orders and their coprimality. In particular $t=Q^{1/(2p)}=u^2$ is a parameter over the geometric cusp field, up to a root of unity. A weight-two cusp form with leading term $a t$ gives the differential with leading coefficient $2p\,a$ in $dt$ under the usual Fourier normalization. This is a unit. The integral saturation argument over the unramified base in the Gaussian immersion theorem applies to the whole Jacobian and the optimal quotient, independently of the point of evaluation. The map on residue cotangents is therefore onto, proving formal immersion.

## 2. Detection of the original point

Suppose $v_q(J)<0$. Then $q\ne p$: the Tate parameter at $p$ would give the split inertia ratio of order $p-1$, impossible in the nonsplit normalizer for $p>37$. At a different pole the Tate description up to quadratic twist gives projective Frobenius eigenvalue ratio $q\bmod p$. A split semisimple element with distinct eigenvalues in the nonsplit normalizer must be a reflection of ratio $-1$; otherwise the ratio is one. Thus $q\equiv\pm1\bmod p$. In particular $q\ge2p-1>p+1$ since $q$ is prime and $p>37$. This gives the required $q\nmid pn$.

The two sign lifts $x,bx$ of the original point are distinct and defined over the field of $\delta$. Both specialize to the same cusp at a place above $q$: the projection to the $p$-normalizer curve is totally ramified at every cusp, by the width ratio two. Equivalently $b$ fixes every cusp. The difference of their images in $B$ is in the formal group over a local field of absolute ramification index at most two. If this difference were torsion it would be zero by the injectivity of the formal logarithm there, since $2<q-1$. Formal immersion on that residue disk would then give $x=bx$. This is impossible because $E$ is non-CM.

Thus $[x-bx]$ has infinite-order image in $B$, and arithmetic Galois acts on this class through $\delta$. The Hecke decomposition up to rational isogeny supplies a factor with the positive twisted rank in (2), forcing the last vanishing by the modular rank-zero theorem (J. Nekovář, *Level raising and anticyclotomic Selmer groups for Hilbert modular forms of weight two*, 2012, Theorem B′). This proves (2). If $\delta=1$ or $\chi_{-4}$ the vanishing contradicts one of the first two nonvanishings, proving (1).

For other square classes (2) is a joint constraint on a single form. The two nonvanishings alone do not give rank zero for the varying quadratic twist.
