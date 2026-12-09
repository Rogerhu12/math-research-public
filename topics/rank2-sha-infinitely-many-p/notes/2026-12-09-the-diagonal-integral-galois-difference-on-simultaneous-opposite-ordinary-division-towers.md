# The diagonal integral Galois difference on simultaneous opposite ordinary division towers

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $G=\frac16\sum_b\chi(b)Z(P+b\Omega/90)$ be the original fixed elliptic function. Retain the fixed old field $F$, exceptional finite set $S$, marked invariant differential and full old ray of [the single-prime Galois difference theorem](2026-12-09-higher-integral-galois-differences-of-a-fixed-elliptic-function-in-the-opposite-division-tower.md). We give a simultaneous version in the actual division fields. The first function and its parameter on $E$ are the same at every modulus.

Fix a nonempty finite set of distinct sufficiently large study primes
$$
              p_i=\pi_i\rho_i,\qquad \rho_i=\bar\pi_i
$$
on this ray; in particular $\pi_i,\rho_i\equiv1\bmod 90^2\mathcal O_K$, and the old field splits at the chosen markings. Let $h_i$ denote the order of the trivial tame unit measure of $G$ at $\pi_i$ at its augmentation, exactly as in the single-prime theorem. Take $n_i\ge1$, and put $l_i=p_i^{n_i-1}$. For each $i$ fix primitive single-tower generators $Q_{i,n}$ in the complete opposite direction $E[\rho_i^n]$ with $[\rho_i]Q_{i,n+1}=Q_{i,n}$. Write
$$
 \lambda=\prod_i\rho_i^{n_i},\quad
 Q_{\mathbf n}=\sum_i[(\lambda/\rho_i^{n_i})^{-1}]Q_{i,n_i}.
 \tag{1}
$$
Each inverse is taken on the indicated finite division group where it is a unit. Thus $Q_{\mathbf n}$ generates $E[\lambda]$ as a CM module, and $[\rho_i]Q_{\mathbf n+\mathbf e_i}=Q_{\mathbf n}$. The factors in (1) ensure this equality simultaneously for the other coordinates. Using independent unscaled single-tower generators in their sum would introduce $[\rho_i]$ on every other coordinate in the transition below.

Let $\mathcal U_i=\mu_{p_i-1}$ act by its marked local scalar on $E[\rho_i^{n_i}]$. Each factor of the full torsion field is abelian over $F$. At a place above $\rho_i$ the $i$th division field has full inertia and the other fields are unramified by good reduction. The image of inertia in the product therefore contains the full $i$th factor independently. This for every $i$ proves independence of the fields. Write
$$
 L_{\mathbf n}=F(E[\lambda])^{\prod_i\mathcal U_i},\qquad
 \Gamma=\operatorname{Gal}(L_{\mathbf n}/F)=\prod_i\langle\sigma_i\rangle ,
 \qquad \sigma=\prod_i\sigma_i .
$$
Here $\sigma_i$ acts by $1+p_i$ on the $i$th coordinate, has order $l_i$ and fixes the other coordinates. The full group is cyclic of order $l=\prod l_i$, with generator $\sigma$. Our algebraic input is the complete tame sum
$$
                 A_{\mathbf n}=\sum_{u\in\prod_i\mathcal U_i}
                                      G([u]Q_{\mathbf n}).
 \tag{2}
$$
This sum uses no tame-group denominators. Its terms are $S$-integral since torsion of order prime to $90$ cannot reduce at a good place outside $S$ to a nonzero primitive old mark. For fixed study-prime set its absolute logarithmic height is bounded independently of all $n_i$, by the bounded height of torsion under the fixed rational map $G$ and the sum inequality.

For any fixed $k\ge1$ we have
$$
 \bigl(h_i\ge k\text{ for every }i\bigr)
 \quad\Longleftrightarrow\quad
 A_{\mathbf n}\in(\sigma-1)^k\mathcal O_{L_{\mathbf n},S}
                                 \text{ for all }\mathbf n.        \tag{3}
$$
Moreover there is a unique $B_{k,\mathbf n}\in L_{\mathbf n}$ of total trace zero satisfying $(\sigma-1)^k B_{k,\mathbf n}=A_{\mathbf n}$. Its adjacent transitions and an integral range are
$$
 \operatorname{Tr}_{L_{\mathbf n+\mathbf e_i}/L_{\mathbf n}}
         B_{k,\mathbf n+\mathbf e_i}=\rho_i B_{k,\mathbf n},\qquad
 \min_i h_i\ge k+1\Longrightarrow B_{k,\mathbf n}\in\mathcal O_{L_{\mathbf n},S}.
 \tag{4}
$$
At every place over any $p_i$ this also identifies precisely the component where a denominator of the canonical primitive can occur. The other wild characters require no assumptions about the orders of multiplicatively twisted elliptic $L$-functions.

## Exact parent factors and the integral decomposition

The original full-ray identity $\sum_{T\in E[\rho_j]}G(P+T)=\rho_j G([\rho_j]P)$ retains its given differential scalar. In (2) the $p_i$ distinct lifts of any given unit whose wild index is fixed modulo $l_i$ fill the entire $\rho_i$-fiber of that point in the next level. The other coordinates are fixed and are the compatible lifts specified in (1). Hence
$$
 \operatorname{Tr}_{L_{\mathbf n+\mathbf e_i}/L_{\mathbf n}} A_{\mathbf n+\mathbf e_i}
        =\rho_i A_{\mathbf n}.
 \tag{5}
