# An integral measure on the original split division grid and its six quadratic trace sections

Let $C$ be the CM elliptic coordinate of the positive definite theta surface $A=C^2$ for $K+jK$, $K=\mathbf Q(\sqrt{-3})$, $j^2=-1$. Use the original curve $y^2=x^3+225$, the split prime values $p=x^3+30y^3$ on the full old ray, and the fixed old section $S$ of [the two tame branches](2026-12-10-a-pair-of-tame-ordinary-mellin-branches-and-a-uniform-two-digit-trace-on-the-original-theta-surface.md). All old components at $2,3,5$, the real Gaussian and the cubical rigidification are those of that source. Enlarge the fixed exceptional set to ensure good unramified integral models of the data. Let $\alpha$ be the arithmetic Euler root which is a unit at the study place, $\beta=p/\alpha$, and $P_n$ the additive modulation of conductor $p^n$ in either of the two parallel dual directions of $C$. Set $pP_n=P_{n-1}$. Let $\theta$ be the cubic character in the first component of the Kummer character of $p$. For $a=1,2$ and $i\bmod3$ set $k=2a-i\bmod3$. Write $\Gamma=1+p\mathbf Z_p$, $U_n=(\mathbf Z/p^n)^\times$, $D_n=\Gamma/(1+p^n\mathbf Z_p)$, and $\langle t\rangle=t/\omega(t)$ for removal of the Teichmüller part. In each $D_n$ use the Dirac group ring basis.

## Distribution before passage to primitive characters

With the symmetric splitting of the Heisenberg group on the marked CM division direction, put
$$
 Q_n=\sum_{A,B\in U_n}\theta^i(A)\theta^k(B)\,
       S([A]P_n,[B]P_n)\,[\langle A/B\rangle]\quad(n\ge1).
 \tag{1}
$$
The torsion scalars are integral at good places. This holds also for connected torsion by the rigidified isomorphism $[p^n]^*\mathcal L\simeq\mathcal L^{p^{2n}}$ on a symmetric line. Its isomorphism on a torsion fiber identifies the indicated power with the rigidified fiber at zero. The canonical symmetric splitting on the odd isotropic subgroup is compatible with restriction and with multiplication by units. These are the same evaluation scalars and the same embedding of the CM period as in the cited source.

Write $\operatorname{pr}$ for the quotient of adjacent finite group rings. The exact distribution and its continuous specialization are
$$
 \operatorname{pr} Q_n=\alpha^2Q_{n-1}\quad(n\ge2),\qquad
 \mathcal W_{a,i}=\lim_n\alpha^{-2n}Q_n
             =\frac{p^2}{G_1(\theta^a)\alpha^2}\, B_{a,i}.
 \tag{2}
$$
The integral measure on the left has no depth-dependent scalar at the study place.

Here is the computation on the physical test, including characters that are imprimitive at the indicated level. Pair (1) with an arbitrary function on $D_{n-1}$. For the input at the study place write the modulations as $e((AX+BY)/p^n)1_{\mathbf Z_p^2}(X,Y)$, with the fixed additive convention in the two-branch formula. Sum over the $p$ lifts in each coordinate of each pair at level $n-1$. The angular coefficients and the test on $D_{n-1}$ are constant over these lifts. Their two additive sums force $(X,Y)\in p\mathbf Z_p^2$ and supply $p^2$. What remains is the full level $n-1$ test evaluated at $(X/p,Y/p)$. It still has the required simultaneous cubic character, so the compact source integral and its original volume are unchanged. In the normalized Godement map of the two-branch formula the substitution $(X,Y)\mapsto(pX,pY)$ multiplies the homogeneous vector by $\beta^2$. The inverse substitution multiplies it by $\beta^{-2}$. This gives $p^2\beta^{-2}=\alpha^2$ for the **entire** matching test. The calculation does not apply the homogeneity to individual nonmatching Heisenberg letters. The primitive even conductor formula in that source now identifies the two sides of the measure identity at all its primitive even conductors.

For bounded Fourier uniqueness one may use a fixed discretely valued coefficient ring: for each fixed $p$, the coefficients in (1) themselves transform under $G_F$, with $F$ the fixed old field containing $\mu_3$, by the order-dividing-three character $\theta^{-i-k}(\rho_{\mathfrak d})$. Here $\rho_{\mathfrak d}$ is the CM character on this division direction. Indeed Galois acts on both indices through the same scalar, fixes their ratio, and preserves the symmetric splitting. Hence one finite extension contains these coefficients at every $n$. After adjoining the normalizations of $B_{a,i}$ and clearing fixed scalars, preparation in the one-variable Iwasawa algebra proves equality from the infinitely many primitive even conductors. This supplies (2) at all orders.

