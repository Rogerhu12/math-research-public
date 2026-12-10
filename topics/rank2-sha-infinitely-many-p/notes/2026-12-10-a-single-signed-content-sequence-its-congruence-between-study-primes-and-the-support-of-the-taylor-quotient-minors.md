# A single signed content sequence, its congruence between study primes, and the support of the Taylor-quotient minors

Use the original marked theta derivatives $h_n=D^nC(0)$ and the integer $v_n=h_n/D(n)$ of [the exact inert factorial content](2026-12-10-the-exact-inert-factorial-content-of-the-original-theta-jets-and-the-collective-cost-of-the-six-step-reference.md). As there, remove a fixed finite set $S$ including the small primes and let $\chi=\chi_{\mathbf Q(\sqrt{-3})}$. For every positive $N$ set
$$
             B_N=\gcd_{j\ge1}|v_{Nj}|\quad\text{away from }S,\qquad
                    \beta_N=\chi(B_N) B_N .
$$
The gcd is the positive generator after removing its $S$-parts. There is a nonzero term even for $6\nmid N$, by the order-two theorem on the progression of multiples of $\operatorname{lcm}(6,N)$. The integer $B_N$ divides $B_{ND}$ for every positive $D$ and is unchanged by deleting any finite prefix. We identify its entire local valuation and the other prime factors which can change in a step of $q$.

## The exact local tube

Fix a retained good prime $q$, put $Q=q-\chi(q)$, $g=\gcd(N,Q)$, and $b=v_q N$. For each $0\le i<Q$ divisible by $g$ use the following analytic function on $\mathbf Z_q$:
$$
 L_{q,i}(z)=
 \begin{cases}
   \displaystyle\int_{\mathbf Z_q^\times}\omega(x)^i
        \exp(z\log\langle x\rangle)\,d\nu(x), &q\ \mathrm{split},\\
   M_{q,i}((z-i)/Q), &q\ \mathrm{inert}.
 \end{cases}                                                        \tag{1}
$$
Here $\nu$ is the true unit restriction, $\omega(x)$ the Teichmüller part and $M_{q,i}$ the inertia-normalized series of the linked factorial-content proof. Identically zero functions have infinite valuation. Then
$$
                 v_q B_N=
     \min_{\substack{0\le i<Q\\g\mid i}}\ 
     \min_{z\in q^b\mathbf Z_q} v_q L_{q,i}(z).                      \tag{2}
$$
Indeed the positive integers $Nj$ in the class $i\bmod Q$ are dense in $q^b\mathbf Z_q$: after imposing one congruence on $j\bmod Q/g$, one can impose its $q$-power congruences independently. At each such $z=Nj$ the valuation in (1) equals that of $v_{Nj}$. In the split case the Igusa period and the Euler factor in the unit moment are units and $D(Nj)$ is a $q$-unit. In the inert case this is the exact removal of $(Nj)!/(q\lfloor Nj/Q\rfloor)!$ at $q$. Taking minima gives (2), since nonzero valuations recur on a neighborhood and the minimum is finite. In particular $v_qB_N$ depends only on $(g,b)$, including at all nonnative classes.

For each $g\mid Q$ put
$$
                t_{q,g}=\min_{g\mid i}\operatorname{ord}_{z=0}L_{q,i}(z)
                      \qquad(0\le i<Q).
$$
At least one of these germs is nonzero by (2). For all sufficiently large $b$ the right side of (2) is exactly $b t_{q,g}+c_{q,g}$. To verify this, take the first nonzero Taylor coefficient of each nonzero analytic germ. On a sufficiently small disk it dominates after division by the appropriate power of $z$, so its valuation plus $b$ times the order is the minimum there, attained at $z=q^b$. The minimum of this finite collection of affine functions eventually has the asserted form. For $g=Q$ only the true native germ remains. It has order one precisely at a finite whole usual primary group and has order at least two otherwise by [the two native comparisons](2026-12-10-one-quotient-of-two-original-theta-taylor-coefficients-at-split-and-inert-primes.md).

## The full rational-integer congruence

Fix $D$ prime to $q$, set $g=\gcd(D,Q)$ and let $a$ tend to infinity. Then, for all sufficiently large $a$,
$$
          \frac{\beta_{Dq^a}}
               {(\chi(q)q)^{t_{q,g}}\beta_{Dq^{a-1}}}
                       \in 1+q^a\mathbf Z_q .                        \tag{3}
$$
The quotient $B_{Dq^a}/B_{Dq^{a-1}}$ is a positive integer divided by no other primes. At $q$ its valuation is eventually exactly $t_{q,g}$ by (2). For every other retained prime $\ell$, its two local tubes in (2) have the same $\ell$-depth, and the tame gcd can change only if $q^a\mid\ell-\chi(\ell)$. Each such factor satisfies $\chi(\ell)\ell\equiv1\bmod q^a$. Multiplication of all of them with their actual multiplicities proves (3). The signed integers
$$
                     (\chi(q)q)^{-a t_{q,g}}\beta_{Dq^a}
