# The external Eisenstein unit and the actual separation of full Cartan levels

Let $E/\mathbb Q$ be non-CM, $J=j(E)$, and let $M=\mathbb Q(\zeta_3)$ occur as its actual nonsplit Cartan quadratic quotient at an exceptional prime $p>37$. Use the set $W=W(J)$ of the [compulsory cubic inertia theorem](R2119-a-compulsory-cubic-inertia-value-for-the-actual-eisenstein-cartan-field.md). Thus $q\ne3$ belongs to $W$ precisely when $v_qJ>0$, $3\nmid v_qJ$, and $q\not\equiv\pm1\bmod9$; two is included under this rule. Include three if $J-1728=-3h^2$ in $\mathbb Q_3^\times$ and the unit part of $(h-24)/(h+24)$ is not $\pm1\bmod9$. Put

$$
       U_0=\prod_{\substack{q\ge5,\ v_qJ>0,\ 3\nmid v_qJ\\q\equiv\pm1\ (9)}}q .

$$
No size restriction on the original denominator is imposed, and no negative contact is included in this product. Use “full” and “index three” below for the actual residual own inertia in the nonsplit Cartan. The chosen higher level $p^h$ need only be attained.

1. For every actual full $p$ with quotient $M$, $W\setminus\{p\}\ne\varnothing$. In particular if the unique visible place is an actual coefficient prime, its own inertia has index three. If $|W|=2$, each member that is an actual $M$-coefficient prime has full own inertia.
2. If $|W|=3$ and distinct actual $M$-coefficient primes $p_1,p_2\in W$ are both full, their actual rationally normalized cubic twist characters are distinct. Among the members of $W$, their inertia choices differ at precisely these two places. For attained levels $m_i=p_i^{h_i}$, for each $\epsilon>0$ one has effectively

$$
                       p_1p_2 U_0\gg_\epsilon
                        \min(m_1,m_2)^{\kappa-\epsilon},              \tag{1}

$$
where $\kappa=(4/3)\exp(2/3)>2$, doubled if the common quartic discrepancy has quadratic part $\theta=1$ in the notation of the [distance theorem](R2119-distinct-actual-eisenstein-cubic-twists-and-a-compulsory-nonprincipal-prime.md). The doubled value holds in particular if any actual $M$-prime of this curve is $5\bmod12$.
3. If all three $p_i\in W$ are actual full $M$-coefficient primes, all three respective cubic twists are pairwise distinct. Order the attained powers $m_1\ge m_2\ge m_3$. Then

$$
             p_1p_2p_3\, U_0\gg_\epsilon (m_2m_3^2)^{(\kappa-\epsilon)/2}.   \tag{2}

$$
For example, for three distinct full first levels in $[X,2X]$ this requires $U_0\gg_\epsilon X^{3\kappa/2-3-\epsilon}$. Two such levels in the same window under assertion 2 require $U_0\gg_\epsilon X^{\kappa-2-\epsilon}$. These give exclusions at arbitrarily moving coefficient and auxiliary primes. They impose no number or size condition on poles, on contacts of $J-1728$, or on any other exceptional field of the same curve.

## Proof

Use the same compatible CM action and orientation as the [unit and angular count, §1](R2119-counting-the-actual-eisenstein-cubic-angles-and-testing-the-remaining-quartic-part.md). With $B_*:y^2+y=x^3$, write $\lambda_m,\psi_m$ for the actual and good reference characters of $G_M$ at an attained $m=p^h$ and $\beta_m=(\lambda_m/\psi_m)^4$. Their cubic values are identified in $\mu_3\subset M$. Evaluate at $\zeta=\zeta_3$, using the fourth power of the raw actual character on external local units and its fourth power after division by the reference at the coefficient place. The earlier local calculations show that the product of these evaluations over the places at a rational $q$ is nontrivial precisely on $W$, including the displayed test at three. At split $q$ the two evaluations agree and their product is their square, still nontrivial if either is. The old proof does not require the excluded coefficient to be small compared to any factor of $J$.