$$
The total trace is zero: iterating the division sum minus its nonprimitive parent at each prime leaves a scalar multiple of $G(O)=0$. This remains true when $n_i=1$. This proves existence and uniqueness of the characteristic-zero trace-zero inverse and its transitions in (4).

Fix $i$ and use the averaging idempotent $e_{\ne i}$ for $\prod_{j\ne i}\Gamma_j$ at places above $p_i$. Its denominator $\prod_{j\ne i} l_j$ is a $p_i$-unit. For any CM scalar $v$ prime to $\rho_i$ write $[v]_i$ for its Galois action on the tame-summed single-tower field: it sends $Q_{i,n_i}$ to $[v]Q_{i,n_i}$ up to the tame subgroup. Then
$$
 e_{\ne i} A_{\mathbf n}=D_{i,\mathbf n}\, A_{i,n_i},\qquad
 D_{i,\mathbf n}=\prod_{j\ne i}
     \frac{\rho_j^{n_j}}{l_j}\big(1-\rho_j^{-1}[\rho_j^{-1}]_i\big).
 \tag{6}
$$
Indeed before (1) is undone, summing the entire unit set at $j$ applies
$\rho_j^{n_j}[\rho_j^{n_j}]-\rho_j^{n_j-1}[\rho_j^{n_j-1}]$
to the remaining argument. The full term cancels the inverse in (1), and choosing the parent leaves exactly $[\rho_j^{-1}]_i$. This proves all factors in (6) regardless of any divisibilities among the $p_j-1$.

On the complementary summand $1-e_{\ne i}$, $\sigma-1$ is an integral automorphism at every place above $p_i$. To see this, first extend unramified scalars to contain the roots of unity of orders dividing $\prod_{j\ne i} l_j$. The corresponding character projectors are integral there. In any nontrivial joint character, $\prod_{j\ne i}\sigma_j$ acts by a root of unity $\xi\ne1$ of order prime to $p_i$: the separate character values have pairwise coprime orders. The reduction of $\sigma_i$ is unipotent because $\sigma_i^{l_i}=1$. Thus $\xi\sigma_i-1$ has invertible reduction, and hence is invertible on the full local integral summand. The integral inverse descends by faithful flatness, or by its unit determinant before extension. This argument includes the interacting characters at different conductor primes.

On $e_{\ne i}$ the operator is precisely $\sigma_i-1$ on the $i$th field. If $h_i\ge k$, the integral preimages from the single-prime theorem, operated on by (6), are integral at every place over $p_i$. This gives (3) in the forward direction by the local-to-global cokernel argument over $\mathcal O_{F,S}$, since at the remaining places the cyclic group order is a unit and the total trace is zero. If $h_i\ge k+1$, the canonical single-prime preimage is already integral; (6) sends it to the canonical preimage on the averaged component. The complementary component has integral inverse as above. This proves the integrality in (4).

For the converse keep the other depths fixed and let $n_i$ tend to infinity. Apply $e_{\ne i}$ and then (6) of the single-prime theorem at $\pi_i$. The group action on a polynomial of conjugate coefficients is the inverse-index action. Accordingly $D_{i,\mathbf n}$ acts on the native series by an Iwasawa multiplier, with unit reindex for each $[\rho_j^{-1}]_i$. Its augmentation is exactly
$$
                  D_{i,\mathbf n}(1)=\prod_{j\ne i}
                          \frac{\rho_j^{n_j}}{l_j}(1-\rho_j^{-1})
                         \ne0.                                      \tag{7}
$$
Each $\rho_j$ has complex absolute value $\sqrt{p_j}$. Thus the multiplier has order zero in characteristic zero even if (7) is not a $p_i$-unit. Integral divisibility of all finite levels implies characteristic-zero divisibility by $(X-1)^k$, by the same truncation of $(1+Y)^{l_i}-1$ in bounded $Y$-degree as at one prime. Removing the nonzero-augmentation multiplier proves $h_i\ge k$. The same argument shows that if $h_i=k$ the canonical $i$-axis denominator, with the other depths fixed, has eventual valuation
$$
  v_{\pi_i}\big(D_{i,\mathbf n}(1)\,[(X-1)^k]\Theta_{\pi_i}\big)-(n_i-1).
 \tag{8}
$$
This refers to the averaged component; the complementary component is integral. The same negative valuation then also holds for the complete canonical element whenever the expression in (8) is negative. The nonvanishing of $A_{i,n_i}$ at large $n_i$ established in the single-prime theorem gives that of $A_{\mathbf n}$: already (6) is nonzero since the factor $1-\rho_j^{-1}[\rho_j^{-1}]_i$ has no kernel in characteristic zero, its Galois element having finite order.

The cyclic generator can be replaced by any other compatible generators on the wild factors, without strengthening these integral conditions. For $\gcd(a,l)=1$, let $ab\equiv1\bmod l$ with $a,b>0$. On the trace-zero lattice the two integral geometric sums $(\sigma^a-1)/(\sigma-1)$ and $(\sigma^{ab}-1)/(\sigma^a-1)$ multiply to the identity, using $\sum_{t<l}\sigma^t=0$ on that lattice. For the image on the whole integer ring, $(\sigma^a-1)^k$ divides $(\sigma-1)^k$ and conversely by the same integral geometric sums and $\sigma^{ab}=\sigma$, which gives equality of images as well. The third preimage and the fourth difference forced by the usual infinite-primary assumption are thus statements about specific algebraic numbers in a complete mixed tower. To use them for the infinitely-many-primes question still requires an independent obstruction to the displayed integral difference for the original function.