$$
therefore converge in $\mathbf Q_q^\times$. Their consecutive ratios lie in $1+q^a\mathbf Z_q$ from some point onward, and their valuations are eventually constant. The congruence accounts for the entire changing integer content, including its positive and negative CM splitting signs.

A version with all prime-power directions at once uses the rational number
$$
                    P_N=\prod_{d\mid N} B_d^{\mu(N/d)} .
$$
If a retained $\ell\nmid N$ occurs in its numerator or denominator, then $N\mid\ell-\chi(\ell)$. If $\ell\mid N$, the corresponding necessary condition is $N/\ell^{v_\ell N}\mid\ell-\chi(\ell)$. To prove both assertions, pair the divisors with the two largest possible exponents at each prime $q\mid N$ with $q\ne\ell$ in the Möbius sum for $v_\ell P_N$. The two $v_\ell B_d$ coincide whenever $v_q(\ell-\chi(\ell))<v_qN$, by (2). At most one retained prime dividing $N$ can satisfy the exceptional condition: if $\ell_1<\ell_2$ both did, the larger odd prime would divide $\ell_1\pm1$. No assertion that $P_N$ is integral is needed.

## One support for every admissible minor

For $90\mid N$ use $J^{(6)}_m(N)$ for the genuine Hankel numerator ideal formed from $K_{Nt}/t^2$, $K_n=h_6[z^n]C/[z^{n+6}]C$, with all sums $t\ge2m$. Then
$$
                q\notin S,\quad q\mid J^{(6)}_m(N)
                        \quad\Longrightarrow\quad q\mid B_N           \tag{4}
$$
for all $m$. In particular all sizes have one and the same effective superset of primes, with $\log B_N=O(N\log(2N))$. For the latter assertion take a fixed sufficiently large exponent $a$ at 89. The known simple zero of $M_{89,0}$ implies $h_{89^aN}\ne0$ for every $90\mid N$. The positive integer $B_N$ divides this nonzero integer, whose logarithmic size has the claimed bound by the Gaussian estimate for $C$.

For (4) suppose $q\nmid B_N$. One of the functions in (1) is a unit somewhere in its tube. In fact its reduction is constant: in the split case $\exp(z\log\langle x\rangle)\equiv1\bmod q$ at every integer $z$ and hence on $\mathbf Z_q$; in the inert case $M_{q,i}\equiv h_i/i!\bmod q$ there. The index $i$ is nonzero since the native constant is zero. Because $90\mid N$, $6\mid g$ and in particular $i<q$. Thus the numerator on the entire chosen class is a unit, up to the explicit geometric and factorial factors in the Taylor quotient. The interpolation formula on that class has a numerator nonzero at $z=0$. In the ordinary case it includes $(z+1)\cdots(z+6)$, a unit at zero. In the second case of the inert identity (2) in the linked quotient source the additional factor is $(1+(z-i)/Q)\gamma^{-1}$, nonzero at zero since $i<Q$. The denominator function is not identically zero since the indices $Nj$ in that class give actual nonzero $h_{Nj+6}$. At a split prime use the character $\omega^{i+6}$ for this denominator; the positive-weight Euler factors tend to one at positive indices tending to infinity in the real ordering. These facts give a pole at zero of order at least two after division by $t^2$, for $z=Nt$. A denominator vanishing at zero can only raise this order.

Set $e=Q/g$. Take a positive integral step $e k$ so that, for all $0<|d|\le m-1$, the denominator at $z=N d e k$ is nonzero in the chosen interpolation. Such $k$ exist since a nonzero analytic function on this closed $q$-adic disk has finitely many zeros, and $d e N$ is nonzero. Take central sums $T$ satisfying $NT\equiv i\bmod Q$ and $T\to0$ $q$-adically, with $T$ as large a positive integer as necessary for the tail. This is possible since $e$ is prime to $q$. Use two increasing lists of step $e k$ with central reverse diagonal $T$. Every entry lies in the same chosen class. The off-diagonal entries stay bounded at the finitely many prescribed offsets. The valuations of the central entries tend to $-\infty$. For split $q$ the Euler factors tend to one, and a denominator which tends to zero in the analytic quotient remains nonzero at each actual index. The reverse diagonal therefore determines the valuation of a genuine negative-valuation minor for all sufficiently large central sums. Its reduced numerator is a unit, proving (4).

Finally the known factor in $K_n=h_6 T(n)v_n/v_{n+6}$ is actually the positive integer
$$
   T(n)=(n+1)\cdots(n+6)\,\frac{D(n)}{D(n+6)}
       =\prod_{s=1}^6 (n+s)_{+}
          \prod_{s=1}^6\prod_{\substack{\chi(\ell)=-1,\ \ell\notin S\\
                                          \ell+1\mid n+s}}
                     \ell^{\,1+v_\ell(n+s)} .
$$
Here $(k)_+$ denotes the part of $k$ supported on split primes or on $S$. This is the exponent-difference calculation of the inert-factorial source. Every denominator of $K_n$ thus comes from the true residual integer $v_{n+6}$. Statement (4) controls the primes supporting the numerator ideal. Estimates sharp enough for the combined exponents at those primes, or a uniform sufficiently small height bound on $B_N$, are still needed for the original infinitude assertion.
