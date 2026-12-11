# The middle character with all denominator corrections, including negative-one primes

Let $p\equiv3\bmod4$ be sufficiently large. Set $K=\mathbf Q(\sqrt{-p})$, $L=\mathbf Q(\zeta_p)$, $F=L^+$, $s=(p-1)/2$, $r=s+1$. Use the [middle-character theorem](R2119-many-small-primes-detecting-one-and-the-same-middle-character.md) and put $C=e_r[C_a]$ for $a$ primitive. Let $E/\mathbf Q$ be an original non-CM curve with exceptional nonsplit normalizer at $p$, let $K_E$ denote its actual Cartan quadratic field, and take **arbitrary** $J=j(E)$. Put
$$
             Q=\{q:v_q(J)<0,\quad p^2\nmid v_q(J)\},\qquad t=|Q|.
$$
All valuation depths at the remaining poles are allowed. Every $q\in Q$ is $1$ or $-1$ modulo $p$.

Fix $N$ distinct detecting primes $3<\ell_i<p/4$ as defined in the middle-character theorem. For example one can take $N\ge p^{1/4-\epsilon}$ with $\ell_i\le\sqrt p$ for each fixed $\epsilon>0$ and sufficiently large $p$. The following is a necessary condition on the **same** $Q$, valid with both signs in any combination.

* The vector $y\in\mathbf F_p^N$ of marked reduction symbols satisfies
$$
                 \boxed{\displaystyle
                       y=\kappa c+\sum_{q\in Q} b_q w_q,\qquad
                                b_q\in\mathbf F_p^\times,}               \tag{1}
$$
where $c$ has all entries nonzero, the $w_q$ are given by the primes alone up to choice of a place, and $\kappa$ is the original local scalar at $p$. The columns are explicit below. Changing the place for $q$ merely rescales its column.
* Given $Q$ and $y$, all coefficients are uniquely determined whenever $[c,(w_q)_{q\in Q}]$ has full column rank. For fixed $t<N$, the relative density of full rank among ordered distinct $q$ with any prescribed signs modulo $p$ is exactly $\prod_{j=1}^t(1-p^{j-N})$.
* At each $i$ where $\ell_i$ is split or ramified in $K_E$, $y_i$ is restricted to a fixed set of size $\le 6\ell_i$, independent of $K_E$. Suppose at least $k$ indices have this property, put $X=\max\ell_i$, and assume $t\ge1$. Then $Q$ belongs to an explicit Chebotarev condition of relative density at most
$$
             \boxed{\displaystyle
                   \binom Nk\,p(p-1)^t(6X/p)^k .}                        \tag{2}
$$
If the indices are prescribed, omit the binomial coefficient. For example with $X\le\sqrt p$, $k=\lceil N/4\rceil$, $1\le t\le N/16$ and $N\to\infty$, (2) is at most $p^{-N/17}$ for large $p$. Thus outside that condition, with this many poles of the indicated depths, more than three quarters of the selected primes must be unramified inert in the actual Cartan field.

Here densities take $p$ and the finite auxiliary data fixed first, and let the bound for the rational primes in the ordered tuples go to infinity. The restrictions concern a tuple of **all** poles not reaching depth two, and do not claim a density result for arbitrary subtuples of a larger support.

## 1. The columns

At a place $\lambda\nmid p$ of $L$ use $I_\lambda(x)$ on local units, defined by
$$
             x^{(N\lambda-1)/p}\equiv\zeta_p^{I_\lambda(x)}\bmod\lambda .
$$
For each $\ell_i$ choose one of the two primes $\mathfrak l_i$ over it in $K$, and $\lambda_i$ above that prime in $L$. Put $h=h(K)$ and choose
$$
        (\alpha_i)=\mathfrak l_i^h,\qquad \delta_i=\alpha_i/\bar\alpha_i
                                  \quad\text{in }K .
$$
The bar is the nontrivial quadratic involution. We have $p\nmid h$ as in the middle-character theorem. Write $f_v$ for the multiplicative order of a rational prime $v\ne p$ modulo $p$. Choose any $\lambda_q\mid q$ in $L$. With $\beta=e_r[V_1]$ of the [normalized products](R2119-exact-twelfth-power-orbit-products-for-every-odd-coefficient-and-the-stronger-finite-count.md), set
$$
 \begin{split}
        y_i&=(hs/f_{\ell_i}) I_{\lambda_i}(\beta),&
        c_i&=(hs/f_{\ell_i}) I_{\lambda_i}(C),\\
        (w_q)_i&= I_{\lambda_q}(\delta_i),&
        b_q&=(s/f_q)\,v_{\lambda_q}(\beta)\pmod p .
 \end{split}                                                             \tag{3}
$$
Fractions here are in $\mathbf F_p$, with $f_q=1,2$ respectively for the two signs. Use integer lifts of projectors for representatives. Where valuation is a multiple of $p$, take unit parts, well defined modulo $p$-th powers. The auxiliary primes are not poles. Thus $y_i$ is a marked reduction symbol as in [the auxiliary support theorem](R2119-recovering-the-original-local-classes-with-a-small-product-of-auxiliary-primes.md), and $c_i\ne0$ by detection. The valuations at the poles of $\beta$ are the translated rows multiplied by $-v_q(J)/p$. At $r=s+1$ the Fourier coefficient is a unit by [the pole-row calculation, §3](R2119-one-digit-for-every-irregular-eisenstein-test-on-the-original-color-products.md). This proves $b_q\ne0$ precisely on $Q$.

