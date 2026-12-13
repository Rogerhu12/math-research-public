# R3315 — All original Stickelberger division fields descend from one-sided unramified strict Kummer extensions of the two fixed rational points

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-all-original-stickelberger-division-fields-descend-from-one-sided-unramified-strict-kummer-extensions-of-the-two-fixed-rational-points.md)。以下保留全部证明正文。

# All original Stickelberger division fields descend from one-sided unramified strict Kummer extensions of the two fixed rational points

Let $A=E_{225}$ and let $P_1,P_2$ be one rational basis up to finite index. Use sufficiently large primes $p=\pi\bar\pi$ on the strong split ray and the primitive original rational strict combination
$$
                      R_p^*=r_{1,p}P_1+r_{2,p}P_2 ,
              \qquad (r_{1,p},r_{2,p})\mathbf Z_p=\mathbf Z_p .
$$
Its coefficients are the normalized relation between the two elliptic logarithms at the connected $\bar\pi$-place. Write $T_A=T_{\bar\pi}A$ for the original integral CM line, using the $[p]$ transitions on its Tate module. Denote the Kummer class of $R_p^*$ on this line by $R_p^*$ as well. It is strict at both study places: its connected localization vanishes by the relation and the other coefficient localization of the points is zero. The [original strict class formula](../notes/2026-12-13-the-original-strict-heegner-class-has-exact-content-equal-to-the-usual-half-length-plus-the-rational-localization-index.md) gives $Z_{A,p}=c_pR_p^*$, setting $c_p=0$ on the infinite usual primary side. Put $\nu_p=v_p(c_p)$.

For $k\ge1$ set $B_k=K(A[\bar\pi^k])$. Let $D_k/B_k$ be the cyclic extension cut out by the mod-$p^k$ Kummer character of $R_p^*$ on $G_{B_k}$, and put $D_0=K$. This field is independent of the integer lifts of $r_{1,p},r_{2,p}$ modulo $p^k$. Then $D_k/B_k$ is everywhere unramified, splits completely at every place above $p$, and has degree exactly $p^k$. The fields $D_k$ are nested; they come from the two fixed rational points independently of the Heegner system.

Let $N=p^b$, let $L_b=K((\psi_A/\bar\psi_A)\bmod p^b)$ be the true point field, and put $F_b=K(A[p^b])$. For the actual [ordinary integral Stickelberger numerator](../notes/2026-12-13-one-ordinary-integral-stickelberger-numerator-on-the-fixed-elliptic-curve-and-its-exact-division-depth.md) $Y_b\in A(L_b)$ let $\mathcal E_b$ be the splitting field over $L_b$ of its entire usual fiber $[p^b]^{-1}Y_b$. With $t=\min(b,\nu_p)$ there is an equality of actual fields
$$
                          \mathcal E_b=F_bD_{b-t}.                         \tag{1}
$$
In particular the extension over $F_b$ has degree $p^{b-t}$, is everywhere unramified, and splits completely at both study places. As $p,b$ vary, all these genuine division points belong to the one field
$$
   K\bigl(A_{\rm tors},[n]^{-1}P_1,[n]^{-1}P_2:\ n\ge1\bigr).           \tag{2}
$$
The points $P_i$ and the curve in (2) do not vary with $p$. This identifies the original field inside a fixed rational-point division tower, in addition to the [abstract affine group and individual orbit degrees](../notes/2026-12-13-the-complete-affine-galois-group-of-the-usual-division-points-of-the-original-stickelberger-numerator-and-one-fixed-split-prime-selecting-its-smallest-field.md).

## The primitive one-sided line

The Kummer class of $R_p^*$ is primitive in $H^1(K,T_A)$. Indeed, excluding a fixed Mordell–Weil index, the rational points give a primitive CM basis in this coefficient, and the finite-level Kummer maps are injective on the point quotients. Compact cohomology has no $p$-torsion by the nontrivial residual character. The restriction of $R_p^*$ to $H=G_{K^{\rm ab}}$ is a homomorphism onto $\mathbf Z_p$. If its reduction were zero, a nonzero mod-$p$ class would inflate from the abelian quotient, whose first cohomology in this nontrivial residual scalar character vanishes. Surjectivity now follows by compactness. In particular $D_k/B_k$ has the stated exact degree.

