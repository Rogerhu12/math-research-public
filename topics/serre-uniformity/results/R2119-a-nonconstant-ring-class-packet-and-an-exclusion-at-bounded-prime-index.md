# Nonvanishing on a full ring-class packet and an exclusion at primes of bounded prime index

**Original-input scope correction.** The conditional packet identities and spectral estimates below retain their proofs. For an original noncube Mordell coefficient, every admissible level has $b_X\ge(p-1)/6$, so $p>4b_X^2$ and its refinements never hold for $p>37$. Every explicit $A_{16m^3}$ example is separately excluded by its dyadic cube class, including the examples with positive rational rank. For cube coefficients, the integral conductor-one vertex forces quaternion discriminant $2$ and $2$ ramified in $K$. The genus-aggregation hypotheses in §5 then have no cube input at all. In the class-number-one construction only $K=\mathbf Q(i),\mathbf Q(\sqrt{-2})$ remain, and the old original discriminant lower bound makes the small-mass range bounded for both the untwisted and $p^*$-twisted target. Every fixed $K$ has the same bounded-range conclusion even without a class-group hypothesis; the precise necessary bound for varying $K$ still permits its discriminant to grow. See [the complete correction, §§1–6](R2119-the-dyadic-cube-class-and-the-actual-level-cost-of-the-mordell-target.md). These spectral estimates therefore provide no claimed new unbounded original-input coverage in those ranges. They do not exclude curves outside their size hypotheses or solve the general cube branch.

Let $E/\mathbf Q$ be non-CM, let $p>37$, $p\equiv1\bmod6$, be an actual nonsplit-Cartan-normalizer prime, and let $K$ be its quadratic rotation field. Write $M=\mathbf Q(\sqrt{-3})$, $K\ne M$, $J=j(E)$, $n=p+1$, $d=\gcd(12,n)/2$, $t=n/d$. The original $p$-neighbor points $Y_U$ belong to $B(D_E)$, where $B:y^2=x^3-1728\Delta_E$ and $D_E=\mathbf Q(\mathbf P E[p])$. Fix a rational elliptic curve $A$ and a $K$-isogeny $B\to A$ (reversing the direction with a dual is allowed). Suppose

$$
          h_K=1,\qquad u_K=[\mathcal O_K^\times:\{\pm1\}]=d.       \tag{1}

$$
In particular the rational character field of the star remains the true $K$. Our conclusions use the whole conductor-$p$ packet, without any condition on the central value for the trivial character or on the rank of $A(K)$.

Suppose there is a definite quaternion algebra $\mathcal B/\mathbf Q$ containing $K$ and an open compact level $U$, containing the integral scalar units, satisfying these requirements. Its reduced-norm image is $\widehat{\mathbf Z}^{\times}$. The weight-two newform of $A$ has a nonzero, trivial-central-character quaternionic transfer at level $U$. The conductor-one point $x_0$ can be chosen with $\widehat{\mathcal O}_K^\times$ fixing its level representative. At the tested $p$, $A$ is good, $\mathcal B$ is split and $U_p=\mathrm{GL}_2(\mathbf Z_p)$ in integral coordinates identifying this local lattice with $\mathcal O_{K,p}$. The algebra, the transfer and the level away from $p$ can be fixed before the test. Conjugating the embedding or the level to normalize $x_0$ is harmless. At a further good split place of $K$ used below we take maximal level.

Write $X$ for the finite set of quaternionic classes at this level, with probability mass $\mu(x)$ proportional to its reciprocal stabilizer order modulo scalars, and put $b_X=1/\min_x\mu(x)$.

**Theorem.**

1. If $p>4b_X^2$, some **nontrivial** character of $\operatorname{Gal}(H_p(K)/K)$ has nonzero central value $L(A/K,\chi,1)$. Its whole rational order is missing from the original orbit in $B(D_E)\otimes\mathbf Q$. Consequently
   
$$
   \log\operatorname{den}J\le {p(p-1)\over4}
           \log\!\left({p(n-1)\over p-1}\right),\qquad
   h(J)\le {p(p-1)\over4}\log\!\left({p(n-1)\over p-1}\right)
                  +C_0p\log(2n).                                    \tag{2}
   
$$
   In particular every nonintegral original input under these hypotheses has Cartan depth exactly one. The missing order need not be a predetermined primitive order.
