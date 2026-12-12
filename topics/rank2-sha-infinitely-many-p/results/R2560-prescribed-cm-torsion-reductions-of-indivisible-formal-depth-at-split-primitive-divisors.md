# R2560 — Prescribed CM torsion reductions of indivisible formal depth at split primitive divisors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-prescribed-cm-torsion-reductions-of-indivisible-formal-depth-at-split-primitive-divisors.md)。以下保留全部证明正文。

# Prescribed CM torsion reductions of indivisible formal depth at split primitive divisors

Let $E/\mathbf Q$ be one of the fixed Gaussian curves $G_d:y^2=x^3-d^2x$ with $d=137,219$, or the Eisenstein curve $E:y^2=x^3+225$. Let $K$ be its imaginary quadratic CM field and $\mathcal O=\mathcal O_K$. These curves have a rational nontorsion point and nonzero rational torsion. Fix any nontorsion point $P\in E(\mathbf Q)$. For large good rational primes $q$, put $N_q=\#E(\mathbf F_q)$ and
$$
d_q(P)=v_q\bigl(\log_E([N_q]P)\bigr),
$$
where the formal logarithm has linear term an integral parameter with coefficient one and $v_q(q)=1$. The integer $d_q(P)$ is positive and finite. For all sufficiently large $q$, the rational torsion makes $N_q$ divisible by a fixed integer greater than one, and the Hasse bound gives $0<N_q<2q$. Hence $q\nmid N_q$. One can equivalently use the reduction order of $P$ in the definition.

Fix $h\ge2$, a positive integer $m$, and a geometric point $T$ generating the free rank-one $\mathcal O/m\mathcal O$-module $E[m]$. Allow $m=1$, $T=O$. For **every sufficiently large rational prime $r$ split in $K$**, choose either factor $\pi\in\mathcal O$ with $(r)=(\pi)(\bar\pi)$. There is a good rational prime $q\ne r$, split in $K$, and a place of a fixed number field containing $T$ above $q$ such that
$$
[\pi]P\equiv T,\qquad
\operatorname{ord}(\bar P)=mr,\qquad
h\nmid d_q(P).
$$
In fact $q$ splits completely in $K(E[m])$. The bounds on the excluded $r$ can be applied simultaneously to any previously specified finite collection of $P,m,T,h$. Distinct $m$ on the same point and at the same $r$ give distinct $q$. A fixed $m$ gives distinct $q$ for distinct $r$. The rational primes $q$ belonging to a single such prescription number $\gg \log X/\log\log X$ up to $X$. The constants may depend on the fixed data.

## A cover which detects a single prescribed torsion point

Take a fixed number field $D$ containing $K$, $E[m]$, a point $B$ with $[2]B=P$, a point $S$ with $[2]S=T$, and a nonzero point $R\in E[2]$. There is a function $f\in D(E)^\times$ with
$$
\operatorname{div}(f)=2[R]-2[O].
$$
For instance one can take $x-x(R)$ on a short Weierstrass model. The divisor class $[R]-[O]$ is nonzero in $\operatorname{Pic}^0(E_{\overline D})$. Thus no nonzero scalar multiple of $f$ is a square even geometrically. Nor can $f$ be a power of an odd prime by its two divisor orders.

For $a\in D^\times$, the normalization of $z^{2h}=a f$ is geometrically connected of degree $2h$. This follows from geometric Kummer theory and the preceding power tests for all primes dividing $2h$. At each of its two branch values it has two points of index $h$ in characteristic zero. Riemann–Hurwitz gives genus $2h-1$. Faltings' theorem applies to every such curve.

Choose a fixed finite set of places of $D$ containing the bad places, primes above $2mh$, places ramified over $\mathbf Q$, and the vertical components of the chosen function or equation. Away from this set, nonzero valuations of $f(U)$ occur only when $\bar U=R$ or $O$; their absolute value is twice the local intersection multiplicity with that point. These assertions follow by extending the divisor equality to the smooth model, where the two disjoint sections have a parameter of order one. At either section the intersection multiplicity is also the depth of $[2]U$ at $O$, since $[2]$ is étale.

