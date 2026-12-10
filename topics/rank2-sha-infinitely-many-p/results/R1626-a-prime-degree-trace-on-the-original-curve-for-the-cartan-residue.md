# R1626 — A prime-degree trace on the original curve for the Cartan residue

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-prime-degree-dihedral-trace-of-the-rational-heegner-residue-on-the-original-curve.md)。以下保留全部证明正文。

# The prime-degree dihedral trace of the rational Heegner residue on the original curve

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $N=24300$. Let $\ell$ be a good prime inert in $K$ and let $p>3$ be a sufficiently large prime dividing $\ell+1$. Take a character $\chi$ of exact order $p$ of $\operatorname{Pic}(\mathcal O_{K,\ell})$. Let $D/K$ be the cyclic degree $p$ extension cut out by $\chi$. The extension $D/\mathbf Q$ is dihedral of order $2p$. Choose complex conjugation $c$ and put $k=D^{\langle c\rangle}$, a degree $p$ field. Write $S=\operatorname{Res}_{k/\mathbf Q}E$, write $i:E\to S$ for the diagonal, and set
$$
 H=\ker(\operatorname{Tr}:S\to E),\qquad H'=S/iE,\qquad q:H\to H'.
$$
Here $\operatorname{Tr}$ is addition over the $p$ embeddings of $k$, and $H$ is connected. These schemes and the following norm subgroup use the fixed curve $E$ itself.

Use the marked Cartan curve, its Jacobian $J$, and the quotient $\pi_\chi:J\to A_\chi$ belonging to $f_\chi=\theta(\psi_E\chi)$. For each auxiliary imaginary quadratic field $F$ split at $2,3,5$ and inert at $\ell$, let $Z_F$ and $\mathcal P_\ell(F)$ be the rational CM divisor and the rational class in $E(\mathbf Q)/p$ defined in [the Cartan residue factorization](../notes/2026-12-10-the-cartan-residue-factors-through-the-primitive-cm-quotients-of-auxiliary-conductor.md). Put $b=\ell-1$.

There exist a $\mathbf Q$-isogeny $I:A_\chi\to H'$ of degree prime to $p$ and one $u\in\mathbf F_p^\times$ such that for **every** $F$ there is a point $R_F\in E(k)$ satisfying
$$
         R_F\bmod iE=I(\pi_\chi Z_F),\qquad
         \operatorname{Tr}_{k/\mathbf Q}R_F
                         =-2bu\,\mathcal P_\ell(F)\quad\bmod pE(\mathbf Q).
                                                                    \tag{1}
$$
Any two choices of $R_F$ differ by a point of $E(\mathbf Q)$. In particular their traces give precisely the same class. The field $k$, the isogeny and the scalar in (1) are independent of the varying discriminant of $F$.

## Uniformity in the auxiliary quadratic field

We spell out the uniformity in $F$ required when applying the rational-residue construction to all discriminants. Its initial fixed-field formulation allowed the exclusion of primes dividing $h_F$ or the discriminant of $F$. Neither exclusion is needed for the Hilbert **sum** at this one prime $\ell$. First form the integral cyclic derivative over $F[1]$ and then corestrict to $F$ by summing all class representatives. No averaging by the class number occurs. The equality between the evaluation of the Cartan cover and the corestriction is the transitivity of corestriction for the full Hilbert trace. Vanishing of the conductor-one Hilbert point modulo $p$ follows from its zero canonical height, using $E(F)[p]=0$. This is uniform: over $FK$ the large residual Cartan contains its subgroup of squares, whose two geometric characters are distinct. An element in $G_F$ outside $G_K$ exchanges them, since $F\ne K$. Thus $E[p]$ is absolutely irreducible over $F$. No abelian extension of $F$ contains a nonzero $E[p]$-point. The square-Cartan argument also supplies the central scalar required for the reciprocity detection.