2. Fix $s\ge1$ and suppose $p+1=s\ell$, $\ell\ge5$ prime, $(\ell,s)=1$. Fix any good prime $v$ of $A$ split in $K$, prime to the quaternion discriminant and level. At that place choose maximal level and $x_0$ corresponding to the lattice $\mathcal O_{K,v}$. All such original inputs, whether $J$ is integral or not, satisfy
   
$$
       p\le\max\left\{v,\ P_0(2s),\
             4 b_X^2 [v^{s-1}(v+1)]^2\right\}.                     \tag{3}
   
$$
   Here $P_0(2s)$ is the absolute fixed-short-sum threshold for at most $2s$ signed labels; its use for integral as well as nonintegral sources need not be effective. Thus the first layer itself is excluded above this fixed bound. The geometric support used in (3) is separately proved for every order divisible by $\ell$. A single faithful component would not suffice.
3. Independently of original-input realizability, there is an explicit collection of transfer levels for $3$ inert in $K$ and
   
$$
   A=A_{16m^3}:y^2=x^3+16m^3,\quad
   m>0\ \text{odd squarefree},\quad m\equiv1\bmod4,\quad (m,6D_K)=1.
   
$$
   For $p\nmid6m$, put $I_m=\prod_{q\mid m}q(q+\chi_K(q))$, with $I_1=1$. One may take $b_X\le 3 I_m$ in (2) and (3). When $p+1=2\ell$, $\ell\ge5$ prime and $J$ is nonintegral, there is moreover a fully effective first-layer exclusion
   
$$
               p>\max(36I_m^2,64)\quad\Longrightarrow\quad
                      \text{no such original input}.                 \tag{4}
   
$$
   At integral $J$ the formal implication has the additional fixed threshold $P_0(4)$. By the dyadic correction, no actual $B$ can be in the indicated $K$-isogeny class, so (4) adds no original exclusion. Positive Mordell–Weil rank for infinitely many of these target twists is an independent construction and does not make the full original-input hypotheses compatible.

Section 5 also removes the class-number-one and unit-index equality in (1) when the original ideal class group has exponent at most two, with the stated local conditions at its ramified primes. It covers every odd fundamental discriminant and both actual quotient indices; the additional dyadic case at index two retains its explicit Artin condition. The true aggregation over the entire kernel is constructed there, with the bound obtained by replacing $b_X$ by $b_XJ_K$.

## 1. From the original marks to a period array

The full projective image gives $\operatorname{Gal}(D_E/K)=C_n$. The original principal-ideal/inertia theorem gives $D_E^{C_n[d]}\subset H_p(K)$, with cyclic degree $t$ over $K$. On the other hand the ring-class formula at the inert prime gives $[H_p(K):K]=h_K(p+1)/u_K=t$ under (1). Thus these are the same field, and $T=\operatorname{Gal}(H_p(K)/K)=C_n/C_n[d]$. The full rotation inertia at $p$ has order $n/e$ with $e\mid3,n$, hence $e=1$; every nontrivial subextension over $K$ of this packet is ramified at $p$. Since $p>3,\ p\equiv1\bmod3$, $KM/K$ is unramified there, and $M$ is not contained in any of the character fields $K_\chi$.

Let $x_1$ be one index-$p$ lattice neighbor of $x_0$. For any transfer vector $f$ at level $U$, let

$$
                      {\cal E}_p f(a)=f(a x_1),\qquad a\in T .

$$
Use the ideal-class parametrization $T=\operatorname{Pic}(\mathbf Z+p\mathcal O_K)$; choice of reciprocity convention may invert the entire parameter. At $p$ the unramified quadratic unit group acts transitively on the $p+1$ directions, with stabilizer $\mathbf Z_p^\times(1+p\mathcal O_{K,p})$. Since $h_K=1$, each ideal class has a representative supported at $p$. Quotienting by global units repeats each toric value $u_K$ times among the $p+1$ raw directions. This describes the full array even if several of the raw neighbors have identical global quaternionic class. The value $f(a x_1)$ is well defined because the order units are in the stabilizer. This argument only needs the compact containments at the other places, and at $p$ uses the exact stabilizer.

