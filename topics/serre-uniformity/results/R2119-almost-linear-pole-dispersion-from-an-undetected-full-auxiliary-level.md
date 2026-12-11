# Almost linear pole dispersion from an undetected full auxiliary level

**Proved.** Use an actual non-CM exceptional pair $(E,p)$, nonintegral $J=j(E)$ and $H=h(J)$. Write $n_q=-v_qJ$ at true poles. Suppose $37<r\le\sqrt p/4$ is prime, the mod-$r$ image is full and all the actual ratios of
[the auxiliary pole theorem](R2119-many-actual-auxiliary-detections-or-exponentially-deep-poles-for-nonintegral-original-points.md)
are $p$-th powers in $M_r=\mathbf Q(\mathbf P E[r])$. Then
$$
 \begin{split}
 \sum_{\substack{q\text{ a pole}\\
       q\not\equiv1\bmod pr\ \text{or }q\text{ not completely split in }M_r}}
                        n_q\log q&\ll r^3 H/p,\\
                  \max_q n_q\log q&\ll
                         r^5 (pr)^{1/(r-1)} H/p .              \tag{1}
 \end{split}
$$
The implied constants are absolute. In the first line every surviving pole also has $pr\mid n_q$. More precisely we include failures of this divisibility in the exceptional set at the same cost. The second estimate is for **every** pole even when the first estimate is vacuous.

In the double-zero branch, if along a sequence $p\to\infty$ each fixed prime $r>37$ is eventually undetected, then the number of distinct denominator primes is at least $p^{1-o(1)}$. No upper bound on the height or the conductor is used.

## 1. Four labels at a reflected pole

Recall the unique $\delta_{ij}^p=u_i/u_j$ with $\delta_{ij}\in M_r$, where $u_i$ is the cyclic-kernel evaluation of $r^{12}\Delta(rz)/\Delta(z)$. At a pole the noncanonical labels are $a\in\mathbf F_r$. Write $Q$ for the Tate parameter, $\xi$ for a primitive $r$-th root of unity, and $\zeta$ for a primitive residue $p$-th root. The simultaneous expansions and residue identities of the auxiliary pole theorem are
$$
 \begin{split}
       u_a/u_b&=\xi^{a-b}
        \big(1-24(\xi^a-\xi^b)Q^{1/r}+O(Q^{2/r})\big),\\
       \overline{\delta_{ab}^{\,r}}&=\zeta^{b_a-b_b},\\
             b_{\rho(a)}&=q b_a+c,\qquad \rho(a)=qa+d
                                        \quad\text{on }\mathbf F_r .
 \end{split}                                                     \tag{2}
$$
Here $b_a,c\in\mathbf F_p$. At every true pole $q=\pm1\bmod p$, $q\ge p-1$ and $p\mid n_q$. For all such places $v(Q)=n_q$ when $v(q)=1$.

The earlier theorem removes $r\nmid n_q$ and $q^2\ne1\bmod r$ at mass $O(r^3H/p)$. In the remaining set the projective $r$-representation is unramified by Tate theory. If $q=1\bmod r$, $\rho$ is a translation. When $q=-1\bmod p$, raising the reflection of the $b$'s to the odd order of this translation makes all $b_a$ equal. When $q=1\bmod p$ and $\rho$ is nontrivial, the translation on the $b$'s has order dividing $r$, hence is trivial, and transitivity again makes all $b_a$ equal. If $q=-1\bmod r$ and $q=1\bmod p$, the involution $\rho$ preserves all $b_a$ and has one fixed label. In each of these cases there are at least $r-1$ distinct ordered pairs with $b_a=b_b$. For each such pair $v(\delta_{ab}^r-1)=n_q/r$ by (2). The earlier bound $\sum_{i\ne j}h(\delta_{ij}^r-1)\ll r^3H/p$ thus removes these cases at the stated cost.

It remains to deal with $q=-1$ modulo both $p$ and $r$. Now $\rho(a)=d-a$ and for every $a$ we have $b_a+b_{d-a}=c$. Choose two distinct two-element orbits, with representatives $a,b$. Then
$$
                       W=\delta_{ab}\delta_{d-a,d-b}
$$
has $\overline W^r=1$. Its $p$-th power has leading constant one in (2) since the label sums agree. Thus $\overline W=1$. The coefficient of $Q^{1/r}$ in $W^p-1$ is
$$
          -24(\xi^a-\xi^b)(1-\xi^{d-a-b}),
$$
a unit since the two orbits are disjoint. It follows that $v(W-1)=n_q/r$.

There are $\gg r^2$ ordered choices of such quadruples at each place. The global sum over distinct labels is bounded by
$$
          \sum_{i,j,k,l}h(\delta_{ij}\delta_{kl}-1)\ll r^4 H/p .