Every auxiliary rational prime $v$ inert in $F$ gives the principal prime $(v)$ in $F$ and splits completely in $F[1]/F$. At any conductor $n$ prime to $v$, the same ideal is principal in the order of conductor $n$ (its generator is the rational $v$), so it splits in $F[n]/F$. Thus the local finite-to-transverse comparison takes the sum of identical local comparison **maps** at all lifts; applied to the respective point values this is exactly the local comparison of the two corestrictions. No inverse to $h_F$ enters. Away from the chosen conductor primes, the ring class extensions are unramified. If a class in $H^1(F_w,E)[p]$ becomes zero in a finite unramified extension at a good prime, it is already zero: its cocycle of points of the unramified extension has integral values by properness and descends to a torsor under the good model on $\mathcal O_{F_w}$. Its special fiber has a point by Lang, which lifts by smoothness. This argument covers good places above $p$, including ramification of $F_w/\mathbf Q_p$. At the three old primes $F$ is split and the unramified obstruction is killed by the fixed component-group orders. The sign projection from $F$ to $\mathbf Q$ divides only by two; the descent of the finite local condition across a quadratic extension at odd $p$ follows by restriction and corestriction. This verifies uniformly the local and global inputs in the one-conductor residual reciprocity argument of [the rational Heegner residue](../notes/2026-12-10-one-rational-mordell-weil-residue-for-all-the-study-primes-on-a-heegner-orbit.md). In particular (1) and its consequence for the original usual group apply to all these quadratic fields at the same sufficiently large $p$.

## The integral dihedral model

Over $D$ the variety $S$ is $E^p$. Choose a generator $\sigma$ of $\operatorname{Gal}(D/K)$ and cyclically number the factors, so that $c\sigma c=\sigma^{-1}$. In characteristic zero the permutation representation on the factors has the trivial summand and the sum of the two-dimensional dihedral representations induced from $\chi^j$ for $1\le j\le(p-1)/2$. Tensoring the latter with the original CM representation $\operatorname{Ind}_K^{\mathbf Q}\psi_E$ gives the pair induced from $\psi_E\chi^j$ and $\psi_E\chi^{-j}$. These are all the $p-1$ distinct conjugates of the newform in the Cartan quotient. Equivalently the coefficient field is $B=K(\zeta_p)^+$, of degree $p-1$, and varying the automorphism of $\zeta_p$ while fixing $K$ realizes all of them. Thus $H'$ and $A_\chi$ are isogenous over $\mathbf Q$, by comparison of their rational Tate modules and Faltings' isogeny theorem. The kernel of the trace is isogenous to the same factor.

Put $\delta=\sqrt{-3}$. The endomorphism $T=[\delta](\sigma-\sigma^{-1})$ of $S_D$ descends to $\mathbf Q$: the cyclic and CM actions commute, and conjugation changes the signs of both factors. It vanishes on $iE$ and maps into $H$. Its induced map $H'\to H$ is an isogeny of degree prime to $p$. Indeed on integral Tate modules at $p$ the map $\sigma-1$ identifies the permutation lattice modulo its diagonal with the augmentation lattice. The additional factors $[\delta]$, $\sigma^{-1}$ and $\sigma+1$ are integral units there; for the last one use $(\sigma+1)(1-\sigma+\cdots+\sigma^{p-1})=2$. This computation after base change proves the assertion about the degree of the descended isogeny.

