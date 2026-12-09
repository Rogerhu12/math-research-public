# One tame triple of orders (1,2,1) for the first digit of the two complete Hamilton derivatives

Use all the notation and both actual old rows of R176/R179/R182. In particular $p=\pi\bar\pi$ is a sufficiently large split study prime, $\alpha=\bar\pi,\ \beta=\pi$, $c=\pi\bmod M$, and the two old norm characters take value $-1$ on $(\pi)$. On putting $\kappa_* =i(2)^2k_0^2/H^4$, every R182 direction equals $\kappa_*d_j'^2$ with $d'_j=1$ or $3$ and with the *same* dilation $H$. Its true trilinear tensor is $T_j$ with the coefficient $c_j$ fixed by the four old translated theta values. The algebraic $\kappa_*$ is common to all summands and both rows. Write $[a]$ for the Teichmüller lift of $a\in\mathbf F_p^\times$ at the selected embedding, and $\langle x\rangle=x/[\bar x]$. Fix $\zeta\in\mu_p$ primitive. If $\eta_E:\widehat E\to\widehat{\mathbf G}_m$ is the ordinary Igusa frame used to define $\Omega_{E,p}$ in R182, choose the generator $u$ of $\ker F$, $F=[\pi]$, by
$$
                              \eta_E([V]u)=\zeta,\qquad V=[\bar\pi].             \tag{1}
$$
The notation in (1) denotes the multiplicative coordinate, with origin represented by $1$. The factor $V$ in (1) matters. The generator satisfying $\eta_E(u)=\zeta$ instead requires an extra common Teichmüller factor $[\bar\pi]^4$ in reconstructing the three moments.

For each rigidified $L=\mathcal O(e[O])$ of R182 put on $H^0(E,L^p)$
$$
 e_a=\frac1p\sum_{h\in\mathbf F_p}\zeta^{-ah}T^F_{hu},\quad
 E_r=\sum_{a\in\mathbf F_p^\times}[a]^{-r}e_a,\qquad
 J_r(s)=\bar\pi^{-r}D^r(E_rV^*s)(O)\quad(r=1,2).                             \tag{2}
$$
The translations are the actual linearization on $F^*L=L^p$; in particular $e_0=e_F$ of R182. Each $J_r$ is a linear functional with algebraic values in $L_0(E[p],\mu_{p-1})$ for sections defined over the fixed original number field $L_0$. To see this with the reduced theta frame, fix a nonzero algebraic section at $O$ of the line $L$, normalized to one using its rigidification. Average it over $[i]$, with the rigidification-preserving lift of that automorphism. Its reduced Taylor series is then $1+O(z^4)$ since its automorphy data are unchanged under multiplication by $i$. Denote it by $s_0$. For $r\le2$ the derivative in (2) is simply the Néron derivative of the rational elliptic function $(E_r V^*s)/s_0^p$ at $O$. This also verifies algebraicity when the section being differentiated vanishes at $O$.

The exact full unit-domain moments are
$$
        \Omega_{E,p}^r J_r(s)=
          \int_{\mathbf Z_p^\times}\langle x\rangle^r\,d\mu_s(x).             \tag{3}
$$
Indeed the quotient $V^*s/F^*s_1$ by a fixed $s_1(O)\ne0$ is rational, with the denominator unchanged at every formal translate by $\ker F$. The same reduced-frame argument as R182 (7), now with the individual character weights, identifies the $a$ term of $e_aV^*s$ with the Amice restriction to $x\equiv a\bmod p$ followed by $[V]$ on the argument. This last step uses (1), since the Amice kernel at $[V]u$ is $\zeta^x$. Differentiation contributes $\bar\pi^r/\Omega_{E,p}^r$. Summing with the weights in (2) proves (3). In particular all the $J_r(s)$ are integral at the chosen place for every integral fixed section outside a finite set, and more generally over each place above $\pi$ after any Galois conjugation of the tame weights: $\mu_p$ acts by its integral grading, and the conjugated weights are units. Direct finite Fourier inversion gives, for $1\le r\le2<p-1$,
$$
 E_r=p^{-1}\tau([\,\cdot\,]^{-r},\zeta^{-1})
            \sum_{h\ne0}[h]^r T^F_{hu},\quad
 \tau(\lambda,\xi)=\sum_{a\ne0}\lambda(a)\xi^a.
