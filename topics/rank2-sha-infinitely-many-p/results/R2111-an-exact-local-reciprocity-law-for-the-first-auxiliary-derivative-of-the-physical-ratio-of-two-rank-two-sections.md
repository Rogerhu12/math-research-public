# R2111 — An exact local reciprocity law at every depth for the first auxiliary derivative of the physical ratio of the two rank-two sections

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-an-exact-local-reciprocity-law-for-the-first-auxiliary-derivative-of-the-physical-ratio-of-two-rank-two-sections.md)。以下保留全部证明正文。

# An exact local reciprocity law at every depth for the first auxiliary derivative of the physical ratio of the two rank-two sections

Let $K=\mathbf Q(\sqrt{-3})$, $A=E_{225}$, $B=E_{-200}$ and $F=K(\sqrt{-2},\sqrt[3]3)$. Use $\eta=\psi_A/\psi_B$, $G=\operatorname{Gal}(F/K)=\langle g\rangle$ of order six, complex conjugation $c$, and the function $U=s_A/s_B$ on the common curve $E_1$ from [the fixed adjoint unit](../notes/2026-12-11-the-adjoint-unit-of-the-two-rank-two-curves-and-the-weight-zero-extension-which-it-determines.md). In particular we retain the actual eight old sigma factors and $U(O)=1$. Choose the same fixed $t=2^a3^b$, $t$-division generator $P_t$, and integral group-ring operators
$$
       e=\sum_{j=0}^{5}(\eta(g)^j+\eta(g)^{-j})g^{-j},
       \qquad D=g-g^{-1}.
$$
Then $v_0=eN_{K_t/F}U(P_t)$ and $v=Dv_0$ are non-torsion global units, where $K_t$ is the Weber ray field of modulus $t$. The operators denote exponentiation in multiplicative groups. In particular $c(v)=v^{-1}$. The rational plane spanned by the conjugates of $v$ has the faithful two-dimensional $G$-type. It is the same global unit plane as the Artin projection of the Beilinson class for $A\times B$, with the fixed rational normalization in (5) of the cited note.

Take a sufficiently large ordinary study prime $p$, split in $K$, and fix an embedding of the values of $\eta$ in $\mathbf Z_p^\times$. The preceding result gives a class $\alpha_p\in H^1(K,\mathbf Q_p(\eta))$ by the annihilator of that very unit in the two semilocal logarithm lines. Multiply it by a scalar to make $\alpha_p(G_F)=\mathbf Z_p$ and use arithmetic Frobenius for the Artin map. All formulas are equivariant under the remaining unit choice. This class is unramified on $F$ away from $p$. Its extension of the two original elliptic CM lines has coefficient $\eta$, without an extra Tate twist.

## The derivative and its authentic local valuations

Fix $n=p^h$, $h\ge1$. Let $s$ be a good rational prime inert in $K$, congruent to $-1$ modulo $nt$ and prime to all old supports. Require its rational Frobenius to be in the conjugacy class of $c$ in $F/\mathbf Q$. Choose $w$ of $F$ over $s$ with Frobenius $c$. The ideal $(s)$ splits completely in $F/K$ and the residue field at every such $w$ is $\mathbf F_{s^2}$. Write $H_s$ for the ring class field of conductor $s$ over $K$. Its group is
$$
 (\mathcal O_K/s)^\times/H,\qquad H=\mathbf F_s^\times\mu_6,\qquad
        |H|=3(s-1),\qquad [H_s:K]=(s+1)/3 .
$$
Here the unit intersection with $\mathbf F_s^\times$ has order two. The extension is totally tamely ramified at $(s)$; the everywhere unramified quotient is trivial because $h_K=1$. Write $H_{s,h}$ for its unique subfield of relative degree $n$ and $L=F H_{s,h}$. The old ray field and $H_s$ intersect only in $K$, since ramification is disjoint and $h_K=1$.

