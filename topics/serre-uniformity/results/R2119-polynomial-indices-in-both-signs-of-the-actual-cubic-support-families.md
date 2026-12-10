# Polynomial indices in both signs of the actual cubic-support families

**Proved.** Let $\eta>0$. Put
$$
 \alpha=\min\{1/100,\eta/(16(1+\eta))\},\qquad
 \delta=\alpha/200,\quad \gamma=4\delta .
$$
Use either splitting of $p$ in $M=\mathbf Q(\sqrt{-3})$, the genuine $x,w_x,R_x,C\asymp1+R_x$ of [the cubic-support theorem](R2119-a-cubic-support-bound-for-the-actual-invariant-independent-of-the-rotation-field.md), and $m_0=p+1$ for inert $p$, $m_0=(p-1)/2$ for split $p$. For every $b\mid m_0$ coprime to six and satisfying $6b\le p^\delta$, take the original specified cubic half of the characters of exact order $m_0/b$. If $p>c_\eta(1+C)^{1+\eta}$, then in the positive-sign case the orbit contains a nonzero central value. In the negative-sign case it contains a nonzero central derivative. The corresponding multiplicities in the specified CM point space are zero and one, respectively.

This allows the index to grow as a fixed positive power of the original exceptional level for every fixed conductor exponent window. At the pole one may delete **any** collection of complete primary factors at primes $\ell\ge5$ with product $D$ satisfying $6D\le p^\delta$, by applying the result separately to all $b\mid D$. For an original nonintegral invariant this gives $w_x=+1\Rightarrow p\ll_\eta (1+R_x)^{1+\eta}$ under the respective numerical test below. The marked first-coefficient tests of [the growing-orbit theorem, §5](R2119-removing-short-split-prime-directions-in-growing-original-coefficient-orbits.md) then only require the prime-order differences outside $D$, at the same actual pole and frequency. In particular the split test has $L=2^{1+\#\{\ell\mid m_0:\ell\nmid D\}}$ and $\sqrt p>2^L(L+2)$, and the inert test has $L=2^{\#\{\ell\mid p+1:\ell\nmid D\}}$ and $p>2^L(L+2)$. These are finite geometric conditions on the positive-sign pole conclusion; no factor-count restriction enters the two central means.

### 1. Scales and the individual line formula

Put $P=\log p,\ Y=P^4$. We use the exact signed split-ideal coordinates of [the growing-orbit theorem, §1](R2119-removing-short-split-prime-directions-in-growing-original-coefficient-orbits.md). In detail, choose one prime over each rational split prime $\ell\nmid m$, where $m=\mathrm{rad}(p^2 C^2)$. Every ideal prime to $m$ is $(h)\mathfrak a_v$, with $h>0$, where the sign of $v_\ell$ selects the prime or its conjugate and $|v_\ell|$ is its exponent. Inert primes enter $h$ and the ramified prime over three is omitted. Then
$$
     \lambda(v)=\sqrt{N\mathfrak a_v}=\prod_\ell\ell^{|v_\ell|/2},
     \qquad K(v)=1/\lambda(v).
$$
The unitary Hecke phase $\xi_\theta(v)$ is a character of this additive exponent group. On projective unit residue lines the character varying over the specified coefficient orbit has quotient period $t_0=(m_0/b)/3$ and kernel size $a\le6b\le p^\delta$. In the split case the two nonunit lines are absent. Put $W(v)=\mathrm{Avg}_\theta\xi_\theta(v)$. The normalized Ramanujan calculation bounds its absolute value on a quotient class of order $d$ by $1/\varphi(d)$, and its absolute mass over the projective lines is at most $a2^{\omega(t_0)}$; the same bounds apply to translated classes. The true local signs, conductor and specified CM line are those in §1 there. The only increasing-order check at $p$ still holds since $m_0/b\gg p^{1-\delta}$.

Write $u=2\pi/(Cp)$, $L_m(s)=L(s,\chi_{-3})\prod_{\ell\mid m}(1-\chi_{-3}(\ell)\ell^{-s})$, $B=-\gamma_E-\log u+2L_m'(1)/L_m(1)\asymp P$. For each shift $t$, the half-average of $\xi_\theta(t)L(\Phi_\theta,1)$ in the positive case, or of $\xi_\theta(t)L'(\Phi_\theta,1)$ in the negative case, has truncated main part
$$
 L_m(1)\sum_{\lambda(v)\le p^{1/10}} W(v+t)K(v)
       \begin{cases}1 &(+),\\B-2\log\lambda(v)&(-).\end{cases}
 \tag{1}
$$
The proof of that §1 gives uniformly in $t$ the absolute error
$$
 O\big(p^{-3/10}+a2^{\omega(t_0)}\sqrt{C/p}
        +a2^{\omega(t_0)}p^{-1/10}(1+P)(1+\log\log(3C^2))\big).
 \tag{2}
$$
Indeed summing the positive or $E_1$ rational multiples $h$ on each short primitive line has error $O(2^{\omega(m)}\sqrt u)$ per direction, all other points on that lattice cost $O(\sqrt{C/p})$ per weighted line, and longer shortest lines use their reciprocal length. The short primitive $\mathfrak a_v$ are unambiguous by the lattice determinant argument. More generally, for all $\lambda(v)\le p^{1/10+\alpha}$, distinct such directions give distinct projective residue lines up to a fixed unit factor: congruent lines have determinant $O(p^{1/5+2\alpha})<p$, so the generators are rationally proportional and the primitive ideal direction is unique. The estimate $2^{\omega(t_0)}=p^{o(1)}$ and $C\ll p^{1/(1+\eta)}$ will be used with (2).

### 2. Truncating a larger Euler product in the correct weighted norm

On the split axes $\ell\le Y$, $\ell\nmid m$, put $\rho=\ell^{-1/2}$, and define the finite coefficients $m_t$ by the product
$$
          \sum_t m_t X^t=
          \prod_\ell\frac{1+\rho^2-\rho(X_\ell+X_\ell^{-1})}{1-\rho^2}.
 \tag{3}
$$
Use as weight on the actual coefficient orbit the polynomial truncated to $\lambda(t)\le p^\alpha$ and evaluated at $\xi_\theta$. Its absolute mass is at most $p^{\alpha+o(1)}$. Indeed $|m_t|\le K(t)\prod_{\ell\le Y}(1+\rho^2)/(1-\rho^2)\ll K(t)(\log(2Y))^{O(1)}$. The number of primitive directions up to length $R$ is $O(R^2)$, and hence their summed reciprocal lengths are $O(R)$. Multiplying (2) by this truncated absolute mass still gives $O_\eta(p^{-c_\eta})$, by the chosen $\alpha,\delta$.

Two other estimates concern the *full* finite product. First, for any $g$ in the exponent group,
$$
       (|m|*K)(g)\le K(g)\,2^{\omega(N\mathfrak a_g)}
                         (\log(2Y))^{O(1)} .
 \tag{4}
$$
At a tame small axis with $g_\ell=0$ the ratio to $K_\ell(0)$ is $(1+3\rho^2)/(1-\rho^2)$; at $g_\ell\ne0$ it is $2(1+\rho^2)/(1-\rho^2)$. Multiply these bounds. Second,
$$
     \sum_{\lambda(t)>p^\alpha}|m_t|K(t)(1+P+\log\lambda(t))
                                \ll p^{-\alpha/4+o(1)} .
 \tag{5}
$$
On this tail insert $p^{-\alpha/4}\lambda(t)^{1/4}$, and absorb the logarithm in $O(P\lambda(t)^{1/16})$. By (3) the logarithm of $\sum_t|m_t|\lambda(t)^{-1+5/16}$ is $O(\sum_{\ell\le Y}(\ell^{-1}+\ell^{-1+5/32}))=O(Y^{5/32}+\log(2Y))=o(P)$. This proves (5). The reciprocal-length factor in (5) is essential at this $Y$.

In the weighted main sum (1) write $g=v+t$. For $\lambda(g)>p^\gamma$ retain only the absolute values in the original truncated range of $v,t$ and apply (4) to bound the inner sum over $t$. All these $g$ have $\lambda(g)\le p^{1/10+\alpha}$, and the possible logarithmic multiplier is $O(P)$. The short-line injection and (1)'s Ramanujan mass give a total $O(p^{\delta-\gamma+o(1)})$ before the common factor $L_m(1)$. Here $2^{\omega(N\mathfrak a_g)}=p^{o(1)}$ uniformly. On the remaining $\lambda(g)\le p^\gamma$, every retained $t$ gives $\lambda(g-t)\le p^{\alpha+\gamma}<p^{1/10}$. Extend the sum over $t$ to (3). Since $K(g-t)\le\lambda(g)K(t)$ and $\log\lambda(g-t)\le\log\lambda(g)+\log\lambda(t)$, (5) and the same mass bound give a total $O(p^{-\alpha/4+\gamma+\delta+o(1)})$ for either sign before $L_m(1)$. The two exponents are negative with the constants above.

Thus the weighted half-mean, to power-saving absolute accuracy, is (1) over $\lambda(g)\le p^\gamma$, with the kernel $K$ or $K(B-2\log\lambda)$ replaced by its exact full convolution with (3). Multiplication of $L_m(1)$ into any of the preceding errors costs $p^{o(1)}$. For $K$ the convolution gives $K(g)$ when all its small coordinates vanish and zero otherwise. Call these surviving exponents rough.

### 3. Rough vectors with none or one designated small prime

For every fixed shift $t$,
$$
 \sum_{\substack{v\ne0\ {\rm rough}\\\lambda(v)\le p^\gamma}}
                       K(v)|W(v+t)|=o(1).
 \tag{6}
$$
We also need
$$
 \sum_{\substack{\lambda(v)\le p^\gamma\\
   v\ {\rm has\ exactly\ one\ small\ prime}\ \ell,\ P<\ell\le Y,\\
   |v_\ell|=1,\ \text{all remaining prime factors}>Y}}
                   (\log\ell) K(v)|W(v)|=o(P).
 \tag{7}
$$
Here and throughout, prime factors in these statements are the actual split axes prime to $m$.

Consider a range $R\le\lambda(v)<2R$ and an exact order $d=d(v+t)$, using $t=0$ in (7). Its residues lie in a coset of the subgroup of size $ad$. Let $e=0$ in (6), $e=1$ in (7), and $k=\lfloor P/(20\log(2R))\rfloor$. Designate independently one side at each split prime and keep only the vectors whose prime factors all use designated sides. Each vector survives with probability at least $2^{-e}(2R)^{-2\log 2/\log Y}$. Fix a designation attaining this fraction.

Ordered products of $k$ retained primitive ideals remain primitive, have generator length at most $p^{1/20}$, and their projective residues belong to one coset of that same size $ad$. Equal residue lines force equal primitive ideal directions by the determinant bound. For each product, the total number of its rough prime occurrences is at most $2k\log(2R)/\log Y$, by its norm. In (7) it has also exactly $k$ small prime occurrences counted with multiplicity. Assigning individual occurrences to $k$ labeled slots therefore bounds its number of ordered decompositions by $k^{2k\log(2R)/\log Y+ek}$. This does not require distinct prime factors in a product. Taking $k$-th roots and restoring the discarded fraction yields
$$
 T_{R,d}\ll k^e (ad)^{1/k}
                      (2R)^{(2\log k+2\log2)/\log Y}.
 \tag{8}
$$
The constants are absolute. For $d\le(2R)^2$ and the present $R\le p^\gamma$, one has $T_{R,d}\ll k^e R^{2/3}$ for sufficiently large $p$. Indeed $k\ge P/(40\log(2R))$, hence $a^{1/k}\le(2R)^{40\delta}$, $d^{1/k}\le(2R)^{100\gamma+o(1)}$, and the last exponent of (8) is at most $1/2+o(1)$. The stated choices give $40\delta+100\gamma<1/6$.

Use $\sum_{d\le X}1/\varphi(d)\ll\log(2X)\log\log(3X)$. The dyadic contribution of these orders with weight $K$ is $O(k^e R^{-1/3}\log(2R)\log\log(3R))$. At $d>(2R)^2$ all vectors can be counted once in the $O(R^2)$ disk; the bound $1/\varphi(d)\ll\log\log(3R)/R^2$ gives $O(\log\log(3R)/R)$. In (6) the dyadic summation starts at $R\ge\sqrt Y/2$ and $e=0$. In (7) it starts at $R\ge\sqrt P/2$, $k\le P$, and the extra factor is at most $\log Y=4\log P$. The resulting bounds are respectively $o(1)$ and $o(P)$. This proves both estimates uniformly in the shift where one occurs.

### 4. Finishing both signs

For the positive sign the unit contributes one and (6) gives $o(1)$ after removing $L_m(1)$. Thus the weighted positive half-mean is nonzero, since $L_m(1)\gg(1+\log\log(3C^2))^{-1}$.

For the negative sign the $B$-term is $B(1+o(1))$. The rough part of $m*(K\log\lambda)$ costs $o(P)$ by (6) times the bound $\log\lambda\ll P$, and is zero at the unit. The small-axis part is given by the exact one-axis convolution in §4 of the growing-orbit theorem: on an individual small axis its coefficients before multiplication by $\tfrac12\log\ell$ are $-2\rho^2/(1-\rho^2)$ at zero and $\rho^{|j|}$ for $j\ne0$, with the other small axes all forced to zero. The remaining crude estimates must be taken on the actual ranges. The zero and the $|j|\ge2$ cases cost $O(\sum_{\ell\le Y}\log\ell/\ell)=O(\log Y)$, using (6) with each fixed small-axis shift and including the rough unit. For $|j|=1,\ell\le P$ the same bound is $O(\sum_{\ell\le P}\log\ell/\sqrt\ell)=O(\sqrt P)$. For $|j|=1,\ P<\ell\le Y$, the small and rough vectors taken together have exactly the form (7), and their absolute contribution is $o(P)$. All length cutoffs are preserved since the small and rough coordinates have disjoint prime supports. This proves that the weighted negative half-mean is nonzero as $B\asymp P$.

If every value, respectively derivative, on the given orbit vanished, its weighted mean would vanish. The original rank conclusions now follow from the same rank-zero or rank-one input and quadratic self-twist as in the growing-orbit theorem. The negative branch supplies a multiplicity-one condition without treating a single non-torsion evaluated point as a contradiction.