$$

Define the *one algebraic number*
$$
 T_{p,d}=\bar\pi\sum_{j\in I_{d,1}} c_j
       \frac{d_j'^2}{[d'_j]^2}(J_1\otimes J_2\otimes J_1)(T_j)
       +\sum_{j\in I_{d,\bar c}} c_j
       \frac{d_j'^2}{[d'_j]^2}(J_1\otimes J_2\otimes J_1)(T_j).              \tag{4}
$$
Each functional uses the corresponding actual theta line; the covolumes in R182 allow common $L$ in the three axes of each particular summand. No old $d_j'^2$ or its Teichmüller correction may be dropped. The entire R182 function has
$$
 F_d^{[p]}(1)=\Omega_{E,p}^4\langle\kappa_*\rangle T_{p,d},\qquad
 \mathcal M_d\equiv-\frac{(\alpha-\beta)\Omega_{E,p}^4\langle\kappa_*\rangle}
 {24\alpha^2g_0(1-\pi/\bar\pi)(1-\bar\pi^{-2})\,\ell_p^2}
                     T_{p,d}\pmod p .                                        \tag{5}
$$
For the first equality just evaluate its exact triple integral at $z=1$. For the second use $F(0)=F'(0)=0$, and every $n$th derivative at zero belongs to $p^n$ times the integral measure lattice: every principal unit logarithm in R182 (10) is divisible by $p$ in the unramified field. For all $n\ge3$ and $p\ge5$, $n-v_p(n!)\ge3$, so $F(1)\equiv F''(0)/2\bmod p^3$. Substitute R182 (11) and $v_p(\ell_p)=1$. The constant $g_0$ and both Euler factors are units outside the fixed excluded set. Thus $v_\pi(T_{p,d})\ge2$ unconditionally, and equality holds precisely when the original integral moment $\mathcal M_d$ is a unit. An infinite original usual primary group forces $v_\pi(T_{p,d})\ge3$. These assertions use the original Mellin derivative with all logarithmic cross terms. There is no implication from the mere characteristic-zero nonzero value of $T_{p,d}$ to that of $\mathcal M_d$.

**The Galois line, and a unit reference.** For $g$ fixing $L_0(\mu_{p-1})$, write $A_g,B_g\in\mathbf F_p^\times$ for its multipliers on $\ker F,\ker V$. The Weil pairing gives $g\zeta=\zeta^{A_g B_g}$. By definition of the canonical rigidified $F$-pullback linearization $gT^F_{hu}=T^F_{hA_gu}$, without a multiplier. Changing the index in (2) gives $g e_a=e_{B_ga}$ and $g E_r=[B_g]^rE_r$. It follows that $gT_{p,d}=[B_g]^4T_{p,d}$. For a Galois action on the tame roots by a power $k$, the corresponding expression instead involves $[B_g]^{kr}E_{kr}$, still followed by the derivative of order $r$. This observation precludes descent through *all* tame conjugates by the character-line argument.