Normalize the nonzero exponents by putting $+1$ for $\psi_m(\operatorname{art}_{M_p}\zeta)$. This is one fixed primitive cube root across all coefficient primes in the compatible orientations: the good coefficient-place Lubin–Tate value is inverse to the value of the one ramified external place of the same reference, namely three, by reciprocity on $B_*$. Each $q\in W$ gives $x_{m,q}\in\{+1,-1\}$ in this normalization. The global principal idèle gives

$$
                           \sum_{q\in W}x_{m,q}=-1\pmod3.             \tag{3}

$$
This is exactly the signed sum underlying the earlier angular count. At an external $q$ one subtracts the same fixed local geometric reference value to recover the restriction of $\beta_m$; at its coefficient the reference has good prime-to-coefficient inertia and the finite corrected local sign is already the restriction of $\beta_m$. Hence different sign entries between two physical levels force different $\beta_m$'s. At $q\in W$ of residue characteristic at least five, the injective evaluation on the two possible opposite local cubic characters also gives equality of restrictions whenever the signs agree, irrespective of which coefficient is used.

Retain the raw factor at its own $p$. The prime is inert in $M$; the local projective image on residues factors through the cyclic group $\mathbb F_{p^2}^\times/\mathbb F_p^\times$ of order $p+1$. Here $[\zeta]$ has order three. The inertia image is the whole rotation or its subgroup of index three by the actual inertia classification ([R1743 §§4,7](R1743-original-finite-Honda-Cartan-depth-and-exact-j-divisibility.md) and the local result cited there). Thus $\lambda_m(\operatorname{art}_{M_p}\zeta)$ is nontrivial exactly in the full case. Indeed a surjective map between these two cyclic groups is an isomorphism, and an endomorphism with image of index three kills their subgroup of order three. Passing from the residual to an attained higher level does not alter any element of order three. The use of the linear character or of its projective image makes no difference on this element, since $3\nmid p-1$.

If inertia is full, the external factors of the **raw** character on this principal idèle cannot all multiply to one. At an external finite place the fourth power is unchanged on the order-three unit, and the local description just recalled puts every possible nontrivial contribution in $W$; its archimedean place is complex. This proves the first assertion's external-place statement. More precisely at any own $p\in W$ its raw factor has exponent $1+x_{m,p}$, since the corrected value has exponent $x_{m,p}$ and the good reference exponent is one. Therefore

$$
        x_{m,p}=+1\quad\Longleftrightarrow\quad\text{own inertia full},\qquad
        x_{m,p}=-1\quad\Longleftrightarrow\quad\text{own inertia of index three}.

$$
If $|W|=1$, (3) forces the sole entry to be $-1$. If $|W|=2$, both entries are $+1$. If $|W|=3$, exactly one entry is $+1$. In the last case the sign vector of a full member must have its unique $+1$ at its own coefficient. Thus two full members have different genuine $\beta_m$'s and agree at the third visible place, without assuming the twists distinct in advance.

Let $U_{ij}$ be the product of the positive active primes $q\ge5$ where those two genuine characters' inertia restrictions differ as in the distance theorem. Every active prime of this size is either in $W$ or divides $U_0$. Their two differing visible primes are $p_i,p_j$. Hence $U_{ij}\mid p_i p_j U_0$; the distance theorem (1) supplies (1) here, since the total attained power in the entire group for each character dominates its individual $m_i$. For three full members, multiply the three lower bounds. At every quiet $q\mid U_0$, there are only two possible inertia choices, so among the three unordered pairs that prime occurs zero or two times. Each of the three visible coefficients occurs twice. Consequently

$$
             \prod_{1\le i<j\le3} U_{ij}\le(p_1p_2p_3 U_0)^2,
 \qquad \prod_{i<j}\min(m_i,m_j)=m_2 m_3^2 .

$$
This proves (2). In (1) one can even delete from $U_0$ all split primes below $L^2/4$ if $\theta=1$, or below $L/2$ otherwise, with $L=\min(m_1,m_2)$. The same deletions hold in (2) with $L=m_3$. Indeed §2 of the distance theorem rules out a discrepancy at any such split prime for every pair being used. All constants retain the effectiveness and parameter dependence of the distance theorem. The result leaves curves with one moving full level and a qualifying external place, or with a sufficiently large quiet positive product, open.