# A nonsplit Cartan Heegner twist at the varying bad primes of the rank-one Mordell curve

The final section extends (1) to all three dyadic valuations of the cube-free parameter. The proof first treats the good dyadic case.

Let $b$ be a cube-free noncube integer with $v_2b=2$, let $A:y^2=x^3+b^2$ have analytic rank one, and put $R=\prod_{q\ge5,\ q\mid b}q$, $F=\mathbf Q(\sqrt[3]{b})$, $d=\dim_{\mathbf F_2}\operatorname{Sel}_2(A/\mathbf Q)$. For $T_A=L'(A,1)/(\Omega_A\operatorname{Reg}A)$ let $\Sha(A)_{(6)}$ be the subgroup of order prime to $6$. Then
$$
 \#\Sha(A)_{(6)}\operatorname{Reg}(A)
 \ll_\epsilon 2^d |b|^{1/3}(2R)^{1/3+\epsilon}
 \ll_\epsilon \#\mathrm{Cl}(F)[2]\,(2R)^{1+\epsilon}.                  \tag{1}
$$
In particular the negative R2112 case with $d=1$ satisfies the exponent $1+\epsilon$ for every initial three-isogeny ratio. Its two actual $p$-Selmer classes and its condition $1+t<c_1p^{h/2}$ exclude $R\le p^{2-\epsilon}$ for sufficiently large $p$, using the regulator lower bound there. The same conclusion holds with $d$ bounded. In general one can insert the cubic class group theorem below. The construction uses two auxiliary fields with distinct local specifications.

## The dyadic denominator of the rank-one quotient

Write $N=\operatorname{cond}A$ and $\phi:A\to A':y^2=x^3-27b^2$ for the rational $3$-isogeny. The finite Sha and rank theorem at analytic rank one give $d$ odd: the rational $2$-torsion vanishes and the Cassels pairing makes $\dim\Sha(A)[2]$ even. Repeatedly use the four-cycle argument in the separate-Heegner-twists note. At each stage the curve $B$ is a quadratic twist of $A$ with the same $S_3$ two-torsion, of sign field $M=\mathbf Q(\sqrt{-3})$. If $\operatorname{Sel}_2(B)$ is nonzero, any one nonzero class yields the full affine $S_4$ extension, since $H^1(S_3,B[2])=0$ and the two-dimensional linear module is irreducible. Its intersection with the cyclotomic field of modulus $24N$ times any product of the earlier selected primes is $M$. Choose a new prime $\ell$ congruent to $-1$ modulo this modulus and having affine Frobenius a four-cycle. Then the nonzero class has nonzero image in the one-dimensional good unramified local line; the twist by $-\ell$ changes it to the transverse line. At all previous bad primes the new twist parameter is a local square, and the real $H^1(\mathbf R,B[2])=0$. Mazur–Rubin, Corollary 3.4(i), lowers the $2$-Selmer dimension by exactly one, also when some nonzero classes have zero localization. After $d$ steps $D_2=-\prod_i\ell_i$ is negative, fundamental, locally square at every prime of $6N$, and $\operatorname{Sel}_2(A^{D_2})=0$. At each new $\ell_i$ the resulting twist has type I$_0^*$, with component number $2$: the two-torsion Frobenius has exactly one nonzero fixed point and the residual cubic of the twist is the good cubic scaled by a unit. This also follows from Tate's algorithm after writing a good short model at $\ell_i\ge5$.

Burungale–Tian gives analytic rank zero. For the rank-zero quotient $T_{D_2}=L(A^{D_2},1)/\Omega_{A^{D_2}}$, the CM rank-zero BSD theorem gives $v_2(T_{D_2})\le d+O(1)$. At the primes of $R$ the old Tamagawa numbers are odd, and there are only bounded local changes at $2,3$. The ordinary Heegner identity (7) of the separate-Heegner-twists note and the uniformly bounded dyadic part of the original Manin coefficient yield
$$
                           -v_2(T_A)\le d+O(1).                              \tag{2}
$$
All $d$ new primes can be arbitrarily large.

## Choosing the three-isogeny ratio at the auxiliary field

