# Equivariant cubic products at exponent twelve and a ray class test for a single original point

Let $p\equiv1\bmod3$ be a sufficiently large nonsplit-normalizer prime of a non-CM curve over $\mathbf Q$. Use the three orbit products $U_i$ of [R2069, §1](R2069-determinant-cubic-and-quartic-units-near-quadratic-integral-height-and-depth-exclusions.md) and the cyclic cubic field $F$ of conductor $p$. Fix the character $\chi$ of order three and a generator $\zeta$ of its values. We allow both integral and nonintegral $J=j(E)$.

**Theorem.** There are products $V_i\in F$ with $V_i^p=U_i$ and $\sigma V_i=V_{i+1}$, where $\sigma$ is the automorphism advancing the three labels. In every diagonal norm frame their cusp leading terms have exactly the product coefficients at exponent twelve, without a variable root of unity.

For nonintegral $J$ the following additional assertions hold for the single original point. At every true pole $q$ put $m_q=-v_q(J)/p$, a positive integer. Take the reference cusp orders $v_i$ at exponent $12p$ and $r_i=v_i-v_{i+1}$ as in [the finite pole count](R2119-a-uniform-count-at-a-fixed-denominator-when-the-finite-poles-dominate.md), and set
$$
                        c_p=r_0^2+r_0r_1+r_1^2\asymp p^4 .
$$
One can choose a single prime $\mathfrak q$ over each $q$ in $F$ and write
$$
        \mathfrak A=\prod_{q}\mathfrak q^{m_q}
              =\mathfrak A_0\mathfrak A_1\mathfrak A_2
$$
with the three factors on disjoint supports, such that

* the ideal $\prod_{j=0}^2(\sigma^{-j}\mathfrak A)^{r_j}$ is principal;
* $\mathfrak B=\sigma^{-1}\mathfrak A/\sigma^{-2}\mathfrak A$ has order dividing $c_p$ in **each** ordinary ray class group of finite modulus $\mathfrak A_i$.

Moreover there is a nonzero rational integer $N_p$ depending only on the fixed coefficient data, with $\log|N_p|\ll p\log p$, such that for the specific generators of $\mathfrak B^{c_p}$ in the three ray tests, the congruence has **exact** valuation $m_q$ at every corresponding $\mathfrak q$ outside $N_p$. Formula (7) gives the precise correction even over $N_p$ when $m_q>v_q(N_p)$. The poles left out of (7) have total $\sum m_q\log q\ll p\log p$. The proof also improves the sufficient condition for the $3^{\omega(N)}$ count in the finite pole theorem by a factor $p$.

## 1. Lifts of the torsion vectors

For a color $O_i$ choose lifts $\tilde v\in\mathbf Z^2$ of its vectors $v$ such that for $s\in\ker\chi$,
$$
                       \widetilde{sv}\equiv [s]\tilde v\bmod p^2,
$$
where $[s]$ denotes the Teichmüller lift modulo $p^2$. Coordinatewise Teichmüller representatives, with zero lifted to zero, work. Define
$$
                        V_i=\prod_{v\in O_i}g_{\tilde v/p}^{12}.
