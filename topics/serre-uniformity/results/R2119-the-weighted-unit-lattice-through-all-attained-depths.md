# The exact weighted formula through any attained depth

**Theorem (proved).** Continue [the first weighted calculation](R2119-depth-weighted-reflected-ideal-classes-at-every-true-pole.md) with the same $K,p,S$ and notation for the Tate basis. Suppose the attained depth is at least $n\ge1$, and use the notation and local input of [the middle wild unit theorem](R2119-the-ordinary-unit-line-through-the-entire-attained-cartan-depth.md). Now put $N=p^n$, $m=p^{n-1}$, $F_n=K(\mu_N)$, $H_n=K(E[N])$, and
$$
 \Delta_0=\operatorname{Gal}(K/\mathbf Q)\times\mu_{p-1},\qquad
 \Gamma=\operatorname{Gal}(F_n/F_1),\qquad R=\mathbf Z_p[\Gamma].
$$
Use the lifted tame character $\widetilde\psi$ on $\Delta_0$. Take $\gamma$ of cyclotomic value $1+p$ modulo $N$ generating $\Gamma$, with $\gamma=1$ for $n=1$, and put $T=\gamma-(1+p)$. For this section use the following depths:
$$
 e_r=-v_r(j)/N,\qquad u_r=v_p(e_r),\qquad w_r=n-1+u_r,\qquad
 v_r'=\max(0,u_r-1),\qquad C_0=\{r:u_r=0\}.
$$
In particular $v_r'=\max(0,w_r-n)$. All $e_r$ are integers and $r\equiv\epsilon_K(r)\bmod N$. Indeed the Tate transvection of a nonzero shallow order below $n$ would, at its first nonzero digit, give a nonzero nilpotent on the trace-zero principal kernel, which cannot be on the nonsplit Cartan line. Once inertia is trivial projectively, the Tate Frobenius is triangular. On the Cartan side a triangular operator in the nonsplit Cartan modulo $p^n$ must be scalar, since the fixed primitive line and its image by a trace-zero nonsplit generator are a basis. In the outside coset the trace is zero. This gives the two congruences, as well as unramifiedness of the sign field at each pole.

Consequently the decomposition group at $r\in S$ in $F_n/\mathbf Q$ lies in $\Delta_0$ and is killed by $\widetilde\psi$. With the previous formula for $C_r$ using $\Delta_0$ and a chosen prime of $F_n$, define
$$
 \begin{aligned}
 U&=(\mathcal O_{F_n,S}^\times\otimes\mathbf Z_p)^{\widetilde\psi},&
 D_x&=\bigoplus_{r\in S}p^{x_r}R C_r,\\
 U_x&=\{a\in U:\operatorname{div}(a)\in D_x\},&
 B_x&=\operatorname{im}\big(D_x\to(\operatorname{Cl}(F_n)\otimes\mathbf Z_p)^{\widetilde\psi}\big).
 \end{aligned}
$$
Each $R C_r$ is free of rank one over $R$, since the $\Gamma$-conjugates involve disjoint primes. In this notation the actual degree-$p^n$ character field has a Kummer generator in
$$
                  \mathcal V_w=\ker\left(T:U_w/p^n U_{v'}\longrightarrow U_w/p^n U_{v'}\right).
$$
At every pole its representative has exact valuation depth $w_r$ at every prime above the pole. The exact size of this candidate group is
$$
              |\mathcal V_w|=p^{n+|C_0|}\,
                         |B_{v'}/(T B_{v'}+B_w)|.                   \tag{4}
$$
If an actual source exists, the number of possible normalized fields for fixed $p,K,S,u$ at this depth is at most
$$
                          p^{|C_0|}|B_{v'}/(T B_{v'}+B_w)|.
$$
When $n=1$ this gives (2) of that calculation. When there are no poles it gives exactly the group of order $p^n$ in the middle wild unit theorem.

To prove the representation assertion, use $N$-division in the Miller calculation of §1 of the first weighted calculation. The Kummer corestriction calculation over $H_n/F_n$ is unchanged in the presence of poles: for the actual diagonal character $\eta$ modulo $p^{2n-1}$ the chosen unit product has character $\eta/p^{n-1}$ on $G_{H_n}$ up to a unit scalar, and its norm has character $([H_n:F_n]/p^{n-1})\eta$ modulo $N$ on $G_{F_n}$. Here $v_p([H_n:F_n])=n-1$. Crucially, the valuation calculation in (3) of the first weighted calculation now gives the congruence
$$
            v(U_E)\equiv e_r(d y_P^2-y_Q^2)\pmod{N e_r\mathbf Z_p},