The toric period for $\chi$ is a nonzero Haar scalar times the Fourier coefficient of ${\cal E}_p f$ at $\chi$ or its inverse. All other vector and archimedean factors are included by taking $f$ itself on the adelic quotient. A nonzero coefficient implies $L(A/K,\chi,1)\ne0$ by the definite Waldspurger formula. If the local signs do not match this algebra the period vanishes by local multiplicity one and the Tunnell–Saito criterion. Under the CM-field condition just verified, Nekovář's Theorem A' implies $A(K_\chi)^\chi\otimes\mathbf C=0$ for a nonzero central value (equivalently use the inverse convention). The original $K$-isogeny respects this eigenspace. Thus a character visible in the original marks kills this coefficient **for every vector $f$**. Conversely one nonzero Fourier coefficient excludes the entire rational order: the rational cyclic span of the original points contains all primitive conjugates of any order which occurs. These implications, including auxiliary-prime existence in Nekovář's theorem, are proved in the [toric-divisibility result](R2119-a-missing-quadratic-rotation-and-an-integer-toric-period-divisor-at-the-coefficient-prime-twist.md). See also [Nekovář, Theorem A'](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf) and [Cai–Shu–Tian, §2, (2-1)](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf).

## 2. Positivity of each entry of one Hecke operator

