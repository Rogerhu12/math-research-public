# R3174 — A common procyclic extension carrying primitive regular point modules from every original rational direction at all ordinary nonexceptional primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-common-procyclic-extension-carrying-primitive-regular-point-modules-from-every-original-rational-direction-at-all-ordinary-nonexceptional-primes.md)。以下保留全部证明正文。

# A common procyclic extension carrying primitive regular point modules from every original rational direction at all ordinary nonexceptional primes

Let $E:y^2=x^3+225$. Take $P_1,\ldots,P_r$ a basis of $E(\mathbf Q)$ modulo torsion, and write $a_p=p+1-\#E(\mathbf F_p)$. There are a fixed finite number field $D$ containing $\mathbf Q(\sqrt{-3})$, a fixed integer $m>0$, and algebraic fields $D\subset T\subset M$ with the following properties. Outside one fixed finite set put
$$
            \mathcal S=\{p:\ p\text{ splits in }\mathbf Q(\sqrt{-3}),\quad a_p\ne\pm1\}.
$$
Then $\operatorname{Gal}(M/T)=\prod_{p\in\mathcal S}\mathbf Z_p$. For each finite intermediate extension $L/T$,
$$
                       mE(\mathbf Q)\subseteq\operatorname{Tr}_{L/T}E(L).                \tag{1}
$$
All the trace preimages are actual algebraic points. Moreover, for the relative layer $L_{p,e}/T$ of degree $p^e$, $p\in\mathcal S$, $e\ge1$, there exist $R_1,\ldots,R_r\in E(L_{p,e})$ with
$$
                   \operatorname{Tr}_{L_{p,e}/T} R_i=mP_i,
 \qquad ((\mathbf Z/p^h)[C_{p^e}])^r
            \lhook\joinrel\longrightarrow E(L_{p,e})/p^h,\quad {\bf e}_i\longmapsto R_i
                    \quad(h\ge1).                                                    \tag{2}
$$
Each individual layer in (2), including its full regular point submodule, has a witness in a cyclic extension of finite number fields of degree exactly $p^e$. The primes omitted by the trace condition $a_p=\pm1$ number $O(\sqrt X)$ up to $X$. At every odd prime, including primes outside $\mathcal S$, $E(D)/p^h\to E(M)/p^h$ is injective. At all sufficiently large primes every finite family of original $p^h$-Kummer cocycles, including those coming from usual Selmer classes, retains its entire joint translation group after passage to $M$ and the $p^h$-torsion field.

The [mixed flag field theorem](../notes/2026-12-13-a-finite-index-subgroup-of-the-rational-mordell-weil-group-consists-of-actual-norms-from-every-mixed-flag-field-at-a-positive-density-of-ordinary-primes.md) keeps a finite starting field, realizes all original directions as absolute integral traces, and obtains positive density by an integer gcd sieve. Here the same prime-power trace expansions occur in **one genuine cyclic group on all initial directions**. This removes the prime-to-$p$ gcd loss; the common base of the cyclic towers is an infinite algebraic field. We prove that it preserves the indivisibility required for (2).

## The simultaneous projective tower and its soluble part

Use the fixed non-CM curve $B/F$, old marked point $x\in X(F)$ on the modular curve $X$, and old maps $f_i:X\to E$ of the mixed flag field theorem. They satisfy $\operatorname{Tr}_{F/\mathbf Q}f_i(x)=mP_i$. Enlarge $D$, independently of $p$, to contain a Galois closure of $F$, the CM field of $E$, and isogenies identifying the conjugates $B^\tau$ of the auxiliary curve within each of their geometric isogeny classes. Take one representative of each such class, say $s$ representatives. All are non-CM and pairwise nonisogenous over the algebraic closure. Exclude finitely many primes dividing the degrees of the chosen isogenies, the levels, $2,3,m,[D:\mathbf Q]$, and the bad primes. At the remaining primes the Tate modules of all conjugates in one class are identified over $D$ integrally. This identification serves only to specify their Galois action on cyclic subgroups; it does not identify the different marked modular images.