$$
We use [Bajolet–Bilu–Matschke, *Computing integral points on $X_{\rm ns}^+(p)$*, Proposition 4.1, Theorem 5.1 and Proposition 5.4](https://arxiv.org/pdf/1212.0665). The three quadratic sums of vector coordinates vanish modulo $p$ by scaling with $s\in\ker\chi$ of square different from one. The exponent sum is divisible by twelve. These are the conditions for level-$p$ modularity, and the transformation formula transports the lifts by an integral matrix lifting each element of $\mathrm{GL}_2(\mathbf F_p)$.

The product is independent of the choice of lifts satisfying the displayed rule. Indeed write a second lift as $\tilde v+p k(v)$, with $k(v)$ integral. The translation law after taking twelfth powers gives a phase whose exponent modulo $p$ is, up to an overall sign, $6\det(v,k(v))$. Since $k(sv)\equiv s k(v)\bmod p$, the sum of the determinants over the color is equal to $s^2$ times itself for every such $s$, hence zero. The transported lifts also satisfy the rule, giving exact equivariance. Their $p$-th powers as products are the original $U_i$. The same Galois calculation as for $U_i$ now gives the assertions in $F$, since the norm multipliers are the determinants up to sign and $\chi(-1)=1$.

## 2. The leading coefficients in every diagonal frame

Use a frame with $Q(x,y)=C(y^2-\lambda x^2)$. The coordinatewise Teichmüller lifts may be replaced here by the least nonnegative representatives **in computing the product**. Indeed the translation phase above has a sum proportional to a difference of two sums of the form
$$
                  \sum_{(x,y)\in O_i} x k_2(y),\qquad
                  \sum_{(x,y)\in O_i} y k_1(x)
                   \qquad\bmod p .
$$
Both vanish by the separate sign symmetries of $O_i$. With the least representatives the leading phase in the product at exponent twelve is
$$
       \exp\left(12\pi i\sum_{(x,y)\in O_i}
                         \left(\frac{xy}{p^2}-\frac{y}{p}\right)\right).
$$
For each fixed $y$ the nonzero $x$ pair to sums $p$ and likewise for the $y$ rows. More explicitly the pairs with $xy\ne0$ occur in quadruples of total product sum $p^2$, and the sum of all $y$ is a multiple of $p$. The phase is one. Thus the leading coefficient is exactly
$$
                    \prod_{\chi(C y^2)=\zeta^i}(1-\zeta_p^y)^{12}.
$$
These numbers belong to $F$ and their ratios are ordinary units by the same support and valuation argument as in R2069. This calculation also applies to a Tate frame at a finite pole: adjust the $p$-th root of the Tate parameter by a $p$-th root of unity to remove the mixed term of the norm form before evaluating. The product transformation of §1 permits this change of frame.

## 3. A ray condition using all original poles

Every pole splits completely in $F$, since $q\equiv\pm1\bmod p$. Put $Y_i=V_i/V_{i+1}$. As $Y_i^p=E_i$, these ratios are units outside the true poles and their valuation triple at the three embeddings above a pole is given by cyclic shifts of $m_q(r_0,r_1,r_2)$. Take the prime $\mathfrak q$ giving exactly this shift-zero triple. This is unique since the shifts are distinct. Then
$$
         (Y_i)=\prod_{j=0}^2(\sigma^{-j}\mathfrak A)^{r_{i+j}},
                \qquad
         (Y_0^{r_1}Y_1^{-r_0})=\mathfrak B^{c_p}.                    \tag{6}
$$
Indeed at $\sigma^{-j}\mathfrak q$ one reads the valuation of $\sigma^j Y_i$ at $\mathfrak q$. The second identity uses $r_0+r_1+r_2=0$.

At the selected prime use a diagonal frame as in §2, with a fixed extension of the embedding to the cyclotomic field. Partition $\mathfrak A$ into $\mathfrak A_k$ according to $\chi(C)=\zeta^k$. Write $G_{i,k}$ for the ratio of the leading coefficients of colors $i,i+1$ of §2. These are global units independent of the pole in that part. At such a prime we have, for a root $T$ of the Tate parameter with $v_q(T)=m_q$,
$$
                   Y_i=G_{i,k} T^{r_i}(1+O(T))
$$
with integral power series after removing the displayed leading terms. Consequently the generator
$$
                Z_k=(Y_0/G_{0,k})^{r_1}(Y_1/G_{1,k})^{-r_0}
$$
of $\mathfrak B^{c_p}$ satisfies $Z_k\equiv1\bmod\mathfrak A_k$. The poles where $\mathfrak B$ is supported are disjoint from the modulus. This proves the ray class assertion with the standard finite-modulus convention.

More precisely
$$
 Z_k=1+D_{k,\lambda}T+O(T^2),\qquad
 D_{k,\lambda}=-24\sum_{y\bmod p}
           w_{i(y)}\zeta_p^y,\quad
 w=(r_1,-r_1-r_0,r_0),\quad
 \zeta^{i(y)}=\zeta^k\chi(y^2-\lambda).
$$
The two first rows $x=1,p-1$ give this expression. Each derivative is a nonzero algebraic integer: the weights are not constant and all three colors occur for sufficiently large $p$ by the quadratic-polynomial character sums in R2069. Use the cyclotomic polynomial as in [the derivative separation](R2119-at-most-three-high-rational-invariants-per-oriented-denominator-and-an-exponential-separation-otherwise.md). For fixed $k$, the shift-zero condition fixes $\chi(\lambda)$. Replacing $\lambda$ by $s^2\lambda$ for $\chi(s)=1$ gives a conjugate derivative, and these replacements act transitively on that class of nonsquares. Take $N_p$ to be the product of the absolute cyclotomic norms of one derivative per $k$. Since all conjugates have polynomial size, $\log N_p\ll p\log p$. For $m_q>v_q(N_p)$ the first term in $Z_k-1$ has strictly smaller valuation than the rest. More precisely
$$
         v_{\mathfrak q}(Z_k-1)=m_q+v_q(D_{k,\lambda}),
                        \qquad 0\le v_q(D_{k,\lambda})\le v_q(N_p).  \tag{7}
$$
Thus equality to $m_q$ holds outside $N_p$, and the total excess at places covered by (7), weighted by $\log q$, is $O(p\log p)$. For primes not covered by (7), $m_q\le v_q(N_p)$ gives the same bound on their total weight.

## 4. The improved finite count

The conclusion of [the finite pole count](R2119-a-uniform-count-at-a-fixed-denominator-when-the-finite-poles-dominate.md) holds already under
$$
                 \log N\ge C p^4(\log^+|J|+p\log p).
$$
Here $N$ is the common denominator in that theorem. Use $Y_i$ instead of $E_i$ throughout that proof, and choose diagonal frames at the start. The first labels are unchanged and the second give the leading factors of §2. In the argument with two points the real logs of all ratios are divided by $p$ because $Y_i^p=E_i$. Thus the upper bound in the norm comparison in §2 there is now $O(p^3(\log^+|J|+\log^+|J'|+p\log p))$, whereas the lower bound remains $(\log N)/(18p)$. After equality of squares, the derivatives in §3 there are divided by $p$ and retain their nonvanishing and separation by the same proof. The integer exponent in its (6) is now $2|r_{i+j}|\ll p^2$, since $T$ has exponent $r_{i+j}$ instead of $p r_{i+j}$. Hence the combined bound on the weight of the coincidence set is $O(p^4\log p)$, still contradictory under the new condition for large $C$. The final four-point argument is unchanged.