Let $m$ count the primes $q\mid R$, $q\equiv2\bmod3$. Put $m_0=v_3(c_3(\phi))\in\{-1,0,1\}$, with $c_3$ as computed in formula (4) of the separate-Heegner-twists note. At every negative fundamental $D$ locally square at $6N$, the global ratio is $c(\phi_D)=3^{m_0-m}$: the real factor is one and the factor at $2$ is one since $v_2b=2$. For $D=D_2$, both isogenous curves have rank zero and finite Sha, and neither of the dual kernels has a nonzero rational point because $D_2,-3D_2$ are nonsquares. The ratio of the two Selmer orders is a square. Indeed the Cassels pairings identify the orthogonal of the image of the isogeny on the finite Sha groups with the kernel of the dual, so the ratio of the kernel orders is the ratio of the two square orders of Sha. Cassels's isogeny formula now makes $m_0-m$ even. Therefore
$$
                            k=(m-m_0)/2\ \in\{0,\ldots,m\}.                 \tag{3}
$$
For $m=0$ evenness forces $m_0=0$.

Choose any $k$ of the $m$ primes, forming $S$. In the new family of negative fundamental discriminants $D$, impose $(D,6N)=1$ and splitting at $2,3$ and every unselected bad prime. At $q\in S$ require that $D$ be an unramified nonsquare. These finite local conditions define a positive-density family of quadratic twists. The old Tamagawa numbers for the isogenous pair at each selected prime are $3$ and $1$. Indeed its types are IV or IV*, with splitting determined by the squareclass of $b^2$ after removing the even valuation, respectively that of $-27b^2$; $-3$ is a nonsquare. The unramified quadratic twist interchanges split and nonsplit for each of these component groups. Its local isogeny ratio thus changes from $1/3$ to $3$. Every new prime of $D$ contributes local ratio one, since it twists good reduction away from $6$. The global ratio is identically $3^{m_0-m+2k}=1$. The Bhargava–Klagsbrun–Lemke Oliver–Shnidman finite-local-condition average for $\phi_D$ is $2$. Choose a $D_3$ in this family with $\phi_D$-Selmer zero. The two kernel characters are nontrivial, so Cassels's identity gives the same vanishing for the dual, and $\operatorname{Sel}_3(A^{D_3})=0$. Burungale–Tian gives analytic rank zero. Its new Tamagawa numbers are $1,2,4$ at primes dividing $D_3$. Thus the CM rank-zero formula gives
$$
                          v_3(T_{D_3})\le \omega(R)+O(1).                   \tag{4}
$$
No primality, size or $2$-Selmer condition on $D_3$ is involved. The Heegner source for this field has nonsplit Cartan level at all $q\in S$.

## The exact local power of three in a correspondence degree

At a selected $q$, the local automorphic representation of $A$ is the depth-zero cuspidal representation induced from the unramified quadratic extension of $\mathbf Q_q$ with regular residual character of order three on the nonsplit torus. This follows directly from CM: $A_1$ is unramified at $q$ and the cubic twist is ramified of order three on units since $v_q b=1,2$. Inertia is prime to $q$ and Frobenius interchanges the two nontrivial cubic characters. The compact type is the finite cuspidal representation $V_\beta$ of $G=\mathrm{PGL}_2(\mathbf F_q)$ for the order-three character $\beta$ of $C=\mathbf F_{q^2}^{\times}/\mathbf F_q^\times$. Its dimension is $q-1$. Write $T$ for the split torus of order $q-1$. The standard character table gives
$$
 V_\beta|_C=\mathbf C[C]-\beta-\beta^{-1},\qquad
 \dim V_\beta^T=1,\qquad V_\beta|_U=\mathbf C[U]-1,
$$
where $U$ is the group of upper unitriangular matrices. These statements can also be read from the values $q-1$ at the identity, $-1$ on nonidentity unipotents, zero on regular split elements and $-\beta(z)-\beta(z)^{-1}$ on regular nonsplit elements. All character values are rational.

Put $n=q+1$ and choose a generator $c$ of $C$. On $V_\beta$ its eigenvalues are the $n$th roots, once each except the two primitive cubic roots. For
$$
             N_C=\sum_{i=0}^{n-1}\pi(c)^i,\qquad
             Q(X)=\frac{X^n-1}{(X-1)(X^2+X+1)}
