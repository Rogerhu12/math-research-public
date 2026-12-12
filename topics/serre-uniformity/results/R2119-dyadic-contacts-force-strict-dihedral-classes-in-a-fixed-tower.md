# A dyadic contact forces many strict dihedral classes in a fixed tower

Let $p>73$ be a prime with $p\equiv3\bmod4$, $X=X_{\rm ns}^+(p)$ and $J=\operatorname{Jac}X$. Write
$$
 K=\mathbf Q(\sqrt{-p}),\quad C=\operatorname{Pic}(\mathcal O_K),\quad
 C'=\operatorname{Pic}(\mathbf Z+2\mathcal O_K),\quad
           h=|C|,\quad h'=|C'|.
$$
These are odd class numbers and $C'\to C$ has kernel of size $1$ or $3$ according as $p\equiv7$ or $3\bmod8$. Let $H$ be the ring class field for $C'$ (the Hilbert class field for $p\equiv7\bmod8$), and put
$$
        F=\mathbf Q(\sqrt[4]{-p}),\qquad L=H F .
$$
We use a fourth root squaring to our chosen $\sqrt{-p}$. Since $[H:K]$ is odd, $\operatorname{Gal}(L/F)=C'$. Let $\mathscr C(L)$ be the ideal class group of $L$ modulo the classes of all primes over two. The ranks below concern its quotient modulo two, with characters read over $k=\overline{\mathbf F}_2$.

Take two rational sources $P,Q$ specializing to multiplicity-one leaves with different rational supersingular vertices $x,y$ at $p$. Suppose their sections in the good model of $X$ over $\mathbf Z_2$ agree modulo four. No assumptions are placed on their values away from $2,p$.

**Theorem (proved).**

* For $p\equiv7\bmod8$, let $o$ be the order in $C$ of a prime above two. Then
$$
             \dim_{\mathbf F_2}\mathscr C(L)/2\mathscr C(L)
                    \ \ge\ 4h/9-h/o,
             \qquad o\ge\log_2(p/4).                              \tag{1}
$$
Every counted direction can be taken of a character nontrivial on the class of the prime over two.
* For $p\equiv3\bmod8$, suppose at least one of $x,y$ is a nonidentity vertex of the conductor-two block of the rational supersingular torsors. Then
$$
      \dim_k\big(\mathscr C(L)\otimes k\big)_{\rm prim}
                                      \ \ge\ 2h'/9 .              \tag{2}
$$
Here primitive means the sum over characters nontrivial on the order-three kernel $C'\to C$. If only one of the vertices is a nonidentity vertex of this block the lower bound improves to $4h'/9$.

In both cases the counted components already occur as characters of a ray class group of $H$ allowing ramification only at $p$ and requiring splitting at every prime above two. There is no unrestricted ramification at two in this statement. For sufficiently large $p$ in either case $L$ has infinite unramified $2$-class field tower. In the first case even the pure quartic field $F$ has infinite class field tower, since $L/F$ is abelian unramified. The latter assertion allows the initial step of odd degree.

## 1. An automatic contact on the ordinary dyadic locus

Here is an application to one actual exceptional source, with no second unknown point. Suppose $j(P)\in\mathbf Z_2^\times$. For all sufficiently large $p$ the prime $p$ must be inert in $K_0=\mathbf Q(\sqrt{-7})$. Let $Q_0,Q_1$ be its canonical rational CM sections of discriminants $-7,-28$ and invariants
$$
                     J_0=-3375,\qquad J_1=16581375 .
$$
Then $P$ agrees modulo four on $X$ with $Q_i$ where $i$ is uniquely specified by $j(P)\equiv J_i\bmod4$. Thus (1) holds whenever $p\equiv7\bmod8$ and the $p$-vertex of $P$ differs from that of this specified $Q_i$. In particular failure of (1) forces
$$
                        j(P)\equiv J_i\pmod p.                   \tag{3}
$$
For $p\equiv3\bmod8$ and $j(P)\equiv1\bmod4$, failure of (2) forces (3) with $i=0$. When $j(P)\equiv3\bmod4$, failure of (2) rules out all nonidentity conductor-two vertices. These are restrictions on the original invariant including when it is integral.

To check the automatic contact, at the unique ordinary dyadic invariant $1$ the geometric automorphisms are just the signs. Over $\mathbf F_2$ the ordinary elliptic curve has trace $\pm1$ and its Frobenius polynomial has discriminant $-7$. Its action on the $p$-torsion is noncentral with projective order greater than two, since the trace and discriminant are nonzero modulo $p$. The only way it can preserve a nonsplit Cartan marking is to belong to that torus, which then is unique by the eigenlines. This proves inertness and uniqueness of the rational reduction. This argument is on the coarse fibre since signs act trivially on all markings. The map to the $j$-line is étale there. Indeed the prime-to-two marking is finite étale on the elliptic moduli stack and the sign lifts over every deformation and acts trivially. Equivalently use the ordinary family $y^2+xy=x^3+t$ with $j=-1/(t(1+432t))$ as an étale local parameterization at a unit $t$ and trivialize the prime-to-two marking over a strict henselization. The two class-number-one sections exist since $p$ is inert, have the same reduction just described and their displayed invariants represent both odd residue classes modulo four. Formal étaleness gives the assertion on the marked sections.