$$
Indeed $\sum_i h(u_i)\ll r(H+\log r)$ as proved in the auxiliary pole theorem and $H\gg p$. A nonzero difference is guaranteed wherever used by the leading term, so unused vanishing candidates can be omitted. With normalized local weights the quadruples contribute at least a constant times $r n_q\log q$ per pole. This gives the required cost $O(r^3H/p)$ without raising $W$ to the $r$-th power in the height sum.

The remaining Frobenius is the identity on all $r$-lines. The field is projective, so this proves complete splitting. Equivalently, the Tate parameter is an $r$-th power locally and $\mu_r$ is rational locally. These statements are insensitive to the possible quadratic twist.

## 2. An individual bound with growing dimension

At any chosen place above any pole, put
$$
                  D=\left\lceil(pr)^{1/(r-1)}\right\rceil .
$$
From the $(D+1)^{r-1}>pr$ vectors with entries in $[0,D]$ subtract two having equal images in $\mathbf F_r\times\mathbf F_p$ under the two forms below. We get nonzero integer data $(e_1,\ldots,e_{r-1})$, $|e_i|\le D$, satisfying
$$
                \sum_{i=1}^{r-1} i e_i=0\bmod r,\qquad
                \sum_{i=1}^{r-1}(b_i-b_0)e_i=0\bmod p.
$$
Thus $W=\prod_{i=1}^{r-1}\delta_{i0}^{e_i}$ has residue one, using both its $p$-th and $r$-th powers as before. The leading coefficient in $W^p-1$ is
$$
                      U=-24\sum_{i=1}^{r-1}e_i(\xi^i-1).
$$
It is nonzero in characteristic zero. The only rational relation between the $r$ powers of $\xi$ is a multiple of the all-ones relation, and the coefficients here sum to zero. Every conjugate is bounded by $48rD$. Consequently
$$
                v_q(U)\le\frac{(r-1)\log(48rD)}{\log q}.
$$
This is strictly less than $n_q/r$ uniformly for all sufficiently large $p$ in the indicated range. Indeed $\log(48rD)\le\log(96r)+\log(pr)/(r-1)$, $q\ge p-1$, $r^2\le p/16$ and $n_q\ge p$. The later terms are integral multiples of $Q^{2/r}$ even for negative exponents. Hence $W\ne1$ and
$$
                          v_q(W-1)\ge n_q/r .
$$

By transitivity of the full image all $h(u_i)$ are equal and hence $O(H)$ by the simultaneous height sum. It follows that
$$
                    h(W-1)\ll r D H/p+1\ll rD H/p .
$$
The chosen place has weight at least $[M_r:\mathbf Q]^{-1}>r^{-3}$. Combining these bounds proves the second line of (1). For instance an undetected full prime $r\asymp\log p$ gives $\max n_q\log q\ll H(\log p)^5/p$.

## 3. A consequence without selecting a growing prime

For each fixed prime $r>37$ the image is full for all sufficiently large exceptional $p$, with an ineffective threshold depending on $r$. Indeed the only remaining failure would put $J$ in the finite set arising from $X_{\rm ns}^+(r)(\mathbf Q)$ by Faltings, as this curve has genus greater than one. For the genus assertion one may use the usual genus formula: the projective geometric index is $r(r-1)/2$, there are $(r-1)/2$ cusps, and the elliptic fixed-point counts of orders two and three are at most $(r+3)/2$ and $1$, respectively. These bounds follow by counting conjugates of a nonsplit Cartan normalizer containing the given element: an order-three element can lie only in the rotation subgroup, and an involution can lie either in that subgroup or in the reflection coset. Equivalently count in $\mathrm{PGL}_2(\mathbf F_r)$, with normalizer of order $2(r+1)$ containing at most $r+2$ involutions and ambient involution centralizer of order at most $2(r+1)$. For precision the reflection coset has $(r+1)/2$ elements of each determinant square class, so at most $(r+3)/2$ involutions of determinant square class one occur. This gives the stated upper bound and genus $>1$ for $r>37$.

For each non-CM $J$ in that finite set the exceptional primes are bounded by Serre's open image theorem, since the twists have the same projective representation. This proves the assertion for fixed $r$. Now given any $\varepsilon>0$ fix $r$ large enough that $1/(r-1)<\varepsilon/2$. Under eventual nondetection, (1) implies that each pole contributes at most $O_r(Hp^{-1+\varepsilon/2})$. The double-zero branch has total mass $(1-o(1))H$ by the matched ternary theorem. Thus at least $p^{1-\varepsilon}$ distinct poles are needed for sufficiently large $p$. This proves the claim. The argument does not assert an effective bound for the last prime where a given fixed auxiliary image can fail.

A large number of split poles can still carry arbitrarily large total depth. In particular the individual bounds do not give an upper bound for $H$.
