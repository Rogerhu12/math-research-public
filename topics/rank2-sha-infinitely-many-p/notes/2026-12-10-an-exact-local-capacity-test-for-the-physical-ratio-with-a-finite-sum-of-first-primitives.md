# An exact local capacity test for the physical ratio with a finite sum of first primitives

Let $U=s_{225}$ and $V=a_{5625}/a_{5625}(0)$ be the two physical degree-ninety sections on $E_1$, in the fixed reduced Néron frame. Write $R_n=h_n(U)/h_n(V)$. Fix $90\mid L$. Keep the original admissible row and column lists, including $x_i+y_j\ge 2m$ and the requirement that every actual reference value be nonzero. Let $S$ be the fixed normalization set of the [native comparison](2026-12-10-the-integer-numerator-ideal-of-the-original-hankel-minors-at-all-primes-and-both-native-reductions.md), enlarged once for small exceptional primes. In particular $2\in S$. Put $r_q=q-\chi_K(q)$ and $\tau_q=1+v_q(L)$.

Let $\mathcal P(L)$ be the explicit finite set from [the common support proof](2026-12-10-a-fixed-prime-support-and-an-all-size-quadratic-bound-for-the-numerator-ideals-of-the-original-hankel-matrices.md), with $S$ removed. It contains every native prime $q\notin S$, meaning $r_q\mid L$. The following construction uses this finite set and $L$, independently of the primary-group answers and of the matrix size.

There exist a number field, fixed elements $\alpha_1,\ldots,\alpha_D$ that are units away from $2$, and a root of unity $s$, such that the single sequence
$$
              f_L(k)=\frac{R_{Lk}}{k^2}
                       +\frac{1}{k}\sum_{i=1}^D s^i(\alpha_i^{Lk}-1)       \tag{1}
$$
has the following properties. Form $\mathcal J_m(L)$ as the sum of the individual numerator ideals in lowest terms of all nonzero admissible minors of $(f_L(x+y))$, outside $S$. At a place over any nonnative $q\notin S$ its valuation is zero for every $m$. At each native place carrying the original bounded Amice comparison, and at every extension of that place to the construction field, its valuation, normalized by $v(q)=1$, satisfies
$$
 \begin{aligned}
       v(\mathcal J_m(L))&=0\quad\text{for every }m
                         &&\text{if the native zero is simple},\\
       \lim_{m\to\infty}\frac{v(\mathcal J_m(L))}{m^2}&=\tau_q
                         &&\text{if its order is at least two}.            \tag{2}
 \end{aligned}
$$
The physical comparison at the specified marking identifies the two cases with finiteness and infinitude of the whole usual primary group of $E_{225}/\mathbf Q$. The assertions about the other places use their indicated local hypotheses. In a sum with local-degree weights the conclusions at all extensions of one old place contribute exactly its original field-normalized weight.

## The simultaneous algebraic parameters

Use the [common denominator construction](2026-12-10-a-common-denominator-for-weight-shifts-covering-prescribed-cylinders-at-finitely-many-study-primes.md) at all primes of $\mathcal P(L)$. We make the residue prescription explicit. At each $q$ choose a generator $\theta_q$ of the order-$r_q$ group in the local CM marking. For its allowed trace disk take $b(x+x^{-1})$ with $x=\theta_q g_q^a$ for a unit exponent $a$, where $b$ is the common power of two and $g_q$ the principal generator. The two residual roots are distinct. The local trace derivative in the multiplicative coordinate is $b(1-\theta_q^{-2})$, a unit, so specifying the trace modulo $q^2$ fixes the appropriate branch through the first principal digit. The compact splitting theorem there supplies, in one conjugation-complete list, both roots over every one of the required trace disks, at every place. All entries of the list lie in the local unit circle, or in $\mathbf Q_q^\times$ at a split prime. At every such place some $\alpha_i$ has both residual order $r_q$ and principal logarithmic coordinate
$$
           u_i=\frac{\log(\alpha_i^{r_q})}{r_q\log g_q}\in\mathbf Z_q^\times .
