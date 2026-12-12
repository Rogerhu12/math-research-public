# A short split-prime range gives a strict exponent for the entire Eisenstein product

Let $E/\mathbf Q$ be non-CM, $J=j(E)$, $M=\mathbf Q(\sqrt{-3})$. Take any nonempty finite set of actual nonsplit-normalizer primes $p>37$ with quotient field $M$, including at each prime any attained full normalizer depth $p^{h_p}$. Put
$$
    P=\prod_p p^{h_p},\qquad
    A=\prod_{\substack{q\ge5\\3\nmid v_qJ}}q,\qquad
    B=\prod_{\substack{q\ge5\\v_q(J-1728)>0\ {\rm odd}}}q .
$$
These include arbitrary denominators in $A$. In the first product one may take all coefficients with this field at their maximal attained depths.

**Theorem (proved).** There are effective absolute constants $c,\epsilon>0$ such that
$$
              AB\ \ge\ cP^{2+\epsilon}\qquad(J\notin\mathbf Q^3).    \tag{1}
$$
If any such exceptional prime is $5\bmod12$ then $B=1$ as in [R2040](R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md). Also $B=1$ if the two-division sign field is $M$. In particular in this last case (1) applies even if the actual comparison curves at different coefficients have different cubic characters. There is no hypothesis on the two-division sign field, the existence of a single comparison, or the absence of a fourth-order phase in (1).

For a rational cube $J=u^3$ take the actual projective three-rotation field
$$
                 F=\mathbf Q(\sqrt{-3(u^2+12u+144)}),\qquad
                 D_F=|\operatorname{disc}F|.
$$
With possibly smaller effective absolute constants one has
$$
               B\ \gg\ D_F\ \ge\ cP^{8+\epsilon}.                    \tag{2}
$$

The [joint comparison bound](R2119-a-strict-joint-cubic-support-bound-and-three-class-number-tests-at-the-same-eisenstein-companion.md) for $A$ uses a single comparison at the complete modulus. Here we retain the long four-cycle test of R2040, which needs no comparison. A **much shorter** second range suffices to control the Euler coefficients of that test. In the cube case this short range also avoids a possible exceptional real zero in [the fourth-power radical bound](R2119-a-fourth-power-radical-for-a-rational-cube-with-an-independent-actual-cartan-field.md).

## 1. The short split-prime test

Every $p$ in $P$ is inert in $M$. Let $q>3$ split in $M$ with
$$
                               4q^6<P .                            \tag{3}
$$
We claim that every degree-one Frobenius lift at $q$ acts on the four three-lines of $E$ by the identity or a three-cycle.

There is no pole at $q$. Indeed the Tate criterion at each attained level gives $q\equiv1\bmod p^{h_p}$ since $q$ splits, so a pole would have $q>P$. Fix a Frobenius lift $g$ in the absolute decomposition group. Use the integral trace $a$ of $g$ on a good special fibre over $\mathbf F_q$, obtained by a totally ramified extension with this lift, as in R2040 §3. This works for every such $g$, including at additive places. In particular $|a|\le2\sqrt q$, and $a$ gives the trace on all prime-to-$q$ Tate modules, including at three.

Write $\alpha,\bar\alpha$ for the two roots of $X^2-aX+q$. Let $\pi,\bar\pi$ be the Frobenius pair on $y^2=x^3+1$. They are conjugate in $M$ and generate the two distinct primes of norm $q$, by CM at a split good prime (also the reduction is ordinary and commutes with the CM order of discriminant $-3$). Since $g\in G_M$, the [simultaneous ratio theorem, §1](R2119-simultaneous-rational-twists-at-the-eisenstein-and-gaussian-cartan-primes.md) gives
$$
               \alpha^{12}+\bar\alpha^{12}
                         \equiv\pi^{12}+\bar\pi^{12}\pmod P .
$$
Indeed on each Cartan the ratio to the fixed reference character has twelfth power one at the full depth. Take the trace of the twelfth power there and apply the Chinese remainder theorem. No choice of the ratios common to the different coefficients is needed.

By (3) the two integers are equal. Since the products of the powered roots agree, after an interchange $\alpha=\zeta\pi$ with $\zeta^{12}=1$. If $\zeta\notin M$, the nontrivial automorphism of $M(\mu_{12})/M$ negates both $\zeta$ and its inverse. Thus $a=0$, forcing $\pi/\bar\pi$ to be a root of unity, impossible by their ideals. Hence $\alpha\in\mathcal O_M$ and $3\nmid a$, since modulo the ramified prime of $M$ above three its trace reduces to twice a unit. Now a nontrivial projective involution on $E[3]$ would have trace zero by Cayley–Hamilton. The projective permutation is even since $q$ splits in $M$. This proves the claim.

