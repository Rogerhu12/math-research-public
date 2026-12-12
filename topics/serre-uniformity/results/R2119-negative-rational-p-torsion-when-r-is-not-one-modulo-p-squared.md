# Negative rational p-torsion when the auxiliary prime is not one modulo p squared

Let $p>37$ and $r\ge5$ be distinct primes, $Y=Y_r$, $J=J(Y)$ and $Z$ the sum of the cusp differences of the [one-line theorem](R2119-both-rational-cusp-signs-and-the-old-new-intersection-at-every-prime.md).

**Theorem (proved).** If
$$
                              r\not\equiv1\bmod p^2,                 \tag{1}
$$
then
$$
        J(\mathbf Q)[p^\infty]^{w_r=-1}
                 =\langle Z\rangle_p\simeq\mathbf Z/p^{1+v_p(r-1)} .
$$
More generally, if there is an extra rational negative $p$-primary point then $r\equiv1\bmod p^2$. At level $r$ and weight $p-1$ there must be a characteristic-zero newform reducing to the coefficient-one Eisenstein difference $E^*_{p-1}(z)-E^*_{p-1}(rz)$ at a place over $p$. A stronger condition on its definite quaternionic realization is given in §4. The assertion here leaves the case $r\equiv1\bmod p^2$ open.

## 1. What an extra point gives at $r$

In the geometric component group at $r$ the class $Z$ generates the full $p$-primary part, of order $p^{1+v_p(r-1)}$, by §3 of the one-line theorem and the chain interpolation in the [positive dual new proof](R2119-exact-positive-dual-new-torsion-away-from-six-p.md). Since $Z$ has that exact $p$-primary order, an extra rational negative $p$-primary point gives a nonzero rational negative point $x$ of order $p$ specializing to the identity component. Specialization is injective on this torsion. We claim its image in the abelian quotient $J_X^2$ of the identity component is zero. Otherwise we get nonzero $p$-torsion there carrying $T_\ell=\ell+1$ for every $\ell\nmid pr$ by Eichler–Shimura and the action on the two normalizations. The $p$-torsion of $J_X$ at $r$ lifts over the maximal unramified extension by good reduction. The good-Hecke action on it is thus a reduction of the characteristic-zero action. This would give a congruent level-$p^2$ form, since the missing relation at $r$ can be restored by simultaneous Chebotarev for those level-$p^2$ representations unramified at $r$. This contradicts the [exclusion at level $p^2$ in characteristic $p$](R2119-no-residual-eisenstein-system-in-characteristic-p-at-level-p-squared.md).

We have a rational toric $p$-point. On the torus the involution $w_r$ acts on the graph by negative Frobenius permutation of the supersingular nodes. Indeed the branches are exchanged and at a supersingular point the degree-$r$ quotient is Frobenius with its transported marking. All the supersingular vertices are rational over $\mathbf F_{r^2}$, using models with Frobenius $-r$. Thus if $w_r=-1$, rationality of the toric point forces $r\equiv1\bmod p$. Explicitly on geometric torus coordinates Frobenius is the permutation times the $r$-power map, while $w_r$ is the same permutation times inversion.

In what follows take $r\equiv1\bmod p$. Write $f_0:Y\to X_0(r)$ for forgetting the $p$-marking. We have
$$
                              (f_0)_*x=0 .
$$
Indeed it is rational $p$-torsion on $J_0(r)$ specializing to the identity component. By Mazur's prime-level theorem (*Modular curves and the Eisenstein ideal*, 1977) all this torsion is cuspidal and specializes injectively at $r$. The injectivity here also follows from the two-branch argument of the one-line theorem applied to $X_0(r)$, with cusp divisor relation $(r-1)(\infty-0)$ and vertical coefficient difference $12$.

## 2. A zero-sum lift of the toric function

Use the full projective $p$-basis curve $\mathscr Y$ with an $r$-line and both geometric pairing components, and $G=\mathrm{PGL}_2(\mathbf F_p)$, $N$ the nonsplit normalizer. Pull $x$ back to this curve. It remains nonzero since $|N|=2(p+1)$ is prime to $p$. The character group of the geometric torus on each component is the lattice of degree-zero sums of supersingular markings. This is the graph description of the generalized Jacobian: a line bundle trivialized on both original branches is given by gluing scalars at the nodes up to a common scalar. Chains inserted in resolving a coarse node have no Jacobian and one takes the product of the transitions along the chain.