Let $d_n(t)\in[0,p^{n-1}-1]$ be the representative of $\log_p\langle t\rangle/\log_p(1+p)$ modulo $p^{n-1}$. For $j=0,1,2$ define
$$
 L_{n,j}=\alpha^{-2n}\sum_{A,B\in U_n}\theta^i(A)\theta^k(B)
                   \binom{d_n(A/B)}j S([A]P_n,[B]P_n).              \tag{3}
$$
It is congruent modulo $p^{n-1}$ to the $j$th power-series coefficient of $\mathcal W_{a,i}$ in the parameter $[1+p]-1$. Indeed the binomial test on any principal coset changes by an element of $p^{n-1}\mathbf Z_p$ there since $j!$ is a unit. In the paired branches $a=1,\ (i,k)=(0,2),(2,0)$ the first two coefficients vanish for all the chosen primes. If the original usual primary group $\Sha(E/\mathbf Q)[p^\infty]$ is infinite the third vanishes as well. These assertions follow from the actual ranks and the product of the two different Mellin branches in the cited source. They retain the scalar in (2). The latter need not be a unit.

## Which direction the additive modulation selects

At the marked study place the $P_n$ are on the étale summand of the ordinary CM group. Consequently they reduce to points of exact order $p^n$. We give a calibration because interchanging the character on the inducing lines does not by itself identify a geometric Heisenberg direction.

Keep the very same Weil realization and degree, using its original spherical source at $p$ for this calibration. There exists a fixed translate of the original old tensor, unmodified at $p$ for all sufficiently large $p$, whose section $S_*$ satisfies $S_*(0,0)\ne0$. More explicitly one can use the class with $W(\delta,4)\ne0$ in [the norm-nineteen calculation](2026-12-09-the-norm-one-logarithm-in-the-original-ordinary-sphere-and-its-fixed-norm-nineteen-coefficient.md). The underlying quaternion $q=\delta+4j$ has norm $19$. A nonzero such old reading, or either of its normalized conjugates giving a nonzero integral reading, is a value of the same spherical lift at a finite adelic argument supported at the fixed old places. The reduced norms there are $19$ or $19^{-1}$, which are norms from $K$ since $19$ splits and is principal. Choose a fixed generator above $19$ and its inverse at the required places to lift this argument to the unitary similitude pair. Away from these finitely many places keep the old data; a fixed ideal factor at $19$ is harmless and all its choices are independent of $p$. Thus, by the defining theta lift with the unramified study vacuum, the value is the fixed compact source sum of the corresponding old theta letters at zero. At least one matching old tensor sum has this nonzero value. Equivalently keep the whole compact old sum as $S_*$. Its old toric character is the one of the original spherical source at the study place. This uses a translate inside the original global theta realization, with its fixed complex period, and changes neither the local additively modulated vacuum nor the CM dual coordinates there. We use this letter only to determine the geometric direction. In the fixed algebraic normalization its nonzero center is a unit off a finite set of primes.

For the original spherical source, the transfer of $1_{p\mathbf Z_p^2}$ is $\beta^{-2}$ times that of $1_{\mathbf Z_p^2}$ by the same Godement substitution, now with trivial simultaneous character. The complete sum of both additive modulations of level one is exactly $p^2 1_{p\mathbf Z_p^2}$. It follows, with the same fixed old normalization on both sides, that
$$
 \sum_{A,B\bmod p} S_*([A]P_1,[B]P_1)=\alpha^2 S_*(0,0).            \tag{4}
$$
The unramified CM torus inducing data and the theta normalization in this argument are those of the original weight-two lift, not of an independently rescaled cubic lift.

Suppose $P_1$ specialized to zero at the study place. On the good model each torsion fiber in (4) would specialize to the rigidified fiber at zero. More precisely the $p^2$-power of its evaluated scalar reduces to $S_*(0,0)^{p^2}$ under $[p]^*\mathcal L\simeq\mathcal L^{p^2}$; both rigidifications at the origin agree and all permissible $p$-power roots of unity reduce to one. Frobenius squared is injective on the residue field, so **every scalar** in this sum reduces to the same $S_*(0,0)$. Its sum reduces to zero, contrary to the right side of (4). This proves the assertion for $P_1$. The split CM decomposition has exactly one connected and one étale summand and the chosen direction is a single CM summand. The compatibility $pP_n=P_{n-1}$ proves the exact reduction orders. At the place over the opposite prime of $K$ the same algebraic points are on the connected summand by the CM action on the tangent line. This last statement concerns the unchanged algebraic points.

