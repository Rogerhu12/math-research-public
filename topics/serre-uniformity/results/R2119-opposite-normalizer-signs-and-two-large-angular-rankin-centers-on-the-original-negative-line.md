# Opposite normalizer signs at the original point and two high-order Rankin centers on its negative line

**Proved.** Let $E/\mathbf Q$ be non-CM with sufficiently large exceptional prime $p$, and let $C,N,x$ be its original nonsplit Cartan, normalizer, and marked point. Put $k=\mathbf Q(i)$ and $T=SO_2(\mathbf F_p)$, of order $p-(-1/p)$. Give $x$ a fixed dyadic full marking. Write $N^-$ for the nontrivial character of $N/C$.

**Theorem.** There are two primitive Gaussian weight-one systems of the same central character, with opposite normalizer signs and nonzero values at the original $x$. There is a trivial-central-character weight-two system $f_-$, of exact odd conductor $p^2$ and absolutely bounded dyadic conductor, whose $N^-$-differential is nonzero at $x$ and for which
$$
 L(1/2,\operatorname{BC}_k\pi_{f_-}\otimes\nu_+/\nu_-)\,
 L(1/2,\operatorname{BC}_k\pi_{f_-}\otimes\nu_+/(\nu_-)^{c_k})\ne0 .
$$
Here the two inputs are induced from $\nu_+,\nu_-$ on $k$. For some $m\gg\log p$ and any fixed $\delta>0$, the orders of both displayed twists on $T$ are at least $m^{1-\delta}$ for all sufficiently large $p$. On restriction to the original exceptional Galois image, $N^-$ cuts out its actual Cartan field. The twisting characters in the displayed centers belong to the Gaussian field.

## Four invariant theta coordinates have bounded fibres

For $u\in T$, the [actual graph construction](R2119-large-angular-order-and-nonzero-primitive-gaussian-weight-one-values-at-every-original-cartan-graph.md) uses the genus-two period $\Omega_u=(\tau I+B_u)/p$, where $B_u=u^tBu$ has an irreducible polynomial $B_u^2+sB_u-rI=0$. All surfaces in this orbit are indecomposable, and each underlying polarized surface can occur for at most four elements of $T$. Use symmetric lifts zero modulo eight as in that construction. Write $\vartheta_{e;f}$ for the thetanull of binary half-characteristics $e,f\in\mathbf F_2^2$. The quarter-turn $i:(X_1,X_2)\mapsto(-X_2,X_1)$ interchanges the two coordinates of each characteristic and contributes a minus sign when both of its one-dimensional factors are odd. This follows by variable change in the defining series, using the parity of the one-dimensional characteristics under $X\mapsto-X$; the change of lifts by an integral symmetric translation divisible by eight acts trivially on these values. Consequently the four functions
$$
 \vartheta_{00;00},\quad \vartheta_{00;11},\quad
 \vartheta_{11;00},\quad S=\vartheta_{00;01}+\vartheta_{00;10}
$$
are invariant under $u\mapsto ui$. The nonvanishing even thetanull $\vartheta_{11;11}$ is anti-invariant.

The map to the four invariant coordinates in projective space has fibres of bounded cardinality on the entire indecomposable theta-null locus. To see this, write $a,b,c,d$ for the second-order theta constants in order $00,01,10,11$. The duplication identities read
$$
 \vartheta_{e;f}^{\,2}=\sum_{\sigma\in\mathbf F_2^2}
 (-1)^{\sigma\cdot f}\Theta_\sigma\Theta_{\sigma+e}.
$$
Normalize by the first nonzero coordinate; equivalently fix one of the finitely many common weight square roots. All ten even theta constants are nonzero on indecomposable genus-two principally polarized surfaces. The squares of the first three invariant coordinates determine $A=a^2+d^2,\ B=b^2+c^2,\ z=2(ad+bc)$, with $z\ne0$. For $U=a^2-d^2,\ V=b^2-c^2$, the squares of the two summands of $S$ are $U+V,U-V$. Hence
$$
 V^2=U S^2-S^4/4,\qquad
 (z^2+A^2-U^2-B^2+V^2)^2=4z^2(A^2-U^2).
$$
The second equation follows by squaring $2z(2ad)=z^2+(2ad)^2-(2bc)^2$. Substitution gives a monic quartic in $U$, even when $S=0$. Thus $U,V$, then the four squares and the second-order constants themselves, have only boundedly many choices. Duplication recovers the squares of all ten first-order coordinates. Taking their signs leaves boundedly many full theta-null points, which determine the polarized surface with theta marking. This also proves the fibre bound without needing a statement about the boundary of a compactification.

Take the numerical Fourier supports of these four invariant functions on $T$. Any element in the common kernel of their character ratios leaves their projective four-tuple fixed at every $u$. By bounded fibres and the at-most-four recurrence of the unmarked polarized surface this kernel has absolute bounded order. Thus the least common multiple of the Fourier orders is at least $|T|/O(1)$, giving a nonzero numerical coefficient of some $\gamma_+$ of order $m\gg\log p$, with $\gamma_+(i)=1$. Independently $\vartheta_{11;11}$ is nonzero and anti-invariant, so some nonzero numerical coefficient has $\gamma_-(i)=-1$. In particular $\gamma_-\ne1$, sufficient for cuspidality even if its angular order remains small.