The coefficient on $G_{B_k}$ is trivial modulo $p^k$, so the local strict conditions imply complete splitting above $p$. Away from $p$ and the fixed bad places, Kummer classes of these integral points are unramified by good reduction and the étaleness of $[p^k]$. At each bad place exclude the finitely many $p$ dividing the order of the component group or of the nonsingular reduction over the fixed local field. Multiplication by $p$ is then bijective on its local points, using its formal subgroup at residue characteristic distinct from $p$, and the class is locally zero. These exclusions do not grow with $k$. Nesting follows by reducing one integral cohomology class at consecutive depths. A change of cocycle representative is zero on $G_{B_k}$ modulo $p^k$, which proves independence of choices. Moreover even after base change to $K^{\rm ab}$ the extension retains degree $p^k$, by the surjectivity on $H$.

## Comparing the ordinary class before taking its kernel

Write $T_{A,\pi}$ for the connected Tate line of the same curve. Over $L_b$ its reduction modulo $p^b$ is isomorphic to $T_A/p^b$: the ratio of their characters is trivial there. Fix underlying integral coefficient bases once for this identification at the different levels; use $[p]$ transitions on both lines. Let $\mathfrak y_b$ be the connected component of the ordinary Kummer class of $Y_b$ on $G_{L_b}$, transported to $T_A/p^b$. Its other CM component is zero, by the integral point decomposition in the numerator theorem.

We claim that for some scalar $a_b\in(\mathbf Z/p^b)^\times$
$$
               \mathfrak y_b=a_b\,\operatorname{res}_{L_b/K}
                                      (Z_{A,p}\bmod p^b).                \tag{3}
$$
For clarity the claim concerns classes, including all imprimitive terms. The normalized direct Heegner system equals one Iwasawa unit times the original trace-compatible point system. By the [finite weighted Kummer specialization](../notes/2026-12-13-the-characteristic-zero-strict-class-on-the-original-curve-and-an-inert-finite-field-criterion-for-finiteness-of-the-entire-usual-primary.md), its weighted norm $D_b y_b$ in the notation of the integral numerator calculation gives the restriction of a scalar unit times $Z_{A,p}\bmod p^b$. The comparison is in the same integral CM line, including the prime-to-$p$ old and tame realization. The factors $(p-1)\alpha^b$ on this term in the original numerator recurrence are units as well.

The remaining term of that recurrence is $p\alpha^{-1}Y_{b-1}$ modulo $p^b$, with $\alpha$ an ordinary unit in the connected embedding. The map on Kummer classes induced by multiplying points by $p$ from the quotient at $p^{b-1}$ into the quotient at $p^b$ is the coefficient inclusion $T_A/p^{b-1}\to T_A/p^b$, $x\mapsto px$. Consequently the induction hypothesis at $b-1$, restricted to $L_b$, contributes a scalar multiple of $p\,\operatorname{res}(Z_{A,p}\bmod p^b)$. Its sum with the unit from the top term is still a unit. Start at $b=1$ with no parent. This proves (3). All identifications of rank-one integral coefficient bases alter only the units. The Tate module conventions ensure compatibility of the inclusions.

## Equality and simultaneous scope

The differences of the points of the fiber give all $A[N]$, so its splitting field contains $F_b$, which already contains $L_b$. On $G_{F_b}$ the connected Kummer class of $Y_b$ is an ordinary translation homomorphism with trivial coefficients; its opposite component is zero. Equation (3) shows that its kernel agrees exactly with that of $c_p R_p^*\bmod p^b$. The latter on this group is the character for $D_{b-t}$ reduced at its own level, up to a scalar unit, or zero if $b=t$. This proves (1), including inside the chosen algebraic closure. Base change preserves unramifiedness and complete splitting at the study primes. The degree is unchanged from $D_{b-t}/B_{b-t}$ since $F_b\subset K^{\rm ab}$ and the translation homomorphism on $H$ was already full.

Finally $D_k$ is contained in the field generated by the torsion and the divisions of the two actual rational points: reduce their two $\mathbf Z_p$ coefficients modulo $p^k$, combine the Kummer cocycles linearly, and project to the indicated CM factor. This proves (2). For a given $p$, after adjoining $K^{\rm ab}$ the union of the original fields is either trivial or the whole $\mathbf Z_p$-extension cut out by $R_p^*$ on $H$, according as $\nu_p=\infty$ or $\nu_p<\infty$. The latter reference extension exists in both cases; its independent existence does not imply that the original fields contain its layers.