$$
one has the operator identity $N_C=3Q(\pi(c))$, by evaluating at every eigenvalue. On a stable lattice over the integers of a sufficiently large finite $3$-adic splitting field, $Q(\pi(c))$ has nonzero reduction. To see this, the $U$-eigenspaces remain distinct in residue characteristic $3$ and have rank one. The split torus permutes the nontrivial frequencies transitively. Consequently the residual representation over the algebraic closure is irreducible. Its Brauer character is the reduction-character of the augmentation heart
$$
 H=\ker\big(\overline{\mathbf F}_3[\mathbf P^1(\mathbf F_q)]
        \longrightarrow\overline{\mathbf F}_3\big)/
        \overline{\mathbf F}_3\,\sum_{x\in\mathbf P^1} [x].
$$
Indeed on the $3$-regular elements its characteristic-zero character equals $\mathrm{St}-1$: at nonsplit elements of order prime to $3$ one has $\beta(z)=1$, and the other three types give the same values. The heart is itself irreducible by the same $U,T$ argument (the projective line has one fixed point and one regular $U$-orbit). Brauer–Nesbitt identifies the two residual representations. The $C$-action on the projective line is regular. In the polynomial model of its group algebra the augmentation ideal is generated by $X-1$, and its constant-sum line by $(X^n-1)/(X-1)$. Hence on the heart the minimal polynomial of $c$ is $(X^n-1)/(X-1)^2$, of degree $n-2$. The monic $Q$ has degree $n-3$ and therefore acts nontrivially. This proves the claimed integrality and primitivity even for arbitrarily large $v_3(q+1)$.

Let $e_T=|T|^{-1}\sum_{t\in T}\pi(t)$. It is integral at $3$ and its image is a line after reduction. We claim that for some $g,h\in G$
$$
       (q-1)\operatorname{tr}\big(e_T\pi(g)^{-1}(N_C/3)\pi(h)\big)
       \quad\hbox{is a $3$-adic unit}.                                      \tag{5}
$$
Over the residue field, write $e_T=v\otimes v^*$ with $v^*(v)=1$. The vectors $\pi(h)v$ span and so do the covectors $v^*\pi(g)^{-1}$ by irreducibility. The nonzero residual operator just proved gives (5). All these traces are rational, since they are rational combinations of the character values. Without the factor $1/3$ the matrix of (5) is real symmetric in $g,h$: in a unitary complex realization $e_T$ projects orthogonally onto a line and $N_C$ is self-adjoint. It is integral at $3$ and divisible by $3$ entrywise. Since $2$ is invertible modulo $3$, one of the quadratic values at $e_g$, $e_h$, or $e_g+e_h$ has valuation exactly one. The coefficients used to obtain this value are ordinary rational integers.

## Actual maps and Gross–Zagier

At $q\in S$ the split-torus model is the conjugate of the original $K_0(q^2)$ level by a single diagonal matrix with entries $q,1$ (or its inverse according to the lattice basis). This carries the original unit newvector to the $T$-fixed line in $V_\beta$. The split and nonsplit levels have the same full determinant image. Work on the full arithmetic level including all Weil-pairing components and quotient out the common scalar group. The split and nonsplit curves are then the quotients by $T$ and $C$. For every local $g$ the pullback to the full-level curve of the map to $A$ obtained from the split quotient may be translated by $g$ and summed over $C$. The sum descends to a $\mathbf Q$-morphism on the nonsplit quotient. Concretely it adds the images in $A$ of all the relabelled level structures in the $C$-orbit, which commutes with Galois on the full moduli problem. Every cusp maps to torsion, since it does so under the original modular parametrization $\varphi:X_0(N)\to A$. The same holds for any integral sum of these maps.

On pulled-back differentials this operation sends the local split vector $v$ to $N_C\pi(g)v$. The normalized invariant norm makes $\|v\|=1$; on an actual component of the nonsplit curve the change from the split curve's unnormalized Petersson integral is $|T|/|C|$. One way to verify this is to pull both integrals to the full arithmetic cover, sum them over all its geometric components, and divide by the degrees $|T|$ and $|C|$ of the two generic quotient maps. The degrees and pullbacks carry the same central-scalar factor, which cancels. Both quotients are geometrically connected. Consequently the bilinear contribution to the degree ratio for maps indexed by $g,h$ is
$$
 \frac{|T|}{|C|}\langle N_C\pi(g)v,N_C\pi(h)v\rangle
       =(q-1)\operatorname{tr}\big(e_T\pi(g)^{-1}N_C\pi(h)\big).           \tag{6}