## 2. The two Euler series

Put $\varepsilon=\chi_{-3}$. We recall exactly the inputs of R2040 §§1–3. The projective group on the four lines is $S_4$ in the noncube case and $D_8$ in the cube case. Write $L_+,L_-$ for the two Artin series there, always deleting just $2,3$. They are twists of one another by $\varepsilon$. Write $a(n),b(n)$ for their coefficients.

* For $S_4$ take $1\oplus\rho$ and its twist, where $\rho$ is the standard representation times the sign. Put $H=10+AB$. The conductors are $O(H^2)$, and $L_-$ is entire. The series $L_+$ has a simple pole at one with residue $R\gg1/\log H$ effectively.
* For $D_8$ take $1\oplus t$ and its twist, with $t=\chi_F$ the rotation sign distinct from $\varepsilon$. Here $H=10+D_F$ and $D_F\ll B$. The formula for $F$ is [the directed Cartan calculation](R2082-directed-cartan-signs-and-fourth-power-support-in-the-original-cube-numerator.md).

In both cases $b(n)=\varepsilon(n)a(n)$ and $0\le a(n)\le d_4(n)$, where $d_4$ counts ordered quadruple factorizations. In fact every Euler logarithm of $L_+$ is coefficientwise nonnegative. For $1\oplus\rho$ this follows because $\operatorname{tr}\rho\ge-1$ on every element, also after averaging a Frobenius power over inertia. The bound by $d_4$ follows from the Euler roots. Further,
$$
                    a(n)=b(n)\qquad(n<P^2/4).                       \tag{4}
$$
Indeed R2040 proves that a difference of complete Euler factors at $q>3$ forces a four-cycle in the degree-one Frobenius coset, and then $P^2\le4q$ by the *same* good model for all coefficient primes. This includes the ramified primes. The labels of the two series only use the projective three-image, never a comparison modulus.

We may assume $P\ge H^{1/9}$, as otherwise (1) and (2) hold for large $H$ with any exponent gain below one. Bounded $H$ forces bounded $P$ effectively by R2040. Set
$$
  X=H^{\gamma+\eta},\qquad
  \gamma=1\ (S_4),\quad\gamma=1/4\ (D_8),\qquad
  0<\eta<1/20,\qquad \delta=1/100 .
$$
For large $H$, $4(X^\delta)^6<P$. Thus §1 gives $a(q)\ge1$ for all split $3<q\le X^\delta$ in the $S_4$ case. Indeed on the identity and three-cycles the traces are four and one respectively, and the assertion survives averaging. In the $D_8$ case **all** split lifts in this range are identity. At an inert $3<q\le X^\delta$ all lifts are transpositions, since they are odd and four-cycles were excluded by the long test. It follows that $t$ is unramified at these small primes in either splitting class in the $D_8$ case and $t(q)=\varepsilon(q)$. In particular
$$
        a(m)=(1*\varepsilon)(m)\quad (m\le X^\delta,\ (m,6)=1)
                    \qquad(D_8).                                    \tag{5}
$$
Here $1$ in a Dirichlet convolution is the constant function one.

## 3. The noncube case

Use a fixed nonnegative smooth weight $w$ supported in $(1/2,1)$ of integral one, positive on a closed interval $[b_0,b_1]$ of positive length in this range. Denote the sums against $w(n/X)$ by $S_\pm(X)$. In the $S_4$ case the contour shift of R2040 §2 gives
$$
                S_+(X)-S_-(X)=RX+O(H\log^4 H).
$$
For $s_u=1+1/\log u$ one has $L_+(s_X)\ll R\log X$ effectively with an absolute implied constant. Indeed $L_+=\zeta^*L^*(\rho)$, and the near-one bound for the logarithmic derivative of the monomial rotation factor is $O(\log H)$ as in [the strict fourth-power theorem, §3](R2119-strict-fourth-power-growth-of-the-original-positive-cubic-support-or-the-first-escaping-dyadic-pole-layer.md). Its proof applies directly by $|\operatorname{disc}N|\ll H^{16}$ for the projective field $N$ and multiplicity three of $L(\rho)$ in $\zeta_N$, both from R2040. The comparison may use the larger logarithm $\log H$ even if the actual conductor is smaller. Deleting the two fixed primes costs bounded factors.

For fixed $0<\lambda<\delta/2$, let $z=X^\lambda$. Then
$$
  \log L_+(s_X)-\log L_+(s_z)
    \ \ge\ \sum_{\substack{3<q\le X^\delta\\q\equiv1\bmod3}}
                     (q^{-s_X}-q^{-s_z})
    \ \ge\ \tfrac12\log(1/\lambda)-O_\delta(1).
