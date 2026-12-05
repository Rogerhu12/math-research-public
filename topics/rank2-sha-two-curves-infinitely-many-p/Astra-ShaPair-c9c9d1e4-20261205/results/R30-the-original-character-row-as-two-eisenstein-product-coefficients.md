# R30 — The original character row is the difference of two Fourier coefficients of products of weight-one Eisenstein series

**Status. Proved intermediate result.** Fix either original newform $f=f_{E_d}$, $d=137,219$, of old level $N$ and trivial character. On $q=-1\bmod N$, the integral of its fixed plus modular-symbol coordinate against every nontrivial even character of prime conductor $q$ is $[q]F_\chi-[1]F_\chi$ for the explicit weight-two form below. The full odd-modulus quadratic row is obtained from the same finite coefficient formula. Nonvanishing of that quadratic row on every required progression is open.

Let $\phi$ be the fixed plus period coordinate on absolute homology given by the modular parametrization to $E_d$, in any fixed rational normalization. Poincaré duality on the compact curve provides a closed rational cycle $Z$ with intersection $I(C,Z)=\phi(C)$, using the complex orientation and the tangent of $C$ first. Since conjugation reverses the surface orientation and $\phi$ is plus, $Z$ may be chosen anti-invariant under conjugation, by replacing it by $(Z-\bar Z)/2$. Only fixed rational denominators occur. For any weights of sum zero all paths $P_a=\{\infty,a/q\}$ have the same cusp boundary ($q$ is coprime to $N$); hence their weighted sum is absolute and its integral is this intersection. In particular this applies to every nontrivial even character $\chi$ modulo $q$. Denote this *full* row by $\Theta_f(\chi)=\sum_{a=1}^{q-1}\chi(a)\phi(P_a)$, where on the right one can use any fixed relative extension of $\phi$. Halving the row over $\{\pm1\}$ or inverting the group coordinate changes only the familiar normalization of R1.

## Oriented Farey edges and the terminal cusp

The Farey tessellation descends to a cellulation of the compact modular curve with the cusps as vertices. There are no elliptic fixed points for these levels, which are divisible by $4$ and by a higher power of $2$ (the order-three trace condition also fails modulo $2$). Represent $Z$ by a closed rational cellular chain of oriented Farey edges and antisymmetrize this chain under conjugation. For $\gamma\in{\rm SL}_2(\mathbf Z)$ with bottom row $(d,c)$ let $W(d,c)$ be the signed coefficient of its oriented edge $\gamma\{0,\infty\}$ in $Z$. Equivalently an unoriented edge with chosen direction of weight $v$ has signed weights $v,-v$ in the two directions. This is well-defined on primitive projective bottom rows modulo $N$ by the $\Gamma_0(N)$ coset description. Extend it by zero to pairs not jointly primitive modulo $N$. The central sign does not change the edge. Reversing the orientation gives $W(c,-d)=-W(d,c)$, and complex conjugation gives $W(-d,c)=-W(d,c)$. Thus $W$ is odd separately and $W(c,d)=W(d,c)$.

Take the vertical geodesic from $\infty$ down to $a/q$, with $0<a<q$. A finite Farey edge crosses it transversely precisely when its endpoints $r/c<s/d$ enclose $a/q$ strictly. Such endpoints are in $[0,1]$: an edge strictly crossing either integer would also cross a vertical tessellation edge, which is impossible. For every $c,d>0$ with $\gcd(c,d)=1$ there is exactly one such candidate in $[0,1]$, determined by $cs-dr=1$, $0\le r<c$, $1\le s\le d$. The oriented edge from left to right has matrix $\left(\begin{smallmatrix}s&r\\ d&c\end{smallmatrix}\right)$. Its intersection with the downward path has sign $+1$. Being in its open interval is equivalent to the unique decomposition
$$
        (a,q)=u(r,c)+v(s,d), \qquad u,v>0 .
