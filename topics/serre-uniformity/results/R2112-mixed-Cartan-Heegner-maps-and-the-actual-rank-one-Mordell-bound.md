# R2112 supplement: mixed Cartan Heegner maps and the actual rank-one Mordell bound

**Status: proved.** For every cube-free noncube integer $b$ for which $A_b:y^2=x^3+b^2$ has analytic rank one, put $R=\prod_{q\ge5,\ q\mid b}q$ and $d=\dim_{\mathbf F_2}\operatorname{Sel}_2(A_b/\mathbf Q)$. There is no local-isogeny-ratio restriction. For every $\epsilon>0$,
$$
 \#\Sha(A_b/\mathbf Q)^{(6)}\operatorname{Reg}(A_b/\mathbf Q)
 \ll_\epsilon 2^d |b|^{1/3}(2R)^{1/3+\epsilon}
 \ll_\epsilon \#\mathrm{Cl}(\mathbf Q(\sqrt[3]b))[2]\,(2R)^{1+\epsilon}.
 \tag{T}
$$
The superscript $(6)$ denotes the subgroup of order prime to $6$; the auxiliary estimates below control the denominator of one rational rank-one quotient. This statement includes every dyadic valuation $v_2b=0,1,2$ and includes an original exceptional prime dividing $b$.

The same original negative R2112 input with bounded $d$, the original two independent marked classes, and $1+t<c_1p^{h/2}$ is therefore excluded in the window $R\le p^{2-\eta}$, for every fixed $\eta>0$ and sufficiently large $p$, under the analytic-rank-one and original regulator hypotheses. With unrestricted $d$, the cubic class-group exponent $\theta=0.2784\ldots$ gives the window $R\le p^{2/(1+2\theta)-\eta}$ under those same marked hypotheses. Neither arbitrary $R$ nor higher rank is excluded.

The body first proves the result for $v_2b=2$, and then treats $v_2b=0,1$ by including $2$ among the available nonsplit Cartan primes. Appendix A proves all arithmetic quotient and period inputs that were formerly stated in the separate-twist note; Appendix B gives the uniform small-prime Manin bounds. The fixed-angular-type analytic estimate is the proved [CM size theorem, §6](R2112-the-size-and-two-three-descent-of-the-actual-CM-target.md), and the pre-existing geometric regulator and marked-Selmer bounds are retained with their original hypotheses. No full rank-one BSD formula is assumed.

Let $b$ be a cube-free noncube integer with $v_2b=2$, let $A:y^2=x^3+b^2$ have analytic rank one, and put $R=\prod_{q\ge5,\ q\mid b}q$, $F=\mathbf Q(\sqrt[3]{b})$, $d=\dim_{\mathbf F_2}\operatorname{Sel}_2(A/\mathbf Q)$. For $T_A=L'(A,1)/(\Omega_A\operatorname{Reg}A)$ let $\Sha(A)^{(6)}$ be the subgroup of order prime to $6$. Then
$$
 \#\Sha(A)^{(6)}\operatorname{Reg}(A)
 \ll_\epsilon 2^d |b|^{1/3}(2R)^{1/3+\epsilon}
 \ll_\epsilon \#\mathrm{Cl}(F)[2]\,(2R)^{1+\epsilon}.                  \tag{1}
$$
In particular the negative R2112 case with $d=1$ satisfies the exponent $1+\epsilon$ for every initial three-isogeny ratio. Its two actual $p$-Selmer classes and its condition $1+t<c_1p^{h/2}$ exclude $R\le p^{2-\epsilon}$ for sufficiently large $p$, using the regulator lower bound there. The same conclusion holds with $d$ bounded. In general one can insert the cubic class group theorem below. The construction uses two auxiliary fields with distinct local specifications.

## The dyadic denominator of the rank-one quotient

