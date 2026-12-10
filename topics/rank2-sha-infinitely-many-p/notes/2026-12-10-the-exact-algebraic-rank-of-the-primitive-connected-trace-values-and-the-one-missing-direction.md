# The exact algebraic rank of the primitive connected trace values and the one missing direction

**Proved.** At every sufficiently large split prime $p$ for $E_{225}$, and every $h\ge4$, write $G=(\mathbf Z/p^h)^\times$, $H=\ker(G\to(\mathbf Z/p^{h-1})^\times)$ and
$$
                       d=\frac{(p-1)^2p^{h-2}}{6}.
$$
Choose a primitive root $\xi$ of order $p^h$ and **two disjoint sets of prime representatives** $\mathcal A,\mathcal B$ of $G$. For either list take the vector of convergent raw primitive values from the [integer lift calculation](2026-12-10-the-full-connected-trace-defect-of-the-raw-euler-primitive-with-arbitrary-integer-lifts.md),
$$
       x_v=J_{\mathcal A}(\xi^v-1),\qquad
       y_v=x_v-\frac1p\sum_{u\in H}x_{uv}
                       +\frac1{|G|}\sum_{u\in G}x_u \qquad(v\in G).
$$
The subscript on the sum germ refers to the chosen list. Only rational operations on the resulting values enter $y_v$. Let $r_{\mathcal A}$ be the dimension of the span of the **numbers** $y_v$ over the algebraic numbers in the chosen $p$-adic field, and define $r_{\mathcal B}$ in the same way. Then
$$
 \max(r_{\mathcal A},r_{\mathcal B})=
 d+\begin{cases}
 1&\Sha(E_{225}/\mathbf Q)[p^\infty]\text{ finite},\\
 0&\text{otherwise}.
 \end{cases}                                                        \tag{1}
$$


There is also a **single small list** form of this statement, without using any logarithmic independence theorem. Put $q=1+p$, $D=p^{h-1}$. Index the classes by $\epsilon q^t$ with $\epsilon\in\mu_{p-1}$ and $0\le t<D$. Use the least positive integers
$$
    u_{\epsilon,t}\equiv\epsilon q^t
            (1+p^h\mathbf1_{(\epsilon,t)=(1,0)})\pmod {p^{h+1}}.       \tag{2}
$$
For this one list, the dimension over **each** of $\mathbf Q,\mathbf Q_p$ and $F=\widehat{\mathbf Q_p^{\rm nr}}$ equals the right side of (1). In fact the same holds over every intermediate field between $\mathbf Q$ and $F$. All the required values belong to $F(\xi)$. Equivalently, the rational matrix of operations giving the $y_v$ followed by the trace form gives the symmetric matrix
$$
           B_{v,w}=\operatorname{Tr}_{F(\xi)/F}(y_v y_w)
$$
of that exact rank over $F$.

## The genuine Fourier factors

Set $c_v=C(\xi^v-1)$ and $M$ equal to the right side of the integer lift formula (2) there. All $c_v$ are algebraic by that formula's proof. The original section is invariant under the six CM units: the series in additive coordinates has degrees divisible by six, and the corresponding integral formal substitutions act as $[u]$ in the Igusa disk. Thus $c_{uv}=c_v$ for $u\in\mu_6$. Its mean is zero: on every valuation shell the average of $\xi^{vx}$ over $v$ is constant and the mass of the shell is zero; the mass at zero is also zero by $\mu=\nu+\kappa[b]_*\mu$ and $\kappa\ne1$.

Write $\widehat c(\chi)=\sum_v\chi(v)c_v$ and similarly for other vectors. For $\chi$ primitive modulo $p^h$,
$$
 \widehat c(\chi)=\left(\sum_{v\in G}\chi(v)\xi^v\right)
                      \int_{\mathbf Z_p^\times}\chi^{-1}(x)\,d\nu(x).
