# Many small dual ideals sharing one enhanced Artin value

**Theorem (proved).** Use any nonempty collection of actual exceptional primes $p>37$ for one non-CM $E/\mathbf Q$ with the same nonsplit Cartan quotient field $K$ of discriminant $-D$ and class number $h>1$. At each take an attained depth $h_p$. Put
$$
       P_0=\prod_p p^{h_p},\qquad P=\prod_p p^{k_p},\qquad
       k_p=\min(2h_p,\min_{q:\ v_q(j(E))<0} v_p(-v_q(j(E)))) ,
$$
with empty minimum infinite. Then $P_0\mid P\mid P_0^2$. On fractional ideals prime to $P$ write $\Phi$ for the CRT product of the actual twelfth-power diagonal characters at the enhanced depths, oriented so that
$$
        \Phi((z))=z^{12}\pmod{P\mathcal O_K}
$$
for all $P$-units $z\in K^\times$. These characters and the pole assertion follow from [R2118, §4](R2118-effective-same-class-primes-and-all-original-Cartan-depths.md).

Suppose $P\ge D^{2/5}$ along a sequence with $D\to\infty$. Then for a single integer $1\le r\le D^{o(1)}$ there are integral ideals $I$ in at least $D^{1/2-o(1)}$ **distinct ordinary classes** such that
$$
            NI\le D^{1+o(1)},\qquad NI\equiv Dr^2\bmod P .          \tag{1}
$$
For each choose an integral ideal $\mathfrak b$ prime to $P$ in its class and write $I=(z)\mathfrak b$. We have, even if $r$ is not a unit,
$$
                 z^{12}\Phi(\mathfrak b)\equiv
                        (r\sqrt{-D})^{12}\pmod{P\mathcal O_K}.     \tag{2}
$$
This is well-defined since $z$ is integral locally at $P$ and changes by the inverse of the factor changing $\mathfrak b$. In particular the left side extends the Artin value to ideals divisible by primes of $P$, in the indicated multiplicative sense. There is no assertion of invertibility for this extension.

## 1. Shortening the prime sample

We give details because the size of the split primes matters for excluding three-dimensional trace lattices. Write $\chi$ for the primitive quadratic character of $K$, $H=L(1,\chi)$, and $a=1*\chi$ for the ideal counting function. We use $H=D^{o(1)}$ in the two-sided sense by the elementary upper bound and Siegel's lower bound as in [many trace planes](R2119-many-trace-planes-and-the-class-number-divisor-in-the-whole-enhanced-product.md). The constants involving that lower bound are ineffective.

For some fixed $\delta>0$,
$$
          A(t):=\sum_{l\le t}a(l)=Ht+O(tD^{-\delta})
                                      \quad(t\ge D^{0.27}).        \tag{3}
