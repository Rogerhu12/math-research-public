# R109 supplement. A fixed rational trace-one function and integral lifts of the primitive ray moments

**Proved intermediate result.** The function and its denominators below are fixed, independently of the auxiliary and the study primes. The moment lifts are those of R109's primitive one-Gaussian-prime source. Their nonvanishing for infinitely many study primes is not asserted.

## 1. One explicit function

On $E_1:y^2=x^3-x$ with differential $dz=dx/(2y)$, set
$$
 \psi_3(x)=3x^4-6x^2-1,\qquad
 h(P)=\frac{3x(P)^4+1}{3x(P)^4-6x(P)^2-1}.
 \tag{1}
$$
This is a rational function over $\mathbf Q$, invariant under the full group $\mu_4$ of CM units. Its only poles are simple poles at the eight nonzero points of $E_1[3]$, and $h(O)=1$. For every Gaussian prime $\lambda$ of rational norm $Q\equiv5\pmod {12}$,
$$
 \sum_{D\in E_1[\lambda]}h(D)=0,\qquad
 \sum_{D\in E_1[\lambda]\setminus\{O\}}h(D)=-1.
 \tag{2}
$$
The same formula holds for the conjugate prime. In particular it holds on the prime progression $Q\equiv17\pmod {24}$ used together with $Q\equiv1\pmod8$.

Here is a complete computation. Write $Z(z)$ for the odd periodic Eisenstein–Kronecker function on the square lattice. Thus its principal part at zero is $1/z$, and
$$
 Z(P+T)=Z(P)+Z(T)+\frac{y(P)-y(T)}{x(P)-x(T)}
 \tag{3}
$$
away from the indicated poles. The nonholomorphic linear term cancels from the addition formula. For a nonzero 3-torsion point $T=(x,y)$, taking $2T=-T$ in the tangent addition formula gives
$$
 Z(T)=-\frac{3x^2-1}{6y}.
 \tag{4}
$$
Put $s=x^2$ and $w(T)=3y(1-s)/16$. The two possible values of $s$ are the roots of $3s^2-6s-1$, each with four points above it. Their sums are $2$ and $s_1^2+s_2^2=14/3$. Consequently
$$
 \sum_{T\ne O}w(T)=0,\qquad
 \sum_{T\ne O}w(T)Z(T)=1.
 \tag{5}
$$
For $a=1+i$, the group law gives on these points
$$
 x(aT)=-\frac{i(s-1)}{2x},\quad
 x(aT)^2=-\frac1{3s},\quad
 y(aT)=-\frac{(1+i)(s+1)}{4s}y.
$$
Substitution into (4) yields $Z(aT)=-2/(3ay)$. Hence
$$
 \sum_{T\ne O}w(T)Z(aT)
   =-\frac1{8a}\sum_{T\ne O}(1-s)=0.
 \tag{6}