Write $N=\operatorname{cond}A$ and $\phi:A\to A':y^2=x^3-27b^2$ for the rational $3$-isogeny. The finite Sha and rank theorem at analytic rank one give $d$ odd: the rational $2$-torsion vanishes and the Cassels pairing makes $\dim\Sha(A)[2]$ even. Repeatedly use the four-cycle argument detailed in this paragraph. At each stage the curve $B$ is a quadratic twist of $A$ with the same $S_3$ two-torsion, of sign field $M=\mathbf Q(\sqrt{-3})$. If $\operatorname{Sel}_2(B)$ is nonzero, any one nonzero class yields the full affine $S_4$ extension, since $H^1(S_3,B[2])=0$ and the two-dimensional linear module is irreducible. Its intersection with the cyclotomic field of modulus $24N$ times any product of the earlier selected primes is $M$. Choose a new prime $\ell$ congruent to $-1$ modulo this modulus and having affine Frobenius a four-cycle. Then the nonzero class has nonzero image in the one-dimensional good unramified local line; the twist by $-\ell$ changes it to the transverse line. At all previous bad primes the new twist parameter is a local square, and the real $H^1(\mathbf R,B[2])=0$. Mazur–Rubin, Corollary 3.4(i), lowers the $2$-Selmer dimension by exactly one, also when some nonzero classes have zero localization. After $d$ steps $D_2=-\prod_i\ell_i$ is negative, fundamental, locally square at every prime of $6N$, and $\operatorname{Sel}_2(A^{D_2})=0$. At each new $\ell_i$ the resulting twist has type I$_0^*$, with component number $2$: the two-torsion Frobenius has exactly one nonzero fixed point and the residual cubic of the twist is the good cubic scaled by a unit. This also follows from Tate's algorithm after writing a good short model at $\ell_i\ge5$.

Burungale–Tian gives analytic rank zero. For the rank-zero quotient $T_{D_2}=L(A^{D_2},1)/\Omega_{A^{D_2}}$, the CM rank-zero BSD theorem gives $v_2(T_{D_2})\le d+O(1)$. At the primes of $R$ the old Tamagawa numbers are odd, and there are only bounded local changes at $2,3$. The ordinary Heegner identity (A3) below and the uniformly bounded dyadic part of the original Manin coefficient from Appendix B yield
$$
                           -v_2(T_A)\le d+O(1).                              \tag{2}
$$
All $d$ new primes can be arbitrarily large.

## Choosing the three-isogeny ratio at the auxiliary field

Let $m$ count the primes $q\mid R$, $q\equiv2\bmod3$. Put $m_0=v_3(c_3(\phi))\in\{-1,0,1\}$, where the explicit local calculation is
$$
 c_3(\phi)=
 \begin{cases}
 3,&3\nmid b,\ b^2\equiv7\pmod9,\\
 1/3,&v_3b=1,\\
 1,&\text{otherwise}.
 \end{cases}
$$
This is Proposition 34 and formula (17) of Bhargava--Elkies--Shnidman for the local coefficient $b^2$; the twist will remain a square at $3$. At every negative fundamental $D$ locally square at $6N$, the global ratio is $c(\phi_D)=3^{m_0-m}$: the real factor is one and the factor at $2$ is one since $v_2b=2$. For $D=D_2$, both isogenous curves have rank zero and finite Sha, and neither of the dual kernels has a nonzero rational point because $D_2,-3D_2$ are nonsquares. The ratio of the two Selmer orders is a square. Indeed the Cassels pairings identify the orthogonal of the image of the isogeny on the finite Sha groups with the kernel of the dual, so the ratio of the kernel orders is the ratio of the two square orders of Sha. Cassels's isogeny formula now makes $m_0-m$ even. Therefore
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

