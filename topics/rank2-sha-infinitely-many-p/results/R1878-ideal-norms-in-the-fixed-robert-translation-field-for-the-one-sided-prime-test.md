# R1878 — Ideal norms in the fixed Robert translation field for the one-sided prime test

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-ideal-norms-in-the-fixed-robert-translation-field-for-the-one-sided-prime-test.md)。以下保留全部证明正文。

# Ideal norms in the fixed Robert translation field for the one-sided prime test

Fix a sufficiently large inert $p$, work at exponent $p$, and retain the curve $E_{225}$, $K=\mathbf Q(\sqrt{-3})$, $A=K(\sqrt[3]{10})$, the two cubic characters, and the marked prime population of [the one-sided density computation](../notes/2026-12-11-the-one-sided-vanishing-density-of-the-two-fixed-cubic-robert-cups-and-the-usual-primary-corank.md). Write $T=E[p]$, $k=\mathbf F_{p^2}$, $x=e_\chi z-e_{\chi^{-1}}z$, $S_\lambda=S_0\cup\{\lambda\}$. Take $M=A(E[p])$; the fixed old ray field used for marking a prime can be kept in the Chebotarev conditions. The degree of $M/K$ is prime to $p$. Let $L/M$ be the field cut out by the homomorphism $x|_{G_M}$, before $\lambda$ is chosen. Its group $H$ is the full additive group of $T$: $x$ is a primitive column and the Cartan acts through $k^\times$. The group $D=\operatorname{Gal}(M/A)$ is abelian of order prime to $p$, and the affine representation defined by $x$ supplies a complement to $H$ in $\operatorname{Gal}(L/A)$. Fix one such complement, also denoted by $D$. Write $\epsilon=\det(T)$ on $D$. All the fields $L,M$ in the prime test below are fixed as $\lambda$ varies.

## An exact computation at each auxiliary prime

Let $w_0$ be the marked prime of $A$ above $\lambda$ and $\eta$ its normalized one-place character. The complete local restriction of $x$ vanishes at $w_0$, since its two unramified evaluations there agree. At $S_A$ the character $\eta$ is zero. Therefore $x\cup\eta$ over $A$ is locally zero, prior to transfer to $K$. Choose a $p$th root of unity $\zeta$ of exact order $p$ in $M$, and two independent additive coordinates of $T$ over $\mathbf F_p$. Over $M$ turn each coordinate of $x$ into a Kummer character using $\zeta$; write their radicands $u_i$, $i=1,2$, and $L_i=M(\sqrt[p]{u_i})\subset L$. Turn $\eta|_M$ into a Kummer character in the same way, with radicand $\beta$. Use fractional ideals away from $S_\lambda$ and all primes above it on each field. Write $\operatorname{div}(\beta)=pB$. In each $L_i$ choose a generator $\sigma_i$ sending $\sqrt[p]{u_i}$ to $\zeta\sqrt[p]{u_i}$. Solve the following norm and divisor equations in additive ideal notation:
$$
 N_{L_i/M}t_i=\beta,\qquad
 \operatorname{div}(t_i)=(1-\sigma_i)C_i+\operatorname{res}B .
