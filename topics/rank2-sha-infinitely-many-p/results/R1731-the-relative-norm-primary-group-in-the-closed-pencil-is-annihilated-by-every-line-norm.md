# R1731 — The relative norm primary group in the closed pencil is annihilated by every line norm

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-relative-norm-primary-group-in-the-closed-pencil-is-annihilated-by-every-line-norm.md)。以下保留全部证明正文。

# The relative norm primary group in the closed pencil is annihilated by every line norm

Take the coefficient-$225$ curve over $F=\mathbf Q(\sqrt{-11})$, and the actual field $D$ of degree $p^2$ in [the rational normal pencil](../notes/2026-12-10-a-rational-normal-curve-of-actual-split-kummer-directions-in-one-bicyclic-field.md). Write $k=\mathbf F_p$, $G=\operatorname{Gal}(D/F)$, and for a projective direction $s$ let $B_s=D^{K_s}$ with $K_s$ a line in $G$. Write
$$
 H_s=\ker\big(\operatorname{Res}_{B_s/F}E\longrightarrow E\big),
 \qquad
 H_{D/t}=\ker\big(\operatorname{Res}_{D/B_t}E\longrightarrow E\big).
$$
The arrows are the full point norms. Let $C_s=\Sha(H_s/F)[p^\infty]$ and $C_{D/t}=\Sha(H_{D/t}/B_t)[p^\infty]$. The group $G$ acts on the latter by the action over $D$ on the norm kernel and on its field of definition. Distinguish the finite groups of the auxiliary abelian varieties from the primary groups of the elliptic curve itself.

For every minimal $s\ne t$, the exact operator $N_{K_s}=\sum_{g\in K_s}g$ is zero on $C_{D/t}$. The operator for $s=t$ is zero by the definition of the relative abelian variety. In particular, for **zero excess** $e=0$ one has, for every $t$,
$$
    p C_{D/t}=0,\qquad
    \mathfrak a^{p-1} C_{D/t}=0,\qquad
       \mathfrak a=\ker(k[G]\longrightarrow k).                       \tag{1}
$$
Thus the entire usual relative primary group is a finite elementary abelian group. On a mixed field $B_t$, the extension $D/B_t$ is everywhere unramified and split above the conductors, $p$ and the fixed bad primes. On each such link
$$
 p\,\ker\big(\operatorname{cor}_{D/B_t}:
           \Sha(E/D)[p^\infty]\longrightarrow\Sha(E/B_t)[p^\infty]\big)=0.
                                                                        \tag{2}
$$
These bounds include the divisible parts without assuming finiteness of the original elliptic primary group. With positive excess the possible contribution to multiplication by $p$ on $C_{D/t}$ has the exact expression (6) below.

## The common diagonal and the positive summands

For each $s\ne t$, linear disjointness gives a canonical equality of field algebras $B_s\otimes_F B_t=D$. It identifies $(H_s)_{B_t}$ with $H_{D/t}$ by the embeddings of points and compatibility of the norms. Let
$$
   \alpha_s:C_s\longrightarrow C_{D/t},\qquad
   \beta_s:C_{D/t}\longrightarrow C_s                                 \tag{3}
$$
be restriction and corestriction for this identification. They are the original group maps, with all $p$ factors retained. For example, after descent from $D$ the composite $\alpha_s\beta_s$ sums the conjugates indexed by the subgroup fixing $B_s$, which maps isomorphically to $\operatorname{Gal}(B_t/F)$. On $C_{D/t}$ this is $N_{K_s}$. Equivalently, on the Weil restriction of $H_{D/t}$ to $F$, its points are the kernel of $N_{K_t}$ on $\operatorname{Res}_{D/F}E$. Under Shapiro the composite in (3) comes from first taking the trace to $B_s$ and then including tuples from $B_s$ in the original tuple. This verifies the operator identity independently of a choice of a generator of a cyclic line.

Put $S=\operatorname{Sel}_p(E/\mathbf Q)$, $d=\dim_k S$ and $n=d-2>0$. The [minimal split primary theorem](../notes/2026-12-10-the-differential-of-the-minimum-split-trace-spans-the-original-selmer-group-and-determines-the-full-new-primary.md) gives, in every minimal direction,
$$
 C_s\simeq(\mathcal O/z_s)^2\oplus(\mathcal O/z_s^2)^{d-2},
 \qquad \mathcal O=\mathbf Z_p[\zeta_p],\quad z_s=\sigma_s-1 .