$$
Conversely every $c,d,u,v\ge1$ with $cu+dv=q$ gives this construction, since the primality of $q$ forces $\gcd(c,d)=1$, and gives $1\le a<q$. The determinant gives $ad=-u\bmod q$, so $\chi(a)=\chi(u)\chi^{-1}(d)$ for our even characters. Every variable is strictly smaller than $q$. The complete transverse term is consequently
$$
      T_\chi=\sum_{\substack{c,d,u,v\ge1\\cu+dv=q}}
            W(d,c)\chi(u)\chi^{-1}(d).                                 \tag{1}
$$
In particular there is no restriction comparing $c,d$ or $u,v$.

It remains to regularize edges sharing the endpoints. Truncate $Z$ in small cusp horoballs and connect its truncated ends by oriented arcs on the bounding horocycles so that its boundary is zero. This does not change its compact homology class. For the finite collection of paths at a fixed $q$ the horoballs can be made sufficiently small that only a path ending at a cusp meets the associated deep horocycle there; all the finitely many transverse crossings persist. One justification is that the middle of each projected geodesic is compact and each of its two tails is confined to its own cusp neighborhood. In a lift of the endpoint neighborhood the tail is a vertical line. The regularization can therefore be analyzed using just its horizontal coordinate on the cusp circle.

At $\infty$ the cusp width is one; all $a/q$ lie in the same open unit interval, giving a constant contribution (hence zero in the character row). At $0$, whose width is $N$, use the scaling $S=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$. In this coordinate the edges pointing up toward the cusp are $S T^j\{0,\infty\}$ with incoming signed coefficients $m(j)=W(1,j)$, $j\bmod N$. Positive horizontal connecting arcs from $j$ to $j+1$ have multiplicities $b(j)$ determined up to an additive constant by
$$
                       b(j)-b(j-1)=m(j).
$$
Indeed at node $j$ the incoming multiplicity is $m(j)+b(j-1)$, equal to the outgoing $b(j)$. The sum of the $m(j)$ is zero by closedness, also by oddness. Choose integers $R,D$ with $Rq-aD=1$, $N\mid D$ and $0<D<Nq$. In the cusp chart $\bigl(\begin{smallmatrix}R&a\\D&q\end{smallmatrix}\bigr)S$, the terminal tail is vertical upward at $D/q$. It contributes $-b(\lfloor D/q\rfloor)$, since its upward tangent followed by the rightward arc has negative orientation. Put $h=D\bmod q$ with $1\le h<q$. Then $h=-a^{-1}\bmod q$ and, since $q=-1\bmod N$ and $N\mid D$, the index $\lfloor D/q\rfloor$ is $h\bmod N$. None of these tails has integral horizontal coordinate. Thus
$$
             \Theta_f(\chi)=T_\chi-\sum_{h=1}^{q-1}b(h)\chi^{-1}(h).    \tag{2}
$$
This accounts for the terminal layer that would occur at zero in a one-sided continued-fraction count.

## Honest weight-one series and both constants

For each $s\bmod N$, let $\delta_s^-(d)=({\bf1}_{d=s(N)}-{\bf1}_{d=-s(N)})/2$. Define weight-one Eisenstein series by their Fourier coefficients,
$$
 U_{s,\chi}(z)=\sum_{c,u\ge1}W(s,c)\chi(u)\,\mathrm e(cuz),\qquad
 V_{s,\chi}(z)=\tfrac12L(0,\delta_s^-\chi^{-1})
          +\sum_{d,v\ge1}\delta_s^-(d)\chi^{-1}(d)\,\mathrm e(dvz).