$$
Indeed the inner classes vanish by primitivity and the change $v\mapsto vx$ handles units. The Gauss factor is nonzero, and for every such $\chi$ trivial on $\mu_6$ the integral is nonzero. Here we use the [split tame transfer, (6) and its ramified evaluation](2026-12-10-the-split-prime-support-of-the-original-hankel-ideals-from-tame-central-values.md) for the original target. The exponent on the tame units is divisible by six; the local sign there is positive and unchanged by the wild part. The principal parameter change is by a unit, so the wild order is exactly $p^{h-1}$. The [uniform third wild layer theorem, (1)](2026-12-10-the-third-wild-layer-and-all-deeper-positive-layers-uniformly-in-the-tame-character.md) applies because $h-1\ge3$.

For precision, the exponential in (6) need only be interpreted as a germ: if $A$ denotes the composed Katz series and $Z$ the target, both analytic on the open unit disk, the germ identity implies
$$
        (1+T)(A' Z-2AZ')=\beta A Z
$$
on the whole disk by uniqueness, with $\beta$ the constant exponent of (6). Since $A$ has a nonzero ramified value, neither series is identically zero. The residues of the logarithmic derivatives at every point of this disk give $\operatorname{ord} A=2\operatorname{ord} Z$. This avoids any use of the radius of a binomial series with exponent outside $\mathbf Z_p$.

The lift formula and the projection give
$$
 \widehat y(1)=|G|M,\qquad
 \widehat y(\chi)=\frac{\widehat c(\chi)}{|G|}
             \sum_{u\in\mathcal A}\chi^{-1}(u)\log_p u                \tag{3}
$$
for primitive $\chi$; all other nontrivial components vanish. Of the primitive ones exactly $d$ are trivial on $\mu_6$, by subtracting the sizes of the two successive quotients by $\mu_6$. In particular the surviving possible subspace in the index variable is defined by rational projections (six-unit invariance and the displayed projection defining $y$), of rank $d+1$. If $M=0$ its mean-zero part has rank $d$.

## Two prime lists over the algebraic numbers

For the two disjoint lists the logarithms of all primes together are independent over $\overline{\mathbf Q}$ by Brumer as in the lift proof. The $d$ primitive rows for each list in (3) are nonzero algebraic multiples of distinct Fourier rows, hence all $2d$ numbers are independent. The two spans intersect only in zero. Invertibility of the Fourier transform over $\overline{\mathbf Q}$ now proves (1): if $M\ne0$ at most one span contains it. Here and below the lift theorem gives precisely the stated interpretation of $M\ne0$.

## A single deterministic list over the unramified field

For (2) put $\lambda=\chi^{-1}(q)$, a primitive $D$th root of unity. The sum at the right of (3), before multiplying by $\widehat c(\chi)/|G|$, is congruent modulo $p^{h+1}\mathcal O_{\mathbf C_p}$ to
$$
  -\frac{D\log_p q}{1-\lambda}
                  \sum_{\epsilon\in\mu_{p-1}}\chi^{-1}(\epsilon)+p^h .
$$
This follows from $\sum_{t<D}t\lambda^t=-D/(1-\lambda)$ and the specified one extra digit. Its valuation is exactly $h-1/\varphi(D)$ on the trivial tame branch and $h$ on every other branch. Thus all $d$ primitive coordinates are nonzero simultaneously.

The ordinary Igusa isomorphism is defined over $\mathcal O_F$ (the connected height-one group has constant étale dual over this strictly henselian base), and $I$ is rational in the additive Taylor coefficients. Consequently all the combined convergent series are over $F$ and $y_v=\sigma_v(y_1)$ in $F(\xi)$, with $\sigma_v(\xi)=\xi^v$. The Galois group is $G$ by the Eisenstein polynomial of $\xi-1$. If $R=(y_{uv})_{u,v\in G}$ then $B=R^{\rm t}R$. After adjoining character values, $R$ takes the column $(\chi(v))_v$ to $\widehat y(\chi)(\chi^{-1}(u))_u$; it is symmetric. Hence $B$ acts by $\widehat y(\chi)\widehat y(\chi^{-1})$. The surviving set is inverse-stable. This proves the asserted trace rank, a lower bound on the $F$-dimension of the span of the numbers, and the matching upper bound over $\mathbf Q$ was proved by the rational projections above. The primitive factors and their exact logarithmic valuations still leave open the nonvanishing of the mean for infinitely many distinct primes.