Let $\Omega$ be the set of isomorphism classes of supersingular elliptic curves in characteristic $r$ with full projective $p$-basis. Fix an identification $\mu_p(\overline{\mathbf F}_r)\simeq\mathbf F_p$ and write gluing ratios additively. The pulled-back toric point gives a nonzero $N$-invariant class in
$$
   \operatorname{Fun}(\Omega,\mathbf F_p)/K,\qquad
   K=\{\text{constants on each of the two pairing components}\}.
$$
As a $G$-module $K=\mathbf1\oplus\epsilon$, where $\epsilon$ is determinant squareclass. The $G$-span $V$ of this class has $T_\ell=\ell+1$ for $\ell\nmid pr$. Here $T_\ell$ is the sum over $\ell$-lines, transporting the basis along each isogeny. This follows on the nodes by pullback and norm of gluing scalars, since a prime-to-$r$ cyclic marking is étale on the elliptic stack and there are no residual automorphisms at full projective $p$-level. Duality gives the same correspondence in either direction.

**Lift claim.** There is a function $y\in\operatorname{Fun}(\Omega,\mathbf F_p)^N$ representing the pulled-back point with
$$
                         \sum_{g\in G/N}g y=0                       \tag{2}
$$
as an actual function, before reduction modulo $K$.

We give details since the vanishing only modulo constants would not suffice. Choose a rational divisor $D$ representing $x$. The obstruction in $\operatorname{Br}(\mathbf Q)$ vanishes since it is killed by $p$ and also by the degree $e=(p-1)/2$ of a rational cusp orbit. On the regular semistable model at $r$ take its multidegree-zero extension. This exists since the component vanishes. Its restrictions to every normalization are trivial since the reduction is toric. We may choose the rational divisor so its closure realizes this extension and misses all cusps and all nodes and the preimages of the nodes of the coarse models. For detail, tensor the chosen extension and the trivial bundle by the same sufficiently high power of a relatively ample line bundle. On the special fibre prescribe nonzero values at these finitely many closed points for both sections by Serre vanishing and lift the sections. On any contracted chains the line bundle extension of $x$ is trivial. One may choose the ample twist to be a high power of the pullback of the $j$-line bundle on the contracted model, finite over the $j$-line, and use sections nonzero on the entire contracted locus, since a line bundle of degree zero on each member of a rational chain descends through its contraction. Equivalently the multidegree-zero extension is pulled back from the line bundle on the coarse semistable model by the usual contraction invariance of the relative degree-zero Picard functor. Approximation of the resulting two generic sections by rational ones in their finite-dimensional spaces over $\mathbf Q$ preserves these open conditions. The quotient of their divisors has the stated properties.

Choose rational functions $f,g$ with $\operatorname{div}f=pD$ and $\operatorname{div}g=(f_0)_*D$. The norm of $f$ to $X_0(r)$ divided by $g^p$ is constant. It is a rational $p$-th power by evaluation at $\infty$, since the cusp indices are all $p$. Normalize $g$ so that this constant is one. The rational $p$-th root is unique as $p$ is odd. Consequently at **both** cusps $c=\infty,0$,
$$
                        g(c)=\prod_{d\mid c}f(d),                   \tag{3}
$$
the product over the geometric cusp fibre without multiplicities. Scale $f$ by a rational scalar to have zero vertical order on the regular model. This is possible by the multidegree condition and the kernel of the intersection matrix. The scalar does not obstruct the norm normalization since $\deg f_0=pe$.

