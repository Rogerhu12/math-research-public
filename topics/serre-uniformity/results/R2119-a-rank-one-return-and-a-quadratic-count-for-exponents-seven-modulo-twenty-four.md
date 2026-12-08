# A rank-one return for prime exponents seven modulo twenty-four and a quadratic count for every such exponent

Fix one of the four original pairs $d\in\{19,43,67,163\}$, $M_d:y^2=x^3+(3d)^3$, $G=G_d$, $k=\mathbf Q(\sqrt{-d})$, and its CM reference $A=A_d$. Let $p>37$ be inert in $k$ and satisfy $p=7\bmod24$. Put $a=v_2(p+1)\ge3$. For the non-CM statements require the original prime-index reconstruction $B_r(G)=Z^p>1$ of [R1336](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md) with its actual two markings on $F$. The reference assertions use only $d,p$.

Let $H$ be the ring class field of conductor $p$ over $k$, with rotation group $C$ of order $p+1$. Write $D_n/k$ for its cyclic degree-$n$ subfield, $L_n=D_n^{\langle c\rangle}$ for the real-embedded fixed field of a chosen complex conjugation, and fix a $c$-fixed line as origin of the colors. For $n=2,4,8$ let $S_{X,n}$, for $X=A,F$, be the *difference* of the sums of the actual $p$-neighbors on $M_d$ over the zero color and over color $n/2$. Thus it is the zeroth coordinate of the integral primitive projection $1-\sigma^{n/2}$ used in [the all-exponent theorem](R2119-effective-counts-residue-classes-and-local-depths-for-all-original-cm-exponents.md), and belongs to $M_d(L_n)$.

1. At least one of $n=2,4$ has a non-torsion reference $S_{A,n}$. The primitive rational rotation space in $M_d(L_n)$ at any such $n$ is a **single rational line**. Also at least one of $n'=4,8$ has a non-torsion reference. Consequently there is an $O(p^2)$ effective upper bound on the number of original invariants, and on the number of original prime indices in the reconstruction range, for every such $p$. For a chosen supported $n'\in\{4,8\}$ the explicit bound is $2\lfloor(4/3)(2g-2+6+2g\sqrt5)\rfloor$, with $g=1+n'(p-1)^2/4$. The counts require no size relation between $r$ and $p$.
2. Choose any supported $n\in\{2,4\}$, independent of $r$. If $S_{F,n}$ is torsion then
$$
      r^2\widehat h(G)\le p(p-1)\log(p+1)/12+
                       C_d\log(2r)\log\log(3r).                       \tag{1}
$$
Otherwise one and the same nonzero integer $m$ satisfies
$$
 |m|\ll_d p\left(1+\frac r{\sqrt{\log(2p)}}\right),\qquad
 [m]S_{A,n}\in M_{d,e_q}((L_n)_u)
             \quad\text{for every }q\mid Z,\ u\mid q,\ e_q=v_qZ .     \tag{2}
$$
Here $M_{d,e}$ is the true good formal group to depth $e$. In particular (2) always holds for $r>C'_d p\sqrt{\log(2p)}$. In (2), if $o_u$ is the order of the reference reduction and $t_u$ the depth of $[o_u]S_{A,n}$, then
$$
 \operatorname{lcm}_{q\mid Z,\ u\mid q}
        o_u q^{(e_q-t_u)_+}\ \mid\ |m|,\qquad
 \sum_{q\mid Z}\max_{u\mid q}(e_q-t_u)_+\le1                         \tag{3}
$$
for all sufficiently large $p,r$. Here $r=p$ is allowed, and there is no assertion that $m$ is odd. The earlier ternary rank-one return used an exponent $p=5\bmod6$ and a different eigenspace. The present exponent is $1\bmod6$.

## Correcting the unsigned trace by one factor of two