$$
In (3), sum with weights $w(T)$. Pair the points $(x,y),(x,-y)$, and use $(s-1)^2=4/3$ at every root. This gives
$$
 \sum_{T\ne O}w(T)Z(P+T)
 =1+\frac12\sum_{\psi_3(t)=0}\frac{t}{x(P)-t}
 =\frac{x(P)\psi_3'(x(P))}{2\psi_3(x(P))}-1=h(P).
 \tag{7}
$$
This derivation proves that the displayed expression is rational; no analytic period occurs in its coefficients.

For every nonzero Gaussian integer $\alpha$, one has the exact multiplication identity
$$
 \sum_{D\in E_1[\alpha]}Z(P+D)=\alpha Z(\alpha P).
 \tag{8}
$$
Indeed both sides have identical principal parts. Their antiholomorphic derivatives agree since $\#E[\alpha]=\alpha\bar\alpha$, so their difference is a holomorphic function on the compact torus and is constant. The difference is odd, because the kernel is stable under negation, so the constant is zero. Since $O_K/3=\mathbf F_9$, all residues of norm $-1$ form $(1+i)\mu_4$. Thus $\lambda\bmod3=a\zeta$ for a Gaussian unit $\zeta$. The rule $Z(\zeta P)=\zeta^{-1}Z(P)$ and (6) show $\sum_Tw(T)Z(\lambda T)=0$. Apply (8) to (7) at $P=O$ to prove (2). There are no pole collisions because $Q\ne3$.

For comparison the complete rational-$Q$ kernel gives
$$
 \sum_{D\in E[Q]}h(D)=-Q,\qquad
 \sum_{\substack{D=D_++D_-\\ D_\pm\in E[\lambda_\pm]\setminus0}}h(D)=1-Q.
 \tag{9}
$$
The first equality follows from $Q\equiv-1\bmod3$ in (8), and the second from (2) and inclusion–exclusion. Thus this fixed function has unit trace on a primitive single axis. Its primitive two-axis trace is divisible by $Q-1$; division by that trace at study primes dividing $Q-1$ is not allowed.

## 2. Uniform integral correlations on the actual one-axis field

Use $F_d=\delta\,\partial\log R_d/\sqrt d\in K(E_1)$, $d=137,219$, with the exact old marking and $F_d(O)=0$ from R109. Write $F=K(E_1[\lambda])$ and take a nonzero generator $T$ of $E[\lambda]$. The primary CM description and CRT with the fixed dyadic conductor identify
$$
 \operatorname{Gal}(F/K)= (O_K/\lambda)^\times=U,
 \qquad \sigma_u T=[u]T.
$$
In particular $[F:K]=Q-1$. It is unramified away from fixed bad places and $\lambda$. All sufficiently large study primes are unramified in it.

There exists a fixed positive integer $A_d$, independent of $Q,u$, such that
$$
 C_{d,\lambda}(u)=
 -\frac{A_d}{\lambda}\operatorname{Tr}_{F/K}
       \bigl(h(T)D_dF_d([u]T)\bigr)
 \quad\text{belongs to }\mathbf Z[i].
 \tag{10}
$$
To check the denominators, use the same good-reduction separation as for R15's fixed original function. At every good place away from $Q$, a nonzero $Q$-torsion point cannot reduce to an old pole unless the place is among the fixed old primes. At an old prime take the appropriate good or potentially good model: the prime-to-residue-characteristic torsion is injective on reduction, whereas any primary component of an old pole reduces to zero. Its remaining prime-to-characteristic order is fixed and prime to $Q$. The marked points and the old poles remain separated. The fixed model changes and vertical coefficients are absorbed by $A_d$. This applies to both the original poles and the extra 3-torsion poles of $h$.

At the place $\lambda$ the entire kernel $E[\lambda]$ is formal, so its nonzero points reduce to $O$. Here $h$ is regular with value one and $F_d$ is regular with value zero. Every term in the trace in (10) therefore has strictly positive $\lambda$-valuation. The trace is in $K$ and integral, hence is divisible by $\lambda$. At the conjugate place the $\lambda$-kernel is étale; its nonzero points cannot collide with the fixed old poles. All other denominators were fixed already. This proves (10).

For a fixed complex embedding, the lattice $\lambda^{-1}\Lambda/\Lambda$ has separation bounded below by a constant times $Q^{-1/2}$. Its distance from every fixed nonzero old torsion pole is also bounded below by such a constant, using its fixed annihilator and $Q$ coprime to it. Each of $h$ and $F_d$ has only simple poles. A disk count, followed by summation in dyadic annuli around each pole, therefore gives
$$
 \sum_{v\in U}|h([v]T)|^2\ll Q\log(2Q),\qquad
 \sum_{v\in U}|F_d([v]T)|^2\ll Q\log(2Q).
$$
The constants are fixed. Multiplication by $u$ permutes $U$. Cauchy–Schwarz in the actual trace, and $|\lambda|=\sqrt Q$, now prove the uniform house bound
$$
             |C_{d,\lambda}(u)|\ll\sqrt Q\log(2Q).
 \tag{11}
$$
The conjugate complex embedding satisfies the same estimate. There is no variable field-degree factor suppressed in (10)–(11).

## 3. Descent and actual moment lifts

Fix an integer $M>1$ dividing $Q-1$, with all prime factors sufficiently large and outside the fixed denominators. Choose $\operatorname{ind}:U\to\mathbf Z/M$. For $e=2$ or $3$ suppose the lower moments of the primitive one-axis element vanish modulo $M$. The unconditional rank-two containment of R109 supplies this supposition for $e=2$; for $e=3$ it additionally requires the actual quadratic moment to vanish.

The element
$$
 \beta_e=\sum_{u\in U}\operatorname{ind}(u)^e
                  D_d F_d([u]T)\pmod M
$$
is Galois invariant: translation of the label changes a degree-$e$ polynomial only by lower-degree terms modulo $M$. Since the relevant integral closures are unramified, faithful étale descent identifies this invariant with a unique element of $O_K/M$. This equalizer assertion does not divide by $|U|$.

Let $w_e(u)$ be any integer congruent to $\operatorname{ind}(u)^e\bmod M$, and put
$$
             Z_{d,\lambda,e}=\sum_{u\in U}w_e(u)C_{d,\lambda}(u)
                        \in\mathbf Z[i].
 \tag{12}
$$
By (2), $\operatorname{Tr}_{F/K}h(T)=-1$. Pull the descended residue through the trace in (10). It follows that
$$
                  Z_{d,\lambda,e}\equiv\frac{A_d}{\lambda}\beta_e
                                      \pmod M.
 \tag{13}
$$
Both $A_d$ and $\lambda$ are units at the study primes in question. Thus (12) is a genuine integral lift of a unit multiple of the original moment, with no division by $Q-1$ or by an opposite-prime Euler factor.

Taking the centered representatives $|w_e(u)|\le M/2$ in (11) gives
$$
        |Z_{d,\lambda,e}|\ll M Q^{3/2}\log(2Q).
 \tag{14}
$$
For $M$ comparable to $Q-1$ this is an $O(Q^{5/2}\log Q)$ house bound. Changing integer representatives changes (12) by a multiple of $M$; it does not produce additional residues.

If the usual $p$-primary group is infinite, R109 forces the primitive one-axis element into $I^4$ for every $p^a\mid M$. For $p>3$ the degree-two and degree-three polynomial moments therefore vanish modulo $p^a$. Consequently the corresponding factor of $M$ divides the actual integer (12). A nonzero such residue would imply finiteness of the original usual primary group. Neither (11) nor (14) proves that the residue is nonzero for any new infinite set of study primes. The strict size gap and the horizontal nonvanishing remain to be proved.

The fixed trace-one construction is independent of any finite Brandt-table computation. In particular it does not identify either R107 or R108 multiplicative pair with a fixed algebraic unit.