On the two original branches write the reductions as $f_i=c_i h_i^p$, with $h_i$ rational functions over $\mathbf F_r$, since the restrictions of $D$ are principal. Their constants have ratio a $p$-th power over $\mathbf F_r$. Indeed compare at a connecting chain, where $f$ is a unit and constant on every inserted component. The ratio is a $p$-th power over $\mathbf F_{r^2}$ by the field of the supersingular markings, so also over $\mathbf F_r$ since $p$ is odd. Rescaling $f$ by a rational unit and adjusting $g$ as before, take $f_i=h_i^p$. The branch norms $N_i h_i$ divided by $g_i$ are then constants in $\mu_p$. This uses compatibility of the norm at the generic point of a branch, where the map is the ordinary forgetful map with separable auxiliary $p$-marking. At the cusp on each branch the norm of $h_i$ is the product of the $h_i(d)^p$, since the ramification indices there are $p$. By (3) this equals $g_i(c)$, so
$$
                                N_i h_i=g_i .
$$
At a supersingular node downstairs the two branch values of $g$ agree, as $g$ is a unit there. Indeed its horizontal divisor misses the nodes and its vertical orders are zero by the norm, so this also holds on the normal coarse model. The logarithm of the ratio of the two $h_i$ at each full marking, up to a common sign, now gives $y$. The branch values are compared at the two ends of the same edge, identifying the nodes downstairs in the same way. The product of the ratios over all normalizer markings of a fixed elliptic curve is one by the two branch norms. At an extra-automorphism vertex the ramification multiplicity in the norm is the index of the marked stabilizer in the elliptic stabilizer, exactly the multiplicity when counting all normalizer markings before quotienting by automorphisms. This proves (2).

## 3. An elementary projective module argument

Work over $k=\overline{\mathbf F}_p$ and extend all function spaces to $k$. Use $D_0=\operatorname{Sym}^{p-3} k^2\otimes\det$, a simple $G$-module. We recall that the simple modules of $G$ in defining characteristic are
$$
       S_{n,d}=\operatorname{Sym}^n k^2\otimes\det^d,\qquad
           0\le n\le p-1,\qquad n+2d=0\bmod p-1 ,
$$
by the defining-characteristic classification for $\mathrm{GL}_2(\mathbf F_p)$ and the central condition. The only use of projective covers below can be seen explicitly.

The projective cover $P$ of $\mathbf1$ has successive factors $\mathbf1,D_0,\mathbf1$, with simple socle and simple top. To see this, consider $\operatorname{Sym}^{2p-2} k^2$. The subspace obtained by multiplying the two $p$-th powers of the variables by all forms of degree $p-2$ is a copy of $k^2\otimes\operatorname{Sym}^{p-2}k^2$ on the finite group. Its quotient is the trivial line by inspection at the middle monomial. The subspace splits into $\operatorname{Sym}^{p-1} k^2$ and $D_0$ by the ordinary multiplication map and its differential splitting since $p-1$ is a unit. The Steinberg summand $\operatorname{Sym}^{p-1} k^2$ is projective and injective, as it is free on restriction to the order-$p$ unipotent Sylow $U$. Removing it gives an extension $M$ of $\mathbf1$ by $D_0$ whose restriction to $U$ is a single block of size $p-1$. Indeed the invariants of the unipotent shear on homogeneous forms of degree $2p-2$ have dimension two, by the invariant polynomials $X,Y^p-X^{p-1}Y$ for $Y\mapsto Y+X$.

Now $H^2(G,k)=0$. Restriction injects into the invariants of $H^2(U,k)$ under its normalizer by transfer. This one-dimensional space has nontrivial diagonal character by the action on the cyclic group $U$ (or the Bockstein from degree one). As $D_0$ is self-dual, the dual extension $0\to\mathbf1\to M^\vee\to D_0\to0$ extends along $D_0\to M$ to an extension $0\to\mathbf1\to P\to M\to0$ by the exact sequence of Ext. Its restriction to $U$ is a single block of size $p$: a lift of a generator of $M|_U$ maps after one difference to a generator of the quotient $D_0|_U$ inside $M^\vee|_U$, hence to a generator of that block of size $p-1$. Thus $P$ is projective, indecomposable and has top $\mathbf1$. This proves the assertion.

The permutation module $L=k[G/N]$ is projective since $p\nmid|N|$. It contains $P$ once, because its trivial quotient has multiplicity one in the top. The total multiplicity of the trivial composition factor in $L$ equals
$$
             \dim\operatorname{Hom}_G(P,L)=\dim(P^\vee)^N=2.