$$
All the other $u_i$ belong to $\mathbf Z_q$. This uses the whole old choice of the two sections; these new scalars occur only in the added term of (1).

Take the order of $s$ to be a prime away from $\mathcal P(L)$ such that its residue degree exceeds $D$ over every old local coefficient field, also adjoining the unramified quadratic field. Existence follows by excluding the prime divisors of finitely many $q^{fj}-1$, $1\le j\le D$. The elements $1,\bar s,\dots,\bar s^D$ are then linearly independent at every indicated place. This remains true at each extension over the given old place. In particular at a native prime, with $\lambda=L\log g_q$ and $v(\lambda)=\tau_q$, all the factors $\alpha_i^{Lk}$ are precisely $\exp(\lambda u_i k)$. After multiplying (1) by $k^2$, its added analytic term has zero value and zero first derivative at $k=0$.

## Excluding every nonnative prime

Outside $\mathcal P(L)\cup S$ the original support proof supplies a single angular class with $R_{Lk}$ a unit, uniformly at the given place. Choose the original steps and middle indices $k_b$ in this class, with $q^b\mid k_b$. At the center the original term has valuation $-2v(k_b)$ and the addition in (1) has valuation at least $-v(k_b)$. At each other offset both contributions are bounded in denominator for fixed $m$ as $b\to\infty$. The middle anti-diagonal is uniquely dominant. This gives a nonzero minor of negative valuation, with all entries defined.

Now take $q\in\mathcal P(L)$ with $r=r_q\nmid L$. Choose $k_b\equiv1\bmod r$, $q^b\mid k_b$, and $k_b\to+\infty$. In its marked extension some $\alpha_i^{Lk_b}-1$ is a unit, by the residual order condition. The old value $R_{Lk_b}$ belongs to the old coefficient field. The independent residue basis just chosen gives
$$
 v\!\left(R_{Lk_b}+k_b\sum_i s^i(\alpha_i^{Lk_b}-1)\right)
   =\min\bigl(v(R_{Lk_b}),\ \min_i v(k_b(\alpha_i^{Lk_b}-1))\bigr)
   \ \le\ v(k_b) .                                                      \tag{3}
$$
Indeed divide all coefficients by one of minimal valuation before reducing. The denominator reference in (3) is nonzero for all sufficiently large indices used below.

Here is the required off-center control, including a possible zero of that reference at weight zero. On the angular class $n\equiv i_0=L\bmod r$, $0\le i_0<r$, the two sections give a meromorphic ratio on a neighborhood of the $q$-adic weight $k=0$, with $n=Lk$. At an inert prime this follows by applying to each section $S_0$ the convergent interpolation
$$
   \sum_{j\ge0} ((Lk-i_0)/r)_j\, c^{-j}
              [z^{jr+i_0}]\exp(-cz^r)S_0(z),
  \qquad v(c)=-1 .
$$
The original bound on the last coefficient is $-\lfloor(jr+i_0)/(5(q-1))\rfloor$ in valuation. Thus the displayed coefficients tend to zero geometrically in the unit Gauss norm on $k$, including when $i_0$ is not small. At positive weights in the class the sum terminates and the factorial multipliers are common. [Invariant factors of the degree-ninety pencil, (5)](2026-12-10-the-invariant-factors-of-a-window-of-elliptic-theta-derivatives-in-the-original-degree-ninety-line.md).

At a split prime use the unit part of the two genuine ordinary measures, with the factor $\omega(x)^{i_0}$ on the unit group. These functions are analytic on the integer disk in $k$. Their ratio differs from the actual ratio at large positive weights by the quotient of the two Euler factors of the form $1-(\eta/a)(\pi/a)^{Lk}$; this quotient tends to one. The common period cancels. [Ordinary Euler separation, (2)](2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md).

