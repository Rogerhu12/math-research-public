# R1636 — Prescribed capitulation modulo divisibles and the exact Selmer trace

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-prescribing-capitulation-modulo-divisibles-and-detecting-the-original-divisible-selmer-space-by-traces.md)。以下保留全部证明正文。

# Prescribing capitulation modulo divisibles and detecting the original divisible Selmer space by traces

**Proved.** Take $E:y^2=x^3+225$, any sufficiently large $p$, and put
$$
 X=\operatorname{Sel}_{p^\infty}(E/\mathbf Q),\qquad S=X[p],
 \qquad W=(E(\mathbf Q)\otimes\mathbf Q_p/\mathbf Z_p)[p]\subset S .
$$
The space $W$ has dimension two. For each line $R\subset S$ there is a positive-density set of inert auxiliary primes $\ell$ with $p\mid\ell+1$ such that for the associated degree-$p$ reflection field $k$ and $Y=\operatorname{Sel}_{p^\infty}(E/k)$:
$$
 \boxed{\ \{s\in S:\operatorname{res}s\in Y_{\rm div}\}
               =X_{\rm div}[p]+R,\qquad
            \operatorname{Tr}(Y_{\rm div}[p])=R\cap X_{\rm div}[p].\ } \tag{1}
$$
Moreover the entire new Selmer summand up to isogeny has uniformizer corank exactly one, with reduced quotient killed by a single uniformizer. The conclusions need no analytic-rank hypothesis on the new quotient.

In particular for each nonzero class in
$$
           \big(\Sha(E/\mathbf Q)[p^\infty]/
                     \Sha(E/\mathbf Q)[p^\infty]_{\rm div}\big)[p]
$$
there are such degree-$p$ fields where the kernel of restriction on this reduced $p$-torsion is **exactly its span**. This is a statement about the reduced groups, not necessarily splitting a torsor. Also when one picks one such field for every line outside $W$, the number of lines giving nonzero trace in (1) is exactly
$$
               \frac{p^{2+d}-p^2}{p-1},\qquad
                 d=\operatorname{corank}_{\mathbf Z_p}
                                    \Sha(E/\mathbf Q)[p^\infty].       \tag{2}
$$

## The forced divisible line

Choose $L$ vanishing on $R$ but not identically on $W$; this is possible since $\dim W=2$. Use [the prescribed lifting obstruction](../notes/2026-12-10-prescribing-the-entire-first-bockstein-on-the-strict-selmer-hyperplane-of-the-actual-cm-quotient.md) with an alternating form on $\ker L$ of radical exactly $R$. Indeed $\dim S$ is even by $p$-parity for this curve and therefore the quotient of $\ker L$ by $R$ has even dimension. The auxiliary primes below are those given by that theorem.

Write $S_k=\operatorname{Res}_{k/\mathbf Q}E$, $H=\ker(\operatorname{Tr}:S_k\to E)$ and $H'=S_k/E$. We use the maps $q:H\to H'$ and $T:H'\to H$ induced respectively by inclusion followed by projection and by $J(\sigma-\sigma^{-1})$ with $J=[\sqrt{-3}]$. As in [R1626](../notes/2026-12-10-the-prime-degree-dihedral-trace-of-the-rational-heegner-residue-on-the-original-curve.md), $T$ is prime to $p$, and $Tq,qT$ act as a uniformizer on the respective $p$-primary parts. The residual groups are identified with the diagonal $E[p]=\ker q$. Put $Z=\operatorname{Sel}_{p^\infty}(H/\mathbf Q)$, over the totally ramified coefficient DVR $\mathcal O$ of degree $p-1$. Then
$$
               Z[\lambda]\simeq\ker L,\qquad
                      Z[\lambda]\cap\lambda Z=R.                     \tag{3}
$$
Here and below $\lambda Z$ denotes the uniformizer image. Indeed $T$ identifies the two Selmer modules and all the corresponding torsion levels up to units. Neither variety has rational $\lambda$-torsion by irreducibility. Thus the finite-level Selmer groups identify with the torsion layers of the full module by Kummer exactness, with transition maps multiplication by the uniformizer.

