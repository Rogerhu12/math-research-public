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