There is a reference for the displayed character line with the chosen study valuation zero. For clarity restrict here to the compatible positive-density subray $p\equiv1\bmod8$. The two old norm conditions at the separate odd conductors of R176 can be imposed with this congruence by CRT. Choose one fixed even degree at least two, a primary elliptic theta space, and the finite matrix table $M=\bar\pi Q_\pi$ of R182. Each such $M$ has finite order. In fact $Q_\pi$ normalizes the chosen finite Heisenberg action up to its finite center because its two descended tables give automorphisms of that group; the chosen finite group includes the scalars of $\mu_{2e}$. Some power of $M$ is consequently scalar by irreducibility. At every finite place $M$ and its inverse are integral automorphisms after a possible good-reduction extension by R182 (5)–(6). This scalar is therefore in $\mathcal O_K^\times=\mu_4$. Let $l=\mathrm{ev}_O$ in the fixed rigidification. If $l$ and $lM$ are independent, choose a fixed $s$ over $K$ such that $l(s)=1,lM(s)=0$. If they are dependent, $lM=\epsilon l$ with $\epsilon\in K\cap\mu_\infty=\mu_4$, and choose any fixed $s$ with $l(s)=1$. In the first case $l(I-Q_\pi)s=1$. In the second case it is $1-\epsilon/\bar\pi$, a unit at $\pi$: if $\pi=a+bi$ then $\bar\pi\equiv2a\bmod\pi$, and $2a$ is even with $0<|2a|<p-1$ for sufficiently large $p$. A congruence to $\pm i$ would require $p\mid4a^2+1$. But $0<4a^2+1<4p$ and, since $a$ is odd, $4a^2+1\equiv5\bmod8$, which is incompatible with $p\equiv1\bmod8$. Thus finitely many fixed sections suffice, one for each actual matrix. By R182 (8) at $k=0$ and then (3) at $r=1$, which reduces to the same unit-domain mass modulo $p$, the number
$$
 R_p=J_1(s)\quad\hbox{satisfies}\quad v_\pi(R_p)=0,\qquad
                 T_{p,d}/R_p^4\in L_0(\mu_{p-1}).                              \tag{6}
$$
The reduction in field degree does not lose any selected-place valuation. It also does not bound the valuations at the other embeddings of this cyclotomic field.

**All complex embeddings.** Use the canonical translation-invariant curvature metric on $L$ for which the rigidification has norm one at $O$. Both maps $F^*L,V^*L\to L^p$ preserve it: the curvatures coincide, and their ratio is constant on the compact elliptic curve and is fixed at $O$. Thus the translations $T^V_v$ preserve the metric at the translated points. The perfect complementary theta-group pairing gives a generator $v_1$ of $\ker V$ such that
$$
           e_aV^*s=T^V_{a v_1} F^*Q_\pi s \qquad(a\in\mathbf F_p).
                                                                                \tag{7}
$$
Indeed conjugation by $T^V_{a v_1}$ takes the weight-zero projector $e_F$ to $e_a$; the sign of $v_1$ is set by this equality. The section $V^*s$ is fixed by all these translations. This proves the entire section identity, including its central scalar. From the finite matrix table $\sup\|Q_\pi s\|\le C/\sqrt p$ for each of our finitely many fixed sections and their conjugates. Isometric pullback and (7) give the same bound for $\sup\|e_aV^*s\|$. In the reduced coordinate centered at $O$ the metric weight on $L^p$ is a fixed positive quadratic exponential to the power $p$. On the disc $|z|\le p^{-1/2}$ this weight and its inverse are bounded independently of $p$. Cauchy's inequality therefore gives, at every complex embedding and for all $a$,
$$
                 \big|\bar\pi^{-r}D^r(e_aV^*s)(O)\big|\le C_r p^{-1/2}
                           \qquad (r=1,2).                                     \tag{8}
$$
Complex conjugation can exchange the orientations; the table is finite for both, and $|\bar\pi|=\sqrt p$ in both.