For the representatives, [Lombardo, Theorem 1.1](https://arxiv.org/pdf/1501.04600), or [Serre's theorem](https://doi.org/10.1007/BF01405086) for $s=1$, gives adelic open image in the product of general linear groups with common determinant. Discard another finite set so that the image contains the entire product of all determinant-one factors at the remaining primes, jointly. Define $M/D$ by the **projective** torsion representations of these $s$ curves at all $p\in\mathcal S$. It is Galois. In its group $G$ there is a closed normal subgroup
$$
                        \prod_{p\in\mathcal S}\mathrm{PSL}_2(\mathbf Z_p)^s               \tag{3}
$$
with elementary abelian 2-quotient. Indeed the quotient of $\mathrm{PGL}_2(\mathbf Z_p)$ by the determinant-one projective group is the group of determinant square classes, of order two for odd $p$.

Each factor in (3) is topologically perfect for $p\ge5$. For example upper elementary matrices are commutators with $\operatorname{diag}(2,1/2)$ since $2^2-1$ is a unit, and likewise for lower elementary matrices. These generate the special linear group over $\mathbf Z_p$. Finite continuous soluble quotients of (3) are trivial, proving that every soluble Galois subextension of $M/D$ is multiquadratic.

For any $A\in E(D)$ and odd $p$, the splitting field of all $p^h$-division points of $A$ is soluble over $D$: its torsion quotient is abelian by CM over $D$, and its translation kernel is abelian. If $A=p^h B'$ for some $B'\in E(M)$, the normal closure of $D(B')$ is contained in $M$ and is soluble, so its degree is a power of two. A trace and Bézout show $A\in p^h E(D)$. This proves the claimed persistence of point classes. The same argument applied to the torsion field shows $E(M)[p]=0$ for all sufficiently large $p$. More explicitly $D$ is fixed and the CM image contains the full group $(\mathcal O_K/p)^\times$ for large $p$. Any multiquadratic subfield of the torsion field is fixed by every square, including the scalar $4$, which fixes no nonzero $p$-torsion point for $p>3$. Enlarge the fixed exceptional set in defining $\mathcal S$ accordingly.

For a finite family of cocycles in $H^1(D,E[p^h])$, let $V$ be the finite Galois field cut out jointly by their affine actions, including $D_0=D(E[p^h])$. The group $\operatorname{Gal}(V/D_0)$ embeds into a power of $E[p^h]$, hence is a $p$-group, while $V/D$ is soluble by CM. Thus $M\cap V$ is multiquadratic over $D$ and is contained in $D_0$, since the translation group has odd order. Galois correspondence gives
$$
              \operatorname{Gal}(MV/MD_0)\simeq \operatorname{Gal}(V/D_0).               \tag{4}
$$
In particular all joint translations and all their additive dependencies are preserved, integrally at every $p^h$. This holds for every odd $p$; when a family was first given over $\mathbf Q$, its translations are compared after restriction to $D$, a finite enlargement of degree prime to all sufficiently large $p$. No claim about representing the restricted cocycles by new global points follows from (4).

## One cyclic group acts simply transitively in every first fiber

For each $p\in\mathcal S$ choose an unramified quadratic $\mathbf Z_p$-algebra $\mathcal O$ which is a domain, and identify each representative's rank-two Tate lattice with $\mathcal O$. Embed its norm-one principal units
$$
                        H_p^0=\ker\!\left(1+p\mathcal O\to 1+p\mathbf Z_p\right)
$$
by multiplication; the map is the norm. The $p$-adic logarithm identifies this group with the trace-zero part of $p\mathcal O$, so it is isomorphic to $\mathbf Z_p$. Its diagonal image $H_p$ in the determinant-one factors of (3) remains injective after projectivizing, since a scalar of norm one in $1+p\mathbf Z_p$ is 1. This holds on the Tate module of every conjugate, via the integral identifications already fixed.

Primitive cyclic order-$p^b$ subgroups are lines generated by primitive vectors modulo $p^b$. In the lattice $\mathcal O$ all such vectors are units. Hence the scalar quotient $\mathcal O^\times/\mathbf Z_p^\times$ acts simply transitively on all $p$-adic directions and its finite quotient acts simply transitively on the directions modulo $p^b$. In the kernel of reduction modulo $p$ the norm-one group $H_p^0$ maps isomorphically to $(1+p\mathcal O)/(1+p\mathbf Z_p)$: divide a principal unit by the unique square root of its norm in $1+p\mathbf Z_p$. Thus $H_p$ fixes each of the $p+1$ initial directions, and its order-$p^{b-1}$ image acts simply transitively on the descendants of **each one**, with the same kernel $p^{b-1}H_p$.

Take $H=\prod H_p\subset G$ and $T=M^H$. For $e\ge1$ the unique degree-$p^e$ subextension $L_{p,e}/T$ in $M$ contains the marked quotients of every conjugate by any cyclic subgroup of order $p^{e+1}$. Indeed the other prime factors and $p^eH_p$ act trivially on these subgroups and their old markings. Their images under each $f_i$ are points of $E(L_{p,e})$.

Fix a conjugate $x^\tau$ and $i$ and choose one such descendant over each initial direction. Sum the $p+1$ corresponding actual $f_i$-images to get a point $W$. By simple transitivity, its trace under the one group $\operatorname{Gal}(L_{p,e}/T)$ sums the entire sphere once, giving
$$
                   \operatorname{Tr} W=S_{e+1}(a_p,p)\, f_i(x^\tau),                      \tag{5}
$$
where $S_1=a_p$, $S_2=a_p^2-p-1$, $S_b=a_p S_{b-1}-pS_{b-2}$ for $b\ge3$. At these primes $S_{e+1}\equiv a_p^{e-1}(a_p^2-1)\ne0\bmod p$. Since trace on a base point is multiplication by $p^e$, an integral Bézout combination of (5) with that base point gives $f_i(x^\tau)$ exactly as a trace. Sum over all embeddings of $F$ and use the original equality $\sum_\tau f_i(x^\tau)=mP_i$. This gives the integral $R_i$ in (2). The count for $a_p=\pm1$ follows by counting the Eisenstein CM generators on the two trace lines, as in the mixed flag field theorem.

For a finite mixed layer of degree $n=\prod_{p\mid n}p^{e_p}$, include the one-prime preimage from $L_{p,e_p}$. Its full trace is $(n/p^{e_p})mP_i$. These factors have gcd one, proving (1). Every finite intermediate field occurs: each factor in $H$ is procyclic and the factors have distinct residue characteristics.

## Finite witnesses, regular integral modules and compatible completions

Let $M_{p,b}/D$ be the finite projective division field of all representatives modulo $p^b$, and let $T_{p,b}$ be the field fixed by the image of $H_p$. For $b=e+1$ the actual points used for (5) and their Bézout combinations are defined in $M_{p,b}$, and $M_{p,b}/T_{p,b}$ is cyclic of order $p^e$. The same trace calculation holds here before base change to $T$. The inclusion $E(\mathbf Q)/p^h\hookrightarrow E(D)/p^h$ follows by trace since $p\nmid[D:\mathbf Q]$, and the further inclusion into $E(M)/p^h$ was proved above. Hence the norm sums $mP_i$ are independent modulo $p$ even in $E(M)$.

For the map (2), any nonzero kernel would meet the socle of the free module over the finite local ring $(\mathbf Z/p^h)[C_{p^e}]$. This socle is spanned over $\mathbf F_p$ by $p^{h-1}\sum_{g\in C_{p^e}}g$ times each basis vector: the socle is killed simultaneously by $p$ and by $g-1$. The image vectors $p^{h-1}mP_i$ are independent in $E(L_{p,e})/p^h$, since $E(M)[p]=0$ and the $mP_i$ are independent modulo $p$ in $E(M)$. This proves injectivity both over the common infinite base and in its finite witnesses. It gives ordinary point Kummer classes of every indicated order and every cyclic group-ring coordinate.

There are also compatible point classes under norm in the $p$-completions. Choose the descendants in each first fiber compatibly as $b$ grows for each conjugate, and write $W_b$ for the sum of its $p+1$ marked modular images, $W_0=(p+1)f_i(x^\tau)$, $W_1=a_p f_i(x^\tau)$. The actual cyclic trace from radius $b+1$ to $b$ is $a_p W_b-W_{b-1}$ for $b\ge1$. For $b=1$ this is (5) at $e=1$. If $\alpha$ is the unit root of $X^2-a_pX+p$, the stabilized classes $\alpha^{-b}(W_b-\alpha^{-1}W_{b-1})$ are norm compatible. Their value at $b=1$ is $(1-\alpha^{-2})f_i(x^\tau)$, with unit coefficient. Dividing by it and summing over conjugates gives compatible classes whose root is $mP_i$. Formulae (1) and (2) used integral Bézout combinations and do not require replacing these completed classes by compatible integral points.

The cyclic base $T$ is algebraic of infinite degree over $D$. The finite witnesses $T_{p,b}$ can contain extensions of $p$-power degree over $D$. This leaves open the behavior of usual Tate–Shafarevich classes under descent from these cyclic towers to the original number field.
