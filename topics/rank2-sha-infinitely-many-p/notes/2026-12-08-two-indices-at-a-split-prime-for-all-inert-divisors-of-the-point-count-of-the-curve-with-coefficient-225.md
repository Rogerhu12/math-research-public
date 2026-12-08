# Two split-prime indices testing the inert divisors of the point count of a fixed rank-two curve

Let $E:y^2=x^3+225$, $R:y^2=x^3-1800$, and $K=\mathbf Q(\sqrt{-3})$. The two signs of $\chi_{-8}(q)$ lead to tests in the multiplicative residue group or in its tensor square, respectively. First take a good rational prime $q$ split in $K$, with $\chi_{-8}(q)=-1$, and use the full quartic old row, its fixed integral descent normalization, and the nonaxial labels of [the split-prime symbol](2026-12-08-a-finite-split-prime-symbol-for-the-ordinary-primary-group-of-the-curve-with-coefficient-225.md). Thus $F(u)=f(u)/i\in\mathcal O_K$ at these marked vertices, and
$$
 W_q=\prod_{u\in\mathbf F_q^\times}u^{\operatorname{Tr}_{K/\mathbf Q}F(u)},
 \qquad I_q=[\mathbf F_q^\times:\langle W_q\rangle],\qquad
 n_q=\#E(\mathbf F_q).
$$
The index is independent of a rescaling or reversal of the chosen eigenbasis, by zero mass of the row. All three quantities are attached to $q$ before selecting a study prime.

For each sufficiently large inert prime $p\mid n_q$ we have
$$
     \boxed{\quad v_p(n_q)>4v_p(I_q)
        \ \Longrightarrow\ \Sha(E/\mathbf Q)[p^\infty]\ \text{is finite}.\quad} \tag{1}
$$
The exclusions on $p$ are fixed by the original curves, integral old normalization and reciprocity comparisons. There is no condition on whether the integer $p$ is a power modulo $q$. For instance, if $p\mid n_q$ and $W_q$ is not a $p$-th power, (1) applies irrespective of $v_p(q-1)$. All the tests at a given $q$ use the same $W_q$.

## The full auxiliary fields and the anti-diagonal quotient

Write $q=\mathfrak l_1\mathfrak l_2$. Take an inert large $p$ and integers $k\ge h\ge1$ with
$$
 k=v_p(q-1),\qquad
 \varphi_E(\mathfrak l_i)\equiv1\bmod p^h\quad(i=1,2).                 \tag{2}
$$
Here $\varphi_E$ is the algebraic CM character in the original proof; the two values are conjugate of norm $q$. Keep the *full* one-prime ray $p$-extensions $F_i/K$ of degree $p^k$. Class number one and the prime-to-$p$ units identify their groups with the full $p$-quotients of the two residue groups. Their compositum $F$ has product group. They are unramified at $(p)$, as is $F$. The anti-diagonal quotient $F^-/K$ has group of order $p^k$ obtained by $(a,b)\mapsto a-b$ in compatible residue coordinates. The prime $(p)$ splits completely in $F^-$: its rational generator $p$ has identical residues in the two labeled residue fields. Equivalently the decomposition group of any prime of $F$ over $(p)$ lies in $\operatorname{Gal}(F/F^-)$.