The denominator analytic function used at either type is nonzero as a function. For completeness the rotation projector $\sum_{\epsilon^r=1}\epsilon^{-i_0}V(\epsilon z)$ is nonzero and has unboundedly many Taylor indices. In the Gaussian-normalized translation-invariant mean, different commensurability classes of the lattices $\epsilon^{-1}\Lambda$ are orthogonal, by the magnetic-translation and Bessel argument of [the native column proof](2026-12-10-infinite-hankel-rank-on-every-native-column-of-the-original-rational-theta-ratios.md). The class of $\Lambda$ gives $6V$ because $6\mid i_0$ and $\mu_r\cap K=\mu_6$. Its squared norm is positive. A polynomial after this Gaussian normalization has zero mean square, so the projection cannot have a Taylor tail of zeros. If only the subprogression of indices $n=Lk$, $k\equiv1\bmod r$, is used, apply the same argument with modulus $Lr$ and angular index $L$. This also works for a conjugate physical reference. Every positive ordinary Euler factor here is nonzero for sufficiently large $n$. We have thereby excluded an identically zero denominator without assuming every low angular value to be a unit.

Take an integer step $e$ divisible by $r$ and a sufficiently large power of $q$. On a sufficiently small punctured closed neighborhood of zero the analytic reference has no zero. All the finitely many nonzero offsets $(i+j-m+1)e$ lie there, and so do the sufficiently late nonzero centers $k_b$. Therefore the off-center reference denominators are bounded at $k_b+(i+j-m+1)e$, since the arguments approach those nonzero offsets. This last bound is for the meromorphic ratio; at a split prime the exact Euler quotient remains bounded there along the positive integer sequence. Each correction term is also bounded off-center. Use nonnegative lists with those sums and take $k_b$ large enough for the tail restriction. Inequality (3) again gives the uniquely dominant anti-diagonal for all large $b$. This proves the claimed exclusion in every size, including at places above the auxiliary prime used to define $s$ when it lies outside $\mathcal P(L)$.

## Native lower estimate and the exact first-layer symbol

At a simple native zero the added term in (1) is analytic at zero. The old simple pole persists and gives the usual anti-diagonal proof in every size. Now assume a double or higher native zero and let $\mu$ be the original bounded native measure, so $\int1\,d\mu=\int t\,d\mu=0$. Put $I Q(t)=\int_0^t Q(v)\,dv$ on polynomials, with the indicated zero constant. On the analytic part of the integer grid the exact identity is
$$
       f^{\rm an}(k)=\lambda\,\nu_1\bigl(\exp(\lambda kt)\bigr),\qquad
       \nu_1(Q)=\lambda\int I^2Q(t)\,d\mu(t)+\sum_i s^i I Q(u_i).
                                                                         \tag{4}
$$
The factor $\lambda$ occurs once outside the functional. Indeed $I^2\exp(\lambda kt)$ is $(\exp(\lambda kt)-1-\lambda kt)/(\lambda k)^2$, while the first primitive has only its constant subtracted. The ordinary inner term of the original comparison is retained when recovering the true tail from (4).

The added $k^j$ coefficient in (1) is $\lambda^{j+1}\sum_i s^iu_i^{j+1}/(j+1)!$. Its valuation is at least $(\tau_q-1/(q-1))(j+1)$. The integral monomial Cauchy–Binet expansion and the two integer Vandermonde factors $\prod_{\ell<m}\ell!$ in the original lower estimate consequently give $\tau_qm^2-O_{q,L}(m\log(2m))$. Replacing $j+2$ by $j+1$ in the coefficient bound changes the cost by only $O_{q,L}(m)$. For split primes the same expansion allowing inner-ball errors on $j$ rows retains the lower bound, since every such error costs at least $2m\tau_q$ on the native positive tail.

To prove the upper estimate one can use the rectangular endpoint theorem with its actual first-primitive symbol. We give the change to the entire proof, since the new second summand of (4) is a path integral. Put $y(t)=(\exp(\lambda t)-1)/\lambda$ and $\vartheta(Z)=\log(1+\lambda Z)/\lambda$. Write $a_j=\int_{j+q\mathbf Z_q}t\,d\mu$ and $b_j=\int_{j+q\mathbf Z_q}d\mu$. For $j\ne0$ put $d_j=\sum_{\bar u_i=j}s^i$. The full endpoint weights are now
$$
   w_{\omega_j}(Z)=
      \frac{\lambda a_j-\lambda\vartheta(Z)b_j+d_j}{1+\lambda Z}.
                                                                         \tag{5}
