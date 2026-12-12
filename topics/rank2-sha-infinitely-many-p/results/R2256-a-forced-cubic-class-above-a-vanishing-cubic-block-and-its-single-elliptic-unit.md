# R2256 — A forced cubic class above a vanishing cubic block and its single elliptic unit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-forced-cubic-class-above-a-vanishing-cubic-block-and-its-single-elliptic-unit.md)。以下保留全部证明正文。

# A forced cubic class above a vanishing cubic block and its single elliptic unit

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and restrict to sufficiently large primes $p$ splitting completely in the fixed field $K(E[20])$. This is a positive-density set of ordinary primes. Choose one CM line $T=\mathbf Z_p(\beta)$, denote its residual character also by $\beta$, and put $F=K(T/p)$, $\Delta=\operatorname{Gal}(F/K)$. Thus $|\Delta|=p-1$. Idempotents $e_j$ below use the Teichmüller lift of $\beta^j$ on this group. Write $D$ for the residual strict Selmer group in this slot, $d=\dim_{\mathbf F_p}D$, and $S$ for the places above $2,3,5,p,\infty$.

For any nonzero $x\in D$ use its actual unramified cyclic extension $M_x/F$ as in [R2249](../notes/2026-12-12-a-single-wild-character-and-the-square-character-class-groups-of-unramified-strict-lines.md); it splits completely at $S$ over $F$. Put $P=\mathrm{Cl}(M_x)[p^\infty]$, the entire **ordinary** primary class group, $C=\operatorname{Gal}(M_x/F)=\langle\sigma\rangle$, and $I=(\sigma-1)$. Choose the complement $\Delta$ arising from the marked torsor. All the dimensions below are unchanged if it is conjugated. Write
$$
 q=q(x)=\dim_{\mathbf F_p}Q_{x,1},\qquad
 g=g(x)=\dim_{\mathbf F_p}e_3(I^2P/I^3P).
$$
Then
$$
      e_2\mathrm{Cl}(F)[p^\infty]=e_3\mathrm{Cl}(F)[p^\infty]=0,
      \qquad q-1\le g\le q.                                       \tag{1}
$$
If $\Sha(E/\mathbf Q)[p]\ne0$, there exists a single $x$ with $g(x)\ge1$. If $d\ge4$ this holds for every nonzero $x$. In particular the second difference of literal ordinary ideals has a nonzero cubic-character quotient, in the same unramified degree-$p$ extension of the single-slot division field. It cannot be supplied by a cubic class from the division field. It also gives an $S$-split cubic-character class field character killed by the third translation difference but not by the second.

There is a test for the possible unit of loss in (1). Choose in $F$ an elliptic unit whose $e_3$-projection modulo $p$ generates the cubic unit line. Such a choice exists for all the primes in question. The corresponding ambiguous ideal class in $e_2P^C$ is defined below. Then $g=q-1$ precisely if this class has nonzero image in $e_2(IP/I^2P)$. In particular, if the cubic elliptic unit projection is the norm of a unit modulo $p$, then $g=q$. Here the norm is from $\mathcal O_{M_x}^\times$. Norms of elements of $M_x^\times$ alone never distinguish these cases.

## The two missing characters downstairs

The square-character vanishing for the $S$-split class group of $F$ is [R2249](../notes/2026-12-12-a-single-wild-character-and-the-square-character-class-groups-of-unramified-strict-lines.md), by Weston's adjoint theorem. It holds for the ordinary group as well: at each finite $v\in S$ the decomposition group in $\Delta$ acts nontrivially through $\beta^2$ modulo $p$. The classes of primes above $v$ are quotients of the permutation module on these primes and have no such component. We record the analogous local facts for $\beta^3$.

At an old place, after passage to a fixed local extension of good reduction, an appropriate Frobenius has CM eigenvalue of complex absolute value greater than one and is algebraic independently of $p$. Its first three powers differ from one, so their reductions differ from one outside a fixed finite set. At the connected $p$-place inertia surjects onto $\mathbf F_p^\times$. At the other place let $\alpha\in\mathcal O_K$ be the ordinary unit-root Frobenius embedding, so $\alpha\bar\alpha=p$. The full splitting in $K(E[20])$ implies that both $\alpha$ and $\bar\alpha$ are $1$ modulo $5\mathcal O_K$ by CM Frobenius on prime-to-$p$ torsion. At this embedding the residual prime is $(\bar\alpha)$. If $\alpha^3=1$ modulo that prime, then $\alpha-u=w\bar\alpha$ for some $u\in\mu_3(K)$ and some $w\in\mathcal O_K$. For large $p$ the complex absolute value bound $|w|\le1+1/\sqrt p$ forces the nonzero integer $N(w)$ to be one. Reducing modulo $5$ gives $w\equiv1-u$, while $N(1-u)$ is zero or three, incompatible with $N(w)=1\bmod5$. For the first and second powers one may use $a_p\equiv2\bmod4$ from the same splitting condition and the Hasse bound, since the residual unit root is $a_p\bmod p$. Thus at **each** finite place of $S$ all of $\beta,\beta^2,\beta^3$ are nontrivial on its decomposition group.

