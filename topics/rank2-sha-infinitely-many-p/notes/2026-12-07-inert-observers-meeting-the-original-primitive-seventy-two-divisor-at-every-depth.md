# Inert observers meeting the actual primitive $72$ divisor at every depth

On $E'=E_{-648}$ write $f=g_0(P)/g_0(-P)$ and $U=f^2/((f\circ[\omega])(f\circ[\omega^2]))$ as in [the original single-unit construction](2026-12-07-one-rational-elliptic-unit-for-both-e24-tame-angles.md). Its simple divisor is $\mathcal P-(-\mathcal P)$, where $\mathcal P$ is one Galois orbit of $432$ primitive $72$ marks, with one point over each primitive Weber value. Let $t$ be the native Teichmüller character at an inert $p>7$. For every generator $P$ of $E'[p]$,
$$
 e_tU(P)=(2-t(\omega)-t(\omega^2))e_tf(P)=3e_tf(P).
$$
All operations here take place in the global multiplicative group with external coefficients. This permits using $f$ itself in the [three-digit complete residue test](2026-12-07-inert-prime-divisors-of-the-fixed-e24-division-sequence-and-the-full-native-unit-residue.md). For real $P$, $U(P)>0$ wherever defined, since the rotated denominator factors are complex conjugates. The sign of the legitimate primitive source $f$ varies.

Let $R_0=[6](22,100)$ from the cited division-sequence proof. Take one fixed positive integer multiple $R$ of $R_0$ as follows. At the fixed finite set of primes of bad integral model for $f$ or its divisor, including $2,3$, put $R$ sufficiently deep inside the formal neighborhood of $O$ that $f$ takes values in $1+\ell\mathbb Z_\ell$ throughout that neighborhood. This is possible since $f(O)=1$, by continuity and finite index of any such subgroup in $E'(\mathbb Q_\ell)$. All integer multiples of $R$ retain this property. Elsewhere the zeros and poles of $f$ form disjoint étale sections after a finite unramified extension.

Fix $j\ge2$. For a rational multiple $S$ of $R$ set
$$
 A_{p,j}(S)= f([(-p)^j]S)/f([(-p)^{j-1}]S)\in\mathbb Q^\times .
$$
At a good prime $\ell\ne p$ outside the fixed exceptions, $v_\ell A_{p,j}(S)\ne0$ holds precisely if one original mark $T$ in the divisor satisfies $\operatorname{ord}_\ell(S-T)=p^j$. Here order and the mark are taken in the algebraic closure of the residue field. Indeed $[-p]$ preserves $\mathcal P$ and $-\mathcal P$ separately by [the global distribution, (1)–(2)](2026-12-07-the-complete-rational-e24-coupling-on-all-inert-primes.md). Thus any occurrence of this support at an earlier $p$-power index persists at the next step with the same local multiplicity: multiplication by $-p$ is étale on the tube. It cancels in the quotient. A new collision is unique, since two distinct $72$ marks cannot differ by a $p$-primary point in good reduction. The nonzero valuation is the intersection multiplicity with sign $\operatorname{ord}_T(f)\in\{1,-1\}$. For an equivalent global identity retaining the center normalization, if $m_T=\operatorname{ord}_Tf$ and $n=p^j$,
$$
 \prod_T\psi_n(S-T)^{m_T}
       =f([(-p)^j]S)/f(S)^{p^{2j}}.
$$
The divisors agree by the action on the marks. At $O$ the constants agree since $\psi_n$ is even for odd $n$, $m_{-T}=-m_T$ and $f(O)=1$. The primitive-support assertion above concerns $A_{p,j}$ itself, without the additional power of $f(S)$.

At a prime in the support, $[p^j]T=[p^j]S$ makes $T$ rational over $\mathbb F_\ell$, since multiplication by $p^j$ is invertible on $E'[72]$. Therefore $S-T$ is rational there too, and has exact order $p^j$. The point $T$ generates $E'[72]$ as an $\mathcal O/72$-module and $S-T$ generates $E'[p^j]$ as an $\mathcal O/p^j$-module, since $p$ is inert. For a split $\ell$ the rational Frobenius commutes with $\mathcal O$ and fixes both generators: the entire $72p^j$-torsion is rational and the Weil pairing gives $\ell\equiv1\bmod72p^j$. For inert $\ell$, $\operatorname{Fr}_\ell^2=[-\ell]$ and the two exact orders already give $\ell\equiv-1\bmod72p^j$. In that case all the torsion is rational over $\mathbb F_{\ell^2}$.