Choose $P_s$ on $E_1$ represented by the same lattice generator divided by $s$. Form the following actual product, norm, and old projection:
$$
 W_s=\prod_{b\in H} U(P_t+[b]P_s),\qquad
 y_{s,h}= D e\,N_{K_t H_s/F H_{s,h}} W_s .
 \tag{1}
$$
The values in the first product lie in the Weber ray field of modulus $ts$. The product is independent of multiplying the $s$-label by $H$. The $\mu_6$-invariance of $U$ also makes it independent of rotating the old label by $\mu_6$, by rotating the new label inversely in the product. The Chinese remainder theorem and the class number one ray sequence then put $W_s$ in $K_tH_s$. Thus the norm in (1) is the norm of the indicated algebraic value.

In the norm of (1) from $L$ to $F$, the new labels run through every nonzero $s$-torsion point once before taking the old norm. The divisor of $U$ is an integral combination of full old CM kernels with a canceled coefficient at $O$. Multiplication by $s$ permutes each kernel and fixes its pushforward divisor. Hence $N_{[s]}U=C_s U$ with $C_s\in K^\times$. Evaluation at $[s]P_t=-P_t$ and evenness give
$$
              \prod_{T\in E_1[s]\setminus\{O\}}U(P_t+T)=C_s .
$$
The old operator kills this constant, so $N_{L/F}y_{s,h}=1$. At every prime away from $s$, after potentially good reduction the point $P_t+[b]P_s$ retains its primitive $s$-part and avoids the old horizontal divisor. The vertical valuation is common and is killed by $e$. At $s$ the old point has full order and avoids that divisor, and $s$ is chosen away from the finitely many vertical primes of the fixed function. All $s$-torsion specializes to $O$ because $E_1$ is supersingular at $s$. In particular $y_{s,h}$ is a global unit and its exact reduction at the unique place of $L$ above $w$ is
$$
             y_{s,h}\bmod w=v^{\,3(s-1)[H_s:H_{s,h}]}
                                =v^{(s^2-1)/n}\bmod w .
 \tag{2}
$$

Let $\sigma$ generate $\operatorname{Gal}(L/F)$. Choose a uniformizer $\varpi$ of the totally ramified local extension at $w$ and take $\zeta=(\sigma\varpi/\varpi)\bmod w$ as generator of its tame $\mu_n$. This character is independent of the uniformizer. The six marked residue fields are identified over the residue field of $K_{(s)}$; in these identifications the marking $\zeta$ is common since $F$ and $H_{s,h}$ are disjoint over $K$. Define
$$
   a_w=\operatorname{ind}_\zeta(v^{(s^2-1)/n}\bmod w),\qquad
   t_w=\alpha_p(\operatorname{Fr}_w),\qquad
   y_{s,h}=\sigma(x)/x,\qquad z_{s,h}=N_{L/F}x\bmod F^{\times n}.
 \tag{3}
$$
Hilbert 90 gives $x$; changing $x$ by an element of $F^\times$ leaves the displayed class unchanged. At any place not over $s$ the divisor of $x$ is invariant because $y_{s,h}$ is a unit, and the extension there is unramified. Therefore the valuation of its norm is divisible by $n$. At $w$ total ramification of degree $n$ and residue degree one give $\operatorname{ord}_w(Nx)=\operatorname{ord}_L x$. Reduction of $\sigma(x)/x$ gives $\zeta^{\operatorname{ord}_L x}$. Thus
$$
        \operatorname{ord}_{g^jw}(z_{s,h})
           =a_w\,\frac{\eta(g)^j+\eta(g)^{-j}}{2}
                   \pmod n \qquad (0\le j<6).
 \tag{4}
$$
Indeed reduction at $g^jw$ tests $g^{-j}v$ at $w$. The residue logarithm annihilates the $c$-fixed part because $c$ induces the $s$-power map and $s\equiv -1\bmod n$. The $c$-negative component of $g^{-j}v$ is $(g^{-j}+g^j)v/2$, the stated scalar times $v$. Only division by the unit two has been used. For compatible generators across the available layers, the $y_{s,h}$ are norm compatible by (1). Taking norms of Hilbert 90 solutions proves the classes $z_{s,h}$ themselves are compatible on reducing $n$.

