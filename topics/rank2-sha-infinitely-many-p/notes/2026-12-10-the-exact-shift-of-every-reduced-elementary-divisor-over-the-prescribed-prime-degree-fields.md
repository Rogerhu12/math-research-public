# Exact shift of every reduced elementary divisor over the prescribed prime-degree fields

**Proved.** In the [prescribed-line theorem](2026-12-10-prescribing-capitulation-modulo-divisibles-and-detecting-the-original-divisible-selmer-space-by-traces.md) write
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

We have $\ker\beta=iX$. Indeed the global sequence of $p$-divisible groups furnishes a cohomological lift through the diagonal. Project its localizations to Weil–Châtelet groups. Since the restriction is locally trivial there, the norm calculation of [R1627](2026-12-10-the-exact-usual-corank-from-two-finite-groups-in-a-dihedral-extension.md) kills all such projections: only $\ell$ is possible, and it is killed by global reciprocity against the nonzero rational row. This is precisely local Selmer membership. That local calculation requires no analytic rank. Also $\beta(Y_{\rm div})=Z'_{\rm div}$ since $\beta\alpha$ is the uniformizer map up to an isomorphism and is onto on divisible parts. Thus $\ker\bar\beta=\bar iT$.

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