$$
Indeed $N$-invariants are exact and $D_0^N=0$. With nonsplit torus eigenvalues $z,z^p$, the monomial weights for $D_0$ have exponents $p-3+(p-1)i+(p+1)=(p-1)(i+2)$ for $0\le i\le p-3$. None is trivial.

It follows that the complement of $P$ in $L$ has no trivial composition factors. The sum of the basis vectors spans the socle of $P$, since $L^G$ is one-dimensional. The $G$-span $\widehat V$ of $y$ is a quotient of $L$ killing this socle by (2). If it contains a trivial submodule, that submodule splits off. Indeed divide first by the image of the complement of $P$. The resulting quotient of $P/\mathbf1=M$ still contains the trivial submodule and hence is $\mathbf1$, since $M$ is nonsplit. This gives a retraction. On $K$ the two characters have Hecke eigenvalues $\ell+1$ and $\epsilon(\ell)(\ell+1)$, since degree $\ell$ multiplies the pairing exponent by $\ell$. Choose a prime $\ell\nmid pr$ nonsquare and different from $-1$ modulo $p$. Replacing $y$ first by
$$
                      \frac{T_\ell+(\ell+1)}{2(\ell+1)} y
$$
preserves its image and (2), and makes $\widehat V\cap K$ a subspace of the trivial line. Indeed applying this operator to the original span cannot bring a vector outside $K$ into $K$ since it acts as one on $V$, and it kills the sign line. By the preceding splitting calculation, every nontrivial simple submodule of $V$ now lifts to an actual simple submodule of functions. The lifts have $T_\ell=\ell+1$ for every good $\ell$, since the difference lands in the trivial character and a nontrivial simple has no map there.

We also need to exclude trivial submodules of $V$. The geometric toric specialization identifies the original $\mathbf F_p$-span with rational $p$-torsion on the full projective curve, since specialization at $r$ is injective on the rational $p$-torsion and all changes of basis are defined over $\mathbf Q$. A nonzero trivial submodule, also after scalar extension, would thus give a nonzero $G$-fixed rational toric point $v$ of order $p$ there.

Such an invariant class is the sum of a pullback from $J_0(r)(\mathbf Q)$ and an integral multiple of the pullback of $Z$. Here are the details. On one connected component the group $H=\mathrm{PSL}_2(\mathbf F_p)$ has cyclic Sylow $p$, so the obstruction to linearization of a fixed $p$-torsion line bundle vanishes by restriction to the Sylow, just as in the [negative torsion proof away from $6p$](R2119-all-negative-rational-torsion-on-the-one-line-curve-away-from-six-p.md). The stabilizers over the two cusps have order $p$, all other stabilizers have order dividing six. After taking the sixth power, one can remove the stabilizer characters above the two cusps by integer multiples of the reduced cusp fibres, since a uniformizer at such a cusp has faithful character. The resulting line bundle descends. If the integer coefficients subtracted are $i,j$, degree zero before subtraction gives $i+j=0\bmod p$ by the degree of the cover and the two ramification indices $p$. Thus only the difference of the two reduced fibres is needed modulo pullbacks. This is the restriction of the pullback of $Z$: the map from full projective level to normalizer level has cusp index one. Multiplying by an inverse to six modulo $p$ gives the claimed expression over the algebraic closure. The other connected component has the same expression by $G$-invariance. The base class is rational by rationality of the difference and injectivity of base pullback, the latter by the perfectness argument in the negative torsion proof.

Writing this expression as $\pi^*z+iZ_{\rm full}$, with $\pi$ the full forgetful map, one obtains
$$
                     pz=-i[\infty-0]\quad\text{in }J_0(r)(\mathbf Q)
$$
since $p Z_{\rm full}=\pi^*[\infty-0]$. By Mazur, as $p\mid r-1$, this forces $p\mid i$. Hence $v$ comes entirely from base rational $p$-torsion. Its specialization on components is injective. On either connected cover the pullback of the cusp difference has component coefficient the degree of that connected cover times the difference of the two original vertices. The order of the latter away from six is that same degree times $(r-1)/12$, in the sense of prime-to-six valuations, by the vertical discriminant calculation applied to this cover. Thus the pullback retains the full $p$-order on components. This contradicts toric specialization and excludes a trivial submodule.