Write $Y_U(X)$ for the true marked neighbor of $X$ and $R_X$ for its marked source, choosing the common source sign so $R_A=G$, $R_F=[r]G$. In the positive normalization $p=1\bmod6$ these are all on the same $M_d$ with the *same* scaling of source and target, and $\sum_U Y_U(X)=[a_p]R_X$, where $a_p$ is the rational trace at $p$ of $B_1:y^2=x^3+1$. This is the exact unsigned trace of the level-six correspondence, not the trace of $A_d$. The genuine halves $H_U(i),H_X(i)$ indexed by the same transported line $i$ of $X[3]$ give a point
$$
           U_X=H_U(i)-H_X(i),\qquad 2U_X=Y_U(X)-R_X .
$$
The notation $U_X$ here depends on the neighbor line $U$. For any pair $i,j$, the two differences $H_U(i)-H_U(j)$ and $H_X(i)-H_X(j)$ coincide: the partition action on two-torsion is $v\mapsto v^\epsilon$ for $v^3=\Delta_X$ and $\epsilon=1$ here. The common scaling preserves this equality. Therefore the difference defining $U_X$ is independent of $i$ and equivariant in $U$ over its genuine line field. [Exact two-power division, §§1–3](R2119-exact-two-power-division-of-the-genuine-neighbors-and-isolated-primes.md). In the free group the coherent orbit has full trace $b_p R_X$, with
$$
                      b_p=(a_p-p-1)/2 .
$$
At nontrivial characters its support agrees with that of the marked neighbors, because subtraction of the constant orbit $R_X$ contributes only in the trivial character.

In the split CM field $\mathbf Q(\sqrt{-3})$ the integral Frobenius of $B_1$ can be written $\pi=(a_p+y'\sqrt{-3})/2$, $4p=a_p^2+3(y')^2$. The full two-torsion over $\mathbf F_p$ gives $4\mid p+1-a_p$. Since $8\mid p+1$, $4\mid a_p$ and then $2\mid y'$. Thus $p=x^2+3y^2$ with $x=a_p/2$ even and $y$ odd. Reducing modulo eight gives $x^2=4\bmod8$. Hence $v_2(a_p)=2$ and $v_2(b_p)=1$.

The free class of $G$ is two-primitive even over $H$. Here $M_d(H)_{\rm tors}=\{0,T\}$, $T=(-3d,0)$, by §7 of the all-exponent theorem. The elementary two-isogeny descent in the translated coordinate $x+3d$ gives the square classes $[3d]$ and $[d]$ for $G$ and $G+T$, respectively. Indeed $x(G)=da_d/4$ with $a_d=96,960,5280,640320$ and $a_d+12=3b_d^2$ with $b_d=6,18,42,462$. The descent class of $T$ is $[3]$. Neither class is square over $H$, since together with $\sqrt{-d}$ this would adjoin respectively $\sqrt{-3}$ or $i$, although $H/\mathbf Q$ is unramified at 3 and 2. Thus neither of the two possible representatives is divisible by two in $M_d(H)$. The same free primitivity holds for $[r]G$ because $r$ is odd.

Sum the coherent half-differences over each of the $2^a$ colors and write $U_0$ for the value at the zero color. Let $J_X$ be the set of $j\in[1,a]$ where the primitive rational part of order $2^j$ occurs in the free span of its rotations. On that cyclic module the full trace operator agrees with
$$
             2^{a-|J_X|}\prod_{j\in J_X}\Phi_{2^j}(\sigma).
$$
Both integral polynomials take value $2^a$ at $1$ and vanish at every other appearing character. Evaluating on $U_0$ in the free lattice and using $v_2(b_p)=1$ and the two-primitivity just proved gives $a-|J_X|\le1$ for both $A,F$. In particular the reference cannot miss both of the first two levels and cannot miss both of the second and third levels. This conclusion uses the canonical corrected halves: using the unsigned $a_p$ alone would spend two factors of two.

For each reference-supported level, the conductor-$p$ comparison with the weight-two Heegner point and Nekovář Theorem 3.2 apply. Every quadratic subfield of $H$ is unramified at 3, so the geometric CM endomorphism field $\mathbf Q(\sqrt{-3})$ of the level-36 quotient is excluded also for the imprimitive dihedral group at $n=2$. The multiplicity of each occurring complex character of order $n$ is exactly one. For $n=4$ the two inverse characters are exchanged by $c$, leaving one dimension in $M_d(L_4)$. At $n=2$ the character is self-inverse; its unique line is $c$-fixed because it contains the nonzero actual difference $S_{A,2}$ of the two $c$-fixed colors. This pays the rank-one assertion without applying a half-dimension rule to a self-inverse character. To obtain the count use the all-exponent Chabauty theorem at the supported $n'\in\{4,8\}$, where $n'>2$ and the fixed dimension is exactly half the abelian dimension. Its genus formula and the two multiplier curves give assertion 1.

