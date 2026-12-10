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


## 补证：The exact shift of all reduced elementary divisors

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-exact-shift-of-every-reduced-elementary-divisor-over-the-prescribed-prime-degree-fields.md)。以下保留全部证明正文。

# Exact shift of every reduced elementary divisor over the prescribed prime-degree fields

**Proved.** In the [prescribed-line theorem](../notes/2026-12-10-prescribing-capitulation-modulo-divisibles-and-detecting-the-original-divisible-selmer-space-by-traces.md) write
$$
 T=X/X_{\rm div},\quad N=Y/Y_{\rm div},\quad
 \bar R\subset T[p]\text{ for the image of }R,\qquad f=\dim T[p].
$$
These are the finite reduced primaries for $E/\mathbf Q$ and $E/k$. Write
$$
      T\simeq\bigoplus_{j=1}^{f/2}(\mathbf Z/p^{a_j})^2
$$
in its symplectic elementary divisors. Then:

* If $\bar R=0$, $N$ has the paired lengths $a_j+1$.
* If $\bar R\ne0$, put $h=1+\max\{m:\bar R\subset p^mT\}$. There is a pair with $a_j=h$. **One** such pair retains length $h$ in $N$; all other pairs have length $a_i+1$.

In particular a comparison between two actual number fields, using only finite-level Selmer groups, sees the exact dropout. Take a control line in the rational point space $W$ and an associated field $k_0$ as in the prescribed-line theorem. For every prescribed line $R$ and its associated $k_R$,
$$
 \frac{|\operatorname{Sel}_{p^n}(E/k_0)|}
      {|\operatorname{Sel}_{p^n}(E/k_R)|}
     =\begin{cases}
        p^2,&\bar R\ne0,\ n>h,\\
        1,&\text{otherwise}.
       \end{cases}                                                  \tag{1}
$$
No lower or upper bound on the lengths $a_j$ is assumed.

## Determining the size and the multiplication-by-$p$ image

Write $Z,Z'$ for the full $p$-primary Selmer groups of $H,H'$ in R1636 and let $i,\alpha,\beta$ be induced respectively by the diagonal, inclusion of $H$, and projection onto $H'$. Use a bar for maps modulo divisible subgroups. Put $e=\dim\bar R$. The prescribed-line theorem gives
$$
       \ker\bar i=\bar R,\qquad
       \bar\alpha(Z/Z_{\rm div})=\bar i(T[p]).
$$
For the second assertion, the new reduced Selmer module is killed by $\lambda$ and thus represented by $Z[\lambda]$, which maps to $i(\ker L)$ under inclusion. The hyperplane $\ker L$ maps onto $T[p]$ because $S\to T[p]$ is onto and the kernel contains $W$, on which $L$ is nonzero.

We have $\ker\beta=iX$. Indeed the global sequence of $p$-divisible groups furnishes a cohomological lift through the diagonal. Project its localizations to Weil–Châtelet groups. Since the restriction is locally trivial there, the norm calculation of [R1627](../notes/2026-12-10-the-exact-usual-corank-from-two-finite-groups-in-a-dihedral-extension.md) kills all such projections: only $\ell$ is possible, and it is killed by global reciprocity against the nonzero rational row. This is precisely local Selmer membership. That local calculation requires no analytic rank. Also $\beta(Y_{\rm div})=Z'_{\rm div}$ since $\beta\alpha$ is the uniformizer map up to an isomorphism and is onto on divisible parts. Thus $\ker\bar\beta=\bar iT$.

On reduced groups $\bar\beta,\bar\alpha$ are adjoint by Cassels–Tate duality, so the two images have the same order $p^{f-e}$. Therefore
$$
                         |N|=|T|\,p^{f-2e}.                        \tag{2}
$$
The endomorphism $[p]-i\operatorname{Tr}$ of $S_k$ factors as $\alpha v\beta$ in map notation, with $v:H'\to H$ induced by that endomorphism. Since $qv=[p]$ and $q$ corresponds to one uniformizer, $v$ corresponds to $\lambda^{p-2}$ up to a unit. It vanishes on reduced groups by the length-one conclusion for $Z'$. Hence on $N$ multiplication by $p$ equals $\bar i\,\overline{\operatorname{Tr}}$. Trace is adjoint to restriction, giving
$$
            pN\simeq\bar R^\perp/\bar R,\qquad
            |pN|=|T|p^{-2e},\qquad \dim N[p]=f.                     \tag{3}
$$
All perpendiculars here use the perfect pairing of the original **reduced** group.

## The exceptional pair

For $\bar R\ne0$ write a generator as $p^{h-1}x$ with $x$ of order $p^h$. Maximality in the definition of $h$ implies that this generator has a nonzero coordinate in some length-$h$ pair: in any direct cyclic decomposition its height is one less than the shortest length on which it is nonzero. Choose $y$ supported in such a pair with $\langle x,y\rangle$ of exact order $p^h$. Then $x,y$ generate a perfect alternating plane of that length and it splits orthogonally. In $\bar R^\perp/\bar R$ that plane becomes a length-$(h-1)$ pair (it disappears for $h=1$), while its orthogonal complement survives.

Recover $N$ from $pN$ and $f$ by increasing every nonzero length by one, and supplying length-one factors up to $f$ total factors. This proves the claimed rule, including $h=1$; for $\bar R=0$ simply use $pN\simeq T$.

Finally the divisible Selmer corank over each field is the original corank plus $p-1$ by R1636 and the isogeny decomposition. The fields have no $p$-torsion on $E$ by the same decomposition on rational points of $S_k$ using $H'(\mathbf Q)[p]=0$ and $E(\mathbf Q)[p]=0$. Thus the finite-level Selmer groups are the torsion layers of the full Selmer groups. Comparing their sizes cancels the divisible contributions and keeps exactly the difference of the single lengths $h+1$ and $h$, twice. This proves (1).

## The remaining uniformity

In particular, original finiteness at $p$ is equivalent to the existence of an $n$ at which the quotient (1) is $p^2$ **for every line outside $W$**. If the original primary is finite all these lines have nonzero reduced image and one takes $n$ greater than the largest length (or any $n$ for an empty list). Conversely a line in $X_{\rm div}[p]$ outside $W$ would give equality at every level. The exact shift supplies the two alternatives, not yet the exclusion of the equality alternative for infinitely many study primes.
