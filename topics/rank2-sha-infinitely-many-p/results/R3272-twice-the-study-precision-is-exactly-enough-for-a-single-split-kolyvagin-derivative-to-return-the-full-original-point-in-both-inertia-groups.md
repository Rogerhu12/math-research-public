# R3272 — Twice the study precision is exactly enough for a single split Kolyvagin derivative to return the full original point in both inertia groups

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-twice-the-study-precision-is-exactly-enough-for-a-single-split-kolyvagin-derivative-to-return-the-full-original-point-in-both-inertia-groups.md)。以下保留全部证明正文。

# Twice the study precision is exactly enough for a single split Kolyvagin derivative to return the full original point in both inertia groups

Use the rank-two original curve $A=E_{225}$, the fixed old marks and the balanced integral inverse-weight point $Y_b$ in the [ordinary specialization theorem](../notes/2026-12-13-two-independent-strict-rows-and-lossless-ordinary-specialization-of-every-descending-point-at-the-same-split-auxiliary-prime.md). Write $N=p^h$, $1\le b\le h$, and use a sufficiently large strong ordinary study prime $p$. Let $H$ denote the projective ring class field at study depth $b$ with sufficiently fine fixed old marks. At the auxiliary split conductor $\ell$ retain the full vertical direction group of order $\ell-1$ over $H$, using these old marks to eliminate the finite CM unit stabilizers. The following single auxiliary rational prime can be used at all precisions $h$ through $2h$.