The finite reduced group $Z/Z_{\rm div}$ identifies with the reduced primary of $H$. It has a perfect alternating Cassels–Tate pairing for which $\lambda$ is self-adjoint, choosing the generator $Tq$. Indeed $H^\vee=H'$ via the product polarization of $S_k$. The map $T$ is symmetric: in the product, $J$ and $\sigma-\sigma^{-1}$ are commuting skew adjoints, so the map factoring through $H'$ to $H$ is its own dual. Also $q$ is symmetric by construction. Use the prime-to-$p$ isomorphism $T$ on primary groups to identify duals; the equality of adjoints follows from $T(qT)=(Tq)T$. Cassels–Tate skew symmetry is alternation since $p$ is odd. See [Milne, *Arithmetic Duality Theorems*, I §6](https://www.jmilne.org/math/Books/ADTnot.pdf).

In particular every exact elementary-divisor length in $Z/Z_{\rm div}$ occurs with even multiplicity. For a direct proof, for maximal length $a$ the form $\langle x,\lambda^{a-1}y\rangle$ is perfect alternating on the quotient by the kernel of $\lambda^{a-1}$; lift a symplectic pair. The two length-$a$ cyclic summands so generated are an orthogonal direct factor by perfection (any nontrivial radical would meet their socle, where pairing against the generators detects it). Repeat. The divisible part splits off as an $\mathcal O$-module by injectivity. Hence (3), with odd first dimension and second dimension one, forces $\mathcal O$-corank one and only length-one finite summands. In particular $Z_{\rm div}[\lambda]=R$.

## The intersection inside the actual field Selmer group

Let $i:X\to Y$ be restriction and $\alpha:Z\to Y$ induced by $H\hookrightarrow S_k$, using Shapiro. Both are injective: for the first, $H'(\mathbf Q)[p^\infty]=0$, and for the second $E(\mathbf Q)[p^\infty]=0$, by the exact sequences on $p$-divisible groups. The composition from $Z$ to $Y$ to the Selmer group of $H'$ is $q$ and kills exactly $Z[\lambda]$. The last projection kills $iX$. On $Z[\lambda]$ the inclusion $\alpha$ is the diagonal map on $E[p]$; the residual Selmer condition here is the strict kernel inside $S$. Therefore
$$
             iX\cap\alpha Z_{\rm div}=\alpha Z_{\rm div}[\lambda]=iR .
$$
This uses actual cocycles in $E[p]$ and the diagonal inclusion, not merely equality of abstract module lengths. The isogeny $E\times H\to S_k$ gives
$$
                  Y_{\rm div}=iX_{\rm div}+\alpha Z_{\rm div}.
$$
Indeed the sum is divisible and contains a fixed nonzero integer multiple of $Y$ by the reverse isogeny. Taking its intersection with $iX$ now proves the first assertion of (1).

For $y=ix+\alpha z\in Y_{\rm div}[p]$ take $x\in X_{\rm div},z\in Z_{\rm div}$. Then
$$
         \operatorname{Tr}y=px,\qquad i(px)=-\alpha(pz)\in iR.
$$
Conversely given $r\in R\cap X_{\rm div}[p]$, choose $x$ in the divisible part with $px=r$ and $z$ in the other divisible part with $\alpha(pz)=-ir$. The resulting $y$ is killed by $p$ and has trace $r$. This proves the other assertion of (1).

The Kummer exact sequence identifies the Selmer and Tate–Shafarevich groups modulo their respective divisible subgroups functorially, since the point term is divisible. Also $X[p]\to(X/X_{\rm div})[p]$ is onto by divisibility. Choosing a line lifting any specified nonzero reduced class proves the assertion on reduced restriction kernels. Finally $\dim X_{\rm div}[p]=2+d$, and counting its lines outside $W$ gives (2). By parity, if $d>0$ this count is at least $p^2(p+1)$.

The trace test still involves the divisible part over $k$. It does not count ordinary norms of points. In particular (1) does not replace a Selmer vector in a prescribed radical by an algebraic point.