$$
Here the target differential and its complex area cancel upon division by $\deg\varphi$. This equality equally follows from the product invariant inner product on the automorphic representation, with the same archimedean and away-from-$S$ vector. Taking at each selected prime the integral combination furnished by (5), expanding their tensor product as an integral sum of the global correspondences, yields a nonconstant $\mathbf Q$-map $f:X_{D_3}(N)\to A$ satisfying
$$
                 v_3\big(\deg f/\deg\varphi\big)=|S|.                       \tag{7}
$$
This argument uses actual maps to $A$, so no isogeny index on a new optimal quotient has been omitted.

Use Cai–Chen–Liu, *Heegner points on modular curves*, Theorem 2.14 (the explicit Cai–Shu–Tian Gross–Zagier formula). In their condition $(*)$ the ring conductor is $1$, $(D_3,N)=1$, and each inert level prime has conductor exponent two. Their order has precisely the nonsplit level in (6). For the trivial class character the formula contains the Petersson norm of the original normalized form on $\Gamma_0(N)$ divided by $\deg f$. The Heegner point sum over the Hilbert class field is a trace in $A(\mathbf Q(\sqrt{D_3}))$. When normalizing a map to vanish at a cusp, its change from our map is translation by a torsion point. Its height is the same as the height of the trace of our actual $\mathbf Q$-map, without any torsion-order multiplier. Equivalently multiply the map by the order of its cusp value; the degree and the trace height in the formula both acquire exactly the same square factor.

Write $I=\left[A(\mathbf Q(\sqrt{D_3}))/\mathrm{tors}:\mathbf Z\overline{\operatorname{Tr} f(P)}\right]$. It is a positive integer, since the rank-zero twist and the simple zero for $A$ give a nonzero trace height. The free subgroup from $A(\mathbf Q)$ has index at most $2$ since the twist has rank zero. The period comparison with the original Néron differentials remains valid at inert level primes $q\in S$: the twist is an unramified unit there and both types IV/IV* retain exactly the same minimal discriminant valuations. At $2,3$ and the other bad primes the twist is a local square. At new bad primes its minimal discriminant valuation is $6$. Substituting the Petersson formula of the original parametrization into the explicit Gross–Zagier identity gives
$$
               c_\varphi^2 T_A T_{D_3}
               =2^{O(1)}\frac{\deg\varphi}{\deg f}\,I^2 ,                  \tag{8}
$$
where the real and imaginary period index and the comparison of the two free rank-one lattices contribute only bounded powers of two, as in the earlier split formula. Since $v_3(c_\varphi)$ is uniformly bounded, (4), (7), and (8) give
$$
                           -v_3(T_A)\le 2\omega(R)+O(1).                    \tag{9}
$$

## Consequences for the marked curve