$$
using $N$ in the theta quotient and the denominator of the Tate coordinates. The two exponents are primitive as a pair modulo $p$, so the parenthesis is a unit. The same congruence holds with exactly the same parenthesis modulo $N$ at the fixed place for every conjugate over $F_n$: the action on the $N$-basis is by a Cartan matrix of determinant one modulo $N$. Thus the norm has valuation congruent to
$$
             [H_n:F_n]e_r(dy_P^2-y_Q^2)\pmod{N e_r\mathbf Z_p}.
$$
The main term has valuation depth $n-1+u_r$, strictly less than $n+u_r$ for the error. No division by the field degree is used here. This distinction is necessary when $n>1$. A different integer lift of $d$ changes only the error. Applying the tame idempotent preserves the main term, since each of the transported quadratic expressions is multiplied by the determinant times the Cartan sign, equal to $\widetilde\psi$ modulo $N$ on $\Delta_0$. Under $\Gamma$ the corresponding multiplier is one modulo $p$, so after division by $p^{w_r}$ the leading valuation residues agree on the different $\Gamma$-translates. The resulting representative is a unit away from $S$ since the unique prime at $p$ has zero valuation in this tame eigenspace. Its Kummer class has full character $\chi_{\rm cyc,N}\epsilon_K$, so is killed by $T$ modulo $p^n U$. Since $U_w\cap p^n U=p^n U_{v'}$, the assertion follows.

For the count the rationalization of $U$ is a sum of $1+|S|$ copies of the regular $\Gamma$ representation, one from ordinary units and one for each pole, by the divisor sequence. It is torsion-free on this tame character. Hence $T$ is injective and
$$
                     [U_w:T U_w]=p^{n(1+|S|)}.
$$
The operator $R_*=p^n T^{-1}$ belongs to $R$, and up to a $\mathbf Z_p$ unit it is
$$
                  \sum_{i=0}^{m-1}(1+p)^{m-1-i}\gamma^i.
$$
This follows by polynomial factorization since $v_p((1+p)^m-1)=n$. Consequently for the finite quotient defining $\mathcal V_w$, equality of the sizes of kernel and cokernel gives
$$
 |\mathcal V_w|=\frac{p^{n(1+|S|)}}{[R_* U_{v'}:R_* U_{v'}\cap U_w]} .     \tag{5}
$$
Indeed the denominator is the index of the image of $p^n U_{v'}$ modulo $T U_w$, after applying the inverse of $T$.

Under the valuation map $U_{v'}$ has image $J'=\ker(D_{v'}\to B_{v'})$. For $k_r=w_r-v'_r$ one has $0\le k_r\le n$. On a term $p^{v'_r}f(\gamma)C_r$ the requirement that its product by $R_*$ have valuation divisible by $p^{w_r}$ is precisely
$$
                              f(1+p)\equiv0\pmod{p^{k_r}}.
$$
Indeed $R_*T=p^n$, and $R_*$ has a unit coefficient in the group-ring basis. The homomorphism $D_{v'}\to\bigoplus_r\mathbf Z/p^{k_r}$ obtained by this evaluation is onto with kernel $T D_{v'}+D_w$, by division by $X-(1+p)$ and $(1+p)^m\equiv1\bmod p^n$. The image of $J'$ under this homomorphism has order
$$
            p^{\sum_r k_r}/|B_{v'}/(T B_{v'}+B_w)|.
$$
It is exactly the denominator of (5). Since $k_r=n-1$ for $r\in C_0$ and $k_r=n$ otherwise, this proves (4).

For normalization, apply the same determinant argument on the corresponding tame component of the local units of $F_n$ at $p$. The rationalized logarithm is the additive local field, a single regular $\Gamma$ summand on this tame component by the normal basis theorem. The roots of unity and valuation have different tame characters. Thus the local $T$-kernel modulo $p^n$ has order $p^n$. The actual Kummer field has degree $p^n$ already locally by the independent norm and norm-one directions. Hence whenever one actual source exists the localization map is onto this cyclic target. Prescribing a fixed generator there divides the count by $p^n$. The actual field over $K$ is recovered uniquely by the anticyclotomic descent of the middle unit theorem.

As in §2 of that calculation, one may discard any pole with $u_r\ge1$ and $p^{u_r-1}[C_r]=0$ in the indicated class group: all its $\Gamma$ translates then satisfy this too, so its valuations can be removed by subtracting $p^n$ times an element of $U$. In particular if $C_0$ is empty and $B_{v'}=0$, the only possible actual Kummer line is the ordinary unit line, even for nonintegral sources.