## A common integer for all genuine denominator places

In the chosen rational line at $n=2$ or $4$ let $D$ be a lift of a primitive generator of its intersection with $M_d(L_n)$ modulo torsion. Write $S_{A,n},S_{F,n}$ as $u_A D,u_F D$ modulo torsion for integers $u_A,u_F$. We know $u_A\ne0$. If $u_F=0$, the order-$n$ character is missing from the actual orbit of $F$ and (1) follows from [the single cyclotomic norm bound](R2119-every-nontrivial-rotation-character-of-the-actual-prime-index-markings-beyond-a-denominator-threshold.md). Suppose $u_F\ne0$.

Uniformly in the two possible fields and in $p$, $\widehat h(D)\gg_d\log(2p)$ for sufficiently large $p$. Indeed $D$ is not rational, because its free class has no trivial component. At least one finite coordinate $\alpha=x(D)$ or $y(D)$ is nonrational and it has degree $2\le f\le4$. The prime $p$ is totally and tamely ramified in $L_n$ and all its subfields, since the decomposition group in $D_n/\mathbf Q$ is the full dihedral group and inertia consists of its rotations. Replacing $\alpha$ by $1/\alpha$ if necessary makes it integral at the unique place above $p$, with the same height. In its primitive integral polynomial of degree $f$ the leading coefficient is a $p$-unit: otherwise all coefficients would be divisible by $p$, as the conjugates are all integral there. Its discriminant is consequently divisible by $p^{f-1}$, the discriminant contribution of its totally tamely ramified local field. The elementary root-difference bound gives
$$
      (f-1)\log p\le f(f-1)\log2+2f(f-1)h(\alpha)
$$
(up to increasing the harmless absolute constant). Finally $h(x(D))\le2\widehat h(D)+O_d(1)$ and $2h(y(D))\le3h(x(D))+O_d(1)$ by the fixed equation. This yields the required height lower bound. This step allows $x(D)$ to be rational when $y(D)$ is not. The uniform positive height bound for all $M_d(H)$ proved in [the joint annihilator theorem, §3](R2119-coprime-reference-annihilators-at-the-compulsory-ordinary-contact-and-all-denominator-primes.md) absorbs the remaining bounded range of $p$ into effective constants.

By the absolute $j$-height bound for $p$-isogenies, the canonical norms of the individual $F$-marks are $O_d(\sqrt{r^2+\log(2p)})$, because $j(F)=(-4x([r]G)/d)^3$. The primitive color difference has at most $p+1$ summands. It follows that
$$
     |u_F|\ll_d p(1+r/\sqrt{\log(2p)}),\qquad |u_A|\ll_d p .
$$
Torsion has exponent two; hence $[2u_F]S_{A,n}=[2u_A]S_{F,n}$ exactly. Every $F$-neighbor is formal to depth at least $v_q Z$ at all places above every $q\mid Z$, by the true Tate parameters. Their color differences inherit this property. Take $m=2u_F$ in (2). At each such unramified place $q>3$, the formal logarithm preserves depth. The reduction order followed by the formal depth of its first return therefore gives the displayed least common multiple. Finally $|m|/(pr)\ll_d 1/r+1/\sqrt{\log(2p)}$. Each excess factor $q$ is larger than $\max(r,p)$: besides $q\ge2p-1$, the exact reduction order $r$ of $G$ together with the rational two-torsion gives $2r\le\#M_d(\mathbf F_q)\le q+1+2\sqrt q<2q$. Hence two of them counted with multiplicity would exceed this uniform bound for sufficiently large $r,p$. This proves (3). The small-index alternative (1) or the complete zero-defect alternative in (3) do not exclude a genuine prime-power denominator of depth equal to its reference return.