At $p$ write $\beta=\kappa C$ locally, using additive class notation. This is possible and unique since $r$ is regular and the local line is one dimensional. The local logarithm gives $\kappa=24d'_r/(a^r-1)$ even with denominators. For generic $J\bmod p$ this is a fixed nonzero scalar times the degree-$(p+1)/2$ lift polynomial for the chosen frame.

## 2. The reciprocity equation

Use the Hilbert product formula on $(\beta-\kappa C,\alpha_i)$ in additive notation for the first argument. The local symbol at $p$ vanishes. Away from $p$ use the tame symbol with exponent
$$
        v_\lambda(\alpha_i)I_\lambda(\beta-\kappa C)
          -v_\lambda(\beta-\kappa C)I_\lambda(\alpha_i),
$$
taking unit parts. The first terms over $\ell_i$ sum to $y_i-\kappa c_i$ since $\ell_i$ splits in $K$, there are $s/f_{\ell_i}$ places over $\mathfrak l_i$, and $I_{\sigma_j\lambda_i}(\beta)=j^{1-r}I_{\lambda_i}(\beta)$, likewise for $C$. The multiplier $j^{1-r}$ is the quadratic character and equals one on $\operatorname{Gal}(L/K)$.

For the other terms fix $q\in Q$. Its sum before the minus sign is
$$
 \begin{split}
  \sum_{\lambda\mid q}v_\lambda(\beta)I_\lambda(\alpha_i)
  &=\frac{v_{\lambda_q}(\beta)}{f_q}\sum_{j\in\mathbf F_p^\times}
                      j^{1-r} I_{\lambda_q}(\sigma_j^{-1}\alpha_i)\\
  &=\frac{s}{f_q}v_{\lambda_q}(\beta) I_{\lambda_q}(\delta_i).
 \end{split}
$$
Indeed valuations transform by $j^{-r}$ and the residue exponent gains $j$ under $\sigma_j$. This proves (1). At $q=-1\bmod p$ the character of $\delta_i$ under conjugation compensates the action on $\mu_p$, so the column is still meaningful over the quadratic residue field. For a change of place by $\sigma_j$ the column is multiplied by $j^{1+s}=j^r$, cancelling the change in $b_q$.

## 3. Distribution for both signs

The $\delta_i$ are independent in $L^\times/L^{\times p}$ by their valuations above the distinct $\ell_i$ and $p\nmid h$. The extension
$$
                    H=L(\delta_i^{1/p}:1\le i\le N)
$$
is Galois over $\mathbf Q$. Its group $A$ over $L$ is $\mathbf F_p^N$ in the coordinates of the Kummer exponents. The action of $\sigma_j$ on $A$ is scalar $j^{1+s}$ by the pairing. The column in (3) is the Frobenius in $A$ of the chosen prime above $q$. For rational Frobenius above $+1$ this is the Frobenius element itself. Above $-1$ it is the **square** of that element. Complex conjugation has order two and centralizes $A$, so squaring on that coset gives uniform distribution on $A$ by invertibility of two. In both cases conditions on columns invariant under separate scalar changes therefore have the probabilities of independent uniform vectors, by Chebotarev and products of one-prime counts. Removing coincidences does not affect these limits.

Starting with the fixed nonzero column $c$, the probability that the next column avoids a subspace of dimension $j$ is $1-p^{j-N}$. This proves the rank formula. For any fixed $\kappa$ and any fixed vector of nonzero coefficients in (1), the right side is uniform in $\mathbf F_p^N$ if $t\ge1$. The union over the $p(p-1)^t$ choices is invariant under separate scalar changes. Thus to prove (2) it remains to give the bound at the selected indices.

## 4. Reduction when an arithmetic Frobenius lift is inside the Cartan

Take $3<\ell<p/4$ in the list. If $\ell$ splits in $K_E$ a Frobenius lift belongs to the Cartan, and at a ramified prime one can multiply a lift by inertia to achieve this. Since $\ell$ is not a pole, the original curve has potentially good reduction. Choose a finite Galois good extension and write $\widetilde E$ for the geometric special fiber. The chosen lift acts on its prime-to-$\ell$ torsion as $\ell$-power Frobenius followed by an isomorphism $\widetilde E^{(\ell)}\to\widetilde E$. This follows by extending the descent isomorphisms of the good models and specializing. This semilinear map is the Frobenius of some form over $\mathbf F_\ell$. Relative to one model of the given rational reduced invariant, the isomorphism specifies a cocycle on the procyclic field Galois group. It is continuous since the automorphism group and its Galois action are finite, so a sufficiently divisible iterate gives trivial cocycle value. This argument allows additive reduction of $E$ itself.

For the resulting form with trace $a_\ell$ we have $-p<a_\ell^2-4\ell<0$. The chosen lift on $p$-torsion is nonscalar and in the Cartan, which must therefore be its full centralizer. Each form determines at most one such Cartan and hence one geometric marking on the original quotient up to isomorphism. Indeed one can normalize any identification of the Cartan by the Weil pairing since the Cartan determinant is surjective. Two normalized identifications differ by a determinant-one normalizer element, which fixes all signed products. The torsion and pairing are compatible with specialization. There are at most six forms per invariant over $\mathbf F_\ell$ for $\ell>3$. This gives the claimed set of at most $6\ell$ values, obtained by ranging over the forms with nonsplit Frobenius centralizer. The sets can be used irrespective of $K_E$. The union bound of §3 now proves (2).

The test excludes neither all tuples in the exceptional Chebotarev sets nor the case of a large number of poles. When $Q$ is empty (1) becomes the common scalar condition without a denominator correction.