The potentially ordinary theorem of Li–Tian–Yan–Zhu and the corrected split-Heegner bound of Matar–Nekovář give $v_r(M_0T_A)\ge v_r(\#\Sha(A))$ for every $r\ge5$ with $M_0$ absolute, as proved in Appendix A below. The Matar–Nekovář input here keeps the ordinary Heegner hypothesis at every bad prime and can use $D_2$ for all $r$; only the small valuation in (9) uses the nonsplit Cartan parametrization. Combining with (2) and (9) and multiplying by $\operatorname{Reg}A$ gives
$$
 \#\Sha(A)^{(6)}\operatorname{Reg}A
 \ll 2^d 3^{2\omega(R)}\,L'(A,1)/\Omega_A.
$$
The fixed angular Weyl bound of R2112 and $\Omega_A^{-1}\ll |b|^{1/3}$ give the first inequality of (1).

For the second bound, use the ordinary $2$-descent map into the squareclasses of norm a square in $F=\mathbf Q(\sqrt[3]{b})$, the cubic algebra cut out by $x^3+b^2$. Outside $6R$ the Kummer classes are unramified and ideal valuations are even. At $q\mid R$ the unique prime of $F$ over $q$ is totally ramified with residue degree one, so its valuation is even by the norm condition. Therefore all ideal valuations are even outside the primes above $6$. The exact sequence of units modulo squares, ideals, and the ordinary $S$-class group for $S=\{w:w\mid6\}$ bounds the number of such classes by a constant times $\#\mathrm{Cl}(F)[2]$. For clarity, the quotient of $\mathrm{Cl}(F)$ by the subgroup generated by $S$ has $2$-rank at most that of $\mathrm{Cl}(F)$; the $S$-unit rank is uniformly bounded because the cubic field has at most six primes above $2,3$. This proves $2^d\ll \#\mathrm{Cl}(F)[2]$ as used in (1). The cubic discriminant satisfies $|\operatorname{disc}F|\ll R^2$ by tame total ramification away from $6$ and the bounded local cube classes at $2,3$. Bhargava–Shankar–Taniguchi–Thorne–Tsimerman–Zhao, Theorem 1.1, gives $\#\mathrm{Cl}(F)[2]\ll_\epsilon|\operatorname{disc}F|^{\theta+\epsilon}$ with $\theta=0.2784\ldots<0.279$. Thus (1) gives an exponent $1+2\theta+\epsilon$ even with variable $d$. In particular any analytically rank-one input with the same marked Sha and regulator lower bounds excludes $R\le p^{2/(1+2\theta)-\epsilon}$. For $d=1$ one uses the exponent $1$ directly.

[Primary source for the mixed moduli problem, cusp, and explicit height identity: CCL §§1–2, Proposition 2.10, Lemma 2.11 and Theorem 2.14](https://archive.ymsc.tsinghua.edu.cn/pacm_download/632/12220-Heegner_points_on_modular_curves.pdf). [Mazur–Rubin, Corollary 3.4 and §5, for the repeated transposition step](https://arxiv.org/pdf/0904.3709). [Cubic class group two-torsion, Theorem 1.1](https://arxiv.org/abs/1701.02458). The split-ordinary arithmetic theorem, the two CM rank-zero results, the exact $3$-isogeny averages and the normalization of the split height formula are stated and applied in Appendix A below.


## Including a bad dyadic prime among the available Cartan primes

The same conclusions hold for $v_2b=0,1$, so (1) applies to every analytic-rank-one curve in this cubic-twist family. Put $m=\#\{q\mid R:q\equiv2\bmod3\}+1$ in these two cases, where the extra place is $2$. Bhargava–Elkies–Shnidman, Proposition 34, computes at every $q\ne3$ that the local ratio for $y^2=x^3+a$ is $3^{-\chi_{\mathbf Q(\sqrt a)}(q)}$ if $q\equiv2\bmod3$ and $v_q(4a)\in\{2,4\}$, and is one otherwise, for the sixth-power-free integral local representative. In particular at $2$ with $a=b^2D^3$ and $D$ odd fundamental this valuation is $2$ or $4$. The ratio is $1/3$ for $D\equiv1\bmod8$ and $3$ for $D\equiv5\bmod8$. At $3$ keep the same split condition throughout. Equation (3) follows exactly as before from $D_2$, which is still square at every bad place. Impose that the dyadic place be unramified inert if selected, split otherwise. This is a finite local squareclass specification in the same quadratic-twist average.

Here $v_2(N)=2$ whenever $v_2b=0,1$. In fact $A_4:y^2=x^3+16$ has the good model $Y^2+Y=X^3$ via $x=4X,y=8Y+4$. Every dyadic unit is a cube, so the twist from $A_4$ to $A_b$ acquires its cubic isomorphism over a tamely ramified extension of degree three. On odd Tate modules the inertia acts through a nontrivial CM automorphism of order three, which has no fixed vector. Its tame conductor is thus two. The unramified CM quadratic extension at $2$ interchanges the two nontrivial characters. This is the depth-zero cuspidal type at $q=2$: the splitting torus has order one, $C=\mathbf F_4^\times$ has order three, and the finite representation is the sign of $\mathrm{GL}_2(\mathbf F_2)=S_3$. Equivalently, it is the finite cuspidal representation distinguished by the regular pair of order-three characters of $\mathbf F_4^\times$. The local finite vector is fixed by $C$ and its unnormalized Cartan sum is exactly $3$ times the vector. Formula (6) with $q=2$ gives the degree ratio $3$. The admissibility condition $(*)$ for the explicitly cited Gross–Zagier theorem includes $2$ among inert primes of even conductor exponent. The mixed moduli problem at $N_1$ likewise allows the factor $2$. If $D_3\equiv5\bmod8$, the minimal differential comparison contributes a dyadic unit: the twist is isomorphic over the unramified quadratic extension and Néron models commute with this unramified base change, while the twisting square root is a unit. Equations (7)–(9) therefore go through, replacing $\omega(R)$ by at most $1+\omega(R)$ in the count of selected places. This changes only the absolute implied constant in (1).

## Appendix A. The arithmetic quotient, with all auxiliary fields accounted for

We record the arithmetic inputs used above in one place. Set
$$
 T_A=\frac{L'(A,1)}{\Omega_A\operatorname{Reg}A},\qquad
 T_D=\frac{L(A^D,1)}{\Omega_{A^D}},
$$
where the real Néron period includes all real components. In our family the real locus is connected. Analytic rank one gives rank one and finite Sha for $A$ by Gross--Zagier and Kolyvagin.

### A.1. Rank-zero input at every prime

Burungale--Tian's CM rank-zero converse says that a CM elliptic curve over $\mathbf Q$ with zero corank of its $l^\infty$-Selmer group has nonzero central complex value, for every prime $l$, including $2,3$. Vanishing of the finite $l$-Selmer groups constructed in the body implies this zero-corank condition.

For a CM curve $B/\mathbf Q$ with nonzero central value, Burungale--Flach, Corollary 2, gives the complete positive rational equality
$$
       \frac{L(B,1)}{\Omega_B}
           =\frac{\#\Sha(B)\prod_v c_v(B)}
                    {\#B(\mathbf Q)_{\rm tors}^{\,2}}.                  \tag{A1}
$$
This includes $2,3$ and bad reduction. In the present case over
$M=\mathbf Q(\sqrt{-3})$ all endomorphisms and the abelian torsion extension satisfy their Theorem 1.1; the twist by $-3$ is rationally $3$-isogenous to $B$. Their Corollary 2 descends the formula to $\mathbf Q$ by restriction of scalars, isogeny invariance and positivity. Thus no restriction excluding primes dividing the CM unit order is being silently imposed.

For the split auxiliary $D_2$, every old bad prime is locally unchanged. Each of the $d$ new primes has component number $2$, as proved in the body, and the local numbers at $2,3$ are absolutely bounded. The vanishing of $\operatorname{Sel}_2(A^{D_2})$ gives $\Sha(A^{D_2})[2^\infty]=0$. Formula (A1) therefore yields
$v_2(T_{D_2})\le d+O(1)$.
For $D_3$, the selected old primes have component number at most $3$, every new prime has component number $1,2$ or $4$, and the fixed primes $2,3$ cost an absolute constant. Its zero $3$-Selmer group gives
$v_3(T_{D_3})\le\omega(R)+O(1)$.
Upper bounds for these valuations need no bound on either auxiliary discriminant.

### A.2. Ordinary Heegner trace and the period comparison

Let $\varphi:X_0(N)\to A$ be the optimal parametrization followed by a rational isogeny of least degree, with $\varphi(\infty)=0$. Denote its positive coefficient on minimal differentials by $c_\varphi$.
Suppose $D<0$ is fundamental, prime to $2N$, split at every bad prime of $A$, with $L(A^D,1)\ne0$. In the uses at $2$ in the body, $D$ is also a local square there. Put $L_D=\mathbf Q(\sqrt D)$ and let $y_D\in A(L_D)$ be the **full** Hilbert-class-field trace of the actual Heegner point under $\varphi$. Define the positive integer
$$
 I_D=[A(L_D)/A(L_D)_{\rm tors}:\mathbf Z\overline{y_D}].                  \tag{A2}
$$
The trace is nontorsion by Gross--Zagier. The free subgroup from $A(\mathbf Q)$ has index at most two: $A^D$ has rank zero, and the trace of any point over $L_D$ represents twice its free class.

For these exact Néron differentials and this actual parametrization, the split Gross--Zagier formula gives
$$
                 c_\varphi^2 T_A T_D=2^{e_D}I_D^2,
                              \qquad |e_D|\le C                         \tag{A3}
$$
with an absolute constant $C$.
Here is the normalization. The height expression is
$c_\varphi^2\sqrt{|D|}L'(A,1)L(A^D,1)/\|\omega_A\|^2$, up to the fixed power of two arising from the convention on the absolute canonical height. The plus and minus integral period lines for complex conjugation have sum of index at most two in the full complex lattice. The number of real components is at most two. The coordinate change for a quadratic twist sends its differential to the original one divided by $\sqrt D$, up to sign. Thus
$$
             \|\omega_A\|^2/\sqrt{|D|}
                         =2^{O(1)}\Omega_A\Omega_{A^D}.
$$
There is no rational scaling with a varying odd prime. At an old bad place the local square twist is an isomorphism on Néron models. At a new prime dividing $D$, the quadratic twist of good reduction has minimal discriminant valuation $6<12$. At the other places an unramified twist preserves minimality. If $2$ is good and $D$ is unramified inert there, both models are good and their isomorphism after unramified quadratic base change also makes the comparison a unit. The free-group index above costs another bounded power of two. These observations prove (A3). In particular $T_A$ is one positive rational number independent of the chosen $D$.

For the mixed $D_3$, the identical differential comparison holds at every inert selected place: the twist is an unramified unit, its minimal discriminant valuation stays the same, and the isomorphism over the unramified extension preserves Néron differentials. This includes $2$ when it is selected. The degree change is exactly the ratio in the body's equation (8); it is not an unrecorded period factor.

### A.3. All primes at least five in one inequality

For every $r\ge5$, the representation $A[r]$ is irreducible over $\mathbf Q$.
Over $M$, $A$ is a cubic twist of $A_1$. If $r$ is inert, the projective supersingular inertia of $A_1$ has order $r+1$; restricting to the kernel of the cubic twist leaves order at least $(r+1)/3>1$. A nonscalar element of a nonsplit Cartan fixes no rational line. If $r$ splits, the ordinary inertia ratio has order $r-1$, and restriction leaves order at least $(r-1)/3>1$. Its only two stable lines are the CM eigenlines, which complex conjugation exchanges. Quadratic twisting does not change these projective arguments. They apply also when $r\mid b$ and when $r$ divides an auxiliary twist. Consequently neither $A$ nor its quadratic twists have rational $r$-torsion.

Use the split Heegner field belonging to $D_2$ for every $r\ge5$. Matar--Nekovář, Theorem (0.3) with the correction (0.11), gives the divisibility of the $r$-primary order of $\Sha(A/L_{D_2})$ by the $r$-primary part of $I_{D_2}^2$. Their corrected hypothesis is irreducibility of $A[r]$ over $\mathbf Q$ and $r\ne2$; no condition $r\nmid ND_2$ is imposed. Restriction of scalars and the quadratic isogeny identify this primary Sha group with
$\Sha(A/\mathbf Q)[r^\infty]\oplus\Sha(A^{D_2}/\mathbf Q)[r^\infty]$.
In (A1) all component groups of $A^{D_2}$ have order prime to $r$, since these are potentially good $j=0$ curves, and its rational torsion has no $r$-part. Combining (A1)--(A3) therefore gives
$$
                v_r(c_\varphi^2T_A)\ge v_r(\#\Sha(A)),
                                        \qquad r\ge5.                   \tag{A4}
$$
The same integral trace index works simultaneously; no separate real height bounds have been multiplied.

For $r$ split in $M$, the curve has potentially good ordinary reduction. Li--Tian--Yan--Zhu, Theorem 1.1(ii), proves the $r$-part of the rank-one BSD formula for these odd primes, including bad reduction. The good-reduction qualification in that theorem is needed at $r=2$, which is not being used here. The rational torsion and components are prime to $r$, so
$$
                         v_r(T_A)=v_r(\#\Sha(A)).                        \tag{A5}
$$
For inert $r>163$, Edixhoven's support theorem gives $v_r(c_\varphi)=0$: the only potentially good types in which such a prime could divide the optimal coefficient are potentially ordinary. The isogeny from the optimal curve to the actual $A$ has degree at most $163$ and does not change this at a larger prime. For the finitely many remaining inert primes the coefficient valuations are bounded uniformly as in Appendix B and the cited large-prime theorem. Combining (A4) and (A5), there is an absolute integer $M_0$ with
$$
                   v_r(M_0T_A)\ge v_r(\#\Sha(A))
                                              \quad(r\ge5).             \tag{A6}
$$

Finally (A3) with $D_2$ and Appendix B give
$-v_2(T_A)\le d+O(1)$.
The mixed degree calculation with $D_3$ gives
$-v_3(T_A)\le2\omega(R)+O(1)$.
Together with (A6), an absolute integer multiple of
$$
                          2^d3^{2\omega(R)}M_0T_A
$$
is a positive integer divisible by $\#\Sha(A)^{(6)}$. Multiplication by the regulator proves
$$
 \#\Sha(A)^{(6)}\operatorname{Reg}A
       \ll 2^d3^{2\omega(R)}L'(A,1)/\Omega_A.                             \tag{A7}
$$
This is an inequality obtained from the recorded auxiliary choices; it is not the full rank-one BSD formula.

The already proved fixed-angular-character estimate in the CM size page gives
$L'(A,1)\ll_\epsilon(2R)^{1/3+\epsilon}$. Its proof supplies the fixed nontrivial angular component rather than dropping that hypothesis from Nelson's general theorem. The minimal real differential satisfies
$\Omega_A^{-1}\ll|b|^{1/3}$: at primes at least five the cube-free Mordell model has minimal discriminant valuation $0,4$ or $8$, and the changes at $2,3$ belong to a fixed finite set. Absorbing $3^{2\omega(R)}$ in $(2R)^\epsilon$ proves (T).

## Appendix B. Uniform small-prime coefficients for this varying family

The modular parametrization used above has
$$
                v_2(c_\varphi)+v_3(c_\varphi)\le C                       \tag{B1}
$$
for an absolute constant. This is also established in the [classical R2112 proof](R2112-a-classical-real-rank-one-bound-for-the-actual-CM-target.md). We recall why the bound does not depend on the number or size of the other bad primes.

Let $c_*$ be the coefficient of the optimal curve, and fix $l=2,3,5,7$. Its local conductor exponent $n=v_lN$ is absolutely bounded. The semistable coefficient is an $l$-unit, so consider $n\ge2$. In Pastén, *Shimura curves and the abc conjecture*, §10, choose the auxiliary prime $\ell=5$ if $l\ne5$, and $\ell=11$ if $l=5$. If $\ell\mid N/l^n$, §10.5 and equations (20),(25) give a bound depending on $l,n,\ell$ alone.

If $\ell\nmid N$, the only variable-field input in §10.6 is the annihilating exponent $u$ in Lemma 10.5. The forgetful-map kernel has exponent bounded in terms of the fixed $\ell$. Its remaining kernel is Eisenstein: an element of order $l^e$ forces
$a_s(A)=s+1\pmod{l^e}$ for every good prime $s\nmid l\ell$. At CM-inert good primes $a_s(A)=0$. Choose $s\equiv5\pmod{12}$ for $l=2$, $s\equiv2\pmod9$ for $l=3$, or $s\equiv1\pmod l,\ s\equiv2\pmod3$ for $l=5,7$, always avoiding the finite bad set. These give $e\le1,1,0,0$, respectively. Thus $u$ is uniformly bounded. Pastén's remaining cotangent and differential comparisons (20),(29)--(34) now bound $v_l(c_*)$ independently of all other bad primes. The fixed good auxiliary $\ell$ is itself inert in $M$, so its eigenvalue is zero wherever that enters the comparison.

For primes at least eleven, Edixhoven's potentially good bound and support theorem give uniformly bounded valuations; those greater than $163$ can occur only at potentially ordinary type II, III or IV. The curve $A_b$ has type IV or IV* away from $2,3$. A least-degree rational isogeny from the optimal curve to $A_b$ is cyclic and has degree at most $163$. Its two multipliers on minimal differentials are integers whose product is its degree. It therefore adds only bounded valuations at the fixed small primes. This proves (B1) and the bounded fixed-prime assertion used in (A6).

## Appendix C. Original marked hypotheses and remaining cases

For precision, the application uses the actual $A_b$ supplied by the negative-square pole branch of R2112, with its one original exceptional prime $p>37$, attained depth $p^h$, pole count $t$, and the two transported point classes. Under the hypotheses of that result, the transported subgroup of $\operatorname{Sel}_{p^h}(A_b/\mathbf Q)$ has size at least $c\,p^{2h}/(1+t)^2$. At rank one the rational-point part has size at most $p^h$, since there is no rational $p$-torsion. If $1+t<c_1p^{h/2}$ with the fixed constant sufficiently small, the actual $p$-primary Sha is nonzero. Its finite order is a square by the Cassels pairing, so
$$
                         \#\Sha(A_b)[p^\infty]\ge p^2.
$$
The previously proved regulator lower bound in the same original family is uniform and positive. Thus (T) contradicts $R\le p^{2-\eta}$ when $d$ is bounded and $p$ is sufficiently large, choosing the epsilon in (T) smaller than the fixed saving. The ordinary two-class and matched-Selmer hypotheses which supplied rank one and these classes are retained. If $p\mid b$ nothing in Appendices A or B changes.

For arbitrary $d$, the norm-square descent and cubic field estimate in the body give
$\#\Sha^{(6)}\operatorname{Reg}\ll_\epsilon R^{1+2\theta+\epsilon}$.
This proves the second window stated in the theorem. If $\dim_{\mathbf F_2}\operatorname{Sel}_2(A)=1$ and $\dim_{\mathbf F_3}\operatorname{Sel}_3(A)=2$, the rank-one Kummer sequences give $\Sha(A)[2]=\Sha(A)[3]=0$: the rational $2$-torsion is zero and the rational $3$-torsion has dimension one. Thus the same bound then controls the entire Sha. Without these two hypotheses the theorem controls precisely $\Sha^{(6)}$.

The result restores the original exponent-two small-$R$ window in its bounded-two-Selmer branch without the unpaid rank-one BSD input, and gives the stated smaller window without a bound on $d$. Arbitrarily large $R$, a pole count outside the marked bound, higher analytic rank, and the original class-group/Selmer alternatives remain part of the unfinished Serre-uniformity problem.

## Primary references and source record

- Burungale--Flach, Theorem 1.1 and Corollary 2, [arXiv:2206.09874v3](https://arxiv.org/pdf/2206.09874); the rank-zero identity includes every prime.
- Burungale--Tian, Theorem 1, [Annals 203 (2026), 1--13](https://annals.math.princeton.edu/2026/203-1/p01).
- Mazur--Rubin, Corollary 3.4(i), [arXiv:0904.3709](https://arxiv.org/pdf/0904.3709).
- Bhargava--Klagsbrun--Lemke Oliver--Shnidman, the finite-local-condition quadratic-twist average and Theorem 6.2, [author text](https://lemkeoliver.github.io/papers/19-3IsogenySelmer.pdf). The averaging is in quadratic twists of the fixed curve used at that step.
- Bhargava--Elkies--Shnidman, Proposition 34 and formula (17), [author corrected text](https://math.huji.ac.il/~shnidman/j=0fixedtypos.pdf).
- Cai--Chen--Liu, §§1--2 and Theorem 2.14, [published offprint](https://archive.ymsc.tsinghua.edu.cn/pacm_download/632/12220-Heegner_points_on_modular_curves.pdf).
- Gross--Zagier, Chapter V §2, especially the period calculation, [original text](https://math.bu.edu/people/svh/GZ1.pdf).
- Matar--Nekovář, (0.3),(0.11), [corrected text](https://webusers.imj-prg.fr/~jan.nekovar/pu/anticycl_v2.pdf).
- Li--Tian--Yan--Zhu, Theorem 1.1(ii) and §9, [author text](https://xiuwuzhu.com/pub/cmbsd.pdf), [published DOI](https://doi.org/10.4310/PAMQ.251115004959).
- Pastén, §10.5--§10.6, [author text](https://lemkeoliver.github.io/papers/20-TwistedZeros.pdf); Edixhoven's large-prime coefficient theorem is recorded with the exact application in the linked classical R2112 proof.
- Bhargava--Shankar--Taniguchi--Thorne--Tsimerman--Zhao, Theorem 1.1 and its cubic refinement, [arXiv:1701.02458](https://arxiv.org/pdf/1701.02458).

Root read the complete mixed source af9f0d04cc8a31b5ec773467d7e9776f5ef3dd43 / blob f939efa4f1628ddec497f1c25e539fcbe20c6525 and the separate-twist source before this proof. The finite integral-lattice argument, actual map degrees, dyadic extension, rank-zero small primes and the uniform Manin comparisons have all been checked explicitly here.