## The all-depth coupling

Evaluate the full local components of $\alpha_p$ on a representative of $z_{s,h}$ at the places over $p$, sum them, and reduce modulo $n$. Equivalently one can remove the local uniformizer powers first, since their exponents are divisible by $n$ and the character is integral. Global reciprocity on $F$ for the principal representative gives
$$
 \boxed{\quad
       \sum_{u\mid p}\alpha_{p,u}(z_{s,h})
                         =-3 a_w\,t_w\pmod {p^h}.
       \quad}
 \tag{5}
$$
All other unramified terms away from $s$ drop by their valuations. At the six primes above $s$ one has $\alpha_p(\operatorname{Fr}_{g^jw})=\eta(g)^j t_w$. The sum of the six multipliers in (4) times $\eta(g)^j$ is $3$, by $\sum_{j=0}^5\eta(g)^{2j}=0$. This accounts for the entire coefficient and sign. Formula (5) computes a genuine local pairing on a Hilbert 90 derivative of the same $U$, at every available power of the study prime. It is independent of choices of global $n$th powers. Changing the tame generator changes both the derivative and the residue index with the same convention.

## Simultaneous prescription, including the elliptic Kummer fields

For each sufficiently large study prime and each $h$, the two residues $a_w,t_w\bmod n$ can be prescribed independently. One may impose any fixed finite list of $A$- and $B$-Selmer classes modulo $n$ and require that their finite evaluations over $K_{(s)}$ all vanish. More generally one may keep an already compatible rational Frobenius class on these finite data whose restriction to $F$ is the marked $c$ and whose cyclotomic residue is $-1\bmod nt$. We prove this without extending an abstract character assignment across an unchecked intersection.

Let $K_0/K$ be a finite abelian field containing $F$, both elliptic $n$-torsion fields over $K$, the necessary ray fields, and $\mu_{nt}$. Enlarge it to be stable under $c$. CM makes the elliptic torsion fields abelian over $K$. The translation group of the two conjugate $\alpha_p\bmod n$ extensions over $F$ is $(\mathbf Z/n)^2$. Both restrictions are primitive by normalization. On their two quotients $G$ acts by $\eta,\eta^{-1}$, distinct even modulo $p$, so they have trivial common quotient over $F$. The commutator with $g$ surjects on the full translation group since both eigenvalues of $g-1$ are units. Thus its image remains full over $K_0$.

Let $V_{\mathbf Z}$ be the rank-two lattice generated by the old conjugates of $v$ modulo torsion. It has finite index in its saturation in $\mathcal O_F^\times$ and the latter is saturated in $F^\times$ modulo torsion, by valuations. Exclude the finite divisors of this index and of the old torsion. Then over $F(\mu_n)$ its Kummer translations form the full $\operatorname{Hom}(V_{\mathbf Z},\mu_n)$. To verify first-layer saturation there, an element of $V_{\mathbf Z}$ that is nonzero modulo $p$ has no $p$th root in $F$. Its Kummer class over $F$ cannot become zero in the abelian cyclotomic extension: $H^1(\operatorname{Gal}(F(\mu_n)/F),\mu_p)=0$ by a central element with nontrivial cyclotomic action. Here $F$ is unramified at $p$ for the good primes in question. The same saturation gives the full higher group by lifting successively, absorbing any $p$th root of unity in $\mu_n$ at each lower step. Equivalently one uses the Kummer pairing and the independent first-layer generators in the compatible full cyclotomic tower. The rank-one $c$-negative line in $V_{\mathbf Z}\otimes\mathbf Z_p$ contains $v$ as a primitive element after the same fixed exclusions.