Put $U_\pi=[\pi]B-S$. Then $[2]U_\pi=[\pi]P-T$. If every intersection of $[\pi]P$ with the specified $T$ away from the fixed set had depth divisible by $h$, every valuation of $f(U_\pi)$ outside the set would be a multiple of $2h$. There are only finitely many corresponding classes in $D^\times/D^{\times 2h}$. This follows from finiteness of the ideal class group and finite generation of the group of units with the fixed places inverted. For infinitely many such $\pi$, one class would occur infinitely often, giving infinitely many $D$-points on one of the curves above. Their images $U_\pi$ are distinct since $B$ is nontorsion. Faltings excludes this. Away from finitely many $\pi$, one can therefore choose a place at which $f(U_\pi)$ has a nonzero valuation whose absolute value divided by two is not divisible by $h$. This proves detection at the **single** $T$, including $T=O$.

## The rational prime and the measured depth

Discard the finitely many rational primes at which $[m]P$ reduces to zero. At the place just detected, $[\pi]([m]P)$ reduces to zero, whereas $[m]P$ does not. If the rational prime below it were inert in $K$, residue Frobenius would take this relation to $[\bar\pi]([m]P)=0$ at the same prime of $K$, since $P$ is rational. The two coprime endomorphisms would kill the same nonzero point. This proves splitting in $K$. If $q=r$, the rational reduction of $[m]P$ would have order $r$ in $E(\mathbf F_r)$, excluded for large $r$ by $r\nmid N_r$. All these exclusions are compatible with the preceding argument upon enlarging the fixed exceptional set of places; the case of $q=r$ is automatically impossible at the varying prime.

Now $[\bar\pi]T$ has exact additive order $m$, and $[r]\bar P=[\bar\pi]T$. Since $[m]\bar P\ne O$, the order of $\bar P$ is exactly $mr$. The specified prime of $K$ has residue field $\mathbf F_q$. The reduction of $T$ belongs to $E(\mathbf F_q)$ because it equals the reduction of $[\pi]P$. The Frobenius there is $\mathcal O$-linear and fixes this generator. It fixes all of $E[m]$ by good reduction and $q\nmid m$. Thus the prime splits completely in $K(E[m])/K$. This extension is Galois over $\mathbf Q$ for $E/\mathbf Q$, giving the assertion about $q$.

In the unramified $q$-adic field used for the intersection, $[m]$ preserves the depth of $[\pi]P-T$. The valuation of the formal logarithm of $[m\pi]P$ equals that of $[N_q]P$ by multiplying both expressions by the unit factors $N_q$ and $m\pi$ and using $\mathcal O$-linearity of the logarithm. The formal logarithm preserves depth for these large primes. This proves that the detected depth is exactly $d_q(P)$.

Finally, if $v$ is the chosen place then $\log q\le [D:\mathbf Q]h_\mathrm{Weil}(f(U_\pi))$, using also the identical height of the inverse when necessary. The height of this fixed function on $E$ is at most a constant times $1+\widehat h(U_\pi)$. Translation by $S$ is by torsion, and $\widehat h([\pi]B)=r\widehat h(B)$. Thus $\log q\ll r$. The prime number theorem for the split primes $r\le c\log X$ and the disjointness in $r$ prove the count.

## Marked variants and scope

Given any finite abelian extension $L/K$, the main theorem of complex multiplication puts $L$ in $K(E[m_0])$ for some fixed $m_0$. Indeed the Weber values on torsion generate the ray class fields, and are contained in the torsion fields. Taking distinct multiples $m_1,\ldots,m_t$ of $m_0$ gives, for each large split $r$, $t$ distinct primes $q$ splitting completely in the fixed marking. The **same rational point** $[\operatorname{lcm}(m_1,\ldots,m_t)]P$ has exact reduction order $r$ at each of them and has the detected depth there. One may avoid any fixed finite set of $q$. Alternatively, $m=1$ gives pure order $r$ for the original $P$.

Voloch's [Elliptic Wieferich primes, Theorem 1(ii)](https://www.math.canterbury.ac.nz/~f.voloch/Pdfs/wief.pdf) uses a two-torsion function and Faltings to rule out concentration in formal depth exactly two. The extra fixed division by two here makes one torsion translate individually detectable. The split CM endomorphism forces ordinary rational primes with the specified torsion order and splitting conditions. [Verzobio's primitive divisor theorem](https://doi.org/10.1007/s40993-021-00267-9) treats general CM-indexed translated sequences. [R2215](../notes/2026-12-12-many-inert-primitive-divisors-of-fixed-elliptic-points-at-prime-power-indices.md) gives inert primes and genuine two-slot torsion for a positive-density set of indices by real signs. Here the auxiliary primes are split, and the multiplier can be either CM factor at every sufficiently large split prime index.

For $h=2$ the forced depth is odd. It may exceed one. Moreover the construction controls one actual point at a time at each detected prime. It gives no upper bound on the usual divisible Tate–Shafarevich group.