For the cubic use the fixed critical motive of infinity character $\psi^3$, with $\psi$ the Hecke character of $E$. Han's split-prime theorem for $(k,j)=(3,0)$ gives vanishing of the discrete Bloch–Kato Selmer group of the cubic CM representation for all sufficiently large such $p$. In its Selmer order formula the factorial and the algebraic critical value are fixed nonzero numbers. Nonvanishing also follows from absolute convergence at $s=3$ for $\bar\psi^3$; its unitary normalization is at $3/2>1$. The period-normalized value is algebraic by Damerell's theorem. The lattice in the theorem is the third CM tensor power of the Tate lattice. The nontriviality of the residual local character just verified removes local invariant corrections. Equivalently one uses the induced two-dimensional motive over $\mathbf Q$ and Shapiro for the one-dimensional summand over $K$. [Han, §§2.2 and 6.1, Main Theorem](https://arxiv.org/pdf/math/9707236).

A cubic scalar $S$-split character of $\mathrm{Cl}(F)/p$ would descend, by prime-to-$p$ inflation-restriction, to a strict class of $H^1(G_{K,S},\mathbf F_p(\beta^3))$. This injects into the discrete Bloch–Kato group: global invariants of $(\mathbf Q_p/\mathbf Z_p)(\beta^3)$ vanish, and zero local restrictions map into the finite conditions. At other primes it is unramified with good coefficients. Thus it is zero. The local permutation-module argument above removes the splitting condition on $F$. This proves both downstairs vanishings in (1).

## Coinvariants and augmentation in the actual ordinary class group

There is a natural identification by the ideal norm
$$
          P/IP\simeq\ker\bigl(\mathrm{Cl}(F)[p^\infty]\longrightarrow C\bigr).
                                                                    \tag{2}
$$
Indeed take the full ordinary unramified pro-$p$ Galois group $G$ over $F$ and the normal subgroup $H$ for $M_x$. The unramified pro-$p$ tower of $M_x$ lies in this tower of $F$: the Galois closure of an unramified $p$-extension over the Galois $p$-extension $M_x/F$ is again unramified of $p$-power degree. Class field theory gives $H^{\rm ab}=P$. The map $H/[G,H]\to G^{\rm ab}$ is injective because $G/H$ is cyclic, whence $[G,G]=[G,H]$ with closures understood. Its image is the asserted kernel. The inclusion is the ideal norm under Artin reciprocity. This proves (2) equivariantly. In particular the square and cubic components of $P/IP$ both vanish.

Set $B=IP$. The norm polynomial $1+\sigma+\cdots+\sigma^{p-1}$ annihilates $B$, which is therefore a genuine finite $\mathbf Z_p[\zeta_p]$-module with $\zeta_p$ acting by $\sigma$. Write $\varpi=\zeta_p-1$, so that $I^jP=\varpi^{j-1}B$ for $j\ge1$. The scalar group acts semilinearly; on successive quotients multiplication by $\varpi$ raises the character by $\beta$, since $\sigma^u-1\equiv u(\sigma-1)\bmod I^2$ when $u=\beta(h)$. All these quotients are killed by $p$.

The definition (1) of R2249 used the $S$-split class group of $M_x$. For a character of scalar type $\beta^j$ killed by $I^j$, the local splitting is automatic for $j=2,3$ under the stated local conditions. Indeed the permutation module of the primes over a base place $v\in S$ is induced from its decomposition subgroup in $C\rtimes\Delta$. This subgroup is conjugate into $\Delta$ because $M_x/F$ splits at $v$. On each $C$-orbit a function killed by the $j$-th difference is a polynomial in the coordinate of degree $<j$ over $\mathbf F_p$. For a stabilizer fixing the origin of that orbit, a coefficient in degree $i$ can survive equivariance only if $\beta^{j-i}$ is trivial on that stabilizer. It projects isomorphically to the decomposition group in $\Delta$, and all powers in the range $1,\ldots,j$ are nontrivial there. One can equivalently use the filtration of the induced permutation module by $C$-augmentation powers; its $i$-th layer is the permutation module downstairs twisted by $\beta^i$. Thus the character kills the primes over $S$.

It follows that $q$ is the dimension of the $\beta^2$ part of $P/(pP+I^2P)$. The square vanishing in (2) places $e_2P$ in $B$, and $pB\subset\varpi B$. Hence
$$
          q=\dim e_2(B/\varpi B).
$$
For the cubic, $e_3P\subset B$ by (2). Multiplication by $\sigma-1$ gives a surjection from $P/IP$ (with a $\beta$ twist after reduction modulo $p$) to $B/\varpi B$. Its $\beta^3$ target vanishes since $e_2(P/IP)=0$. It follows that $e_3P\subset I^2P$, and again $p e_3P\subset I^3P$. Thus
$$
       e_3\bigl(P/(pP+I^3P)\bigr)=e_3(I^2P/I^3P),
       \qquad e_3\bigl(P/(pP+I^2P)\bigr)=0.                       \tag{3}
$$
This proves the stated exact order of the difference of any nonzero cubic character in (3).

## The only possible short direction

Multiplication by $\varpi$ maps $e_2(B/\varpi B)$ onto $e_3(\varpi B/\varpi^2B)$ with the indicated twist of the source. Its kernel is exactly the image of $e_2(B[\varpi])$ in $B/\varpi B$. Indeed $\varpi b=\varpi^2b'$ implies $b-\varpi b'\in B[\varpi]$, and conversely. The tame idempotent can be applied after this statement about modules. Since $e_2P\subset B$, we have $e_2(B[\varpi])=e_2(P^C)$. In particular
$$
              q-g=\dim_{\mathbf F_p}{\rm im}\bigl(
                     e_2(P^C)\longrightarrow e_2(IP/I^2P)\bigr).    \tag{4}
$$

The equivariant ambiguous ideal sequence computes this particular source. Denote by $U_k$ the ordinary global units of a field $k$. The invariant fractional ideals of $M_x$ are exactly the extended ideals of $F$, since the extension is everywhere unramified. The sequence from principal ideals, fractional ideals and ideal classes identifies the ambiguous classes modulo the extended ordinary class group with $H^1(C,\mathrm{Prin}(M_x))$; the first cohomology of the ideal permutation module vanishes. By Hilbert 90 this last term is the kernel of
$$
                 H^2(C,U_{M_x})\longrightarrow H^2(C,M_x^\times).
$$
Using the power of a lift of $\sigma$ identifies these groups with invariant elements modulo norms, with a $\beta^{-1}$ twist on the $p$-torsion under $\Delta$. In fact an automorphism of $C$ acting by $u$ on its generator acts by $u^{-1}$ on the argument of a degree-two cohomology class; this is seen by lifting $\sigma^{u^{-1}}$ and taking its $p$-th power. Every unit of $F$ is a local norm everywhere (unramified or split extensions), hence an element norm globally by the cyclic Hasse norm theorem. The lower square class group vanishes. We obtain
$$
             e_2(P^C)\simeq
                 e_3(U_F/N_{M_x/F}U_{M_x})\otimes\beta^{-1}.       \tag{5}
$$
The norm quotient is killed by $p$. The units of $F$ have one copy of the cubic character over $\mathbf Z_p$ because $K$ is imaginary quadratic, the complex places afford the regular representation of $\Delta$, and $\mu_p$ is absent from the one-slot field. Equations (4) and (5) prove (1), without any restriction on the exponent of $P$.

In fact Rubin's characterwise elliptic-unit index theorem for $p\nmid 6[F:K]$, applied to the vanishing cubic class group of $F$, identifies the cubic completed elliptic-unit line with the full cubic completed unit line. Thus take the projection modulo $p$ of a genuine elliptic unit (or a product of generators) spanning that line. Choose an ordinary unit representative $\varepsilon$ of its projected class modulo $p$-th powers. Take $b\in M_x^\times$ of norm $\varepsilon$ and a fractional ideal $\mathfrak c$ with $(b)=(1-\sigma)\mathfrak c$, in additive divisor notation. Such $\mathfrak c$ exists orbit by orbit since the ideal of $b$ has norm one. The square projection of its class is the ambiguous element in (5), up to the fixed sign convention: this is the connecting construction in the two preceding cohomology sequences. Changing $b$ alters $\mathfrak c$ by a principal and an invariant ideal; the latter is extended and its square projection is zero. Changing $\varepsilon$ by a $p$-th power has no effect since this is a norm of a base unit. This proves the promised norm and ideal test. [Rubin, *Global units and ideal class groups*, Theorem 3.3](https://doi.org/10.1007/BF01388983).

Finally, if $\Sha[p]\ne0$, the original finite Selmer rank gives $d\ge3$ as in R2249. If $d=3$ choose a line in the radical of the alternating compact pairing, giving $q=2$. If $d\ge4$, every nonzero line has $q\ge d-2\ge2$. Equation (1) forces $g\ge1$ in both cases. The criterion $g(x)=0$ on every strict line is therefore sufficient for the entire usual primary to vanish. The known vanishing of the completed cubic block and the primitivity of the cubic elliptic-unit line established here take place over $F$. A uniform upper bound for the new cubic classes over the unramified extensions $M_x$ at infinitely many primes has yet to be proved.