Fix a place $w$ of $F$ over $p$, and use its restrictions at all lower layers $F'$. View all local coefficient rings in the one finite unramified ring $\mathcal O_{F_w}$ over $\mathcal O=\mathcal O_{K_p}$. On these local fields use precisely $D_C=p\,\exp^*_{C,p}/(p+1)$ for each of the two original CM curves $C$. This functional remains integral. Indeed write $f_w=[F'_w:K_p]$. The reduction group has order $(1-(-p)^{f_w})^2$, prime to $p$, because Frobenius on the special fiber over $\mathbf F_{p^2}$ is $[-p]$. The formal logarithm on its pro-$p$ points gives $p\mathcal O_{F'_w}$ in the same Néron coordinate. The trace dual of $\mathcal O_{F'_w}$ is itself since $F'_w/\mathbf Q_p$ is unramified. Duality for the local exponential and integral Tate pairing now yield $\exp_C^*(H^1(F'_w,T_C))\subset p^{-1}\mathcal O_{F'_w}$, exactly as on the base. This argument pays no factor of $f_w$, even when $p\mid f_w$.

For each actual Robert class of the original proof, form its group-ring array by assigning
$D_C(\operatorname{loc}_{w}(\sigma z_{F'}))$ to $\sigma\in\operatorname{Gal}(F'/K)$. The one- and two-variable arrays in this construction may have coefficients in the larger unramified ring. For an intermediate subgroup $H$ the coefficient of a coset in the pushed array is the sum of the corresponding localizations. After embedding the smaller completion into $F_w$ this equals the smaller array of the corestriction. Indeed $\operatorname{res}\operatorname{cor}(z)=\sum_{\tau\in H}\tau z$ for the abelian extensions at hand, and localization, the dual exponential, and the fixed Néron coordinate commute with restriction. The same reasoning applies to the norm relations with group-ring Euler factors. In particular, pushing to the anti-diagonal gives coefficients in $\mathcal O$ itself. There the study prime splits completely, so Kato's removed Euler factor is still $1+1/p$ for every Fourier character. Multiplication by $p/(p+1)$ removes exactly that factor. No assertion that every character on the *two-variable* field has this constant Euler factor is needed.

## Two independent precisions

Run the two-prime Kolyvagin derivative with coefficient ring $\mathcal O/p^h$ under (2). Each auxiliary Frobenius fixes this coefficient representation and $\mu_{p^h}$, each field $F_i$ still has degree $p^k$, and its augmentation variable is subject to $(1+S)^{p^k}-1$. In the derivative use the actual generator and the operator
$$
                  D_i^{\mathrm{Kol}}=\sum_{a=1}^{p^k-1}a\sigma_i^a.
$$
This is the operator before passing to smaller quotients. Its correction formula, with the tensor of the two $\sigma_i-1$, is the same as in the original proof. After tensoring a cyclic group of order $p^k$ with $\mathcal O/p^h$ its generator gives a free rank-one $\mathcal O/p^h$-module. The integral Euler system and the admissibility and core-vertex hypotheses used there apply with this coefficient ring. Burns–Sakamoto–Sano define the full $K(\mathfrak l)$ and require only that $p^h$ divide $|G_{\mathfrak l}|$ in §3.1.2, after Hypothesis 3.3. Their identity (15) uses that actual order. For the Fitting inclusion use Theorems 5.4(iii), 6.15 and Corollary 6.18 of the [accepted version](https://kclpure.kcl.ac.uk/portal/files/345599305/bss-acceptedversion.pdf).

If the full primary for $E$ is infinite, the rank bound on its canonical dual forces the Fitting ideals of indices zero, one and two to vanish over $\mathcal O/p^h$. The two raw one-prime derivatives and the raw mixed derivative consequently vanish modulo $p^h$, by the induction on the correction terms in the split-prime proof. Applying the integral local functionals above gives zero for the mixed $SV$ coefficient in the two-variable array. On the first axis the pushed Euler factor is $1-a_2(1+S)^{e_2}$ with $a_2\equiv1\bmod p^h$; it multiplies a one-prime array whose augmentation and first coefficient vanish modulo $p^h$. This kills the axis through degree two. Interchanging the primes does the same on the other axis. The first two positive coefficients of $(1+S)^{p^k}-1$ vanish modulo $p^h$ since $p>3$, and similarly in $V$. Thus the anti-diagonal substitution still gives $Z_E^-\in(p^h,T^3)$ on the full group of order $p^k$. The reference $Z_R^-$ is a unit there, because its two removed auxiliary Euler factors are $2\bmod p^h$ and its primitive central value is a unit outside the fixed exclusions.

The probability toric integral and its two local Gauss factors use all $q-1$ labels and give the same group-ring identity $\Theta\Theta^\dagger=C_0q Z_E^-(Z_R^-)^\iota$. This identity already holds on the full $p$-quotient: all its nontrivial characters have conductor one at both split primes, irrespective of their exact $p$-power orders. For a generator of the $p$-quotient write $\operatorname{ind}_q:\mathbf F_q^\times\to\mathbf Z/p^k$. The fixed normalizer involution on the row still identifies $2\sum_u\operatorname{ind}_q(u)F(u)$ with the rational class $\operatorname{ind}_q(W_q)$ modulo $p^h$. Taking the quadratic term as in the original proof gives
$$
       \operatorname{ind}_q(W_q)^2=0\bmod p^h,\qquad
                  v_p(I_q)\ge\lceil h/2\rceil .                      \tag{3}
$$
Here the valuation of the index is the valuation of the discrete logarithm truncated at $k$, including $k$ when that logarithm is zero in $\mathbf Z/p^k$.

## Simultaneous consequence for one rational prime

For $u=\varphi_E(\mathfrak l_1)$ the characteristic polynomial of good reduction gives $n_q=(u-1)(\bar u-1)$. At the unique inert place over $p$, conjugation preserves the valuation, so $v_p(n_q)=2v_p(u-1)$. Whenever $p\mid n_q$, both $u$ and $\bar u$ are one modulo $p^{h}$ for $h=v_p(n_q)/2$. Their product is $q$, hence $k=v_p(q-1)\ge h$. Applying (3) proves (1).

In particular, outside the fixed exclusions, if all inert primes dividing $n_q$ have infinite primary then the entire inert part of $n_q$ divides $I_q^4$. More generally every sufficiently large inert prime divisor of $n_q/\gcd(n_q,I_q^4)$ certifies a finite primary for this fixed rank-two curve. To obtain the desired infinitude it would suffice to show that these positive integers, as $q$ varies with the prime and sign conditions above, have infinitely many distinct inert prime divisors. The result here gives the test for each such divisor; it does not establish that variation.


## The other quadratic sign and the tensor square of a residue

There is a separate test at a good split $q$ with $\chi_{-8}(q)=+1$. In this case the original norm descent puts $f(u)\in\mathcal O_K$ itself. The rational normalizer still gives $\overline{f(u)}=f(\kappa/u)$ for a $q$-unit $\kappa$, and the complete mass is still zero because $L(E,1)=0$ and the two axial values vanish. Define the element of a cyclic group of order $q-1$
$$
  W_q^{(2)}=\sum_{u\in\mathbf F_q^\times}
       \operatorname{Tr}_{K/\mathbf Q} f(u)\,(u\otimes u)
       \quad\in G_q^{\otimes_{\mathbf Z}2},\qquad G_q=\mathbf F_q^\times,
 \qquad I_q^{(2)}=[G_q^{\otimes2}:\langle W_q^{(2)}\rangle].
$$
Addition in this formula is the tensor-group operation. For every sufficiently large inert $p\mid n_q$ one has
$$
          v_p(n_q)>6v_p(I_q^{(2)})
             \quad\Longrightarrow\quad
                   \Sha(E/\mathbf Q)[p^\infty]\ \text{is finite}.       \tag{4}
$$

To prove this, take the same $k=v_p(q-1)$ and $h=v_p(n_q)/2$. For $R$ the two auxiliary Frobenius values now agree with those for $E$ modulo $p^h$, since the quadratic twist has positive value. The reference elementary array at one prime has augmentation zero modulo $p^h$ by the one-prime norm relation, even though its unmodified central value is a unit. On each axis of its two-prime array the additional Euler factor has constant term zero modulo $p^h$ and multiplies that one-prime array. Hence the two-variable array has zero constant and both first coefficients modulo $p^h$. We obtain $Z_R^-\in(p^h,T^2)$. For $E$ the proof under (2) still gives $Z_E^-\in(p^h,T^3)$ under the infinite-primary hypothesis. The complex local Gauss calculation is unchanged: the unramified old toric value at the split prime cancels in the absolute square, both full primitive factors have the given auxiliary Euler deletions, and the zero-character identity has both sides zero. Thus $\Theta\Theta^\dagger\in(p^h,T^5)$. The normalizer identity on the complete array is $\Theta^\dagger=[\kappa]^{-1}\Theta$. Since the group element is a unit we obtain $\Theta^2\in(p^h,T^5)$.

Choose a generator of the $p$-quotient, and write $c_j=\sum_u\binom{\operatorname{ind}_q(u)}{j}f(u)$, where the indices are lifted to integers. Then $c_0=0$ exactly, and coefficients through degree four are unambiguous modulo $p^h$ since $p>5$ and $k\ge h$. The quadratic, cubic and quartic coefficients of the square give
$$
   c_1^2=0,\qquad 2c_1c_2=0,\qquad c_2^2+2c_1c_3=0\pmod {p^h}.         \tag{5}
$$
In particular $v_p(c_1)\ge\lceil h/2\rceil$. If $2v_p(c_2)<h$, cancellation in the last relation requires $2v_p(c_2)\ge v_p(c_1)$, while the middle relation requires $v_p(c_1)\ge h-v_p(c_2)$. In every case $v_p(c_2)\ge\lceil h/3\rceil$. This does not treat the quartic term as a square by itself.

In the cyclic tensor-square coordinate the residue is $\sum_u\operatorname{ind}_q(u)^2\operatorname{Tr} f(u)$. Before taking the trace the corresponding sum is $2c_2+c_1$. Its conjugate differs from it by $-2\operatorname{ind}_q(\kappa)c_1$ modulo $p^h$, using the reflection and zero mass. Equation (5) therefore forces $v_p(I_q^{(2)})\ge\lceil h/3\rceil$, proving (4). Changing the generator changes the tensor coordinate by a unit. Rescaling or reversing the affine eigenbasis adds a multiple of the first trace moment and a multiple of the total trace mass. These are zero on the odd primary components: by reflection and zero mass the first trace moment equals its negative. Thus the criterion is intrinsic on each of the study components. Its fixed trace row on the positive norm component has some nonzero value. Otherwise that row would be purely imaginary there; a dyadic torus element with quartic eigenvalue $i$ would make it real on the negative component, giving the excluded relation $\bar f=-(\chi_{-8}\circ\operatorname{nrd})f$ of the split-prime proof.

Both auxiliary Euler factors on the positive-sign reference contribute to this result. Even without infinite primary, the two auxiliary Euler deletions put each anti-diagonal array in $(p^h,T^2)$ by the same two axis arguments. Thus the first trace moment alone would not supply the extra order in (5). The new sufficient condition uses the tensor square. Together (1) and (4) attach a test to every good split $q$. Infinitely many distinct inert prime divisors of $n_q/\gcd(n_q,(I_q^{(2)})^6)$ on the positive-sign primes would also suffice.