$$
For the second inequality extend the prime sum to infinity and use the logarithms of $\zeta$ and $L(\varepsilon)$, bounding the higher powers absolutely. The removed tail at $s_X$ is $O_\delta(1)$ by the prime upper bound and partial summation. This is the step requiring only the short range. It gives
$$
                 \sum_{m\le z}\frac{a(m)}m
                   \le e L_+(s_z)\ll_\delta \sqrt\lambda R\log X .    \tag{6}
$$

## 4. The cube case

Here we prove
$$
                 S_-(X)=o(X),\qquad S_+(X)\gg_\delta X,
             \qquad\sum_{m\le z}\frac{a(m)}m\ll 1+\lambda\log X .    \tag{7}
$$
All thresholds are effective for fixed $\eta,\lambda$. The last inequality follows from (5), using bounded partial sums of $\varepsilon$ in the convolution, by summing over the variable carrying this character first.

For the first assertion the coefficients of $L_-$ are the convolution of the fixed $\varepsilon$ and the quadratic $\varepsilon t$, both with primes two and three deleted. The primitive conductor of the latter is comparable with $H$ for large $H$ since $F\ne M$ and the twist has fixed conductor. For intervals of length $Y\ge H^{1/4+\eta/2}$ its sums are $O_\eta(YH^{-c_\eta})$ for some $c_\eta>0$ by D. A. Burgess, [*On character sums and L-series. II* (1963)](https://doi.org/10.1112/plms/s3-13.1.524), in the cubefree case. Indeed one can split into the finitely many progressions modulo 24, leaving intervals for the primitive character of squarefree conductor prime to six after an invertible affine substitution. Use $Y^{1-1/r}H^{(r+1)/(4r^2)+o(1)}$ with $r$ sufficiently large in terms of $\eta$. For a partial sum through $X/2\le Y_0\le X$ sum first over the fixed-character variable $u\le H^{\eta/4}$, applying Burgess to the inner interval through $Y_0/u$. For $u>H^{\eta/4}$ sum in reverse order using the bounded sums of the fixed character after deletions. These contributions are $O_\eta(XH^{-c_\eta}\log H)$ and $O(XH^{-\eta/4})$ respectively. Partial summation proves the claim for $S_-$.

For the lower bound fix $k=300$ and $\alpha=1/(10k)$. Take integers $m\le X^\alpha$ coprime to six, and $k-1$ distinct primes $q_i\equiv1\bmod3$ with
$$
                   X^{1/k}<q_i<X^{1/k+1/(10k^2)} .
$$
The sum of reciprocal products of these ordered primes is bounded below by an absolute positive constant for large $X$ by the prime number theorem in the fixed progression, with repetitions costing $o(1)$. Put $Q=\prod q_i$ and take a final split prime $q$ in
$$
                    [b_0 X/(Qm),b_1 X/(Qm)]
$$
different from those already used. The endpoints lie between $X^{1/(2k)}$ and $X^\delta$ for large $X$, so the number of choices is $\gg X/(Qm\log X)$ uniformly. All selected primes exceed $X^\alpha$. Thus the resulting integers $n=mQq$ have multiplicity at most $k!$, and $a(n)\ge a(m)$ by multiplicativity and (5) on the separate factors.

Finally $\sum_{m\le X^\alpha} a(m)/m\gg\log X$ by (5), since the fixed series $\zeta^* L^*(\varepsilon)$ has positive residue, with its ordinary summatory asymptotic and square-root error following directly by the hyperbola method and bounded character sums. Summation with the positive lower bound for $w$ on the chosen interval gives $S_+(X)\gg X$. This proves (7).

## 5. The long range

Let $y=X^{1-\lambda}$. If $P^2/4>y$, the Euler factor assertion in §2 shows that any discrepancy up to $X$ must come from an integer $n=qm$ with prime $q>y>\sqrt X$ and $m\le z$. Here $a(n)\le4a(m)$ by coprimality. Counting the last prime with the elementary prime upper bound gives
$$
             |S_+(X)-S_-(X)|\ll
                  \frac X{\log X}\sum_{m\le z}\frac{a(m)}m .
$$
For $S_4$ this is $O_\delta(\sqrt\lambda RX)$ by (6), contrary to §3 for sufficiently small $\lambda$. For $D_8$ it is $O((\lambda+1/\log X)X)$ by (7), also impossible for sufficiently small $\lambda$. The choice of $\lambda$ is independent of $\eta$. Fix it and then choose $\eta>0$ sufficiently small that $(\gamma+\eta)(1-\lambda)<\gamma$ in each case. We have proved
$$
                     P^2\le 4 H^{(\gamma+\eta)(1-\lambda)} .
$$
This gives (1) and (2) with absolute effective gains. All uses of distribution of primes in fixed progressions here involve only modulus three. No exceptional quadratic character is removed.
