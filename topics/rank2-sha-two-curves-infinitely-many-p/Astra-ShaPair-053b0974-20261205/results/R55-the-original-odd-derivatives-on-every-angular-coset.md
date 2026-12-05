# The two original odd derivatives on each individual tame angular coset

**已证明（中间结果）。** The exact individual-coset identity and the stated short-direction bounds concern the two original curves. The missing intermediate-length estimate is retained explicitly; no original angular nonvanishing or usual Sha finiteness is asserted.

Fix the two Gaussian type-$(1,0)$ characters $\psi_d$ of $E_d:y^2=x^3-d^2x$, $d=137,219$, and let $N_d$ denote the conductor of the weight-two theta series, $b_d=\sqrt{N_d}/(2\pi)$. Let $q\equiv-1\bmod 8\cdot137\cdot219$ be prime, let $p\mid q+1$ be an odd prime, put $h=(q+1)/p$, and write $C_p$ for the order-$p$ quotient of the Gaussian ring class group of conductor $q$. Before passage to Gaussian units the norm-one projective circle has $q+1$ elements; its kernel for this quotient has $h$ elements. Each coset below consists of $h$ projective lines. All implied constants may depend on the two fixed characters. Put $A_d=b_d q$ and $V(x)=\int_x^\infty e^{-u}\,du/u$. For $c\in C_p$ define the genuine angular statistic
$$
 S_d(c)=2\sum_{\substack{(\mathfrak a,\mathfrak f_d q)=1\\[\mathfrak a]=c}}
 \frac{\psi_d(\mathfrak a)}{N\mathfrak a}\,V(N\mathfrak a/A_d).
 \tag{1}
$$
This is an ideal sum, so Gaussian associates contribute once. Complex conjugation interchanges $c,c^{-1}$. No reality for a single non-self-inverse coset is assumed.

**Individual cosets.** For each $d$ separately, the vanishing of $L'(1,\psi_d\eta)$ for every nontrivial order-$p$ character is equivalent to equality of all $p$ numbers $S_d(c)$. In that case their common value is $O_d(e^{-\delta_d q}/p)$, for a fixed $\delta_d>0$. The sign of each of these primitive twists is minus. On the family $\beta=33/64,\ q\asymp X,\ p\asymp X^\beta$ of R51, the identity-coset statistic from shortest non-torsion Gaussian directions of length at most $X^{35/256-\epsilon}$ is $o(1)$ outside $O_\epsilon(X^{1-c_\epsilon})$ auxiliary primes. The same exceptional set works for both $d$. The entire range of intermediate lengths is not estimated by this assertion.

## Fourier transform and exponential precision

Use the registered rank-two certificates and the positive signs recorded in this session's R32. The analytic-rank-zero implication in the Gross–Zagier–Kolyvagin theorem (for example Zhang, *Heights of Heegner points on Shimura curves*, Ann. of Math. **153** (2001), [Theorem A, p. 28](https://arxiv.org/pdf/math/0101269)) implies $L(E_d,1)=0$: a nonzero central value would force algebraic rank zero. The positive functional-equation sign then gives central order at least two. An exact analytic-rank-two computation is not used.

