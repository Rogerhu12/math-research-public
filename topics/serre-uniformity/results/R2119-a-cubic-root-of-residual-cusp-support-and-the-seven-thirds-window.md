# A cubic root of residual cusp support and the seven-thirds window

**Theorem (proved).** Uniformly over the coefficient fields and fixed nonzero cusp frequencies of [the power support theorem](R2119-a-power-lower-bound-for-the-surviving-principal-types-at-every-cusp-in-every-tame-characteristic.md), for either parity,
$$
                               m_s\gg p^{1/3}.                      \tag{1}
$$
Consequently on either applicable row of [the angular second moment theorem](R2119-an-angular-second-moment-and-the-nine-fourths-conductor-window-for-every-actual-denominator.md), including the dyadic and $p$-ramified cases, for every $\epsilon>0$ and sufficiently large actual $p$,
$$
                 D\le p^{7/3-\epsilon}
                         \quad\Longrightarrow\quad j(E)\in\mathbf Z,
                                                                         \tag{2}
$$
where $D$ is the conductor with $p$ removed. The implied constants in (1) are absolute.

## 1. Separating the two terms of a product

As in the linked support theorem work in the given coefficient field with the single primitive $p$th root $\zeta$. Put
$$
      C(z)=\zeta^z+e\zeta^{-z},\quad
      g(y)=C(Ay+B/y),\quad S=\operatorname{sp}(g),\quad |S|=m_s,
$$
where $e=\pm1$, $AB\ne0$, and $\operatorname{sp}$ denotes multiplicative character support. The set $S$ is stable under inversion, so $g^2-2e$ has support contained in $S^2$. For $t\ne0,\pm1,\pm4$, multiply $g(y)$ by $(g^2-2e)(ty/2)$. This gives the sum
$$
     U_t(y)+V_t(y)=
 C\big(A(1+t)y+B(1+4/t)/y\big)+
 C\big(A(1-t)y+B(1-4/t)/y\big)                                      \tag{3}
$$
with support contained in $S^3$. The same is true on replacing $t$ by $4/t$. That replacement dilates the two summands separately, by
$$
        u=\frac{1+4/t}{1+t},\qquad v=\frac{1-4/t}{1-t}
$$
respectively. Thus at a character $\chi\notin S^3$ the two coefficients have zero sum, and the sum after multiplication by $\chi(u),\chi(v)$ also vanishes. Both coefficients vanish if $\chi(u/v)\ne1$.

The rational function
$$
              u/v=\frac{(t+4)(1-t)}{(t-4)(1+t)}
$$
is nonconstant of degree at most two. Discard parameters where its order is at most $\sqrt p$. There are at most $2\sqrt p\,\tau(p-1)$ such parameters by cyclicity. For all remaining parameters, every character trivial on $u/v$ has order at most $\sqrt p$. Let $L$ be the common set of characters of those small orders; $|L|\le\sqrt p\,\tau(p-1)$. In particular **each** $U_t$ has support in $S^3\cup L$, with the same set for all retained $t$. By dilation, so does
$$
           y\longmapsto C(Ay+B r/y),\qquad
                     r=(1+t)(1+4/t)=5+t+4/t .
$$
The set $\mathcal R$ of such $r$ has size at least $(p-o(p))/2$ since the parametrization has fibres of size at most two.

## 2. Linear rank over the residue field

Consider the matrix with rows $y\in\mathbf F_p^\times$, columns $r\in\mathcal R$, and entries $C(Ay+B r/y)$. Its rank $d'$ is at most $|S^3|+|L|$. Choose $h\ne0$ such that
$$
           |\mathcal R\cap(\mathcal R-h)|
                 \ge |\mathcal R|(|\mathcal R|-1)/(p-1)
$$
by averaging differences. On this intersection stack the matrix at $r$ with the matrix at $r+h$. The stacked rank is at most $2d'$. For each $y$ the two rows are the two linear combinations of the exponentials with opposite phases, with coefficient matrix
$$
              \begin{pmatrix}1&e\\
                \zeta^{Bh/y}& e\zeta^{-Bh/y}\end{pmatrix}.
$$
It is invertible since $2Bh/y\ne0$. Taking row combinations and scaling now gives the rows $(\zeta^{B r/y})_r$ on the intersection. This matrix has full column rank: complete the columns to the additive line by extending a putative dependence by zero. Its Fourier transform vanishes at every nonzero frequency, so the extended vector is constant, and the intersection is a proper subset since $r=0$ was excluded. This uses only invertibility of $p$ in the coefficient field.

It follows that $2(m_s^3+\sqrt p\,\tau(p-1))\ge p/4-o(p)$, proving (1). In fact $|S^3|\ge p/8-o(p)$. The argument separates the two phases in (3) before taking a rank; a large complex norm of a minor alone would not suffice for the residual assertion.

## 3. Consequence for the original point

At a denominator prime the individual-block implication from R1923, recalled in the first linked proof, forces $\gg p^{1/3}$ indexing characters with identically vanishing central values after omitting at most two characters. But the angular moment bounds their number by $O_\kappa(p^\kappa(1+D/p^2))$ for any fixed $\kappa>0$, since each such moment vanishes. Take $\kappa<\min(1/3,\epsilon)$ to obtain (2).