The average over the tame embeddings improves the individual bound. Fix the action on all fixed data; the conjugate numerator without the tame weights gives coefficients $b_a$ as in (8). Any compatible extension to the moving torsion changes $a$ by one common nonzero multiplier, which changes a multiplicative Fourier sum only by a root of unity. More explicitly fix one extension of the chosen fixed-field embedding into $\mathbf C$ to the entire algebraic closure. Every other extension differs by an automorphism fixing the fixed data; in the formula for its effect on the labeled $e_a$ only the multiplier $B_g$ occurs. Thus, up to absolute value, the sums are $\sum_{a\ne0}\chi(a)^{-kr} b_a$ with $\chi$ a fixed generator of the complex character group of $\mathbf F_p^\times$. The compatible $k$ range through a coset in $(\mathbf Z/(p-1))^\times$ of index bounded by $[L_0:\mathbf Q]$; the number of extensions of each embedding is uniform in a normal closure. Parseval over the whole group, and the fact that $k\mapsto kr$ has fibers of size at most $r$ modulo $p-1$, give
$$
    \operatorname{mean}_{k}\left|\sum_{a\ne0}\chi(a)^{-kr} b_a\right|^2
       \ \ll\ \frac{p}{\varphi(p-1)}\sum_{a\ne0}|b_a|^2
       \ \ll\ \frac{p}{\varphi(p-1)} .                                        \tag{9}
$$
Averaging over all fixed embeddings costs a fixed constant. Decompose the finitely many fixed tensors into finite sums of simple ones over $L_0$. Bound the maximum absolute value of their finite sum by a fixed constant times the product of the maxima of $1$ and the finitely many individual absolute factors. Jensen's inequality applied to (9) shows that the normalized archimedean mean of $\log\max(1,|T_{p,d}|,|R_p^4|)$ is at most
$$
                 \frac12\log p+
                   O\!\left(1+\log\frac{p}{\varphi(p-1)}\right).
                                                                                \tag{10}
$$
The $\tfrac12\log p$ is from the genuine first old column $\bar\pi$. The bound for $\log^+|R_p^4|$ alone omits that term.