For the twisted signs one may use the calculation in [the original Gaussian large-order theorem, first section](https://github.com/Rogerhu12/math-research-public/blob/main/topics/rank2-sha-infinitely-many-p/results/R1082-the-original-137-genus-cartan-heegner-point-at-large-gaussian-orders.md). Here is the specialization to both $d$. At split odd old primes the conjugate conductor exponents are equal and the two unramified angular factors on conjugate uniformizers are reciprocal. At inert odd old primes the rational uniformizer has trivial angular character. At the ramified dyadic prime the angular class of $1+i$ has order at most two; the odd-order angular character is trivial there. At $q$ the twist has conductor exponent one and the normalized angular Gauss sum is $+1$: summing a trace additive character on the rational lines of $\mathbf F_{q^2}$ gives $-1$ away from the trace-zero line and $q-1$ on it; its angle is represented by $i$, hence trivial. The underlying unramified unitary Gaussian character takes value $-1$ on $q$, by $\psi_d((q))=-q$. This changes the global sign once. The theta conductor is $N_dq^2$. Splitting the completed Mellin integral using this sign gives $\sum_c\eta(c)S_d(c)=L'(1,\psi_d\eta)$ for every nontrivial $\eta$, with the $V$ above (Gaussian large-order theorem, (2)). Fourier inversion on $C_p$ gives the equivalence claimed in either direction.

For the trivial character the left side has imposed conductor $q$ and weight $V$; its definition in (1) is essential. Temporarily restore the $q$-Euler factor and put $F_d(A)=2\sum_{(\mathfrak a,\mathfrak f_d)=1}\psi_d(\mathfrak a)V(N\mathfrak a/A)/N\mathfrak a$. Put $\Lambda_d(s)=b_d^s\Gamma(s)L(\psi_d,s)$. On any vertical line $\Re z>1/2$,
$$
 F_d(A)=\frac2{b_d}\frac1{2\pi i}\int \frac{\Lambda_d(1+z)}{z^2}(A/b_d)^z\,dz .
 \tag{2}
$$
The numerator vanishes to order at least two at $z=0$; cuspidality removes all other poles and the completed function decays rapidly on fixed vertical strips. Apply $\Lambda_d(1+z)=\Lambda_d(1-z)$ and shift to get the exact identity $F_d(A)=F_d(b_d^2/A)$. For $A=b_d q$ this gives $F_d(A)=F_d(b_d/q)=O_d(e^{-\delta_d q})$. In fact the reinsertion can be calculated: since $q$ is inert of norm $q^2$, the contribution with $q\mid\mathfrak a$ is $\psi_d((q))F_d(A/q^2)/q^2=-q^{-1}F_d(b_d/q)$. Thus
$$
 \sum_{c\in C_p} S_d(c)=(1+q^{-1})F_d(b_d/q).
 \tag{3}
$$
Absolute convergence, $|\psi_d(\mathfrak a)|=(N\mathfrak a)^{1/2}$, and the exponential decay of $V$ prove the uniform bound in (3). Moreover $F_d(b_d/q)=2V(q/b_d)+O_d(e^{-(2-o(1))q/b_d})$ from the unique norm-one ideal. The common value in the zero case is a genuine exponentially small positive real number for large $q$.

## The complete shortest-direction formula

Set $l_d(s)=\sum_{k\ge1,(k,2d)=1}\chi_{-4}(k)k^{-s}$ and extend the coefficient $b(k)=\chi_{-4}(k)1_{(k,2d)=1}$ periodically as an odd function. It has bounded partial sums, $l_d(1)>0$, and
$$
 R_d(u)=\sum_{k\ge1} b(k)V(k^2u)/k
 =l_d(1)\log(1/u)+2l_d'(1)-\gamma l_d(1)+O_d(e^{-\kappa_d/u})
 \qquad(0<u\le C_d).
 \tag{4}
$$
The Mellin transform is $\Gamma(z)l_d(1+2z)/z$, with the displayed residue at zero. Moving to a fixed negative line initially gives a power-saving remainder (Dirichlet $L$ is entire here). For the stronger estimate, two derivatives in $\log u$ give $u\sum_{k>0} k b(k)e^{-k^2u}$. The summand is even in $k$; expand the periodic odd $b$ by its finite additive Fourier series. Its zero frequency vanishes, and Poisson summation of the Gaussian derivative gives $O_d(u^{-C} e^{-c_d/u})$. Integrate twice, matching the constant and slope from the Mellin residue; reduce $c_d$ to absorb polynomial factors. Enlarging the implied constant covers a fixed compact $u$-interval.

For each projective line in $c$ choose a primitive shortest vector $v$ of its determinant-$q$ lattice (the gcd of its two coordinates is 1 since $|v|\ll\sqrt q<q$). Pair a line with $i$ times that line, choosing the associated shortest vector there. Inertness makes these two lines distinct; this accounts for all four Gaussian units together with $v\sim -v$. For each resulting representative $v$ put $w_d(v)=\psi_d((v))/N(v)$ when $(v,\mathfrak f_d)=1$ and zero otherwise. Along its rational span the ideal weights are exactly $w_d(v)b(k)/k$. Removing $q\mid k$ gives an exponentially small error, already covered by (3). In particular $w_d(v)$ carries both the original ray weight and the original archimedean phase. Then
$$
 S_d(c)=2\sum_{v\ {\rm as\ above}}w_d(v)
  \{ l_d(1)\log(A_d/|v|^2)+2l'_d(1)-\gamma l_d(1)\}
  +O_d(h/\sqrt q).
 \tag{5}
$$
Here and in each estimate the two original values of $d$ can be handled at once. To check the error line by line, all noncentral rows are at multiples of $q/|v|$. There are no off-row points below this threshold and in a larger disk of radius $T$ there are at most $O(T^2/q)$: count the $O(T|v|/q)$ noncentral rows and $O(1+T/|v|)$ points per row, using $|v|\ll\sqrt q$. Sum their absolute weights $V(|\alpha|^2/(b_dq))/|\alpha|$ on dyadic shells starting at $q/|v|$. This gives $O_d(q^{-1/2}e^{-c_d q/|v|^2})$, including a constant change to cover the shortest admissible shells. The error in (4) divided by $|v|$ has the same bound after reducing $c_d$. Loss from excluded $q$-multiples is exponentially small as $q$ grows. Summing yields (5). A single short direction can give an exponentially accurate approximation for its own line, but the $h$ lines in (5) need not all be short. The bound $h/\sqrt q$ is a power saving for R51 and cannot be replaced by an exponential saving just from simultaneous vanishing.

## Averaged short directions and deterministic product windows

In the identity coset a projective line from an ordinary rational ideal gives the known main contribution; the other rational torsion directions generated by $1+i$ have weight zero. For a non-torsion direction write $z_v=v/\bar v$. It lies in the identity coset exactly when its reduction belongs to the subgroup of $\mathbf F_{q^2}^\times$ of order $h$. Put $H\asymp X^{31/64}$ a common upper bound on $h$. For any fixed multiplicatively independent pair $z_v,z_w$, with representatives of length at most $2T$, membership of both in such a group implies $z_v^az_w^b=1\bmod q$ for some nonzero integral pair $(a,b)$ of sup-norm at most $2\sqrt H$, by comparing the $>\!H$ elements of an exponent square. After clearing Gaussian denominators the relation is nonzero in characteristic zero and its log norm is $O(\sqrt H\log(2T))$. Hence there are at most $O(H^{3/2}\log(2T)/\log X)$ possible primes $q\sim X$, since there are $O(H)$ such exponent differences. A dyadic shell contains $O(T^2)$ directions. For any fixed non-torsion $z_v$, only $O(\log(2T))$ of them are multiplicatively dependent with it modulo $\mu_4$: in the free lattice of split-prime valuations its saturation is rank one, and the height of a generator is bounded away from zero since every valuation-supported non-torsion Gaussian element has positive absolute logarithmic height bounded below on this fixed field. Passing through $\mu_4$ and associates costs a bounded factor.

Consequently, if $g_q(T)$ denotes the number of non-torsion shell directions in the identity subgroup, then, for $T$ bigger than a fixed large power of $\log X$, the number of $q$ for which $g_q(T)>T/(\log X)^5$ is
$$
 \ll H^{3/2} T^2(\log X)^{11}.
 \tag{6}
$$
Indeed each offending $q$ supplies $\gg g_q(T)^2$ independent pairs. At smaller $T$ the one-generator estimate $O(H^2\log(2T)/\log X)$ for each direction suffices to exclude even one such direction outside $O(H^2(\log X)^C)$ primes. Since $(3/2)(31/64)+2(35/256)=1$, (6) and a dyadic sum give the asserted power-saving exceptional set. Outside it the contribution to (5) of that whole range is $O((\log X)^{-3})$, with fixed old phases, even on taking absolute values.

For completeness, write $\theta=31/64$. A disjoint useful range follows without averaging in $q$: if $T=X^t$ and some fixed positive integer $k$ satisfies $\theta<kt<1-\theta$ with fixed margins then $g_q(T)\ll T X^{-c}$. Remove the dyadic bad directions (they have zero original weight). For every split Gaussian prime pair randomly choose one orientation. A primitive vector has only one of either pair among its factors, and has $O(\log(2T)/\log\log(3T))$ distinct factors by the elementary divisor bound. Some choice retains $\gg g T^{-o(1)}$ odd primitive directions from any set of $g$ such directions. Products of $k$ retained representatives are primitive integer pairs, and each resulting Gaussian direction has at most $T^{o(1)}$ such representations by unique factorization and the fixed-$k$ divisor bound. Their reductions are on the $h$ lines. On any one line there are $O(1+T^{2k}/q)$ primitive directions of length at most $(2T)^k$: its central row has at most two and other rows obey the preceding disk estimate. Therefore $g^k\ll T^{o(1)}H(1+T^{2k}/q)$, which is the stated saving for the original-weight-bearing directions.

For example $t=1/3$ is in neither the pair range nor any fixed product window here. Formula (5) retains the true signs and amplitudes in this range; it does not establish a nonzero original order-$p$ first derivative on the horizontal family.