## Conversion to the two original normalizer signs

We recall the [geometric-Cartan descent and spectral projection](R2119-three-nonzero-central-values-on-the-original-normalizer-quotient-from-gaussian-weight-one.md). For any chosen numerical coefficient the $p$-Schwartz vector is a linear combination of $w_{B_u}(X)=\psi(X^tB_uX/2)$. The group $H=C\cap SL_2(\mathbf F_p)$ fixes every $w_{B_u}$. Fix $h\in (N\setminus C)\cap SL_2(\mathbf F_p)$, which exists by determinant surjectivity of $C$. The two distinct geometric eigenlines of the original Cartan in $\mathbf P^1$ are the two roots of $X^2+sX-r$. The fractional action of $h$ exchanges them. Applying that rational function to $B_u$ gives $-sI-B_u=i^tB_u i=B_{ui}$, since evaluation on the two eigenspaces determines a semisimple matrix. The denominator is invertible because both roots are nonrational. The finite Weil action on $w_{B_u}$ therefore takes it to a scalar multiple of $w_{B_{ui}}$. The scalar $\kappa$ is independent of $u$: the orthogonal action of all $u\in T$ on the variables commutes with the diagonal Weil action. It is independent of the dyadic characteristics, and $\kappa^2=1$ because $h^2\in H$ and $B_{ui^2}=B_u$.

Thus the connected Fourier form of angular character $\gamma_\pm$ has eigenvalue $\kappa\gamma_\pm(i)$ under $h$. Extend by zero from the chosen determinant component and average over $C$. This preserves both the nonzero value and the $h$-sign, as $h$ preserves that component and normalizes $C$. Hecke projection selects two original nonvanishing weight-one Gaussian eigensystems with opposite signs. Their central characters are unramified at odd primes; both are odd globally. Their quotient is a dyadic Dirichlet character trivial at $-1$. On $\mathbf Z_2^\times/\{\pm1\}\simeq\mathbf Z_2$ it has a finite-order square root of bounded conductor (take compatible generators at the next cyclic level). An appropriate dyadic determinant twist equalizes the central characters. This twists adelic point values by nonzero scalars and preserves $p$-unit actions and angles.

## Two large twisting orders and exact $p^2$

Keep the minus system fixed, with angular character $\lambda$ up to inverse. Galois conjugacy of the plus system through automorphisms fixing the original marked point and the bounded dyadic central character gives $\gg\varphi(m)$ exponents $a\in(\mathbf Z/m)^\times$ for $\gamma_+^a$. This is the bounded cyclotomic intersection proved in the preceding paper. Its normalizer sign is rational, so it is unchanged by conjugation. Write $M=\langle\gamma_+\rangle$, and let $t$ be the order of $\lambda M$. Every element of $\lambda^{\pm1}M$ has order divisible by $t$. If $t>m^{1-\delta}$, both required orders already suffice. Otherwise $|\langle M,\lambda\rangle|=mt\le m^2$, and in this cyclic group at most $2m^{1-\delta}\tau(mt)$ exponents make at least one of the two orders too small. This is $o(\varphi(m))$. Choose the corresponding conjugate plus system. Its $p$-type is inequivalent to that of the minus system, since equality up to the finite Weyl action would trivialize one of the two angular quotients.

The product of the plus vector with the holomorphic reflected contragredient of the minus vector is nonzero at $x$, of trivial central character and $N^-$-sign. Its finite $p$-representation has no copy of $1$ by Schur's lemma on the two inequivalent types. The finite Steinberg has no $C$-fixed vector by transitivity on $\mathbf P^1(\mathbf F_p)$. A nonzero weight-two spectral projection at $x$ thus has exact $p$-conductor exponent two. The split diagonal Petersson period on the full adelic quotient is nonzero, by pairing that projection with the product. The Harris--Kudla theorem and dihedral tensor-product factorization give the asserted two central values. The differential belongs to the negative line over the Cartan double cover. This construction retains the dyadic level and does not assert simultaneous standard nonvanishing over the actual quadratic Cartan field.

## References

- F. Cléry, G. van der Geer and S. Grushevsky, [*Siegel modular forms of genus 2 and level 2*](https://arxiv.org/abs/1306.6018), theta constants and duplication.
- M. Harris and S. S. Kudla, [*On a conjecture of Jacquet*](https://arxiv.org/abs/math/0111238).
- [Original angular support](R2119-large-angular-order-and-nonzero-primitive-gaussian-weight-one-values-at-every-original-cartan-graph.md) and [three-center and exact-conductor argument](R2119-three-nonzero-central-values-on-the-original-normalizer-quotient-from-gaussian-weight-one.md).