The ordinary theorem of Li–Tian–Yan–Zhu and the corrected split-Heegner bound of Matar–Nekovář give $v_r(M_0T_A)\ge v_r(\#\Sha(A))$ for every $r\ge5$ with $M_0$ absolute, as proved in (10) of the separate-Heegner-twists note. The Matar–Nekovář input here keeps the ordinary Heegner hypothesis at every bad prime and can use $D_2$ for all $r$; only the small valuation in (9) uses the nonsplit Cartan parametrization. Combining with (2) and (9) and multiplying by $\operatorname{Reg}A$ gives
$$
 \#\Sha(A)_{(6)}\operatorname{Reg}A
 \ll 2^d 3^{2\omega(R)}\,L'(A,1)/\Omega_A.
$$
The fixed angular Weyl bound of R2112 and $\Omega_A^{-1}\ll |b|^{1/3}$ give the first inequality of (1).

For the second bound, use the ordinary $2$-descent map into the squareclasses of norm a square in $F=\mathbf Q(\sqrt[3]{b})$, the cubic algebra cut out by $x^3+b^2$. Outside $6R$ the Kummer classes are unramified and ideal valuations are even. At $q\mid R$ the unique prime of $F$ over $q$ is totally ramified with residue degree one, so its valuation is even by the norm condition. Therefore all ideal valuations are even outside the primes above $6$. The exact sequence of units modulo squares, ideals, and the ordinary $S$-class group for $S=\{w:w\mid6\}$ bounds the number of such classes by a constant times $\#\mathrm{Cl}(F)[2]$. For clarity, the quotient of $\mathrm{Cl}(F)$ by the subgroup generated by $S$ has $2$-rank at most that of $\mathrm{Cl}(F)$; the $S$-unit rank is uniformly bounded because the cubic field has at most six primes above $2,3$. This proves $2^d\ll \#\mathrm{Cl}(F)[2]$ as used in (1). The cubic discriminant satisfies $|\operatorname{disc}F|\ll R^2$ by tame total ramification away from $6$ and the bounded local cube classes at $2,3$. Bhargava–Shankar–Taniguchi–Thorne–Tsimerman–Zhao, Theorem 1.1, gives $\#\mathrm{Cl}(F)[2]\ll_\epsilon|\operatorname{disc}F|^{\theta+\epsilon}$ with $\theta=0.2784\ldots<0.279$. Thus (1) gives an exponent $1+2\theta+\epsilon$ even with variable $d$. In particular any analytically rank-one input with the same marked Sha and regulator lower bounds excludes $R\le p^{2/(1+2\theta)-\epsilon}$. For $d=1$ one uses the exponent $1$ directly.

[Primary source for the mixed moduli problem, cusp, and explicit height identity: CCL §§1–2, Proposition 2.10, Lemma 2.11 and Theorem 2.14](https://archive.ymsc.tsinghua.edu.cn/pacm_download/632/12220-Heegner_points_on_modular_curves.pdf). [Mazur–Rubin, Corollary 3.4 and §5, for the repeated transposition step](https://arxiv.org/pdf/0904.3709). [Cubic class group two-torsion, Theorem 1.1](https://arxiv.org/abs/1701.02458). The split-ordinary arithmetic theorem, the two CM rank-zero results, the exact $3$-isogeny averages and the normalization of the split height formula are cited with their original statements in the separate-Heegner-twists note, corrected at commit 67fef3be178585330e9ddaae7707da02091d3c9f.


## Including a bad dyadic prime among the available Cartan primes

The same conclusions hold for $v_2b=0,1$, so (1) applies to every analytic-rank-one curve in this cubic-twist family. Put $m=\#\{q\mid R:q\equiv2\bmod3\}+1$ in these two cases, where the extra place is $2$. Bhargava–Elkies–Shnidman, Proposition 34, computes at every $q\ne3$ that the local ratio for $y^2=x^3+a$ is $3^{-\chi_{\mathbf Q(\sqrt a)}(q)}$ if $q\equiv2\bmod3$ and $v_q(4a)\in\{2,4\}$, and is one otherwise, for the sixth-power-free integral local representative. In particular at $2$ with $a=b^2D^3$ and $D$ odd fundamental this valuation is $2$ or $4$. The ratio is $1/3$ for $D\equiv1\bmod8$ and $3$ for $D\equiv5\bmod8$. At $3$ keep the same split condition throughout. Equation (3) follows exactly as before from $D_2$, which is still square at every bad place. Impose that the dyadic place be unramified inert if selected, split otherwise. This is a finite local squareclass specification in the same quadratic-twist average.

Here $v_2(N)=2$ whenever $v_2b=0,1$. In fact $A_4:y^2=x^3+16$ has the good model $Y^2+Y=X^3$ via $x=4X,y=8Y+4$. Every dyadic unit is a cube, so the twist from $A_4$ to $A_b$ acquires its cubic isomorphism over a tamely ramified extension of degree three. On odd Tate modules the inertia acts through a nontrivial CM automorphism of order three, which has no fixed vector. Its tame conductor is thus two. The unramified CM quadratic extension at $2$ interchanges the two nontrivial characters. This is the depth-zero cuspidal type at $q=2$: the splitting torus has order one, $C=\mathbf F_4^\times$ has order three, and the finite representation is the sign of $\mathrm{GL}_2(\mathbf F_2)=S_3$. Equivalently, it is the finite cuspidal representation distinguished by the regular pair of order-three characters of $\mathbf F_4^\times$. The local finite vector is fixed by $C$ and its unnormalized Cartan sum is exactly $3$ times the vector. Formula (6) with $q=2$ gives the degree ratio $3$. The admissibility condition $(*)$ for the explicitly cited Gross–Zagier theorem includes $2$ among inert primes of even conductor exponent. The mixed moduli problem at $N_1$ likewise allows the factor $2$. If $D_3\equiv5\bmod8$, the minimal differential comparison contributes a dyadic unit: the twist is isomorphic over the unramified quadratic extension and Néron models commute with this unramified base change, while the twisting square root is a unit. Equations (7)–(9) therefore go through, replacing $\omega(R)$ by at most $1+\omega(R)$ in the count of selected places. This changes only the absolute implied constant in (1).
