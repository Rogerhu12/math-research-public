# Simultaneous nonvanishing for a prescribed quadratic twist on one auxiliary isogeny tree

**Proved.** Let $p>37$ be a prime, $k=\mathbf Q(i)$ and $\chi=\chi_{-4}$. Take any quadratic Hecke character $\delta$ of $\mathbf Q$, including the trivial character. In particular $\delta$ may be the true binary character of an exceptional elliptic curve, or its product with the true Cartan character. Fix a marked interior complex point $x$ of the modular tower, a nonsplit Cartan at $p$ with normalizer $N$, and either character $\epsilon$ of the quotient of $N$ by the Cartan. Choose any prime $\ell\equiv3\bmod4$ distinct from $p$ (in particular $\ell=3$ is allowed).

There is a weight-two trivial-central-character cusp representation $\sigma$ with exact conductor $4\ell^a p^2$ for some $a\ge0$. A differential in this representation is nonzero at the given point with a suitable $\ell$-marking. At two it transforms by the sign of $\mathrm{GL}_2(\mathbf F_2)$ and at $p$ by the prescribed $\epsilon$ on $N$. In unitary normalization,
$$
 L(1/2,\sigma\delta)\ne0,\quad
 L(1/2,\sigma\delta\chi)\ne0,\quad
 L(1/2,\operatorname{BC}_k(\sigma\delta)\otimes\nu^2)\ne0 ,
$$
where $\nu$ can be prescribed as any faithful character of
$$
          (\mathbf Z[i]/p)^\times/(\mathbf F_p^\times\langle i\rangle)
$$
viewed as a Gaussian ray character. In particular its order is $(p-\chi(p))/2$. The auxiliary marking need not descend to the original field of definition.

## 1. A finite tensor with the required compact types

The Gaussian ray character is well-defined because $k$ has class number one and the local character kills the units. It is trivial on the scalar ideles. Conjugation sends $\nu$ to its inverse. The weight-one theta representation $\pi=\operatorname{AI}_k^{\mathbf Q}\nu$ is cuspidal, with central character $\chi$. Its only nontrivial self-twist is $\chi$, since on the Artin side
$$
             \operatorname{End}(\operatorname{Ind}\nu)
                      =1\oplus\chi\oplus\operatorname{Ind}\nu^2
$$
and the last term is irreducible because the order of $\nu$ exceeds four.

Use the two representations $\pi$ and $\pi^\vee\delta$ with holomorphic weight-one vectors at infinity. Take spherical vectors at good primes and any nonzero smooth initial vectors at $\ell$. We specify the following tensors for the diagonal compact groups at the remaining places. The two inputs before twisting the second form dual compact models. Thus a matrix unit in the endomorphism representation gives a tensor, and after the twist the action is multiplied by $\delta(\det)$.

At an odd prime $r\ne\ell,p$ ramified in $\delta$ the untwisted representations are unramified principal series. The compact models contain the permutation module on $\mathbf P^1(\mathbf Z/r^2)$. The ordered pair $X=\langle e_1\rangle$, $Y=\langle e_1+r e_2\rangle$ has stabilizer with square determinant modulo $r$, because its matrices are upper triangular with equal diagonals modulo $r$. Sum the matrix units on this orbit with coefficient $(\det g/r)$ for the image by $g$. This is well-defined and nonzero, since the original matrix unit has coefficient one. Each row and column has sum zero on its reduction fibre: for fixed $X$ the other points $Y$ have nonzero tangent coordinate $t$ and the entries are proportional to $(t/r)$. The operator belongs to the tensor of the fibrewise augmentation with its dual. Twisting by $\delta(\det)$ makes it invariant. This works at all external primes simultaneously.

At two the representation has a principal-series model with characters $\mu,\mu\chi$, where $\mu$ is unramified: $\nu_2$ is unramified over $k_2$ and extends via norm from an unramified character. At level $2^b$ with $b$ large the compact model is a line bundle on the finite projective line with Borel stabilizer acting by $\chi$ on one diagonal entry. In its endomorphisms seek $\lambda=\operatorname{sgn}\cdot\delta(\det)$. If $\delta$ and $\chi$ agree on units, take the pair of coordinate lines. On its diagonal stabilizer the sign is trivial and the ratio of fibre characters is $\chi(\det)$. Otherwise $\eta=\delta\chi$ has unit conductor exponent $n=2$ or $3$. Put $h=n-1$ and $b\ge h+3$. The ordered pair of lines $\langle e_1\rangle,\langle e_1+2^h e_2\rangle$ has stabilizer consisting of upper triangular matrices with entries $a,c,d$ satisfying $d\equiv a+2^h c\bmod 2^{b-h}$. Write $t=1+2^h c/a$. The sign is $(-1)^c$, the determinant character is $\delta(t)$, and the ratio of fibre characters is $\chi(t)$. Since $\eta(t)=(-1)^c$, this ratio equals $\lambda$ on the stabilizer. The projection of the matrix unit to $\lambda$ is nonzero by the same disjoint-orbit calculation with fibre factors. Twisting the second input leaves the pure sign type.