$$
The everywhere trivial local Hilbert symbols and the cyclic norm theorem give the first equation. For the second, the difference of the two sides after dropping the $(1-\sigma_i)$ term has zero norm; on each unramified orbit of primes the kernel of the norm on divisors is the augmentation subgroup. By [McCallum–Sharifi, Theorem 2.4](https://arxiv.org/pdf/math/0202161#page=8), the two restricted cup coordinates are $[N_{L_i/M}C_i]$ in $\mathrm{Cl}_{M,S_\lambda}/p$, with the fixed $\zeta$ identifications. Their extra parity term vanishes for odd $p$. Equivalently, apply the theorem with values in $\mu_p^{\otimes2}$ and undo the two fixed basis identifications on the input and output. This specifies a vector $c_\lambda$ in the locally zero part of $H^2(G_{M,S_\lambda},T)$ independently of the norm solutions.

Restriction after transfer gives the following zero test over $K$:
$$
 X_\lambda=0\quad\Longleftrightarrow\quad
             \sum_{\sigma\in\operatorname{Gal}(A/K)}\tilde\sigma c_\lambda=0.       \tag{1}
$$
The lifts $\tilde\sigma$ to $M/K$ act on the class group, the Tate basis and the root-of-unity marking together. The vector is invariant under the natural $D$-action, so the sum does not depend on the lifts. This is restriction after transfer; the restriction to $M$ detects the entire class since the degree is prime to $p$. In the present fixed cubic case the sum in (1) can be removed. Both nontrivial cubic constituents of the usual Selmer group over $A$ vanish for every sufficiently large $p$: they are the $k$-twisted realizations of the two fixed analytic-rank-zero CM companions $E_{22500},E_{144}$; their Mordell–Weil groups and usual Tate–Shafarevich groups are finite by the rank-zero theorem. Hence the entire strict group over $A$ at the old set comes by restriction from $K$, by the prime-to-$p$ degree. Upon adjoining any one place over $\lambda$ or all three places, strictness on such a class is just the same equation $l(y)=0$ over $K$. Restriction on strict dual groups at the full inverse image of $S_\lambda$ is consequently an isomorphism. By Poitou–Tate the transfer on locally zero $H^2$ is an isomorphism as well. The class $x\cup\eta$ belongs to that locally zero subgroup already over $A$. Its restriction $c_\lambda$ is thus invariant under the three transported actions and the sum in (1) is $3c_\lambda$. We obtain the individual, effective equivalence
$
     X_\lambda=0\quad\Longleftrightarrow\quad
       [N_{L_1/M}C_1]=[N_{L_2/M}C_2]=0
                         \ \text{in }\mathrm{Cl}_{M,S_\lambda}/p.       \tag{1a}
$
Both ideals here are computed over fixed cyclic fields and the equality is tested at one prime, without using any basis of the unknown strict group. The descent on the strict dual applies at every precision for these sufficiently large $p$; the restriction to the full torsion field used for the individual ideal formula has prime-to-$p$ degree at the first precision.

## A sufficient condition on one prime ideal

In $L$ take a modulus $\mathfrak m$ supported at the finite primes above $S_0$, invariant under $\operatorname{Gal}(L/A)$. Take its powers sufficiently high that congruence to one implies being a local $p$th power there, and that all exponent-$p$ abelian characters unramified outside $S_0$ are admitted. Such powers exist by local class field theory. Set
$$
 B_L=\mathrm{Cl}_{\mathfrak m}(L)/p,\qquad I=\ker(\mathbf F_p[H]\to\mathbf F_p),
 \qquad C=e_\epsilon(B_L/I^2 B_L).
$$
The ideal $I^2$ is stable under $D$. Select a place $w$ of $M$ over $w_0$ compatible with the marks; it splits in $L$ since $x$ vanishes there. Let $W_0$ be a prime of $L$ over $w$. Then
$$
                        e_\epsilon[W_0]=0\ \text{in }C
                         \quad\Longrightarrow\quad X_\lambda=0.        \tag{2}
$$

Indeed, lift $e_\epsilon$ to an integral linear combination $P$ of elements of $D$ with the indicated reduction. The premise gives an element $\gamma\equiv1\bmod\mathfrak m$ and a divisor expression
$$
            \operatorname{div}\gamma=P W_0+I_{\mathbf Z}^2 D_1+pD_2 .
$$
Here $I_{\mathbf Z}^2 D_1$ denotes a finite sum of second augmentation differences of divisors and the ideals can be chosen prime to $\mathfrak m$. One may apply $P$ once more to this equality: it leaves the marked valuation pattern unchanged modulo $p$, preserves the two error modules, and ensures that the Kummer class of $N_{L/M}\gamma$ belongs to the $\epsilon$-line. With the changed $\gamma$ call its norm $\beta'$. It is a local $p$th power at $S_M$, and the only ramified residue outside $S_M$ is the complete $D$-orbit of $w$ with coefficients proportional to $\epsilon(d)^{-1}$. The coefficient at $w$ is nonzero since $D$ acts freely on this split orbit and $p\nmid |D|$. Upon undoing the $\zeta$ identification it descends to a $\mathbf Z/p$-character over $A$ by restriction and degree prime to $p$. The one-place ray group of $A$ has a unique $p$-line and all old places split there. Thus this descended character is a nonzero multiple of $\eta$.

Apply the preceding exact calculation to $\beta'$. In $L_i$ take $t_i=N_{L/L_i}\gamma$. Away from $S_\lambda$, write
$$
             \operatorname{div}t_i=(1-\sigma_i)^2 D_i+pD_i',
                    \qquad B'=N_{L_i/M}D_i' .
$$
All terms over the marked prime were removed and $\operatorname{div}\beta'=pB'$. Subtracting $\operatorname{res}B'$ from the first expression leaves the second difference and $(p-\sum_{j=0}^{p-1}\sigma_i^j)D_i'$. The latter is
$$
 (1-\sigma_i)\sum_{j=0}^{p-2}(p-1-j)\sigma_i^j D_i' .
$$
After removing one augmentation factor, the norm of the first term is zero, and the norm of the second is $p(p-1)N D_i'/2$. Both ideal classes in the norm formula vanish modulo $p$. This proves (2) by restricted cohomology; using only the Hasse norm theorem over the fields would lose these ideal classes.

## Relative probability and the residual coinvariant

Let $d_A=\dim_{\mathbf F_p}\mathcal O_{A,S_A}^{\times}/p$. The fraction of the marked population satisfying the premise of (2) is exactly $p^{-c}$, where
$$
                            c=\dim_{\mathbf F_p}C-d_A .                 \tag{3}
$$
To verify the subtraction, view the Frobenius elements as elements of $G_L$ with the finite additional marks. The whole vector space $C$ is obtained from Artin reciprocity. The $S_A$-unit Kummer characters give $d_A$ independent linear forms on $C$ as their radicals split in the marked population. Their independence after restriction follows either by the Kummer and distinct Cartan weights in the fixed strict-dual calculation or by observing $\operatorname{Hom}(H,\mu_p)^D=0$. They are $H$-invariant and have the indicated cyclotomic weight as ordinary scalar characters. There are no other restrictions on the $\epsilon$-part: the equal nonzero values on the two Robert columns have Cartan character $T$ rather than its determinant, and the next Cartan digits fixing $v_p(q-1)=1$ are trivial under $D$ since the division tower over $K$ is abelian. Fixed abelian old-ray splitting likewise has no nontrivial cyclotomic component. Over $L$ the nonzero Robert evaluations are homomorphisms, since $T$ is trivial there. Projection to the distinct $D$-isotypic summands of the abelian exponent-$p$ quotient shows that all compatible $\epsilon$-values occur uniformly; in particular the all-zero value is compatible. Prime-to-$p$ splitting conditions are disjoint from this elementary quotient. These assertions refer to marked Frobenius measure as in (1) of the density computation.

The extra dimension already at $B_L/IB_L$ is exactly one:
$$
             \dim_{\mathbf F_p}e_\epsilon(B_L/IB_L)=d_A+1 .             \tag{4}
$$
Use the five-term sequence for $L/M$, take $D$-invariants with coefficient $\mu_p$, and use $p\nmid|D|$. The first term $H^1(H,\mu_p)^D$ vanishes. The initial global contribution is $H^1(G_{A,S_0},\mu_p)$ and is the $S_A$-unit space since $p\nmid h_A$. In the transgression target $H^2(H,\mu_p)^D$ only the alternating determinant pairing survives: for $H\simeq\mathbf F_p^2$ and odd $p$ the other summand is the Bockstein of its linear dual, and neither Cartan character there is the determinant. For the semidirect group $H\rtimes D$, the determinant extension is represented by the Heisenberg cocycle $\frac12 e(v,dv')$ on $(v,d),(v',d')$, with $e$ the additive Weil pairing. Its inflation to $G_{A,S_0}$ is $\frac12 x\cup_e x$.

We check that this inflation vanishes for the actual Robert columns. Over $A$, each nontrivial cubic summand of the global relaxed $H^1$ is one-dimensional over $k$. Each corresponds to a fixed rank-zero CM companion with nonzero central value, and its usual finite Selmer group vanishes for sufficiently large $p$ by the fixed rank-zero CM theorem. Local invariants of the dual vanish at the old and study places. Poitou–Tate therefore gives global $H^2=0$ on this summand; the Euler characteristic over $K$ gives the asserted dimension. Complex conjugation preserves each of these summands: it inverts the cubic group and conjugates its scalar character at the same time. At the study place of $A$ fixed by conjugation, both local lines are thus stable under the quadratic involution on $H^1(K_p,T)$, and both project nontrivially to the quotient by the finite local line.

The Weil self-cup of either column has equal invariants at the three study places since the cubic eigenvalues have norm one. At old places the $T$-cohomology in degree one vanishes for these sufficiently large $p$; elsewhere the classes are unramified. Reciprocity and $p\ne3$ imply individual vanishing at each of the three places. To compare the two lines use the perfect Hermitian pairing on $H^1(K_p,T)$ defined by local cup and Weil pairing via the $k/\mathbf F_p$ trace. Symmetry of the scalar pairing follows from the two minus signs, and the CM adjoint is conjugation. The local quadratic involution preserves the scalar invariant and is semilinear. Its fixed plane over $\mathbf F_p$ consequently has a nondegenerate symmetric form and contains the finite isotropic line. A split binary form in odd characteristic has exactly two isotropic lines. Equivalently there are exactly two involution-stable isotropic $k$-lines after descent. Each of the two Robert columns gives the other line, so their local $k$-lines coincide. Translation of places by the cubic group proves the same at the other study places. All local invariants of $x\cup_e x$ now vanish. Its restricted class is zero since $\mathrm{Cl}_{A,S_A}/p=0$. This proves (4), including transgressivity of the genuine Heisenberg class.

## The cost of imposing zero before cubic transfer

The sufficient event (2) is quantitatively more restrictive than (1). Write $r=\dim_k Y_1$ for the strict space over $K$. Then
$$
                         c\ \ge\ 3+2r .                                \tag{5}
$$
In particular the sufficient fraction in (3) cannot reach the $p^{-4}$ comparison threshold merely by bounding this untransferred class group.

Here are details. On $H$ consider the $\mathbf F_p$-space $P$ of affine functions with values in $\mu_p$. The affine Galois action from $x$ gives an exact sequence
$$
               0\longrightarrow\mu_p\longrightarrow P
                      \longrightarrow T^\vee(1)\longrightarrow0 .
$$
The connecting homomorphism on global $H^1$ is cup with $x$ up to sign, by taking the zero-constant-term splitting of affine functions. Identify $T^\vee(1)$ with $T$ via the Weil pairing. The image of this connecting map has dimension at most two: only the three study-prime invariants can be nonzero, their sum is zero, and the restricted locally zero part of $H^2(A,\mu_p)$ vanishes. The Euler characteristic gives $\dim H^1(G_{A,S_0},T)=6+2r$. Indeed the strict dual over $A$ consists of the base strict space, since both nontrivial cubic constituents have zero usual Selmer at these large $p$. Local $H^2(T)$ vanishes, so $\dim H^2(G_{A,S_0},T)=2r$ by duality. Invariants $H^0(A,T)$ are zero. It follows that $H^1(G_{A,S_0},P)$ has dimension at least $d_A+6+2r-2$.

Restriction of this last group to $L$ followed by evaluation of affine functions at zero lands in the dual of $C$. On invariant homomorphisms over $L$ this evaluation is injective: conjugation by the translations supplies the values at all arguments. The second differences vanish on affine functions, and the action at zero of $D$ is the cyclotomic one. The one global kernel under restriction is $H^1(H,P)^D$, of dimension one. In fact $H^1(H,\mu_p)^D=0$ and the ensuing connecting map from $\operatorname{Hom}_D(H,T^\vee(1))$ onto the alternating determinant class sends $a\in k$ to $\operatorname{Tr}_{k/\mathbf F_p}(a)$ times a nonzero scalar. This follows by alternating $e(v,aw)$ and $e(w,av)$; there is no Bockstein part for the resulting bilinear cocycle in odd characteristic. The kernel is precisely the trace-zero line. Subtracting this dimension and $d_A$ proves (5). The untransferred ray certificate also annihilates affine cohomology classes with unrestricted old local data. This extra cost is distinct from the cubic transfer, which is already an isomorphism on the actual strict target by (1a). No assertion of nonvanishing or finiteness at infinitely many study primes follows from (2)–(5).