There is an element acting trivially on $F$ which acts by an integer scalar $u$ on both elliptic $n$-torsion modules, with $1,u,u^2$ pairwise distinct modulo $p$. For example choose a rational integer congruent to 1 at both fixed CM conductors and at the conductor of $F/K$, congruent to a prescribed such $u\bmod n$, and take the Artin symbol of its principal ideal in the abelian torsion compositum; choose it also prime to the fixed moduli. Its cyclotomic action is $u^2$. Lifts to further fields retain this conjugation action on their abelian translation groups. In the Kummer extension of $V_{\mathbf Z}$ the commutator with this element is surjective on translations, on which it acts by $u^2$. Its intersection with the abelian $K_0/K$ therefore does not shrink the Kummer translation group over $K_0$.

Finally restrict the finite elliptic cohomology classes to $G_{K_0}$. They become homomorphisms to the torsion modules, and the combined image is an abelian subgroup of their direct sum. Include their complex conjugates for normality over $\mathbf Q$. On these translations the same element acts by $u$. Over $K_0$ the three groups, from $\alpha_p$, the old units, and the elliptic Kummer classes, have respective scalar actions $1,u^2,u$. The joint image is their full direct product: polynomial projections in the scalar operator separate the three groups since the differences of the eigenvalues are invertible modulo $p$. This proof allows all original usual finite-level Selmer classes at the same depth, including classes outside the image of rational points.

Choose compatible markings in these finite fields and start with complex conjugation itself as rational Frobenius on the old ray and elliptic Kummer data, so its square is the identity there. Vary a lift by translations in the first two independent groups. On the pair of $\alpha_p$ components $c$ exchanges the two lines, so squaring the lift adds $(1+c)\gamma$, whose projection onto the marked first line is surjective. On the Kummer group with values $\mu_n$, $c$ inverts both the coefficient roots and $v$. Thus evaluation of $(1+c)\gamma'$ on $v$ is twice that of $\gamma'$, also surjective. The same statements hold starting with another compatible old lift, since its restriction to $F$ and its cyclotomic action are as stated. Chebotarev supplies a positive-density set of good rational primes for each such choice, together with a compatible marked prime. Their squared Frobenius is arithmetic Frobenius at $w$. The Kummer action on an $n$th root of $v$ gives exactly $v^{(s^2-1)/n}\bmod w$. Select $\sigma$ by the corresponding primitive residue root in (3). In particular (5) can be a unit modulo every prescribed $p^h$, even when all listed elliptic finite evaluations vanish. The choice of eligible $s$ depends on $h$.

## The comparison needed for a usual Selmer bound

For $V_i=\mathbf Q_p(\psi_i)$ one has $V_B\otimes V_A^\vee(1)=\mathbf Q_p(\eta^{-1})(1)$. Pairing (5) uses exactly this Artin Tate coefficient after projection of the derivative and the dual character $\eta$ of the ordinary extension. A strict $B$ class and a dual $A$ class have a cup product in degree two with this coefficient. To use the computed nonzero value to bound the original usual groups, one needs a reciprocity law identifying the framed local contribution of that cup, or of actual derived elliptic Euler classes, with the class measured in (5). The motivic proportionality of the bottom Rankin unit and $v$ identifies a class in degree one. Under finite-level elliptic Kummer data alone, (5) still takes all residues as proved above.

There is a concrete Euler factor to preserve in such a comparison. For inert $s$ the primitive Rankin product is $L_K(\psi_A\psi_B,z)L_K(\eta,z-1)$. At $(s)$ one has $N(s)=s^2$, $\psi_A((s))=\psi_B((s))=-s$, and $\eta((s))=1$. Removing this good factor from *both* primitive Hecke functions therefore multiplies their product by $(1-(s^2)^{1-z})^2$. These are two additional zero factors at $z=1$. This does not change the primitive derivative calculation used to identify the fixed Beilinson line. It prevents using mere equality of bottom lines to identify a first derivative after this imprimitive deletion.