On the finite set $X=\mathcal B^\times(\mathbf Q)\backslash\widehat{\mathcal B}^\times/(\widehat{\mathbf Q}^\times U)$, $T_p$ is the unnormalized sum over the $p+1$ cyclic neighbors. Its matrix has nonnegative integer entries. It is self-adjoint for $\mu$: the inverse double coset differs by a central factor, which acts trivially. Its constants have eigenvalue $p+1$. Every one-dimensional automorphic constituent factors through reduced norm. The quotient of finite rational ideles by positive rational scalars and all integral units is trivial; reduced norms of rational elements of a definite quaternion algebra are precisely the positive rationals. Together with the hypothesis on $\operatorname{nrd}(U)$, this makes the constants the full one-dimensional part. In the orthogonal complement Jacquet–Langlands transfers every constituent to a weight-two cuspidal representation. Ramanujan–Petersson bounds every $p$-eigenvalue there by $2\sqrt p$, including on the entire space of vectors fixed at the other places. See [Jacquet–Langlands, §16](https://doi.org/10.1007/BFb0058988), [Martin, §1, (1.5) and the paragraph on the Eisenstein space](https://intlpress.com/site/pub/files/_fulltext/journals/mrl/2017/0024/0006/MRL-2017-0024-0006-a011.pdf#page=10), and [Deligne, La conjecture de Weil I, Theorem (8.2)](https://www.numdam.org/article/PMIHES_1974__43__273_0.pdf#page=31).

For $x,z\in X$, apply this norm bound to the centered indicator of $z$ and then evaluate at $x$. It gives

$$
 (T_p1_z)(x)\ \ge\ (p+1)\mu(z)
          -2\sqrt p\,\sqrt{\mu(z)(1-\mu(z))}
                           \sqrt{(1-\mu(x))/\mu(x)} .

$$
In particular $p>4b_X^2$ makes every entry strictly positive. From any $x_0$ a single Hecke step therefore visits every element of $X$. By §1 these are all values of the true conductor-$p$ packet, and the linear evaluation map $f\mapsto{\cal E}_p f$ is injective on the space of functions on $X$. A nonzero vector of a cuspidal transfer is nonconstant. Its packet must consequently have a nontrivial Fourier coefficient. This proves the first assertion. For a missing whole rational order $m>1$, the original sparse-height theorem uses $s_m=(n/m)2^{\omega(m)}\le n$, giving (2) at once. A genuine nonintegral second Cartan layer has a pole $q\ge2p^2-1$ with $p^2\mid-v_q(J)$; its denominator contradicts (2). See the [original common-norm sparse-height theorem](R2119-a-sparse-cyclotomic-norm-for-missing-cm-rotation-characters-at-all-places.md).

## 3. Extra transfer vectors along one split segment

Choose a place $v$ as in part 2 and different from $p$. Identify $K_v=\mathbf Q_v\oplus\mathbf Q_v$ with diagonal matrices inside $M_2(\mathbf Q_v)$. A change of integral basis accomplishes this because $\mathcal O_{K,v}$ decomposes the original $v$-lattice into its two rank-one summands. For the local unitarized representation let $w_0$ be a unit spherical vector and $g=\operatorname{diag}(v,1)$. For any $k\ge1$ the $k+1$ vectors

$$
                         w_0,\pi_v(g)w_0,\ldots,\pi_v(g^k)w_0

$$
are linearly independent. Indeed, setting $c_j=\langle\pi_v(g)^j w_0,w_0\rangle$, the radial neighbor sums on the tree give $c_0=1,\ (v+1)c_1=a_v(A)$, and $v c_{j+1}=a_v(A)c_j-c_{j-1}$ for $j\ge1$: one neighbor moves towards the origin and $v$ move away. Both roots of its characteristic equation have modulus $v^{-1/2}$, by Hasse, so $c_j\to0$, including in the repeated-root case. A dependence would make the forward cyclic space for this unitary $g$ finite dimensional. On that space one has $c_j=\sum_\lambda b_\lambda\lambda^j$ for finitely many unit eigenvalues, $b_\lambda\ge0,\ \sum b_\lambda=1$. The Cesàro limit of $|c_j|^2$ is $\sum b_\lambda^2>0$, a contradiction.

These vectors are fixed by the intersection of the stabilizers of the segment's vertices from $0$ through $k$. Within $\mathrm{GL}_2(\mathbf Z_v)$ it is the subgroup whose upper right entry belongs to $v^k\mathbf Z_v$. Its index $I_v(k)=v^{k-1}(v+1)$ is the cardinality of $\mathbf P^1(\mathbf Z/v^k)$. It contains the full integral diagonal torus, so the compact toric condition and norm surjectivity persist at the refined level $U(k)$. Tensoring with one fixed nonzero vector at the other places gives $k+1$ independent global transfer functions. One can start with a pure tensor: fixed-vector spaces of a product of compact local groups in the restricted tensor product admit such choices. The change of level gives

$$
                          b_{X(k)}\le I_v(k)b_X .

$$
To see the inequality, use the mass of each old class before normalizing, $1/w_x$. Over it the $I_v(k)$ choices are acted on by the old finite stabilizer, so the sum of the new masses is $I_v(k)/w_x$ and every new stabilizer is a subgroup of the old one. The same argument applies to general compact finite-index refinements containing the same scalar units.

For $p>4I_v(k)^2 b_X^2$ the packet evaluations of these $k+1$ functions are linearly independent by §2. Let $\mathcal Z$ be the set of characters of $T$ with $L(A/K,\chi,1)\ne0$. Fourier transformation and §1 give, already for a single actual $p$,

$$
                           \#\mathcal Z\ \ge\ k+1.                    \tag{5}

$$
In particular at least $k$ nontrivial characters, counted individually, are missing from the original star. The proof controls the dimension of a space of toric vectors even when the period at conductor one vanishes.

For (3), take $k=s$. Each order $m\mid t$ with $\ell\mid m$ has the shape $m=c\ell,\ c\mid s/d$; indeed $d\mid s$ and $\ell\nmid s$. Trace the **original** star over the subgroup of order $n/m$; in the quotient of order $m$ apply $1-\sigma_r$ for an element of order $r$ for each distinct prime $r\mid m$. On cyclic characters this operator retains exactly order $m$: it annihilates every character trivial on any of the order-$r$ subgroups. Lift operators to the original group after the trace. The resulting sum has exactly $(n/m)2^{\omega(m)}$ distinct original labels with coefficients $+1$ or $-1$, because the chosen cyclic subgroups form their direct product in the quotient. This length is at most $2s$. For $p>P_0(2s)$ each of these projected sums is nontorsion by the original fixed-short-sum theorem. Thus every corresponding Fourier coordinate of **each** transfer vector vanishes. The remaining coordinates, the characters of order dividing $s/d$, span a space of dimension only $s/d$. This contradicts (5) and proves (3). This use of fixed-length nonvanishing for all the possible orders introduces no varying support. See [large fields for short sums of original neighbors and simultaneous primary support](R2119-large-fields-for-short-sums-of-original-neighbors-and-simultaneous-primary-support.md).

## 4. An independent level construction and its positive-rank CM curves

All vector, mass and rank calculations in this section are independent statements. Its explicit $A_{16m^3}$ original-input applications are empty by the correction linked at the beginning.

Write $A_1'=A_{16}$, whose weight-two newform is in the isogeny class of conductor $27$. On the quaternion algebra ramified at $3,\infty$ the order of Pacetti and Tornaría has two classes of weights $2,1$ and quaternionic eigenfunction taking values $2,-1$. At 3 it contains the integers of the unramified quadratic extension: the element $(i+ij)/2$ squares to $-1$ in their presentation. At every other prime the order is maximal. Thus if $3$ is inert in $K$ one can embed $K$ in that algebra and choose the conductor-one toric point with all $\mathcal O_{K,q}^\times$ in its conjugated level. At 3 this uses the unramified quadratic integer ring just exhibited, and at all split quaternionic primes it uses the lattice $\mathcal O_{K,q}$. Its norm on units is all $\mathbf Z_3^\times$ at 3, and at the other primes maximal-level determinants give all units. Details of the weights, integral function, and embedding are in the toric-divisibility result cited in §1, based on [Pacetti–Tornaría, §2](https://www.cmat.edu.uy/~tornaria/pub/Pacetti-Tornaria-CompositeLevels.pdf).

For $q\mid m$, use the subgroup

$$
       U_q=\mathcal O_{K,q}^\times(1+qM_2(\mathbf Z_q))
                  \ \subset\ \mathrm{GL}_2(\mathbf Z_q).

$$
The torus here is either split or unramified nonsplit; its norm onto $\mathbf Z_q^\times$ is surjective. The reduction of this subgroup is the complete split or nonsplit Cartan in $\mathrm{GL}_2(\mathbf F_q)$, so its index is $q(q+1)$ or $q(q-1)$, respectively. Change no other level. This gives the claimed index $I_m$, retaining full norm and toric unit conditions. The old total mass is $1/2+1=3/2$, and every new stabilizer modulo the scalar units has size at most two. Hence the reciprocal least normalized mass is at most $3I_m$.

Here the twisted transfer really occurs at this compact level. At $q\mid m$ translate the spherical vector of the *untwisted* local representation over its $q+1$ neighbor lines. The map from $\mathbf C[\mathbf P^1(\mathbf F_q)]$ to the representation carrying basis vectors to translates is $\mathrm{GL}_2(\mathbf Z_q)$-equivariant: replacing a lattice representative by right multiplication by a maximal-compact matrix or by a rational central scalar preserves the spherical vector. Its restriction to the augmentation space is injective. That space is irreducible over $\mathbf C$, by double transitivity. If its image were zero all the translates would be the same vector of the original norm. Their sum is $a_q(A_{16})$ times the spherical vector, contradicting $|a_q|\le2\sqrt q<q+1$.

The ramified local quadratic twist $\delta_{m,q}\circ\det$ of the newform restricts to the Legendre symbol of the torus norm on units. There is a line in the augmentation transforming by exactly this quadratic character. In the nonsplit case the torus modulo scalars acts regularly on all the neighbor lines. In the split case it acts regularly on the $q-1$ nonzero affine slopes. In each case the character in question is nontrivial and trivial on scalars, so take the signed sum on that free orbit and zero off it. The coefficients sum to zero; its image in the local representation is nonzero by injectivity. Twisting makes this vector invariant by $U_q$. Elsewhere the given twist is unramified at the finite primes outside $m$ (as $m\equiv1\bmod4$), preserving all the fixed-vector conditions. Tensoring gives a nonzero form of the transfer of $A_{16m^3}$. It may be taken integer-valued, with

$$
                             \|f_m\|_\infty\le 2\prod_{q\mid m}(q+1).

$$
Indeed start with the two-valued global form. At each $q\mid m$ take the indicated signed sum of right translations by the individual neighbor representatives. The unramified spherical line was one dimensional at that factor, so the successive operations realize the nonzero tensor just proved. Finally multiply by the global quadratic character $\delta_m\circ\operatorname{nrd}$ on the adelic argument; its values have absolute value one. Twisting respects the global quotient as $\delta_m$ is an idele class character. This verifies part 3's assertions about (2) and (3).

For the entirely effective two-index case $n=2\ell$ one has $d=u_K=1$. A nonintegral true input supplies the order-$\ell$ projection from the original two-point trace as proved in §4 of the toric-divisibility result, using the common Tate chart, its reflected affine coordinate, and $q\ge2p-1$. The order-$2\ell$ projection is nonzero by the original coefficient-place theorem for every $J$. Thus the Fourier array for $f_m$ can have only the constant and quadratic coordinates. Its values are two integers $a,b$ on the even and odd indices respectively, each repeated $n/2$ times; equality between them is allowed. At $p>36I_m^2$, positivity of all entries makes $x_0$ occur among these values, so relabel them to have $a=f_m(x_0)$. The spherical eigenrelation now gives

$$
                             \tfrac n2(a+b)=a_p(A_{16m^3})\,a .

$$
For $p>\max(36I_m^2,64)$, $4\|f_m\|_\infty<\sqrt p$. For $m=1$ this follows from $\|f_1\|_\infty=2$; otherwise each $q\mid m$ is at least 5 and $(q+1)/(q(q-1))\le3/10$, so $8\prod_{q\mid m}(q+1)\le(12/5)I_m$. The displayed identity implies $|a+b|<1$ by Hasse. Thus $a+b=0$, and $a_p(A_{16m^3})\ne0$ because $p$ splits in $M$, is good and ordinary. Hence $a=b=0$. Every class would then have $f_m=0$, contrary to the construction. This proves (4). If $J$ is integral, the order-$\ell$ projection is still nonzero for $p>P_0(4)$ by the fixed-short-sum theorem. See [a faithful rotation character at the coefficient prime of every original curve](R2119-a-faithful-rotation-character-at-the-coefficient-prime-of-every-original-curve.md).

Finally take $K=\mathbf Q(\sqrt{-7})$ and positive $x\equiv1\bmod12$. Set $r=x^3+16=mz^2$ with $m>0$ squarefree. Then $r\equiv1\bmod4,\ r\equiv2\bmod3,\ 7\nmid r$ (the cubes mod 7 are $0,1,-1$); hence all the stated odd twist and coprimality conditions hold. The rational point $(rx,r^2)$ on $A_{16r^3}$ transfers to $A_{16m^3}(\mathbf Q)$. Over $\mathbf Q(\sqrt r)$ its image on $A_{16}$ has abscissa $x$. Only finitely many such points can be torsion: they have degree at most two and canonical height zero on the fixed curve, so Northcott applies. Infinitely many distinct $m$ occur since, for each fixed $m$, $x^3+16=mz^2$ has only finitely many integral solutions by Siegel. Each positive-rank target permits infinitely many distinct rational pairs $c_4,c_6$ with $c_6^2=c_4^3+16m^3$, using multiples of its point. The associated smooth rational curves $y^2=x^3-(c_4/48)x-c_6/864$ realize these source invariants; $J$ varies, and hence all but finitely many choices have non-CM rational $J$. This verifies only compatibility with a nontorsion rational source point before imposing exceptional-prime conditions. The dyadic proof shows that none of these constructed source curves can satisfy the original $p\equiv1\bmod6$ exceptional-prime hypothesis. Thus the level costs and positive-rank construction do not instantiate bounds (2)–(4). The abstract variable-level estimates remain conditional.


## 5. Every class fixed by complex conjugation, both original quotient indices, and the full aggregation over the true kernel

**Scope of the formal aggregation theorem.** The proof below gives a conditional identity and mass estimate. A cube original Mordell coefficient cannot satisfy its good-reduction hypotheses at the ramified primes of $K$: the actual conductor-one vector would force $2$ to ramify in $K$ and the target to be bad there. For a noncube original coefficient the weaker mass threshold already fails. The complete local and discriminant arguments are in the linked scope correction; the algebraic aggregation does not remove either obstruction.

The degree equality (1) is unnecessary in the following setting. Let $K=\mathbf Q(\sqrt{d_K})\ne M,\mathbf Q(i)$, with $d_K<0$ squarefree, and suppose every ideal class has order dividing two. Let $\mathcal R$ be the set of primes ramified in $K$ and put

$$
                     J_K=\prod_{q\in\mathcal R}(q+1).

$$
Keep the actual $p,E,B,A,C_n,d,t$ and the definite transfer data in the theorem. Suppose in addition that $A,\mathcal B,U$ are unramified or split-maximal as appropriate at every $q\in\mathcal R$: $A$ is good, $\mathcal B_q=M_2(\mathbf Q_q)$, and $U_q$ is maximal. In particular the characteristic of such a place is distinct from the inert prime $p$. Any one of the following hypotheses suffices:

* $d=1$;
* every ramified prime divides $d_K$ (all odd fundamental discriminants and also even squarefree $d_K$);
* $d=2,\ d_K$ is odd and $2$ ramifies in $K$, and the unramified Artin symbol of the dyadic ramified prime ideal of $K$ is trivial in $F=D_E^{C_n[2]}$.

Then **parts 1 and 2 hold with $b_XJ_K$ in place of $b_X$**, for every such actual rotation field and transfer. In particular the results apply to every odd fundamental $D_K$ of ideal class group exponent at most two and both genuine indices $d=1,2$; the order of that class group does not replace the norm index in the bound. The maximum in (3) uses a good split $v\nmid D_K$ outside the given levels. For the explicit $A_{16m^3}$ transfers, retain $3$ inert, $(m,6D_K)=1$ and use $b_X\le3 I_m$ as before. This gives the upper alternatives $p\le36I_m^2 J_K^2$ or a missing nontrivial order, and the bound $\max\{v,P_0(2s),36I_m^2J_K^2 I_v(s)^2\}$ when $p+1=s\ell$. These are formal costs for the independent transfer construction; the $A_{16m^3}$ original-input family is empty at 2. For instance $K=\mathbf Q(\sqrt{-7})$ has $J_K=8$, but that fact does not supply an original example. Under the same formal hypotheses and $p+1=2\ell$, the nonintegral argument gives the conditional bound

$$
                p\ \le\ \max\{36I_m^2J_K^2,\
                                  64(2^{|\mathcal R|}I_m)^2\}.       \tag{10}

$$
The dyadic Artin condition in the third case is an explicit extra condition on $F$, not a claimed consequence of its degree.

Here is the proof. Normalize $x_0$ to the identity by conjugating the level/embedding as in §1. Write $\mathcal P=\operatorname{Pic}(\mathbf Z+p\mathcal O_K)$, $T=C_n/C_n[d]$ as before; this time the restriction $\mathcal P\longrightarrow T$ is a **surjection**, not in general an isomorphism. There are no extra units, so the local subgroup $P_p=\mathcal O_{K,p}^\times/(\mathbf Z_p^\times(1+p\mathcal O_{K,p}))$ inserts as a cyclic group of order $n$ in $\mathcal P$. It surjects onto $T$ by the full actual $p$-inertia, with kernel of order $d$. The kernel $H$ of $\mathcal P\to T$ has order $dh_K$, and $P_p$ surjects onto $\mathcal P/H$.

Choose for each $q\in\mathcal R$ a local uniformizer $w_q\in K_q$ of the quadratic ramified field, and view it as a finite idele supported only there. If $q\mid d_K$, choose $w_q=\sqrt{d_K}$ at $q$. In the ring class group $[w_q]$ has order at most two, since the square of the ramified ideal is the rational ideal $(q)$, and all local units at $q\ne p$ are ignored. The subgroup $G_0$ generated by these classes is elementary abelian of order $2^{|\mathcal R|}$; its image in the maximal-order class group is all of that group, and its kernel there is the unique involution $z$ in $P_p$. For clarity, in this assertion the product giving $z$ is over primes dividing $d_K$, omitting 2 when it ramifies but $d_K$ is odd. To verify the assertion, conjugation fixes every ideal class since it acts by inversion. If $\mathfrak a/\bar{\mathfrak a}=(\alpha)$, then $N\alpha=1$ (positive rational unit), so $\alpha=\delta/\bar\delta$ by Hilbert 90. Dividing $\mathfrak a$ by $(\delta)$ gives a conjugation-stable fractional ideal. Outside the ramified factors such an ideal is rational up to rational scalars; at the ramified factors squares are rational. For any principal product of distinct ramified primes its generator $z'$ has $z'/\bar z'\in\{\pm1\}$. It is either rational, giving the empty subset, or a rational multiple of $\sqrt{d_K}$, giving exactly the primes dividing $d_K$. These are the only relations in the maximal-order group. In $\mathcal P$ the latter product equals the class of the $p$-component $(\sqrt{d_K})^{-1}$ by division by this global element and by units at the other places. Its reduction is trace zero and noncentral at the odd inert $p$, so is the unique nontrivial involution on the $n$ directions. Thus this relation has not become an identity in $\mathcal P$. In particular $h_K=2^{|\mathcal R|-1}$.

If $d=1$, the image of $G_0$ in $T$ has order two: all its elements have order at most two and $z$ remains nontrivial. Its kernel in $G_0$ has order $h_K$, so

$$
                  H=\ker(G_0\longrightarrow T)

$$
in this case. Its precise index-two subgroup may depend on $E$.

If $d=2$, use also the true faithful projective character $\gamma$ of $\operatorname{Gal}(D_E/K)=C_n$, prior to quotienting. It is trivial on embedded rational ideles. Indeed the inclusion of rational ideles is the transfer from $G_{\mathbf Q}^{\rm ab}$ to $G_K^{\rm ab}$ under reciprocity. In a dihedral group with rotations $C_n$, transfer of a rotation is its product with its conjugate inverse, and transfer of a reflection is its square; both are identities. Hence for $q\mid d_K$ the actual $\gamma(w_q)$ has order dividing two **even if $\gamma$ ramifies at that prime**, because $w_q^2$ is a rational local idele. Its image in $T$ vanishes. When there is an extra dyadic prime not dividing $d_K$ we use exactly the trivial Artin condition stated above: $F/K$ is unramified there as a subextension of $H_p(K)/K$. We now have $G_0\subset H$, with both orders $2h_K$, so here $H=G_0$. In all the indicated cases **every term in the true aggregation** over the kernel can therefore be represented away from $p$ by a distinct subset of the fixed $w_q$. No class representatives of high or varying $p$-conductor have been silently inserted.

Let $f$ be a pure nonzero transfer vector, spherical at the ramified rational places $q\in\mathcal R$. Set

$$
              f_H=\sum_{S:\ [\prod_{q\in S}w_q]\in H}
                             \pi\!\left(\prod_{q\in S}w_q\right)f .     \tag{11}

$$
There is exactly one term for every member of $H$. For each $q$, $w_q$ carries the base local lattice to an index-$q$ sublattice, since $\mathcal O_{K,q}$ acts on it and $v_q(Nw_q)=1$. A spherical vector and its translate by this particular neighbor are linearly independent. If they were proportional, so would all $q+1$ translates be with the same scalar: the maximal compact acts transitively on the neighbors and fixes the base vector. Unitarity gives that scalar absolute value one, contrary to $ |a_q(A)|\le2\sqrt q<q+1$. Taking tensor products of these independent pairs proves independence of all the subset translates in (11). In particular $f_H\ne0$, regardless of the selected index-two subgroup or of the value of the untwisted maximal-order period. It is a cuspidal vector in the same representation. The level $U'$ which preserves every old vertex and its $w_q$-neighbor at $q\in\mathcal R$ has index $J_K$ in $U$. Each local edge stabilizer is conjugate to an Iwahori subgroup, contains all $\mathcal O_{K,q}^\times$ in the chosen embedding, and still has full determinant on units. Thus $b_{X'}\le b_XJ_K$.