Call $\lambda$ the unique place of $B$ above $p$, and write $\mathcal O=B_\lambda^\circ$. On each faithful cyclic character the eigenvalue of $T$ has valuation $1/(p-1)$ in the normalization $v(p)=1$. Hence it generates the totally ramified field $B_\lambda$ and its full valuation ring over $\mathbf Z_p$. The $T$ on $H'$ is the composite of the preceding prime-to-$p$ isogeny with $q$. The group $\ker q=iE[p]$ is the original Galois module, with the diagonal identification. Thus $H'$ has a free rank-two $\mathcal O$-Tate lattice with absolutely irreducible reduction $E[p]$ (using the prime-to-$p$ isogeny $H'\to H$). On $A_\chi$ the full local Hecke order and the specialization $A_\chi[p]/\lambda A_\chi[p]\simeq E[p]$ are those of [the local Hecke-order theorem](../notes/2026-12-10-the-full-local-hecke-order-and-the-exact-selmer-defect-of-the-auxiliary-cm-quotient.md).

For clarity, the rational isogeny can be chosen prime to $p$. After identifying the rational representations, the two lattices are stable under $\mathcal O$ and have irreducible residual representation. Multiply one lattice by a power of a uniformizer to place it inside the other with nonzero reduction. By irreducibility that reduction is surjective, and Nakayama gives equality. This change is multiplication by a scalar in the rational local endomorphism field. Approximate the resulting local lattice isomorphism by an integral rational homomorphism: the integral Tate isogeny theorem identifies $\operatorname{Hom}_{\mathbf Q}(A_\chi,H')\otimes\mathbf Z_p$ with the group of equivariant integral Tate maps. The integral homomorphisms are dense, and invertibility of a full Tate matrix modulo $p$ is open. The resulting $I$ is a rational isogeny whose degree is prime to $p$.

## The single boundary and its rational lift

There is an isogeny $v:H'\to H$ induced by the endomorphism $[p]-i\operatorname{Tr}$ of $S$, with $qv=[p]$. Hence
$$
   v_p:H'[p]\longrightarrow iE[p]
$$
is onto. Its kernel is the image of $H[p]$ under $q$, namely $\lambda H'[p]$, since $q$ composed with the prime-to-$p$ map induced by $T$ is the uniformizer action just computed. The original quotient row $u_\chi:A_\chi[p]\to E[p]$ has the same kernel after transport by $I$. Absolute irreducibility and Schur's lemma therefore give $i^{-1}v_p I=u\,u_\chi$ with one $u\in\mathbf F_p^\times$. Consequently for all $P\in A_\chi(\mathbf Q)$ the two boundaries satisfy
$$
                   \delta_q(I P)=u\,\delta_{\varphi_\chi}(P)
                            \quad\text{in }H^1(\mathbf Q,E[p]).       \tag{2}
$$
This compares the isogeny boundaries by factoring multiplication by $p$ on the two varieties. It uses neither a Heegner-point period nor a choice of a global generator of a rank-one lattice.

Apply (2) to $P=\pi_\chi Z_F$. By the original rational-divisor formula its right side is $2bu\,\delta_p\mathcal P_\ell(F)$. Under $E[p]\hookrightarrow E$ this class dies in $H^1(\mathbf Q,E)$. The diagram from $0\to iE[p]\to H\to H'\to0$ to $0\to iE\to S\to H'\to0$ now shows that $IP$ lifts to an actual rational point of $S$. This proves the first half of (1), including integral lifting without adjoining a point or multiplying $Z_F$. If $R_F$ is a lift, take $[p]X=\operatorname{Tr}R_F$. Then $R_F-iX$ belongs to $H$ and maps to $IP$. Its Kummer cocycle is $-i(\gamma X-X)$. This gives the sign in (1).

In fact for the full groups, independently of CM divisors,
$$
 \frac{\operatorname{Tr}E(k)+pE(\mathbf Q)}{pE(\mathbf Q)}
   \ \simeq\
 \ker\left(H'(\mathbf Q)/qH(\mathbf Q)\longrightarrow
                                      H^1(\mathbf Q,E)[p]\right).    \tag{3}
$$
The arrow is the boundary for $S\to H'$; its kernel consists of classes of rational lifts. The trace of a lift gives the displayed correspondence up to the sign in (1): trace divisible by $p$ allows subtraction of a rational diagonal point to put the lift in $H$, and every point of $E(k)$ gives a class in the kernel.

## Analytic rank one and the remaining index

Suppose $L'(f_\chi,1)\ne0$ with root number $-1$. This occurs in the range stated in the Cartan residue factorization. The rank-one theorem for modular abelian varieties gives $\operatorname{rank}A_\chi(\mathbf Q)=[B:\mathbf Q]$, and all conjugate forms have a simple central zero. Here the base is $\mathbf Q$ and the local factor at $\ell$ is supercuspidal. Both satisfy the alternatives in [Shou-Wu Zhang, Arithmetic of Shimura curves, Theorem 4.3.2](https://archive.ymsc.tsinghua.edu.cn/pacm_download/355/9141-crmnote.pdf). The theorem also gives finiteness of the Tate–Shafarevich group of this new quotient. Its conclusion is at the quotient, while the Kummer target on the right in (1) is the original $E$.

One obtains infinitely many of the allowed $F$ for which $P=\pi_\chi Z_F$ has infinite order. Indeed prescribe a negative quadratic discriminant prime to $N\ell$, split at the primes dividing $N$ and nonsplit at $\ell$. These local square classes are compatible by quadratic reciprocity or primes in progressions. The sign of the quadratic twist of $f_\chi$ is $(-1)\chi_F(-N\ell^2)=+1$. Infinitely many such twists have nonzero central value by [Friedberg and Hoffstein, Nonvanishing theorems for automorphic $L$-functions on GL(2)](https://annals.math.princeton.edu/1995/142-2/p04). Thus the base-change derivative is nonzero. The Gross–Zagier height formula uses the actual torus test vector. At $\ell$ the torus is the unramified quadratic torus; modulo rational scalars it is compact and lies in the Cartan level. Its local period on the invariant line is its nonzero norm. At the primes of $N$ the torus is split and the two old ideal markings align it with the diagonal torus on the newvector. The trivial split-torus period in the Whittaker realization is the newvector zeta integral at the central point; its local $L$-factor here is $1$. Reversing the two split markings by the Atkin–Lehner element multiplies this test by a unit scalar. The spherical vectors elsewhere are the usual conductor-zero test vectors; at an odd prime ramified in $F$ the additional uniformizer coset has normalized matrix coefficient $a_v/(v+1)$ of absolute value $<1$, so the average is again nonzero. At the archimedean place use the original holomorphic weight-two parametrization. These are precisely the toric local factors of [Yuan–Zhang–Zhang, The Gross–Zagier Formula on Shimura Curves](https://press.princeton.edu/books/paperback/9780691155920/the-gross-zagier-formula-on-shimura-curves), with the Cartan marking as in [Kohen and Pacetti, §3](https://arxiv.org/abs/1403.7801).

The rational trace retains this point. Complex conjugation on the old CM level reverses all split ideal orientations and conjugates the residue-field embedding at $\ell$, up to a Hilbert class. The former is $W_N$, with eigenvalue $-1$ (at each old place the character $\chi$ is unramified and trivial on its uniformizer up to units, since these primes in $K$ are inert or ramified principal with class of order at most two). The latter is the Cartan normalizer with eigenvalue $-1$ from the finite-character computation. Thus conjugation acts by $+1$ on the projected Hilbert trace up to cuspidal torsion. The rational normalizing cusp term has zero image in rational divisor classes modulo torsion after the Abel–Jacobi base cusp is subtracted, by Manin–Drinfeld. The rational trace used in $P$ is twice the Hilbert trace up to the fixed nonzero scalar $b$ and torsion.

Finally $H'(\mathbf Q)\otimes\mathbf Z_p$ is free of rank one over $\mathcal O$: its rational rank is $[B:\mathbf Q]$ and $H'[\lambda](\mathbf Q)=0$ by irreducibility. In particular $H'(\mathbf Q)/qH(\mathbf Q)$ is one-dimensional over $\mathbf F_p$. Formula (3) bounds the dimension of the whole rational trace image modulo $p$ by one. It also isolates the discriminant-dependent factor precisely. Write $I(\pi_\chi Z_F)=a_F e$ in this free module, with $e$ any generator. Then
$$
        \mathcal P_\ell(F)\ne0\quad\Longleftrightarrow\quad
                              a_F\notin\lambda\mathcal O.             \tag{4}
$$
Consequently the $p$-local subgroup generated over $\mathcal O$ by all these genuinely nontorsion and torsion CM traces has ideal $(a_F)_F=\lambda^j\mathcal O$ for a finite $j\ge0$. The index at this one prime is $p^j$. Formula (1) proves that if $j=0$, a trace on the original $E$ is nonzero modulo $p$ and $\Sha(E/\mathbf Q)[p^\infty]=0$. Conversely, $\Sha(E/\mathbf Q)[p]\ne0$ forces $j\ge1$ for every such auxiliary quotient. The rank-one height theorem proves finiteness of $j$; it supplies no upper bound of zero for its value at the varying prime of congruence.


## 补证：A quadratic discriminant window for the common Heegner index

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-quadratic-discriminant-window-for-the-full-heegner-index-at-the-auxiliary-cartan-prime.md)。以下保留全部证明正文。

# A quadratic discriminant window for the full Heegner index at the auxiliary Cartan prime

Let $E:y^2=x^3+225$, $N=24300$. Fix a sufficiently large prime $p$, an inert prime $\ell$ of $\mathbf Q(\sqrt{-3})$ with $p\mid\ell+1$, and an exact-order-$p$ character $\chi$ for which $L'(f_\chi,1)\ne0$, as in [the primitive Cartan quotient](../notes/2026-12-10-the-cartan-residue-factors-through-the-primitive-cm-quotients-of-auxiliary-conductor.md). On the mixed modular curve $X$ use the original cyclic level $N$ and nonsplit Cartan level $\ell$. Set
$$
 d=2N\ell,\qquad L=4d^2,\qquad
 B_\ell=\left\lceil\frac{L}{8}\prod_{v\mid L}\left(1+\frac1v\right)\right\rceil ,
                                                                    \tag{1}
$$
where the product is over distinct primes. Thus $B_\ell=O_N(\ell^2)$.

For negative fundamental discriminants $D_F$ such that $2,3,5$ split and $\ell$ is inert, write $P_F=\pi_\chi Z_F$ in $A_\chi(\mathbf Q)$ with the Hilbert sum and the original cusp correction. Let $\lambda$ be the place above $p$ of the coefficient field $B$, and let $\mathcal O$ be its local valuation ring, completed when using the Mordell–Weil lattice. In the rank-one lattice choose a generator $e$ and write $P_F=a_F e$. Then
$$
          (a_F:\ F\text{ as above})\,\mathcal O
       =(a_F:\ F\text{ as above},\ |D_F|\le B_\ell)\,\mathcal O .    \tag{2}
$$
This equality determines the full local index, including its depth when the index is divisible by $p$. The admissible fields and the indices are those of [the prime-degree trace on the original curve](../notes/2026-12-10-the-prime-degree-dihedral-trace-of-the-rational-heegner-residue-on-the-original-curve.md). In particular if any of these discriminants detects a nonzero rational residue modulo $p$ on $E$, one with $|D_F|\le B_\ell$ already does. For an individual $F$ one may fix any of its permissible orientations: replacing a split local ideal factor by its conjugate is the associated old Atkin–Lehner involution up to a Hilbert class, and exchanging the two Cartan orientations is its normalizer. On the new quotient these act by signs, and Hilbert translation leaves the sum unchanged.

## Marked integral divisors

Consider the rational space of trace-zero two-by-two matrices with quadratic form $Q(M)=-\det M$. The lattice $L_0=\mathfrak{sl}_2(\mathbf Z)$ is even for the bilinear form with $(M,M)=2Q(M)$, and has signature $(2,1)$. Use $\mathscr L=dL_0$. An element of $\mathscr L^\vee$ has the form
$$
          d^{-1}\begin{pmatrix}a/2&b\\ c&-a/2\end{pmatrix},
                     \qquad a,b,c\in\mathbf Z .
$$
The quadratic module $\mathscr L^\vee/\mathscr L$ has level dividing $L$. In particular every class in $L_0/dL_0$ is a discriminant-module class of integral quadratic value modulo one.

In $\operatorname{SL}_2(\mathbf Z)$ let $\Gamma$ impose upper-triangular reduction modulo $N$ and the chosen Cartan at $\ell$. The resulting complex modular curve is the original $X$: the determinants in the nonsplit Cartan are all units, so the varying determinant in the canonical moduli description does not add components. Write $\mathscr C$ for the fixed nonsplit matrix algebra $\mathbf F_{\ell^2}\subset M_2(\mathbf F_\ell)$. For each $r$ prime to $2N$ modulo $2N$ and each nonzero trace-zero $u\in\mathscr C$, define a set $\mathcal R_{r,u}$ of residue classes of $M\in L_0/dL_0$ by
$$
   M\equiv I\bmod 2,\quad M_{21}\equiv0\bmod 2N,\quad
   M_{11}\equiv r\bmod 2N,\qquad M\bmod\ell=u .                    \tag{3}
$$
These are $\Gamma$-invariant conditions. In fact $(I+M)/2$ preserves the old cyclic line modulo $N$ and acts on it by $(1+r)/2$. This description shows invariance even at the even part of $N$. At $\ell$ conjugation by the Cartan fixes $u$. If $Q(M)=D<0$, (3) gives an embedding of the quadratic order of discriminant $D$ via $\sqrt D\mapsto M$. In particular $D$ is odd, is a square unit at each prime of $N$, and is nonsquare modulo $\ell$. At $2$ the claimed splitting follows also from
$D=M_{11}^2+M_{12}M_{21}\equiv r^2\bmod 4N$. Conjugating an integral complex structure in the trace-zero matrix model identifies the fixed CM point with the oriented positive plane perpendicular to $M$.

Let $C(n;r,u)$ be the divisor on $X$ of these marked vectors with $D=-n$, using both signs of the complex embedding. It is zero if there are no such vectors. For fundamental $D$ this is exactly the rational trace of the marked Hilbert point. To check the multiplicity, fix the normalized complex embedding of the order. At each old prime the split local algebra gives the unique eigencyclic subgroup for the selected eigenvalue of $(I+M)/2$. At $\ell$ the order is the maximal unramified order. The bases conjugating its element to $u$ form one coset of the full nonsplit Cartan. Adjusting the determinant by its norm makes the description valid on the chosen complex component. Thus the ideals in the Hilbert orbit occur once. The other complex embedding gives the conjugate orbit with opposite normalized local roots. The sum is rational by the moduli description and CM reciprocity. There are no elliptic stabilizers in the projective old group at this level: $4\mid N$ excludes order two and $9\mid N$ excludes order three. In the admissible quadratic fields the only units are $\{\pm1\}$.

The same count works for $D=f^2D_F$: here $f$ is prime to $2N\ell$, and the endomorphism ring of the marked elliptic curve can have any conductor $s\mid f$. Partition by this actual endomorphism ring. At conductor $s$, the chosen vector is $f/s$ times the one attached to $s\sqrt{D_F}$. Dividing the two unit labels by $f/s$ gives exactly the two conjugate ring class orbits of conductor $s$, with multiplicity one. This proves rationality of the coefficient divisor for all $n$.

Let $D_0$ be the fixed rational sum of cusps over the original cusp at infinity, of degree $b=\ell-1$, and use $D\mapsto[bD-(\deg D)D_0]$ on divisors. After applying $\pi_\chi$, the Mordell–Weil coordinates of **all** the normalized $C(n;r,u)$ belong to the $\mathcal O$-ideal generated by the fundamental ones with $|D_F|\le n$. Here is an integral argument. For a prime $v\mid f$, the original good $T_v$ sends the full trace of a conductor-$s$ orbit with $v\nmid s$ to the conductor-$sv$ trace plus the horizontal neighbors. There are $1+\chi_F(v)$ horizontal lines, each a class translation of the conductor-$s$ orbit. Starting from $v\mid s$, the neighbors are the full conductor-$sv$ orbit and the unique ascending neighbor for each ideal; after summing, the latter gives an **integer** multiple of the conductor-$s/v$ trace. These counts follow from the cyclic order-$v$ subgroups on the two neighboring endomorphism orders. The descending orbits have multiplicity one because each has a unique ascending subgroup. The old and Cartan labels are transported along these prime-to-$d$ isogenies, using $s\sqrt{D_F}$ at conductor $s$. The normalized cusp correction respects the recursion up to cuspidal torsion (all degree-zero cuspidal differences are torsion). The quotient has no rational $p$-torsion. On it $T_v$ acts by the integral eigenvalue $a_v(f_\chi)$. Subtracting the other neighbors, inductively for each prime power in $s$, requires no division even for $v=p$. Since $|D_F|=n/f^2$, the assertion follows.

## A modular series with its arithmetic coefficients

Choose $e$ to be the image of a global rational point generating the localized lattice; this is possible by reduction of the free rank-one $\mathcal O$-module. The torsion-free rational Mordell–Weil space is then $Be$. The coordinate of any rational point belongs to $B$ and is integral at $\lambda$. Let
$$
 b(n;r,u)=\operatorname{coeff}_e\left(
       \pi_\chi[bC(n;r,u)-\deg(C(n;r,u))D_0]\right),\qquad
 f_{r,u}(\tau)=\sum_{n>0} b(n;r,u)e^{2\pi i n\tau}.                 \tag{4}
$$
If $-n$ is fundamental, this coefficient is the actual $a_F$ for the indicated orientation. The entire collection therefore has the same coefficient ideal as the fundamental traces. It has nonzero coefficients by the rank-one Gross–Zagier nonvanishing for suitable $F$.

We give the modularity argument including the marking and normalization because a result for an elliptic quotient of prime-square level alone would not supply (4). Pass to the auxiliary principal group $\Gamma(2d^2)$, which acts trivially on $\mathscr L^\vee/\mathscr L$ and lies in $\Gamma$. Indeed conjugation by a matrix congruent to one modulo $2d^2$ changes each entry of a dual vector by a multiple of $d$. Apply [Borcherds, The Gross–Kohnen–Zagier theorem in higher dimensions, Theorem 4.5 and Example 5.1](https://math.berkeley.edu/~reb/papers/gkz/gkz.pdf) to the special divisors of the complex upper half-plane at this group. The corresponding series has weight $3/2$ for the dual Weil representation; the rationality of the space of forms in this statement is [McGraw, The rationality of vector valued modular forms associated with the Weil representation](https://doi.org/10.1007/s00208-003-0413-1). In passing from the open Heegner divisor class group to the normalized compact Jacobian tensored with $\mathbf Q$, cusp divisors disappear by Manin–Drinfeld. The weight correction in a principal Heegner relation disappears as well, since a power of the Hodge bundle has a section with divisor at the cusps (use $\Delta$). Equivalently one may raise the Borcherds product to kill its finite multiplier and then use $\Delta$ to clear its weight. This gives a well-defined homomorphism on the divisor classes in that theorem.

Push the coefficient divisors to $X$. For the sum of discriminant-module coordinates in the $\Gamma$-stable set $\mathcal R_{r,u}$ each downstairs orbit occurs with the same multiplicity, the degree of the auxiliary projective cover. Dividing by this common degree at this characteristic-zero modularity step gives the genuine downstairs divisor just counted. There is no such division in the downstairs arithmetic definition (4). Apply the normalization and $\pi_\chi$, then extend the coordinate functional on the rational point subspace linearly to the ambient rational divisor-class space after tensoring with $\mathbf C$. The sums in (4) already lie on the rational Mordell–Weil line, so their values are independent of this extension. Neither the zero coset nor a constant coefficient occurs in (3). Thus (4) is exactly the indicated component sum of a holomorphic Weil modular form.

## The simultaneous window

Let $j$ be the minimum $\lambda$-valuation in (4), which by the Hecke recursion is also the minimum over fundamental coefficients. Fix a uniformizer in $B$ and put $g_{r,u}=\lambda^{-j}f_{r,u}$. All these Fourier expansions are integral at $\lambda$, and at least one is primitive. For $\gamma=\left(\begin{smallmatrix}A&B'\\ C&D'\end{smallmatrix}\right)\in\Gamma_0(L)$ the Weil action on a basis element indexed by $x$ is multiplication by an eighth root of unity and $e(B'D'Q(x))$, followed by the permutation $x\mapsto D'x$ [Strömberg, Weil representations associated to finite quadratic modules, Lemma 5.6](https://arxiv.org/abs/1108.0202). In the dual convention use the inverse permutation and conjugate scalar. Here every $Q(x)$ is integral, and scaling carries (3) to $\mathcal R_{D'r,D'u}$. Consequently the eighth powers $g_{r,u}^8$ are weight-twelve forms on $\Gamma_1(L)$, and $\Gamma_0(L)$ permutes them through its diamond operators with no scalar. This keeps all the required local orientations together.

Choose one primitive $g_{r,u}$. All its diamond translates are primitive at $\lambda$. Indeed the good compact curve of level $\Gamma_1(L)$ at $p\nmid L$ has geometrically irreducible special fiber, and the cusps used for expansions are defined after an unramified cyclotomic extension. By the $q$-expansion principle an integral expansion of $g_{r,u}^8$ at infinity extends the section over the model: clearing a minimal vertical denominator otherwise gives a nonzero special-fiber section with zero expansion. The same argument detects nonzero reduction at every cusp, and diamond operators are automorphisms of this integral model. It follows that every eighth power in the chosen diamond orbit is nonzero after reduction. These arguments remain valid after the ramified coefficient extension $B_\lambda$; the special fiber stays geometrically irreducible.

Take the product of the eighth powers over the $s$ labels in this orbit, counting repeats of equal forms if appropriate. It is a weight-$12s$ holomorphic form on $\Gamma_0(L)$, and its reduction is nonzero. If all the fundamental coefficients through $B_\ell$ had valuation $>j$, the Hecke recursion would give the same inequality for every coefficient of all the series (4) through that bound. Their product after normalization would have order at infinity greater than $8s B_\ell$. The weight-$12s$ Sturm bound is $s[\operatorname{SL}_2(\mathbf Z):\Gamma_0(L)]=sL\prod_{v\mid L}(1+1/v)$, a contradiction. This is also the valence bound on the good compact modular curve applied to the nonzero reduction. The factor $s$ cancels: the argument uses a product of integral translates of one primitive series, without dividing by the order of a diamond orbit. This proves (2).

The finite window computes exactly the divisibility obstruction in (4) of the prime-degree trace formula. The argument does not force its minimum to be zero. A nonzero characteristic-zero coefficient in that window can still have positive $\lambda$-valuation.