## A quadratic trace in a vector bundle of rank six

We describe the full reduction of (3) for $n=2$, including its Teichmüller factors. Denote reduction at the marked prime by a bar, and work over an algebraic closure of its residue field. The degree-$p$ CM endomorphism $V$ cutting out the étale line $\langle\bar P_1\rangle$ is separable. Use the twofold product $v=V\times V$ on $\bar A$. Let $\mathcal L$ denote the symmetric rigidified polarization line of $S$. Its Hermitian form is diagonal of equal CM type; the entire calculation also works for the two separately fixed diagonal degrees. Thus $v^*\mathcal L$ and $\mathcal L^p$ have the same polarization. Their difference, being symmetric in $\operatorname{Pic}^0$, has order dividing two. If necessary use once and for all the line $[2]^*\mathcal L$ and $[2]^*S$, and replace each $P_n$ by $[2^{-1}\bmod p^n]P_n$. This changes none of the original values in (1), by functoriality of symmetric evaluation. On this line the difference disappears, giving the rigidified integral isomorphism $v^*\bar{\mathcal L}\simeq\bar{\mathcal L}^p$. In particular $\bar S^p$ gives a section of $v^*\bar{\mathcal L}$. Evaluating it at a selected lift of a base division point, in the fiber over that base point, gives exactly the $p$th power of the old evaluation. This follows either by pullback of the symmetric lift or by raising the torsion identification to its $p$-power order and using injectivity of Frobenius in the residue field. Consequently the deck translations used next put all terms in each sum in a common line.

Let $G=\ker v=(\mathbf F_p)^2$, with generators $\bar P_1$ on each axis. Set $I=(T_{1,0}-1,T_{0,1}-1)$ in the deck group algebra, where $T_{u,v'}$ translates the argument by $(u\bar P_1,v'\bar P_1)$. Define the subbundle
$$
             \mathcal D_2=(v_*\mathcal O_{\bar A})[I^3].
 \tag{5}
$$
It has rank six. Indeed, on an étale trivialization of this finite étale torsor the pushforward is the function algebra on a simply transitive $G$-set. Its functions killed by all third differences are the polynomials of total degree at most two in the two sheet labels. Alternatively the regular pairing gives the dual of $k[G]/I^3$, which has basis of degrees $0,1,2$ and dimension $1+2+3$. Descent gives the asserted bundle. For $h,l\ge0,\ h+l\le2$ put
$$
        M_{h,l}=\sum_{u,v'\in\mathbf F_p} u^h(v')^l\,
                   T_{u,v'}(\bar S^p)
       \in H^0(\bar A,\bar{\mathcal L}\otimes\mathcal D_2).          \tag{6}
$$
The third finite differences of the scalar polynomial vanish identically, proving the asserted inclusion even when some of these sections vanish.

For each $a_0,b_0\in\mathbf F_p^\times$, let $\hat a_0,\hat b_0$ be their Teichmüller lifts modulo $p^2$. Use the base point $v([\hat a_0]\bar P_2,[\hat b_0]\bar P_2)$ and the sheet $([\hat a_0]\bar P_2,[\hat b_0]\bar P_2)$. Evaluate (6) there and use the fixed torsion rigidification at the base point. For the coefficients of the six basis monomials use the polynomial
$$
                          \binom{a_0^{-1}u-b_0^{-1}v'}{j}.            \tag{7}
$$
Multiply the resulting value by $\bar\theta^i(a_0)\bar\theta^k(b_0)$ and sum over all $a_0,b_0\ne0$. The result is exactly $\overline{\alpha^{4}L_{2,j}}^{\,p}$. To see it write $A=\hat a_0(1+pt)$, $B=\hat b_0(1+pt')$. In characteristic $p$, $d_2(A/B)=t-t'$, and the deck shifts from the chosen sheet are $u=a_0t,\ v'=b_0t'$. Tame roots and coefficients of (7) lie in $\mathbf F_p$, so the $p$th power needed for the common fiber accounts for every term. This also shows why the distinguished lifts matter even though the vector bundle has small rank.

In particular the paired order-two test at level $p^2$ involves evaluations of six specific traces on the étale isogeny of the original surface. A nonzero result for $j=2$ at one such prime implies finiteness of its usual primary group by (2)–(3). The dimension of (5) counts the ambient sections at that prime. It gives no lower bound for this particular weighted trace and supplies no assertion of infinitely many nonzero primes.