$$
Indeed D. A. Burgess, [*On character sums and L-series II* (1963)](https://doi.org/10.1112/plms/s3-13.1.524), gives $\sum_{l\le u}\chi(l)\ll uD^{-\delta_1}$ for $u\ge D^{0.26}$ with some $\delta_1>0$: apply the cube-free bound $O_\varepsilon(u^{1-1/b}D^{(b+1)/(4b^2)+\varepsilon})$ with $b=50$ and sufficiently small $\varepsilon$. Split into residue classes modulo eight and invert eight on the odd part of the conductor as in [the four-character estimate, §1](R2119-a-four-character-burgess-witness-for-the-actual-binary-field-with-all-poles-removed.md). Up to $D^2$ use the bound or complete periods, and thereafter periodicity. Split the convolution at $Z=D^{0.26}$ on the character variable. Its initial part is $t\sum_{l\le Z}\chi(l)/l+O(Z)$, with tail in the coefficient $O(D^{-\delta_1}\log D+D^{-1})$ by partial summation. For the rest sum over the other variable $j\le t/Z$, bounding the inner sum by $O((t/j)D^{-\delta_1})$ up to length $D^2$. For longer inner sums use periodicity on the full initial sum and the same estimate on the subtracted sum to $Z$, giving in total $O(t/D+tD^{-\delta_1})$ there. This proves (3) after reducing the saving.

Take
$$
               Y=D^{0.51},\qquad X_1=D^{0.78},\qquad X_2=D^{0.79}.
$$
Partial summation in (3), using $A(t)\ll t\log(2t)$ below its range, gives
$$
 \frac1X\sum_{l\le X}a(l)\log l=H(\log X-1)+O(D^{-\delta_2})
                                      \quad(X=X_1,X_2)
$$
for some $\delta_2>0$. The left side equals
$$
          \frac1X\sum_{q^a\le X}(1+\chi(q)^a)\log q\, A(X/q^a)
$$
where $q$ runs through rational primes and the exponent $a\ge1$ is a summation index. This is the logarithmic derivative identity for $\zeta(s)L(s,\chi)$. Subtract the expression at $X_1$ from that at $X_2$. The terms $q^a\le Y$ cancel to a power-saving error by (3). The remaining sum at $X_2$ alone is therefore $\gg H\log D$ by positivity. Powers $a\ge2$ contribute $O(D^{-\delta_3})$ for some $\delta_3>0$ by $A(t)\ll t\log(2t)$ and the reciprocal prime-power tail (already summing over integer bases gives $O(Y^{-1/2}\log^2 X_2)$ before logarithmic weights). Ramified primes above $Y$ also give a power saving since there are $O(\log D)$ of them. Thus
$$
                    \sum_{Y<q\le X_2,\ \chi(q)=1}\frac1q
                                \gg H/\log D .
$$
For some dyadic interval $(T,2T]$, truncated at $X_2$ and starting no lower than $Y$, there are at least $T D^{-o(1)}$ distinct split primes. Every split true pole is $1\bmod P_0$ by R2118. Since $P_0\ge D^{1/5}$, discarding them all costs $O(1+T/P_0)$ primes.

## 2. Graphs in many classes

Orient each remaining prime by choosing one of its prime ideals $\mathfrak q$. In any one ordinary class the number of chosen primes is $O(1+T/\sqrt D)$. Indeed multiply by a fixed integral ideal $\mathfrak b$ in the inverse class of norm $B$ prime to $P$, and choose generators $\gamma_i$ of $\mathfrak b\mathfrak q_i$. The vectors $\gamma_i/\sqrt B$ have lengths at most $\sqrt{2T}$ in the lattice $\mathfrak b/\sqrt B$ of covolume $\sqrt D/2$. Distinct rational prime norms prevent collinearity, so their angles modulo $\pi$ are separated by $\gg\sqrt D/T$. As $h=D^{1/2+o(1)}$ by the class number formula, at least $D^{1/2-o(1)}$ different classes each have $t\ge (T/\sqrt D)D^{-o(1)}$ primes. To see this take the threshold half the average and use the individual upper bound for those above it.

Within each such class for each $\mathfrak q_i$ let $c_i$ be the CRT diagonal value at the common good Frobenius lift of R2118 §4. Then
$$
       c_i^{12}=\Phi(\mathfrak q_i),\quad
       \operatorname{Tr}c_i=a_i,\quad Nc_i=q_i\pmod P ,
                    \qquad |a_i|\le2\sqrt{q_i},
$$
where the $a_i$ are integers. Thus $(c_i/\gamma_i)^{12}=\Phi(\mathfrak b)^{-1}$. The [many trace planes theorem](R2119-many-trace-planes-and-the-class-number-divisor-in-the-whole-enhanced-product.md) gives $P\le D^{1/2+o(1)}$. Since $12^{\omega(P)}=D^{o(1)}$, retaining $t'\ge (T/\sqrt D)D^{-o(1)}$ rows makes $c_i/\gamma_i$ a common residue $\lambda$ modulo $P$ with $N\lambda=B^{-1}$.

The points $(\gamma_i/\sqrt B,a_i)$ now lie on a graph modulo $P$. If they span three real dimensions their generated lattice has covolume at least $P\sqrt D/2$, as every integer three-row determinant in ideal coordinates is divisible by $P$. Packing as in [the trace-plane argument](R2119-a-trace-plane-and-a-near-linear-discriminant-bound-for-every-nonprincipal-rotation-field.md) gives
$$
               t'P\sqrt D\ll T^{3/2},\qquad
               P\ll\sqrt T D^{o(1)}\le D^{0.395+o(1)},
$$
impossible. For the packing, three independent rows in the ball of radius $\sqrt{10T}$ give covering radius at most $3\sqrt{10T}/2$ by rounding, so all the cells centered at the given rows fit in a ball of comparable radius. There are at least two rows because $T\ge D^{0.51}$. The projected rows span the plane, so there is an exact real linear functional $F$ with $F(\gamma_i/\sqrt B)=a_i$ on all retained rows.

## 3. A common scalar and its full ideal residue

Let $r$ initially depend on the class and be the index of the lattice generated by the $\gamma_i$ in $\mathfrak b$. The graph lattice has covolume $r\sqrt D\sqrt{1+\|F\|^2}/2$ by the area formula. The same packing in two dimensions gives
$$
                   r\sqrt{1+\|F\|^2}\ll T/(t'\sqrt D)=D^{o(1)} .
$$
There is $t_0\in K$ with $F(\gamma/\sqrt B)=\operatorname{Tr}(t_0\gamma)$ on $\mathfrak b$: the values on two independent elements are rational and the trace pairing is nondegenerate. Hence $\|F\|=2\sqrt B\,|t_0|$. On the full ideal $\mathfrak b$ the form $\operatorname{Tr}(rt_0\,\cdot)$ is integral and agrees modulo $P$ with $\operatorname{Tr}(r\lambda\,\cdot)$, because $r\mathfrak b$ is inside the lattice of retained rows. The trace dual is $(\sqrt{-D})^{-1}\mathfrak b^{-1}$, and at every prime of $P$ the pairing is perfect and $\mathfrak b$ is the full local order. Thus
$$
              I=(r\sqrt{-D}\,t_0)\mathfrak b\ \text{is integral},
              \qquad rt_0\equiv r\lambda\pmod P .
$$
Here $t_0\ne0$: otherwise $P\mid r$ by the unit property of $\lambda$, which contradicts $r=D^{o(1)}$. Its ideal has norm $Dr^2 B N(t_0)\le D^{1+o(1)}$, congruent to $Dr^2$ modulo $P$. The twelfth-power identity for $\lambda$ gives (2). Passing to inverse classes is a bijection and fixing $r$ costs only $D^{o(1)}$ by pigeonhole. This proves both assertions.