Finally $\operatorname{Sym}^{p-1}k^2$ cannot occur as a submodule of $V$, since it is injective and has zero $N$-invariants. Indeed it is the Steinberg summand of the permutation module on the $p+1$ lines and the nonsplit torus is transitive. A direct summand without $N$-invariants cannot occur in a module generated by such invariants.

## 4. Weight transfer

Choose a simple submodule $S_{n,d}$ of the nonzero $V$, lifted as above into actual functions, with $0\le d\le p-2$. Thus there is an embedding of $S_{n,d}$ into the simultaneous $T_\ell=\ell+1$ eigenspace of functions on $\Omega$ for $\ell\nmid pr$.

We recall the normalization for the definite quaternionic weight transfer. On every geometric supersingular curve in characteristic $r$ choose a $p$-adic Tate basis, with the same compatible primitive Weil roots. Evaluating the embedding of $S_{n,d}$ on these bases yields a collection of degree-$n$ homogeneous polynomials, viewed as functionals on $\operatorname{Sym}^n k^2$. Concretely if $F_E(v)$ is the evaluation of the function associated to $v$ on the marked $E$, then for the matrix $M_\phi$ of $\phi:E\to E'$ in these bases the change of basis has action $\operatorname{Sym}^n(M_\phi)\det(M_\phi)^d$ in the argument $v$. For an automorphism the determinant is one. For a degree-$\ell$ isogeny the determinant is $\ell$. Hence the quaternionic operator
$$
      \mathcal T_\ell F_E(v)=
             \sum_{A\subset E[\ell],\,|A|=\ell}
                       F_{E/A}\big(\operatorname{Sym}^n(M_{\phi_A})v\big)
$$
has eigenvalue $\ell^{-d}(1+\ell)$. Matrices here are reduced modulo $p$ when acting on $v$. The collection is nonzero, as $G$-equivariance recovers all markings from the chosen ones.

This is the usual algebraic modular form model for the definite quaternion algebra ramified at $r,\infty$ with maximal order level, under the Deuring correspondence. The polynomial action uses precomposition by the isogeny on the Tate module and no unitary scalar. Under Jacquet–Langlands this is the Fourier normalization at weight $n+2$: omitting that polynomial action's central factor $\ell^{n/2}$ would give the weight-two unitary normalization instead. Equivalently in the ideal description the operator sums substitutions by the norm-$\ell$ generators between the local lattices, with a scalar matrix $c$ acting by $c^n$. One may fix the determinant trivializations by the Weil pairing as above, since changing bases of determinant one just conjugates the substitutions. These are the classical polynomial Brandt operators (Deuring correspondence and algebraic modular forms for quaternion orders as in J. Voight, *Quaternion Algebras* (2021), on Brandt matrices and supersingular curves, and H. Jacquet and R. Langlands, *Automorphic Forms on GL(2)* (1970), on the definite Jacquet–Langlands correspondence). The integral collection space is a direct sum of invariant polynomial lattices under automorphism groups of orders prime to $p$. It therefore reduces onto the polynomial collection space used here, with the integral operators just displayed.

For $n>0$ all its characteristic-zero constituents give weight $n+2$ cusp forms of level $r$, trivial character, new at $r$. Lifting the maximal ideal in the finite integral Hecke image gives a normalized such $f$ at a place over $p$ with
$$
                     a_\ell(f)\equiv\ell^{-d}(1+\ell)
                                  \qquad(\ell\nmid pr).              \tag{3}
$$
If the degree is zero the only remaining simple is the determinant sign. For $n=0,d=(p-1)/2$, the same argument gives a weight-two form with (3), since the constant collection has eigenvalues $\ell+1$ inconsistent with $\ell^{-d}(1+\ell)$ at a nonsquare prime different from $-1$. Thus we can allow this latter case temporarily in the argument below.

The residual trace relation (3) gives $a_r(f)\equiv1$. Indeed the semisimplified residual representation is the sum of the cyclotomic powers of exponents $-d$ and $1-d$ by Chebotarev and Brauer–Nesbitt. At $r$ the trace on a Frobenius lift in the Steinberg representation is $(1+r)a_r(f)$ and $r\equiv1\bmod p$.

