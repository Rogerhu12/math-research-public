# One doubling on an original rational line forces its phase-free Miller correction to generate the entire torsion-label field

Fix the curve $A:y^2=x^3+225$ over $K=\mathbf Q(\sqrt{-3})$, an old point $U$ of prime order $\ell\ge7$, and $N=p^b$ on the strong ordinary ray away from the old data. Put $W_0=[N]U$. For $S\ne O$ in $A[N]$ use the corresponding [genuine Fourier radical](2026-12-13-one-moving-chord-recovers-the-exact-miller-radical-and-fixed-coordinate-derivatives-recover-arbitrarily-many-simultaneous-conductor-digits.md) $\beta(P)=s_\chi(Q+U)/s_\chi(U)$, with $[N]Q=P$. Its $N$-th power is the Miller quotient $M_S(W_0+P)/M_S(W_0)$.

For every nontorsion point $P\in A(K)$, the single doubling correction
$$
                  D_{P,S}=\frac{\beta(2P)^N}{\beta(P)^{2N}}
$$
satisfies
$$
                      K(U,D_{P,S})=K(U,S)                                \tag{1}
$$
as soon as the $K(U)$-orbit of $S$ has more than $18$ points and the two CM units $-1,\omega$ are available over $K(U)$ on $A[N]$. Here $\omega$ is a primitive cube root of unity in $\operatorname{End}_K(A)$. For all sufficiently large $p$ these scalars are available. The bound is independent of the choice and height of $P$. In particular on every original rational line the correction at a doubly primitive label generates a field of degree $\gg_{A,U}\varphi(N)^2$. The same assertions hold after increasing $K(U)$ by any field over which the indicated scalar actions and orbit bound still hold.

## A fixed degree-two function

There is a unique rational function $f$ with $f(O)=1$ and
$$
       \operatorname{div}f=[W_0]+[W_0+2P]-2[W_0+P].
$$
Indeed the divisor has degree zero and zero group-law sum. All three support points are distinct and $O$ is outside its support. At $S\in A[N]\setminus\{O\}$ the function is finite and nonzero since $W_0$ has order $\ell$ and the other support points are nontorsion. The supports of this divisor and $\operatorname{div}M_S=N([S]-[O])$ are disjoint. Weil reciprocity therefore gives
$$
          D_{P,S}=M_S(\operatorname{div}f)
                            =f(\operatorname{div}M_S)=f(S)^N.            \tag{2}
$$
Thus the correction is already in $K(U,S)$. In particular every possible choice of roots or division points gives exactly the same element in (2). This also gives an explicit rational function for the abelian correction in the [uniform height comparison](2026-12-13-the-exact-miller-radical-on-the-original-division-fiber-has-canonical-height-up-to-an-absolute-additive-constant.md) on a single rational line.

## A degree-six plane curve separates torsion labels

Work over characteristic zero. Put $R=W_0+P$ and take the map
$$
           \Phi(X)=\big(f(X):f(-X):f(\omega X)\big).
$$
The three pole points $R,-R,\omega^{-1}R$ are distinct, and each is a double pole of its unique coordinate. The zero sets consist of the corresponding unit translates of $W_0$ and $W_0+2P$. The torsion zeros are distinct because $\ell\ge7$ and the norm of the difference of two of these units is at most $4$. The three nontorsion zeros are distinct since $P$ is nontorsion. No pole of any coordinate is a zero of another: such an equality would make an endomorphism of the form $u-2v$ kill $P$ modulo torsion for two units $u,v$, whereas $u-2v\ne0$. These assertions show that clearing the polar divisor gives a basepoint-free linear series of degree $6$ and that the sections are linearly independent by their separate poles.

The fiber over any coordinate vertex is the single corresponding pole. For example the two other coordinates have no common zero away from all poles, and at $R$ both ratios to $f$ vanish to order exactly two. Factor the map through the normalization of its plane image. Over a coordinate vertex there is just one point of that normalization, since there is just one point of $A$ over it. Its ramification index for the cover from $A$ is the entire degree of the cover and divides $2$ by the order of either displayed ratio. If the degree were two, its deck involution would fix $R$ and $-R$. Every nonidentity involution of an elliptic curve in characteristic zero with a fixed point is $X\mapsto T-X$, as follows by translating that point to $O$. Fixing both $R$ and $-R$ forces $[4]R=O$, which contradicts nontorsion. Thus $A$ is the normalization of the plane image and this image has degree six.

Its arithmetic genus is ten and its normalization has genus one. Over the algebraic closure the sum of the local delta invariants is nine. At a point of the image with $r\ge2$ distinct preimages one has $\delta\ge r-1$, for example by comparing the independent branch constants with the common value on the singular local ring. Hence the total number of source points that coincide with a different point under $\Phi$ is at most $2\cdot9=18$. The argument works uniformly for every nontorsion $P$.

## Descent through all root-of-unity phases

Suppose that $S,S'\in A[N]\setminus\{O\}$ and $f(S')^N=f(S)^N$. The ratio $z=f(S')/f(S)$ lies in $\mu_N$. Choose Galois elements over the coefficient field inducing multiplication by $-1$ and by $\omega$ on all of $A[N]$. Each action has determinant $1$, thus fixes $\mu_N$ by the Weil pairing. Applying the elements to $f(S')=z f(S)$ shows that the pairs in the other two coordinates have the same scalar $z$. Therefore $\Phi(S')=\Phi(S)$. If $S'\ne S$, the geometric set of at most eighteen source points contains $S$ and every one of its conjugates over the field of definition of $\Phi$. When the orbit exceeds eighteen this is impossible. Applied to Galois conjugates of $S$ the conclusion proves (1), and it also excludes collisions with unrelated $N$-torsion labels.

For the CM curve over $K$ the image on full torsion has finite index and is open in the adelic CM units. Passing to the fixed field $K(U)$ preserves openness. Consequently all unit actions on the two $p$ factors, trivial outside $p$, occur for every sufficiently large split $p$. This supplies the two required scalars and the full doubly primitive orbit at every $p^b$. Equality (1) concerns the actual multiplication correction for doubling a rational point. Its field is abelian over $K$ and can be large whether or not the conductor-dependent original graph numerator has a nontrivial Kummer character.