Choose $\ell$ split in $K=\mathbf Q(\sqrt{-3})$ so it splits completely in $H$ and its two study eigenvalues $\alpha,\alpha'$ satisfy
$$
             v_p(\alpha-1)=v_p(\alpha'-1)=h,\qquad \ell\equiv1\pmod{N^2}.
                                                                            \tag{1}
$$
The connected-coefficient Kummer rows of two fixed independent rational points at the two $K$-places above $\ell$ may simultaneously be prescribed as any two rows modulo $N$. The full tame and high auxiliary wild unit readings at a fixed seventh-reading supersingular $q$ from the preceding theorem may be kept on this very same $\ell$-tower. Indeed at modulus $N^2$ in the three simultaneous quadratic norm prescriptions take the two components on $K$ to be $1+N$ and $(1+N)^{-1}$, their product $1$. This gives (1), with trivial old ray, and does not change the other two norm-one return prescriptions at $q$. The translation rows modulo $N$ remain free over the abelian ray conditions as in the cited construction.

Let $H_\ell/H$ be the auxiliary depth-one extension, $G=\langle\sigma\rangle$ its cyclic group of order $m=\ell-1$, and $Z$ the angular point on one actual vertical branch. For $j=0,\ldots,h$ set $M=p^{h+j}$. A single integral group-ring derivative $D=\sum_{i=0}^{m-1}i\sigma^i$ gives an explicit global class
$$
                 \kappa_j\in H^1(H,A[M]),\qquad
                 \kappa_j|_{H_\ell}=\operatorname{Kum}_M(DZ).
$$
It satisfies every usual finite local condition away from $\ell$. At each place of $H$ over $\ell$ the restriction to tame inertia on the indicated generator is, up to the opposite signs at the two $K$-places,
$$
        -\frac{\#A(\mathbf F_\ell)}{M}\ \overline{Y_b}
                 \quad\in A[N]\ \subset A[M].                              \tag{2}
$$
We identify the prime-to-$\ell$ torsion with its geometric specialization. Choose the tame generators at the two places by mapping the same residue unit to its local Artin element: it gives $\sigma$ in one split ratio coordinate and $\sigma^{-1}$ in the other. Formula (2) is an equality of points at each place. Different places may give different reductions of $Y_b$.

In particular at $j=0$ the class is everywhere usual. At $j=h$ its singular restriction records the entire $p$-primary reduction of the original point without loss. At each intermediate precision, if the $p$-part of the reduction has order $p^a$, the inertia reading has exact order $p^{\max(0,a-h+j)}$. The two endpoint effects occur for the same actual derivative, with compatible coefficient reduction maps.

## Integral descent

The complete auxiliary sphere on the balanced point gives $a_\ell(A)Y_b$. Each horizontal sends $Y_b$ exactly to itself because its old and study actions are trivial by (1). Therefore
$$
          \operatorname{Tr}_{H_\ell/H} Z=tY_b,\qquad t=a_\ell(A)-2 .
$$
By (1), $m$ is divisible by $N^2$ and $m-t=(\alpha-1)(\alpha'-1)=\#A(\mathbf F_\ell)$ has valuation exactly $2h$. Consequently $M\mid m,t$. In additive notation for the elliptic curve set
$$
                 B=(m/M)Z-(t/M)Y_b .
$$
The exact trace gives $\operatorname{Tr} B=0$, while $(\sigma-1)DZ=MB$. Hence there is a genuine $1$-cocycle $\mathcal B:G\to A(H_\ell)$ given by $\mathcal B(\sigma)=B$ and the geometric sums at powers of $\sigma$. No choice of a torsion lift enters this cocycle. Take $W\in A(\overline H)$ with $MW=DZ$. For $g\in G_H$ define
$$
           k(g)=gW-W-\mathcal B(g|_{H_\ell}).
$$
Multiplication by $M$ kills $k(g)$ by the derivative identity, and the cocycle identities give $k\in Z^1(H,A[M])$. Changing $W$ gives a coboundary. Restricting to $G_{H_\ell}$ gives the actual Kummer cocycle of $DZ$. This constructs $\kappa_j$ without an assumption on invariants of torsion over the marked field. Making the division points compatible as $M$ varies shows that $\kappa_j$ is obtained from $\kappa_h$ by multiplication by $p^{h-j}$ on coefficients.

## Local conditions and the sign

The class field extension $H_\ell/H$ is unramified away from $\ell$. At a place $v\nmid\ell$ the image of $\kappa_j$ in $H^1(H_v,A)$ dies after this unramified local extension. Its $p$-primary part vanishes. Here are details. For an unramified cyclic extension $L/F$ of local fields, $H^1(\operatorname{Gal}(L/F),A_0(L))=0$ for the points reducing to the identity component. Indeed the positive formal filtration has successive quotients isomorphic to the additive residue field with its natural Galois action. Their positive cohomology vanishes by the normal basis theorem. Lifting down the filtration and using completeness kills formal cocycles. For the connected special fiber apply Lang's theorem: a cocycle with norm zero is a Frobenius coboundary over the algebraic closure and the norm-zero condition makes a preimage already rational over the given finite residue extension. Smooth reduction is onto for the connected component. The quotient $A(L)/A_0(L)$ has order prime to $p$ here: the fixed curve has potentially good reduction everywhere, and the geometric component group of an additive elliptic special fiber has order at most four. Good reduction gives trivial component group. Thus $H^1(\operatorname{Gal}(L/F),A(L))$ has vanishing $p$-primary part by the cohomology sequence. This proves the usual local condition, including at the study primes. The archimedean places of $H$ are complex.

At each place $v\mid\ell$, inertia surjects onto $G$: in the split local ratio model the unit at either of the two primes independently runs through $(\mathbf Z/\ell)^\times$, with the other unit set equal to one. Under the two choices of factor order the maps are inverses. The other fixed marks are away from $\ell$. Let $g$ be an inertia element inducing $\sigma$. Inertia acts trivially on geometric reductions of points and on $A[M]$. Thus
$$
          \overline{k(g)}=-\overline B
                  =-(m/M)\overline Z+(t/M)\overline{Y_b}.
$$
The ordinary specialization of each descending branch, with the study flags still attached, is the horizontal étale quotient at this place. The horizontal scalar is trivial on the flags. Hence $\overline Z=\overline{Y_b}$ exactly and this gives (2). For the inverse generator $\mathcal B(\sigma^{-1})=-\sigma^{-1}B$ and its reduction is $-\overline B$, proving the opposite sign. These formulas are independent of changing $W$ or the representing cocycle on inertia.

Finally, $A(\mathbf F_\ell)[p^\infty]=A[N]$ by (1): the two integral CM Tate factors have Frobenius-minus-one of valuation $h$. The integer $\#A(\mathbf F_\ell)/M$ kills the prime-to-$p$ component and has $p$-valuation $h-j$. This proves the order formula and both endpoints. In particular, a primitive auxiliary wild component at the supersingular place does not by itself imply a nonzero endpoint (2). That endpoint singles out the original unweighted auxiliary descent and the actual reduction of $Y_b$.