If $S$ is fixed, omit the finitely many $p$ where $S$ reduces to the old divisor or its integral model is bad. Then $p$ does not divide $A_{p,j}(S)$ since $[-p]$ fixes $E'(\mathbb F_p)$. The fixed exceptional primes make no contribution by the choice of $R$. Also $A_{p,j}(S)\equiv1\bmod3$. Thus whenever $A_{p,j}(S)<0$, at least one **inert** rational prime contributes with odd valuation to this very signed quotient: $|A_{p,j}(S)|\equiv-1\bmod3$. The argument applies equally to negative valuations of a rational number. The preceding congruences of all the individual prime factors also give $A_{p,j}(S)\equiv1\bmod p^j$. This latter congruence alone does not control the angular residue at $\ell$.

## The complete real sign partition

Use the real uniformization $\mathbb R/\mathbb Z\to E'(\mathbb R)$ with zero at zero. There is a real point in $\mathcal P$ generating the full $\mathcal O/72$-module: the primitive point above the real Weber value $X_1$ in the original construction is unique in this Galois-stable orbit. It has exact integer order $72$ and therefore generates the real cyclic $72$-torsion. Exactly the real points indexed by $b/72$ with $\gcd(b,72)=1$ are primitive as $\mathcal O/72$ generators. Every such pair of opposite real points is the intersection of one primitive Weber fiber with the real circle. The unique chosen point of $\mathcal P$ in this fiber must again be real by conjugation. Exactly one member of the pair is a simple zero of $f$ and the opposite one is a simple pole. Hence $f$ changes sign at all $24$ real primitive marks, and nowhere else. Since $f(O)=1$, the negative arcs are exactly
$$
 ((6r+1)/72,(6r+5)/72),\qquad 0\le r<12.
$$
They have total measure $2/3$. In particular if $S=R$ and $u$ is its irrational real angle, the sign at $[(-p)^j]S$ is that at $p^j u$ since $f(-P)=1/f(P)$. The [polynomial prime equidistribution argument](2026-12-07-inert-prime-divisors-of-the-fixed-e24-division-sequence-and-the-full-native-unit-residue.md) makes the signs at any finite set of distinct positive powers independent, with probabilities $2/3$ and $1/3$, along every fixed reduced progression of inert $p$. The sign-change subset for each $j\ge2$ has relative density $4/9$. Among $m$ consecutive adjacent pairs the probability of no change is $(2/3)^{m+1}+(1/3)^{m+1}$. For any fixed $k\ge2$, this gives a subset of relative density one on which a primitive inert intersection exists for some $j\ge k$; the upper cutoff $k+H(p)$ may grow arbitrarily slowly to infinity.

There is also an every-$p$ statement. Fix a sufficiently large inert $p$ and an individual $j\ge2$. One can take $S=[2^i3^r]R$ with $i,r\ge0$ and achieve the negative sign. First take lower bounds on both exponents large enough that the $2$- and $3$-parts of $R\bmod p$ are killed; later multiples never reduce to the primitive $72$ divisor. On the real circle let $N$ be the union of negative arcs. Choose $z$ in a small open subinterval where $z$ and $pz$ have opposite signs, for instance take $z$ near $1/(24p)$, so $z$ is in the positive arc at zero and $pz$ is strictly inside $(1/72,5/72)$. By [Furstenberg's multiplication-by-two and multiplication-by-three theorem](https://mathweb.ucsd.edu/~asalehig/F_Disjointness.pdf), the set of angles $2^i3^r p^{j-1}u\bmod1$ is dense, still after either prescribed lower bound. This gives the claimed $S$ and hence an inert prime $\ell\equiv-1\bmod72p^j$ with an odd intersection multiplicity at a unique original mark. If desired, negate $S$ to put the mark in the zero orbit $\mathcal P$.

For $j\ge3$ one may now use in the complete native sum the rational residue point
$$
 P_\ell=[p^{j-1}](\overline S-T)\in E'(\mathbb F_\ell)[p]\setminus\{O\}.
$$
The full present divisor, rather than an arbitrarily chosen old translate, supplies $T$. All values $f([a]P_\ell)$ themselves are units, since their orders are $p$, whereas the horizontal divisor has order $72$. The odd intersection concerns $f([(-p)^j]S)$ relative to the preceding level. It does not by itself imply failure of $p^3$-divisibility for the weighted multiplicative residues of $f([a]P_\ell)$.