The vertex of $Q_0$ belongs to the conductor-two block. Indeed $2$ splits in $K_0$, and the inert Frobenius at $p$ acts by interchanging the two eigenspaces on the CM two-torsion, hence is nonscalar. In $\mathbf Q(\sqrt{-p})$ the maximal order contains $(1+\sqrt{-p})/2$, which acts integrally exactly when Frobenius is scalar on the two-torsion. This is the block criterion, unchanged by a quadratic twist. The vertex is nonidentity since $J_0\ne1728$ modulo sufficiently large $p$. The unique rational two-kernel leads to the conductor-two CM section $Q_1$ in characteristic zero, since the other two kernels are horizontal and conjugate. Upon reduction at $p$ the unique rational two-kernel ascends to the maximal-order block for $K$, in accord with the two-torsor calculation. The vertices of the two sections are different for all sufficiently large $p$.

## 2. Which residual systems detect the difference

Put $D=[P-Q]\in J(\mathbf Q)$. We use the full geometric component calculation of §1 of [the rational torsion theorem](R2119-all-rational-torsion-is-cuspidal-including-the-dyadic-part.md) and the description in §4 of [the common CM support theorem](R2119-one-cm-trace-with-large-common-support-for-every-rational-source.md). For $p\equiv3\bmod4$ the geometric component group at $p$ has two-primary part exactly
$$
                  B^0/2B^0,\qquad B^0=\mathbf Z[S]^0
$$
on the geometric supersingular set $S$. This follows from $v_2(p-1)=1$ and the odd order of the single additional relation. In particular specialization of $D$ is represented there by $[x]-[y]$. We use the good operators at primes other than $2,p$ only.

In the Frobenius-fixed part one may project modulo two to the rational coordinates and delete the coordinate $1728$. The terms over nonrational vertices cancel in pairs and the Gaussian column outside itself is zero modulo two. The remaining two blocks are the nonidentity elements of $C$ and $C'$ respectively, each modulo inversion. This is [the class torsor description](R2119-dihedral-residual-support-on-the-rational-supersingular-locus.md) with the two models at $1728$ as origins. On either block the functions
$$
                         e_\chi(a)=\chi(a)+\chi(a)^{-1}
$$
for nontrivial $k$-valued characters up to inversion form an orthogonal eigenbasis. Their eigenvalues at odd primes $l\ne p$ are zero at inert $l$ and $\chi(\mathfrak l)+\chi(\mathfrak l)^{-1}$ at split $l$. This follows from the two ideal kernels and the orthogonality calculation in the common support theorem. A character on $C$ is viewed on $C'$ by inflation. In the case $C'=C$ the two blocks are kept separate, even though they have the same systems.

Thus a character is detected if the difference has nonzero projection on at least one of these lines. If the two vertices occur in the same block with representatives $a,b$, the condition is $\chi(a/b)\ne1$ and $\chi(ab)\ne1$, since two nonzero scalars have equal sum with their inverses precisely when they are equal up to inversion. The group elements $a/b,ab$ are both nonidentity by distinctness. If just one nonidentity vertex occurs on the block the condition is $\chi(a)\ne1$. These assertions also account for the Gaussian vertex, which contributes zero.

For $p\equiv7\bmod8$ there are at least $4h/9$ detected characters, counting both members of each inverse pair. Indeed, for two nonidentity elements of an odd abelian group the proportions of their annihilators are at most $1/3$ each, and the intersection has proportion at least the product, by the order formula for the sum of two subgroups. Discarding all characters trivial on a prime over two costs at most $h/o$. An ideal power giving the order $o$ is generated by a nonrational integer in $K$, since the prime two splits. Its norm is $2^o\ge p/4$, as claimed.

For $p\equiv3\bmod8$ take the conductor-two block and restrict to characters nontrivial on the order-three kernel. There are $2h'/3$ such characters. Within this subset the proportion trivial at any given nonidentity element is at most $1/3$. Indeed if its cyclic group contains the kernel this proportion is zero. Otherwise characters on the two disjoint subgroups are freely prescribed, since characters extend over finite abelian groups over $k$ of characteristic two and the groups have odd order. The union bound for the two possible exclusions proves the counts in (2).

## 3. From an actual local contact to a strict residual class

For any character retained in §2 let
$$
                  V_\chi=\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}\chi
$$
over $k$, using ring class reciprocity. This is absolutely irreducible since $\chi$ is nontrivial of odd order and conjugation sends it to its inverse. Its trace and determinant at the good odd primes equal the displayed eigenvalues and one. Moreover
$$
                           H^0(\mathbf Q_2,V_\chi)=0.             \tag{4}
$$
For $p\equiv7\bmod8$ this is because two splits in $K$ and $\chi$ is nontrivial on its prime class. For $p\equiv3\bmod8$ the inertia at two in the ring class extension is the order-three kernel by the local unit description of the ring class group. The two inertia characters are nontrivial.