At $p$ take the finite type $\tau$ of $\pi$. The character of the split diagonal ratio is regular when $p$ splits, giving a principal series of dimension $p+1$. When $p$ is inert the regular character gives a cuspidal of dimension $p-1$. Scalar units act trivially. Every nonidentity element of the projective normalizer is regular semisimple, so $|\operatorname{tr}\tau(g)|\le2$ there by the finite character table. The multiplicity of $\epsilon$ in $\operatorname{End}(\tau)\otimes\delta(\det)$ is at least
$$
                  \frac{(p-1)^2-4(2p+1)}{2(p+1)}>1.
$$
The multiplicity of the full compact trivial type is at most one by Schur's lemma. Take a nonzero vector of the $\epsilon$-space orthogonal to that trivial summand. It is Cartan invariant. On an unramified principal series the first principal-congruence vectors have type $1\oplus\mathrm{St}$, and $\mathrm{St}$ has no Cartan invariants since the nonsplit Cartan acts transitively on the projective line. Thus a nonzero spectral component of the product with these types cannot be spherical at $p$. The first principal-congruence invariants force conductor exponent at most two. Exponent one would give an unramified twist of Steinberg, already excluded. At two the finite sign is cuspidal and forces exponent two.

## 2. Nonzero evaluation at the chosen point

The finite tensor is nonzero in the external product of two automorphic spaces. Its restriction to the determinant classes reached from $x$ must be justified. Choose a common compact open subgroup $U_0$ fixing all its component vectors. In the idele group take the open subgroup $H$ generated by $\mathbf Q^\times$, positive real scalars, squares, $\mathbf Q_\ell^\times$ and $\det U_0$. The quotient $\mathcal D$ is a finite elementary abelian two-group. On the automorphic quotient restricted to determinants in a given coset of $H$ the squared Petersson norm of a vector in either representation is its total squared norm divided by $|\mathcal D|$. Indeed expand the coset indicator in characters of $\mathcal D$. All nontrivial characters in the expansion are quadratic and trivial at $\ell$. None is a self-twist, since $\chi(\ell)=-1$. Their inner products vanish by orthogonality of distinct cuspidal representations. Polarization gives the corresponding inner-product identity. Restriction of the external tensor product to any two specified reachable determinant cosets is therefore injective.

Strong approximation for $\mathrm{SL}_2$ gives exactly these determinant cosets as the obstruction to reaching a component by varying the archimedean and $\ell$ components, allowing central scalars and $U_0$. Inside each component reached this way the $\ell$-Hecke orbit of the chosen point is dense. Indeed the stabilizer away from $\ell$ of any fixed finite representative contains the two rational unipotent subgroups with parameters in $b\mathbf Z[1/\ell]$ for a suitable nonzero integer $b$. They generate a subgroup dense in $\mathrm{SL}_2(\mathbf R)$ by density of these parameters. Moving the $\ell$ component absorbs their local $\ell$ actions. The fixed weights and central characters make vanishing independent of the allowed frame changes.

Vary the two $\ell$ components independently. These evaluations are dense in the product of the two reachable sets, so the nonzero restricted tensor has nonzero evaluation at a pair of such translates. Translate its arguments accordingly at $\ell$ and multiply on the diagonal. The result is a weight-two holomorphic cusp form nonzero at $x$, with the required compact types at every place other than $\ell$. Only a finite level at $\ell$ is used because the translated vectors are smooth.

The spectral expansion at a common level has some component nonzero at $x$. The Petersson projection to this representation has positive squared norm, so at least one summand has a nonzero triple period against a vector in that component. A. Ichino, [*Trilinear forms and the central values of triple product L-functions* (2008)](https://doi.org/10.1215/00127094-2008-052), implies nonvanishing of the triple product central value. The endomorphism decomposition in §1 and quadratic induction give exactly the three displayed factors. This uses a global nonzero period and does not infer global nonvanishing from local trilinear models alone.

## 3. A precise limitation on lowering the auxiliary level

Take for example $\delta=\chi_8$ or $\chi_{-8}$. The two standard root numbers satisfy
$$
                    w(\sigma\delta\chi)/w(\sigma\delta)
                              =-(-1)^{a_\ell(\sigma)} .
$$
Indeed at two the parameter has tame inertia of order three and determinant one. Both characters $\delta_2$ and $\delta_2\chi_2$ have conductor exponent three. The local calculation of [the binary sign theorem](R2119-the-binary-sign-forces-an-exact-level-four-times-p-squared-zero-at-every-original-point.md) gives the ratio $-1$. The archimedean discrete series is unchanged by the sign twist. At odd primes $\chi$ is unramified, giving $\chi(q)^{a_q(\sigma\delta)}$, which is one at $p$ by the even conductor. Hence $a$ must be odd. For two distinct inert auxiliary primes the resulting spectra are then disjoint: each representation is ramified at its own auxiliary prime and unramified at the other. If $a>0$ the full trace along the auxiliary marking kills the differential since there is no spherical vector there.

The conclusion concerns one variable quadratic twist at a time. It does not imply that the positive-level differential survives unmarked trace, is a unit at a prescribed residue place, or gives rank zero over the whole auxiliary marking field.