$$
They are integral and at least one is a unit: a nonzero $\bar u_i$ occurs, the corresponding $d_j$ is a unit by the independence of the reductions, and the first two terms are in $q$ times the Gauss ring. No value of an individual unknown native mass has been used.

To verify (5) in the growing rectangle, put $c_n=\nu_1(y^n)$. In the first primitive at $u_i$ for the monomial in $y$, change variables to $Y=y(t)$; the Jacobian is $(1+\lambda Y)^{-1}$. Thus its contribution in degree offset $\ell$ is precisely
$$
           (-\lambda)^\ell
             \frac{\sum_i s^i y(u_i)^{n+\ell+1}}{n+\ell+1}.
$$
The old double primitive contributes its original expansion multiplied by $\lambda$. Its coefficients are those of $(t-\vartheta(Z))/(1+\lambda Z)$. In both expansions the coefficients of the numerators decay geometrically in $\ell$, uniformly in $t$ and the finite list of $u_i$. Fix a block size $a$ and $R=a+q-1$, take $Q=q^H$ and $0\le n<(R+a)Q$. In $Q c_n$ all $\ell$ beyond a fixed cutoff give an error in $q\mathcal O$ by $v_q(n+\ell+1)\le H+\log_q(R+a+2)$ up to $\ell\le Q$ and logarithmic growth thereafter. For the remaining offsets with $Q\nmid n+\ell+1$ the prefactor $Q/(n+\ell+1)$ is in $q\mathcal O$. If $n+\ell+1=uQ$ with $u$ in a fixed finite range, the usual Teichmüller substitution on every residue disk gives $\omega_j^u$ at a unit and zero at a nonunit, with error tending to zero even after dividing by $u$. Here $y(t)\equiv t\bmod q$ and $u_i\in\mathbf Z_q$. This proves exactly (5) in the endpoint matrix $\big(\sum_{j\ne0}w_{\omega_j}(Z)\omega_j^{I+J+1}/(I+J+1)\big)_{I<R,J<a}$.

The remainder of [the full first-layer proof, (2)–(8)](2026-12-10-the-residues-of-the-hankel-pade-matrices-and-the-full-quadratic-limit-at-an-active-first-layer.md) now applies with $\kappa=0$. More explicitly, the distinct endpoint residues and the unit weight give an integral left inverse of this rectangular matrix over the Gauss ring by its rational derivative. Evaluating a fixed polynomial approximation at the nilpotent $Q$-step shift gives an integral error in $q\mathcal O$ and a corner of bounded rank. Thus $Q c_{i+j}$ on $RQ$ rows and $aQ$ columns has a minor of size $m_H=aQ-O_{a,q,L}(1)$ with valuation at most zero. The genuine integer forward differences in (4) multiply $c_{i+j}$ by $\lambda^{i+j+1}$, so the original analytic minimum at $m_H$ is at most
$$
          \tau_q(1+(q-1)/a)m_H^2+O_{a,q,L}(m_H\log(2m_H)).
$$
The integral analytic minima are nondecreasing. The positive-tail exponents are bounded above by them via the simultaneous large $q$-adically vanishing shifts of the lists, with the ordinary inner error tending to zero. For $A Q\le m<qA Q$ take $a=\lfloor m/Q\rfloor+2$, as in the cited proof, and then $A\to\infty$. This proves (2) at every such place with the same integer sizes tending to infinity.

The auxiliary parameters depend on $L$. On native branches they preserve exactly the zero and first derivative of the old numerator in the additive weight. The construction gives an explicit first-primitive change to the matrix and the full local limit for that changed matrix. Its native main term equals the known original Vandermonde lower coefficient. A global estimate strictly smaller than the necessary sum over bad native primes would require further arithmetic information.