For $u\in P_p$, commutativity of the torus and the disjoint supports of $u,w_q,x_1$ give the exact equality

$$
           f_H(u x_1)=\sum_{a\in H} f(a u x_1).

$$
Here $x_1$ has its only nonidentity component at $p$. In particular these $n$ local neighbor values factor through $T$, with equal fibers $d$. Their Fourier series on $T$ is exactly that of the original toric array aggregated over every class in the true $H$. Its coefficients are the full toric periods of $f$ for those $\chi$ factoring through the actual field $F$, up to a nonzero scalar. We have not replaced the sum on the right by a single value in an unobserved ideal class. If all nontrivial periods vanished, these neighbor values would be constant. By one-step positivity for $U'$ they include every value of the nonconstant function $f_H$. This proves (2) and the second-layer exclusion above the new threshold.

The auxiliary split segment in §3 is disjoint from $\mathcal R$, so (11) carries the $k+1$ independent split translates to $k+1$ independent vectors: their common complementary tensor is the same nonzero subset sum. At the doubly refined level one-step evaluation from $x_0$ again sees every class. The map into functions on $T$ given by these aggregated values is therefore injective on this $k+1$ dimensional space. The same argument with all orders divisible by $\ell$ yields (3). For (10), $p+1=2\ell$ forces $d=1$. The signed integer vector of §4 remains spherical at every $q\in\mathcal R$, and (11) is integer valued, with $\|f_H\|_\infty\le 2^{|\mathcal R|}\,2\prod_{q\mid m}(q+1)\le 2^{|\mathcal R|+1}I_m$ for $m>1$, with the same bound at $m=1$. It still has Hecke eigenvalue $a_p(A)$. Apply the even/odd argument of §4 to $f_H$ across the $n$ raw directions; this time the valid Fourier coordinates were obtained by (11). This proves (10). No assumption on the size of the original Mordell–Weil group or on the prior existence of an exceptional curve for a given $K,m,p$ enters these estimates.