Let $e$ be the integral local idempotent at the corresponding residual system in the $2$-adic Hecke order generated by the odd good primes, grouping coefficient conjugates over $\mathbf F_2$. All Jordan--Hölder factors of $eJ[2]$ over $k$ are $V_\chi$ or coefficient conjugates. Indeed the rational Tate module after splitting coefficients is the sum of the weight-two two-dimensional systems. For every retained characteristic-zero summand its residual trace and determinant outside $2p$ specify this semisimplification by Chebotarev and Brauer--Nesbitt. One can take a direct sum of stable lattices for these summands, since semisimplified reduction is independent of the lattice. There is no multiplicity-one assertion about $eJ[2]$ here. In particular (4) holds for every constituent and every subquotient.

The local congruence modulo **four** now suffices. Write $J_i$ in this paragraph for the kernel of $J(\mathbf Z_2)\to J(\mathbf Z_2/2^i)$ on the good model. The difference lies in $J_2$, by the relative Abel map. The compact pro-two group $eJ_1$ is torsion-free by (4), and is a finite free $\mathbf Z_2$-module of rank equal to the dimension of $e$ on the rational Lie algebra, by the formal logarithm on $J_2$. The quotient $eJ_1/eJ_2$ has order two to that very same rank: the first formal quotient is the mod-two Lie algebra and the differential of the integral idempotent splits the Lie lattice. This applies to the completed Hecke order by continuity, since actual endomorphisms act on the good model and their differentials respect its lattice. Since $2eJ_1\subseteq eJ_2$, comparison of indices gives
$$
                              2eJ_1=eJ_2 .                         \tag{5}
$$
The idempotent is used on the pro-two group, or equivalently on the two-adic completion for the local Kummer map. Without the torsion assertion one cannot infer (5) merely by formally dividing a point congruent to zero modulo four.

The Kummer class $e\delta_2(D)\in H^1(\mathbf Q,eJ[2])$ is therefore zero at two. It is unramified at every other good prime by good reduction and finite étaleness. It is nonzero globally: divisibility by two in the rational completion on this summand would force zero two-primary specialization at $p$ since that component group is killed by two. This contradicts detection in §2.

Let $G_{\{2,p\}}$ denote the Galois group unramified at all finite primes outside $2,p$. We have obtained a nonzero class for this group that vanishes at two. Some Jordan--Hölder constituent has the same property. In fact if the class maps to zero in cohomology of a simple quotient, lift it to the kernel. Its local restriction still vanishes by the injectivity of the local map in degree one, which follows from (4) for that quotient. Induct on length. Extend coefficients to $k$ and apply a coefficient automorphism if necessary. Thus for each retained character
$$
             \ker\big(H^1(G_{\{2,p\}},V_\chi)
                            \longrightarrow H^1(\mathbf Q_2,V_\chi)\big)
                                        \ne0 .                     \tag{6}
$$

## 4. The simultaneous class group consequence

Restriction of (6) to $G_H$ is nonzero. In fact $H^1(\operatorname{Gal}(H/\mathbf Q),V_\chi)=0$ by inflation-restriction for its normal odd-order subgroup $C'$, since the invariant subspace is zero. Over $H$ the representation is trivial, and the restriction gives an equivariant additive character with values in $V_\chi$. Its $k$-span is the entire representation by irreducibility. In particular both $\chi$ and $\chi^{-1}$ occur among characters of $G_H$ with values in the additive group of $k$, unramified outside $p$ and trivial at every prime above two. At $p$ ramification of a quadratic extension is tame, giving the ray class assertion.

At a prime above $p$ the extension $H/K$ is unramified and $\sqrt{-p}$ has valuation one. Thus $L/H$ is ramified quadratic there. Restriction to $L$ kills the ramification of every additive character just obtained because the pro-two quotient of tame inertia is procyclic and the ramification index is two. The characters still vanish over two. Restriction does not kill either nontrivial $C'$-constituent: the kernel consists of characters through $\operatorname{Gal}(L/H)$ and has trivial $C'$ action since $L=HF$ and $F\cap H=K$. By class field theory both inverse characters now occur on $\mathscr C(L)\otimes k$, with dualization merely interchanging them. Distinct characters give independent directions by odd-order semisimplicity. This proves (1) and (2).

Finally $[L:\mathbf Q]=4h'$ and $L$ is totally imaginary. Its signature term in the Golod--Shafarevich class tower criterion is $2h'$. The lower bounds (1), (2) grow linearly with $h'$, which tends to infinity with $p$ by the imaginary quadratic class number theorem. In particular they eventually exceed $2+2\sqrt{1+2h'}$, a sufficient bound for an infinite unramified two-tower. See E. Benjamin, [*On a question of Martinet concerning the 2-class field tower of imaginary quadratic number field* (2002), pp. 1–2](https://www.labmath.uqam.ca/~annales/volumes/26-1/PDF/001-013.pdf#page=2), for the general inequality in terms of the unit rank modulo squares. For $p\equiv7\bmod8$ the base change $L/F$ of the Hilbert class field is unramified abelian, hence included in the first Hilbert class field of $F$. This proves the last tower assertion.