$$
The positive $z_s$-kernel is the image of $S/kY_s$, and its negative part is the line of the old negative rational point. Every length-two socle lies in the positive part: the classes that lift are precisely the hyperplane $\ker\ell_s$ modulo the point line $kY_s$. Write $w_s=\sigma_s-\sigma_s^{-1}$. It has the same image and kernel as $z_s$ on this primary group and changes the reflection sign. Since the whole image of $w_s$ consists of positive socles, $w_s$ vanishes on $C_s^+$. Consequently the *entire* positive eigenspace is
$$
                           C_s^+=S/kY_s .                             \tag{4}
$$

Fix $t$. For each minimal $i\ne t$, the restriction to $B_t$ of the class $Y_i$ is a genuine point class for $H_{D/t}$. Indeed it is the base change of its point realization on $H_i$. Under the field-algebra identification all the subgroups $H_i[z_i]$ become the same diagonal $E[p]$ inside $H_{D/t}$. If the image of $\sigma_i$ on the norm kernel is the $a$-th power of another chosen generator $\sigma$ of $K_t$, the quotient
$$
                    (\sigma^a-1)/(\sigma-1)
$$
acts by a $p$-adic unit, with residue $a\ne0$. The point Kummer subspace of $H^1(B_t,E[p])$ therefore agrees for these choices. One may also see this from the endomorphism square with the identity on the source of the isogeny and the indicated unit on its target. By the rational normal formula any $d$ minimal directions among $i\ne t$ span $S$; there are at least $p-e\ge d$ such directions. It follows that every class of the original $S$ becomes a point class for $H_{D/t}$. Apply this to the diagonal representatives in (4). For every minimal $s\ne t$ one obtains
$$
                              \alpha_s C_s^+=0 .                       \tag{5}
$$
This uses points from other fields in the pencil, including for a class whose image in the original elliptic curve survives in $B_t$.

## The transpose and the group identity

The canonical Cassels–Tate pairing for an abelian variety and its dual is compatible with restriction in one argument and corestriction in the other. For $H_s$, use the $p$-integral identification of its dual with $H_s$ on the cyclic permutation lattices given by $w_s$ from quotient by the diagonal to the augmentation lattice. On the augmentation lattice itself $w_s$ is a uniformizer; its use here between the two different lattices is an isomorphism after localizing at $p$, as the cyclic difference sends the cyclic quotient lattice onto the augmentation lattice and $\sigma_s+1$ is a unit. The resulting pairing on the finite $C_s$ is perfect, and reflection changes its sign. Hence the positive space is totally isotropic and its full annihilator is itself: the two opposite eigenspaces are perfect duals. For the adjunction in (3) base change this same dual identification, so no comparison between generators on different cyclic lines is required. By (5), $\beta_s(C_{D/t})$ annihilates $C_s^+$ and thus lies in $C_s^+$. Applying (5) again gives $\alpha_s\beta_s=0$. The argument applies to an arbitrary input class upstairs.

In the integral group ring one has $\sum_s N_{K_s}=p+N_G$: each nonidentity element belongs to precisely one line and the identity occurs $p+1$ times. On the relative abelian variety $N_{K_t}$ vanishes and therefore $N_G$ also vanishes. We obtain with no condition on the excess
$$
                [p]=\sum_{\substack{s\ne t\\Y_s=0}}N_{K_s}
                    \quad\text{on }C_{D/t}.                            \tag{6}
$$
If $e=0$ this is the empty sum. The $p$-torsion in the usual Tate–Shafarevich group of a fixed abelian variety over a number field is finite by finiteness of the isogeny Selmer group. For the second assertion of (1), use $k[G]=k[x,y]/(x^p,y^p)$ with $x,y$ the differences of two generators from one. The initial forms in degree $p-1$ of all line norms are $(a x+b y)^{p-1}$. The $p$ forms $(x+t y)^{p-1}$ for $t\in k$ span this homogeneous degree, by the Vandermonde determinant and the units $\binom{p-1}{j}$. The ideal of all line norms therefore generates $\mathfrak a^{p-1}$ modulo $\mathfrak a^p$, and Nakayama gives generation of $\mathfrak a^{p-1}$ itself. This proves (1).

Finally the exact norm sequence over $B_t$ maps $H^1(B_t,H_{D/t})$ onto the kernel of corestriction on elliptic cohomology. For a usual class in this kernel, the local obstructions to a usual lift are in $E(B_{t,v})/N E(D_w)$, using all local factors of the field algebra. At the fixed bad places and ramified support on a mixed link the field algebra splits. At other places of good reduction the unramified point norm is surjective: the residue-field norm is onto on the connected smooth reduction and unramified traces are onto on the successive formal quotients. Hence every cohomological lift is locally trivial. Taking the primary part of a lift gives a surjection from $C_{D/t}$ onto the kernel in (2), proving the claim. For example an original divisible class of order $p^2$ may have a nonzero restriction to $D$ of order $p$. The exponent bound on the relative norm kernel alone allows this behavior.