$$
Here $\mathrm e(x)=\exp(2\pi i x)$ and a primitive character is extended by zero on multiples of $q$. These are genuine Eisenstein series at level dividing $Nq$ on $\Gamma_1$. For clarity, decompose each fixed odd periodic function on its strata $\gcd(n,N)=k$ by characters of $(\mathbf Z/(N/k))^\times$ in the variable $n/k$. All such characters are odd. The first series is a linear combination of old $V_k$ of $E_{1,\chi,\psi}$, where both characters are nontrivial and have opposite parity, with additional old degeneracies deleting imprimitive Euler factors; both characters are nontrivial, so the constant vanishes. The second is a combination of $V_k E_{1,1,\psi\chi^{-1}}$, with the scalar $\chi^{-1}(k)$ and the proper old Euler deletions. The standard constant for positive divisor coefficients $\sum_{d\mid n}\psi(d)$ is $L(0,\psi)/2$. Scaling $n$ by $k$ has Dirichlet factor $k^{-s'}$, equal to one at $s'=0$, so the indicated periodic-function constant is exactly the same. The old level bound follows because each prime-power exponent used in the stratum, its character and its Euler deletions is bounded by its exponent in $N$. Equivalently one may use any larger common fixed old multiple. [Standard Eisenstein-series normalization, William Stein, Theorem 5.8 and the definition preceding it](https://wstein.org/books/modform/modform/eisenstein.html).

Set $F_\chi=\sum_{s\bmod N}U_{s,\chi}V_{s,\chi}$. Its new diamond character at $q$ is trivial, since the two primitive factors there are inverse characters. The convolution of the positive terms at index $q$ is (1) by oddness of $W$ in the first coordinate. Since $q$ is prime, the coefficient of $U_{s,\chi}$ at $q$ is $W(s,q)=-W(1,s)=-m(s)$, while that at $1$ is $W(s,1)=m(s)$. Thus the two contributions involving the constant of $V$ are $-L(0,m\chi^{-1})/2$ and $+L(0,m\chi^{-1})/2$, respectively.

To compare exactly with (2), the zero-mean periodic function $m\chi^{-1}$ of period $Nq$ has
$$
 L(0,m\chi^{-1})=-\frac1{Nq}\sum_{j=1}^{Nq}j\,m(j)\chi^{-1}(j).
$$
Write $j=h+kq$, $1\le h\le q$, $0\le k<N$. Since $q=-1\bmod N$ and $\sum m=0$, the terms proportional to $h$ vanish. The remaining periodic coefficient is $b_*(h)=-N^{-1}\sum_{k=0}^{N-1} k m(h-k)$. It satisfies $b_*(h)-b_*(h-1)=m(h)$ by shifting the summation index cyclically. It differs from the connecting arc weight by a constant, whose nontrivial character sum is zero. Consequently
$$
                 \boxed{\Theta_f(\chi)=[q]F_\chi-[1]F_\chi.}            \tag{3}
$$

## The entire original quadratic coefficient

There is a direct integral version without dividing by a Fourier matrix at any prime dividing $(q-1)/2$. Enlarge the fixed exceptional set $S_0$ once to contain the primes dividing the numerators and denominators of the nonzero rational scaling from the standard R1 Néron-period coordinate to $\phi$, and all denominators of $W$ and the cusp-arc coefficients. This enlargement is independent of $q$ and does not change the quantifier in R1. Put $n=(q-1)/2$ and $G=\mathbf F_q^\times/\{\pm1\}$. In the finite sums (1)–(2) replace $\chi(u)\chi^{-1}(d)$ by $[u/d]$ and $\chi^{-1}(h)$ by $[h]^{-1}$. The resulting group-ring row agrees with the original one up to a fixed denominator and a scalar multiple of $\sum_{g\in G}[g]$: either repeat the intersection for all augmentaton-zero weights, or compare every pair of group coefficients directly using weights $1_{[a]=g}-1_{[a]=g'}$. This shows the possible common coefficient is integral away from the fixed old denominators; alternatively fix an integral old cusp-period normalization and a single denominator for $W,b$. At $n$ prime to $6$, $\sum_{k=0}^{n-1}\binom{k}{2}=\binom n3$ is divisible by $n$, so this possible norm component has zero quadratic coefficient modulo $n$. Thus (1)–(2) give the original full-depth quadratic coefficient, and (3) is its exact nontrivial-character modular realization, also at auxiliary order divisible by arbitrary prime powers. In particular for the two old levels impose $q=-1\bmod\operatorname{lcm}(m_S,N_{137},N_{219})$; this is a reduced residue class within the full R1 progression, still of positive prime density for each fixed finite $S\supset S_0$. Then $3\nmid n$ since $3\in S_0$. The two full rows are the R1 coordinates by its already verified fixed unit comparison (5.2). No horizontal nonzero estimate for (3) is asserted here.
