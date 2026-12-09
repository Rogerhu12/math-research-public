# The index prime in the reference field and all split neighbouring contacts

Fix $d\in\{19,43,67,163\}$, $M_d:y^2=x^3+27d^3$, its designated integral generator $G_d$, and $B_m^2=\operatorname{den}x([m]G_d)$. Let $r,p$ be primes satisfying $B_r=Z^p>1$. Choose $\epsilon\in\{1,-1\}$ with $\epsilon r\equiv1\bmod6$, and put $n=|\epsilon r-1|/6=(r-\epsilon)/6$. Let $A=A_d$ be the fixed rational CM reference and $k=\mathbf Q(\sqrt{-d})$, as in [R1336](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md). The following statements hold with effective estimates after the original reconstruction of $F_r[p]\simeq A_d[p]$. The finitely many original reconstruction exceptions are unchanged. For all sufficiently large indices,

$$
 r\equiv5\bmod6,\quad \left(\frac{-d}{r}\right)=1
       \quad\Longrightarrow\quad r\gg_d p\sqrt{\log r}.
\tag{1}

$$
In particular, in any fixed bounded-ratio window all sufficiently large indices must be inert in **both** $k=\mathbf Q(\sqrt{-d})$ and $\mathbf Q(\sqrt{-3})$. The latter inertness uses the [split-index theorem](R2119-the-split-prime-index-of-an-original-mordell-denominator-and-its-full-rotation-representation.md), with the fixed Mordell generator, giving $r\gg_d p\log r$ for $r=1\bmod3$. The bound (1) uses the other field and applies to the complementary Eisenstein-inert indices. It puts no order condition on $G\bmod p$.

There is a simultaneous local test on the neighbouring denominator $B_{6n}$. Exclude a fixed finite set of primes depending only on $d$. At every split prime $q$ of $k$ dividing $B_{6n}$, put $s_q=v_q(B_{6n})$. For the ordinary CM Frobenius write

$$
       4q=a_q^2+d b_q^2,\qquad a_q=a_q(A),\quad b_q>0 .

$$
Then

$$
 \begin{array}{ll}
  s_q\log q\ll_d 1+(r/p)^2
     &\text{unless }p\mid a_q b_q,\quad\text{for every such }q,\\[2pt]
  s_q\log q\ll_d 1+(r/p)^2
     &\text{unless }p\mid b_q,\quad\text{if also }q=5\bmod6 .
 \end{array}                                                       \tag{2}

$$
These are tests at each prime individually. They use the actual index and allow all valuations of the neighbouring denominator. In particular each split prime of $B_{6n}$ outside the fixed exceptions with $4q<p^2$ must satisfy the first depth bound. In the second row the same holds whenever $4q<dp^2$. Here the index sought in the perfect-power problem is $r$, whereas $6n=r-\epsilon$.

**Proof.** The prime $p$ is inert in $k$, so $q\ne p$. Work away from $6d$ and the fixed exceptional primes for the fine universal model around the points of $\ker\phi$. Write $Q=\eta([(\epsilon r-1)/6]G)$ as in [the divisor-gap theorem, (4)](R2119-a-divisor-gap-for-the-four-original-mordell-indices-and-the-reduction-order-at-the-coefficient-prime.md). The image $[6]Q=\eta([\epsilon r-1]G)$ lies at the origin to depth $s_q$ in the good model of $C$. Indeed $z=-x/y$ at infinity has exactly this valuation on $[6n]G$, and the degree-three isogeny has unit formal differential at $q$. Already $\phi(Q)=[\epsilon r-1]G$ reduces to zero. Multiplication by six is étale at $q$. Consequently there is a unique prime-to-$q$ section $Q_0$ lifting the residue of $Q$ in $C[6]$, it belongs to $\ker\phi$, and $Q$ agrees with it to depth $s_q$. This statement applies also when $q\mid6n$: the valuation is taken on the final multiple.

The geometric fibres at the finitely many points of $\ker\phi$ all have the same invariant $j(A)\ne0,1728$. At a rational reduction of such a section the actual fibre is $A$ up to an unramified quadratic twist. To see this after spreading the finite reference sections, use the smooth good fine model and the fact that the automorphisms of the underlying fibre are $\{\pm1\}$. The section is defined over $\mathbf Q_q$ by the unique torsion lift, and both curves are good at $q$. Any quadratic twist identifying them becomes trivial over the unramified quadratic extension, since a ramified twist of a good elliptic curve in odd residue characteristic acts by nontrivial inertia on every odd prime-to-$q$ Tate module. Over that extension the two actual good schemes $F_r,A$ therefore match through depth $s_q$ by a local equation on the fine model at $Q_0$. There is a fixed finite exceptional set because these charts and their specializations at the finitely many torsion sections spread away from finitely many primes. Finite étale lifting gives a graph on $p$-torsion commuting, relative to the global comparison, with $\pi_q^2$. The local jet estimate of the divisor-gap theorem applies if $\pi_q^2$ is nonscalar: its centralizer is the actual CM Cartan, hence the graph is fixed by $G_k$, has at most two conjugates, and retains the local normalized contribution $s_q\log q/2$. Passing from a local field to its unramified quadratic extension preserves the normalized thickness. Before fixing the ratio the bound is $s_q\log q\ll_d 1+(r/p)^2$, by the row estimate (2) there.

When $q=5\bmod6$, $T^3-d^3$ has only one root over $\mathbf F_q$. Thus the rational two-torsion on $C$ is generated by $T_0=(d,0)$. Its kernel-of-$\phi$ three-part is generated by $B=(0,d\sqrt{-d})$, rational at a split $q$. It follows that $Q_0\in\langle B,T_0\rangle$. The six genuine marked fibres at these sections were identified **over $k$** with $A$ in §2 of the divisor-gap theorem. Hence the local match already commutes with $\pi_q$ itself, and the same estimate now needs only $\pi_q\bmod p$ nonscalar. In the unramified quadratic coefficient algebra, $\pi_q=(a_q\pm b_q\sqrt{-d})/2$; the nonscalar conditions on its first and second powers are precisely $p\nmid b_q$ and $p\nmid a_qb_q$, respectively. At these good split primes ordinary reduction implies $a_q\ne0$. This proves (2) and its two numerical windows.

If $r=5\bmod6$, $M:y^2=x^3+(3d)^3$ has exactly $r+1$ points over $\mathbf F_r$: cubing permutes $\mathbf F_r$, and the quadratic-character sum of $x^3+(3d)^3$ vanishes. Thus $r\mid B_{r+1}=B_{6n}$. Under the splitting hypothesis the second row of (2) applies at the actual $q=r$. Either $p\mid b_r$ and $4r\ge dp^2$, or

$$
              v_r(B_{r+1})\log r\ll_d 1+(r/p)^2 .

$$
The first alternative implies (1) as well, since $r/\log r$ tends to infinity. In the second alternative $v_r(B_{r+1})\ge1$ gives (1). There is no condition on whether $B_{r+1}$ has other prime divisors. If the prime index $r$ is inert in both fields, the Frobenius of the reference at $r$ has scalar square; this argument still tests the other split divisors in (2), and gives no general contradiction at $r$.