## 5. Filtration at tame level

Let $j$ be the representative of $-d\bmod p-1$ in $[0,p-2]$. If $j=0$, then $n=0$ or $p-1$ and we get one of the two excluded simples. Thus $1\le j\le p-2$. Put
$$
                 E=\frac{r-1}{24}+
                     \sum_{\nu\ge0,\ r\nmid b}\sigma_1(b)q^{r^\nu b}
$$
with $b\ge1$. This is the level-$r$ weight-two Eisenstein form with sign of coefficients chosen positive. It is cuspidal after reduction since $r\equiv1\bmod p$. The Hecke recursions of (3) and $a_r(f)\equiv1$ give the identity of reduced expansions
$$
          \bar f-\overline{a_p(f)}(\bar f^{\sigma^{-1}})^p=\theta^j\bar E,
                            \qquad\theta=q\,d/dq .                 \tag{4}
$$
Here $\sigma$ acts on coefficients by $p$-Frobenius, so $(\bar f^{\sigma^{-1}})^p$ has expansion $\bar f(q^p)$. This uses $n=2j\bmod p-1$ and $r^j=1\bmod p$.

Here is the needed filtration argument. Put $H=\overline E_{p-1}$, the Hasse invariant with constant one, and let $B$ be the reduction of $E_2 E_{p-1}-12\theta E_{p-1}/(p-1)$ of weight $p+1$. It has expansion $E_2$ modulo $p$ and does not vanish at any supersingular point, by the simple Hasse zeros and the modular derivative formula. For an integral form $F$ of weight $w$, the modular derivative
$$
               H\big(\theta F-w E_2F/12\big)+(w/12)B F
$$
read after reduction realizes $\theta\bar F$ in weight $w+p+1$. At a supersingular point where $\bar F$ is nonzero this form is nonzero if $p\nmid w$. The starting form $\bar E$ is nonzero somewhere on the supersingular locus because otherwise it would be divisible by $H$, impossible by its weight. Since $p$ divides none of $2+i(p+1)$ for $0\le i<j\le p-2$, the right side of (4) occurs in weight $2+j(p+1)$ with no factor $H$.

On the left the weight $k=n+2$ satisfies $2\le k\le p+1$. Remove any $H$-factor of $\bar f$ by dividing, giving a form of weight $k'$ with $2\le k'\le p+1$ (weight zero is excluded by cuspidality). If $a_p(f)$ reduces to zero the left has weight $k'$ without $H$-factor, impossible since $2+j(p+1)>p+1$. Otherwise the left is realized in weight $pk'$ without $H$-factor, by multiplying its first term by $H^{k'}$. Such weights are unique since for two congruent weights one compares by multiplying the smaller form by a power of $H$ and applying the expansion principle. We conclude
$$
                         2+j(p+1)=pk'.
$$
Modulo $p$ this gives $j=p-2$, and hence $d=1$, $n=p-3$, $k=p-1$. This also eliminates the temporary determinant-sign case.

Let $E_k^*=-B_k/(2k)+\sum_{a\ge1}\sigma_{k-1}(a)q^a$ denote the coefficient-one Eisenstein series at $k=p-1$. The form $F=E_k^*(z)-E_k^*(rz)$ is integral by its expansion at infinity and good level. Its coefficients of indices prime to $p$ reduce to those of $f$ by (3) and $a_r(f)\equiv1$. Therefore $\theta(\bar f-\bar F)=0$. By the same modular derivative identity this difference vanishes at every Hasse zero and is divisible by $H$. The resulting weight-zero form has zero constant, so $\bar f=\bar F$. In particular the constant of $F$ at the opposite cusp reduces to zero. After the determinant-normalized $W_r$ it is
$$
                       -\frac{B_k}{2k}
                              \left(r^{k/2}-r^{-k/2}\right).
$$
The Bernoulli factor has $p$-valuation $-1$ by von Staudt–Clausen. The parenthesis has valuation $v_p(r-1)$ since $p\nmid k$ and $r\equiv1\bmod p$. Thus $v_p(r-1)\ge2$. This proves the stated restriction.