**The opposite study place.** Use any embedding above $\bar\pi$, transporting all the fixed geometric data accordingly. Let $\omega$ denote the intrinsic Teichmüller character of $\mathbf F_p^\times$ for this embedding. The originally selected lifts $[a]$ are now $\omega(a)^k$ for the corresponding $k\in(\mathbf Z/(p-1))^\times$. Here $\ker V$ is the formal kernel. Choose the local formal differential period $\Omega'$ with the same Amice convention, and let $\zeta'$ be the formal multiplicative image of $Fv_1$ in (7). This is a primitive $p$th root of unity. In the reduced frame $T^V_{a v_1} F^*Q_\pi s$ is computed by the actual formal translation of $F^*Q_\pi s$ by $a v_1$. This follows by dividing by $V^*s_1$, invariant under this pointwise translation and nonzero along the formal origin fiber, exactly as in R182 (7). Inserting $Q_\pi s=\bar\pi^{-1}M s$ gives the exact local identity
$$
  J_r(s)=
    \frac{\pi^r}{\bar\pi^{\,r+1}(\Omega')^r}\,
       \tau(\omega^{-kr},\zeta')
         \int_{\mathbf Z_p^\times} x^r\omega(x)^{kr}\,d\mu_{M s}(x).           \tag{11}
$$
In fact each translated Amice integrand gives $(\zeta')^{ax}$, while differentiating the $F$-argument gives $\pi^r$. Summing over $a$ is zero on $p\mathbf Z_p$ and gives the Gauss sum times $\omega(x)^{kr}$ elsewhere. Every $M$ belongs to the fixed finite table. The last integral is integral after the same finite exclusions for the fixed basis; it is not generally the principal-unit moment at the original study place.

For $h$ the representative of $kr\bmod p-1$ in $[1,p-2]$, the Gauss valuation is $h/(p-1)$. For an elementary proof expand $(\zeta')^a=(1+\delta)^a$ for the positive representatives $a=1,\ldots,p-1$, where $v(\delta)=1/(p-1)$. For $j<h$ the coefficient $\sum\omega(a)^{-h}{a\choose j}$ vanishes modulo $p$ by summing polynomials of degree at most $j$ on $\mathbf F_p^\times$ with the indicated character. At $j=h$ the leading monomial gives $-1/h!\ne0\bmod p$. All terms of degree $>h$ have larger valuation, and the coefficients of degrees $<h$ divisible by $p$ have larger valuation too. This proves the formula for our exact Gauss sum and root convention. Since $k$ is a unit and $p>5$, $h$ is always in the indicated range. Set $u=\{k/(p-1)\}$ and $v=\{2k/(p-1)\}$, with the usual fractional part. Equation (11) gives
$$
 v_{\bar\pi}(T_{p,d})\ge -7+2u+v,\qquad
 v_{\bar\pi}(R_p^4)\ge -8+4u.                                                 \tag{12}
$$
The former lower bound is at least the latter since $1+v-2u$ is either zero or one. At every place above the selected $\pi$, even when the tame weights are conjugated, both entries in this projective pair have nonnegative valuation. The improved lower bounds in (5) are for the embedding with the original tame character. At other places away from $p$ the finite averages have integral coefficients. To check uniformity at the fixed bad places, pass once to good reduction locally and use a local integral generator of $L_O$. The direct isomorphism $V^*L\simeq F^*L$ preserving this common fiber and the kernel actions extend over the DVR exactly as in R182. At $O$ divide the resulting section by $F^*s_1$, choosing a section over the local ring with $s_1(O)$ a generator, possible by basepoint freeness. The ratio is regular on a neighborhood of the reduced $O$ with bounded fixed denominators. Undoing this division for $r\le2$ uses only $\pi^j D^j s_1(0)$ for $j\le2$, since the denominator is a single $F$-pullback. These reduced-frame derivatives for a fixed local algebraic section are algebraic numbers of bounded local denominator: compare with the above $[i]$-averaged global section and its rational quotient. Equivalently choose $s_1$ over a fixed good-reduction number-field extension with reduction nonzero at $O$, and spread out. Fixed changes of differential and rigidification in this low order cost a bounded amount. In this argument no local frame is raised to a variable power without the compensating rigidified pullback. Thus nonstudy finite places contribute only a fixed error to the upper bound for the projective height of $(T_{p,d}:R_p^4)$.

For the normalized product formula, half of the places counted with local degrees over $p$ are above $\bar\pi$. Since $p\equiv1\bmod8$, $K\subset\mathbf Q(\mu_{p-1})$ and at those places $k\equiv-1\bmod4$, relative to the selected embedding. When averaging over *all* extensions of the fixed-field embeddings at the opposite place, the $k$ in this coset occur with uniform multiplicity. Their mean $u$ is $\tfrac12+O(2^{\omega(p-1)}/\varphi(p-1))$: inclusion-exclusion over the odd primes dividing $p-1$ counts this progression in each initial interval with that error after normalization. Thus the opposite prime costs at most $(3+o(1))\log p$ by the second bound in (12), with the factor one-half for the two Gaussian places. One may check its sign explicitly: for $n=p-1$ divisible by eight the mean of $k/n$ among reduced residues $k\equiv3\bmod4$ is
$$
         \frac12+\frac{\prod_{\ell\mid n,\ \ell\ \mathrm{odd}}
                                      (1-\chi_{-4}(\ell))}{2\varphi(n)} .
$$
Indeed for each odd squarefree $d\mid n$, multiples $k=dj$ have $j\equiv3d^{-1}\bmod4$, and the average of $j/(n/d)$ in that arithmetic progression is $\tfrac12+\chi_{-4}(d)/(n/d)$. Summing with the inclusion-exclusion signs and dividing by $\varphi(n)/2$ gives the displayed sign and constant. In particular the cost bound $3\log p$ is valid after this full average. With (10) this yields a height upper bound $\tfrac72\log p+O(1+\log(p/\varphi(p-1)))$ for the descended projective pair; after descent (6) its ratio has the same height. This is an upper estimate, not a statement that every residual local moment in (11) is a unit. The selected-place gain from an original vanishing cannot be repeated at every one of the different tame embeddings. No contradiction in the product formula or cross-prime nonvanishing follows at this stage.
