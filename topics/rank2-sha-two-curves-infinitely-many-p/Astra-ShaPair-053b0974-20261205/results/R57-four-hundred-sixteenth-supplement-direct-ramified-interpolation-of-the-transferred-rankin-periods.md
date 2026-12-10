# R57.416. Direct ramified interpolation of the actual Rankin periods at the study prime

Use the prime ray, marked curves, characters and conventions of R413–415. Fix $q$ on this ray, sufficiently large. Write $\pi=\sqrt{-q}$, normalize $v_\pi(\pi)=1$, and take all local data over $O$, the integers of the completed maximal unramified extension of $\mathbf Q_q(\pi)$. For each original $d$ there is an explicit nonzero restricted series
$$
                   \mathcal D_d(W)\in \pi^2 W O\langle W\rangle
$$
whose value at every integer $k\ge1$ is a normalized toric root for the actual $L(f_d\times \theta_{\mathrm N_F^k\rho^k},k+1)$. The normalization is given below, using the same differential and scaling for all classes, with no class-dependent period ambiguity.

## 1. Two eigenlines in one residue disk

Take ideal representatives $\mathfrak a$ prime to $qN_d$, with $\mathfrak a=1$ representing the principal class. Write $m_a=\mathrm N\mathfrak a$, $P_a$ for the marked CM point of R413 §4 and $\phi_a:A_0\to A_a$ for its isogeny. One can work over $O$ with good models and the full tame markings here. Indeed the main theorem of complex multiplication puts the marked CM moduli points with full level prime to $q$ over ray fields unramified over $F$ at $q$. One may add a fixed fine auxiliary level, take ideal representatives also prime to it, and pass to these marked points before forgetting it. Integrality of the $j$-invariant keeps the extension to the proper tame modular curve off the cusps. The universal elliptic curve therefore has good reduction. The ideal kernels and quotient maps are defined by CM and extend integrally. Concretely the CM endomorphisms are defined over the field of definition of the elliptic curve containing $F$, since their action on the differential distinguishes them; the quotient by the ideal kernel with the transported marking gives the required model at $a$. See the main theorem in J. Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves* (1994), Ch. II.

Choose an integral de Rham basis $(\omega_0,u_0)$, $\omega_0$ an invariant differential, $\langle\omega_0,u_0\rangle=1$ in the alternating cup pairing. Choose all data over finite extensions inside the indicated local field, taking algebraic basis elements. Transport by
$$
         \phi_a^*\omega_a=\omega_0,\qquad \phi_a^*u_a=m_a u_0 .
$$
The degree is a unit here; the pairing is normalized in each basis.

Write
$$
  [\pi]^*\omega_a=\pi\omega_a,\qquad
  [\pi]^*u_a=b_a\omega_a-\pi u_a,\qquad
      b_a=m_a b_0,\quad c_a=b_a/(2\pi)=m_a c_0 .
$$
Here $b_a$ is a unit. Indeed the special fiber endomorphism is purely inseparable of degree $q$ since its differential is zero; it is relative Frobenius followed by an isomorphism. Relative Frobenius acts with rank one on de Rham cohomology in characteristic $q$: its pullback kills differentials and induces the injection of the first cohomology of the structure sheaf into de Rham cohomology in the conjugate filtration (Cartier isomorphism). Therefore its matrix cannot reduce to zero. In particular $v_\pi(c_a)=-1$, and the conjugate eigenline is spanned by $\eta_a=u_a-c_a\omega_a$.

Choose an integral smooth parameter $s$ centered at $P_a$ on the marked modular curve. Trivialize de Rham cohomology horizontally using the chosen basis at $s=0$. In this frame the Hodge line is spanned by $\omega_a+t u_a$. The series $t=t(s)$ and its inverse are Hurwitz integral (coefficient of degree $r$ times $r!$ is integral). In fact the integral connection equation implies this for horizontal solutions and their inverse matrix by recursion; divide the two coordinates of an integral Hodge generator with initial value $\omega_a$. The linear coefficient of $t$ is a unit by the Kodaira–Spencer isomorphism at a smooth noncuspidal point of prime-to-$q$ fine level. The inverse function claim now follows by the exponential series chain rule, as in R391. Thus these series converge on $\pi O$ and give inverse coordinates there, since $v_\pi(r!)\le 2(r-1)/(q-1)$.

Let $\sigma$ be the nontrivial automorphism over the completed maximal unramified field of $\mathbf Q_q$. The point $\sigma P_a$ has the same reduction as $P_a$, including the marking. In the chosen horizontal frame
$$
                         t(\sigma P_a)=-1/c_a.                        \tag{1}
$$
Indeed parallel transport identifies the two lifts of the same special fiber endomorphism. Here is the crystalline comparison being used: the de Rham module of a lift of an abelian variety evaluates its crystalline first cohomology on the divided-power thickening, functorially for lifted morphisms. Between two lifts over a smooth base, the crystal isomorphism is the Taylor isomorphism of the Gauss–Manin connection (P. Berthelot and A. Ogus, *Notes on Crystalline Cohomology*, 1978, §§6–7; W. Messing, *The Crystals Associated to Barsotti–Tate Groups*, 1972, Chs. IV–V). Here use the canonical divided powers on $(\pi)$ modulo $q^m$, compatible with those of $q$, and pass to the limit. These exist by the displayed factorial estimate; the Taylor series converges on our disk. The reduction of the conjugate morphism is identical since $\sigma$ is inertia, but its eigenvalue on the Hodge line is $-\pi$. The line is therefore spanned by $\eta_a$, proving (1).

## 2. Coefficients and the exact normalization

Use the modular differential $\omega_{f_d}$ given by the normalized weight-two form via Kodaira–Spencer (fix the convention given by the cup pairing of §1). A change by a fixed scalar unit poses no problem. It is integral at the large primes here by good tame level and the expansion principle. In the $t$-coordinate let
$$
             \Phi_a(t)=\int_0^t\omega_{f_d}=\sum_{r\ge1} h_{a,r}t^r,
             \qquad v_\pi h_{a,r}\ge -2 v_q(r!) .                      \tag{2}
$$
This follows by composing the integral of the smooth integral $s$-expansion with $s(t)$ using the Hurwitz chain rule. It is an integral on a single residue disk, so no branch of a global primitive enters.

In the horizontal eigenbasis the Hodge line is represented by $\omega_a+x\eta_a$, and
$$
           t=\frac{x}{1-c_a x},\qquad
           G_a(x)\,dx=d\Phi_a\!\left(\frac{x}{1-c_a x}\right).
$$

For $k\ge1$ the coefficient $[x^{k-1}]G_a(x)$ is the marked $(k-1)$-fold Maass–Shimura derivative in the transported differential divided by $(k-1)!$, up to the common fixed convention for Kodaira–Spencer at each weight. To verify the comparison, the pairing of the Hodge generator with its covariant derivative is $dx$, so evaluation of the form in that generator is $G_a(x)$. For a section of weight $b$ with coefficient $g(x)$, differentiate it in the symmetric de Rham bundle and use Kodaira–Spencer. The term free of $\eta_a$ is $g'(x)$; differentiation of the generator itself inserts $\eta_a$. In each further iteration the ideal of terms containing $\eta_a$ is preserved by horizontality. At the center, projection along the conjugate line is exactly the CM Hodge projection. This proves the coefficient formula by iteration, with the same algebraic convention as Bertolini–Darmon–Prasanna (BDP), *Generalized Heegner cycles and p-adic Rankin L-series* (2013), §§1.2, 1.4. This is a characteristic-zero calculation; it uses no ordinary splitting at $q$.

Set
$$
            Z_d(k)=\sum_{[a]}(m_a\rho(\mathfrak a))^{-k}
                                      [x^{k-1}]G_a(x).
$$
This is the precise toric root convention we use. Indeed in R413 §4 the BDP character at raising index $k-1$ is $\chi=\mathrm N_F\rho^k$, and the weight on ideals in BDP §5.1 is $\chi_{k-1}^{-1}=(\mathrm N_F\rho)^{-k}$. Their ideal action transports the differential by inverse pullback. Changing the initial differential scales every term by the same nonzero constant. Thus $Z_d(k)\ne0$ if and only if the indicated Rankin central value is nonzero, by their Theorem 4.6 (or its algebraic formulation at the start of §5.1).

## 3. A convergent series in one undivided weight disk

Define
$$
 \mathcal D_d(W)=
   \sum_{[a]}\rho(\mathfrak a)^{-W}
          \sum_{r\ge1}\binom{W-1}{r-1}\,h_{a,r}c_a^{-r}.               \tag{3}
$$
There is no weight congruence restriction: by R413 the chosen ideal values belong to $1+\pi O$. The exponential for $\rho^{-W}$ is integral restricted. The $r$-th inner summand has every coefficient of valuation at least
$$
              r-2v_q(r!)-2v_q((r-1)!),                                \tag{4}
$$
tending to infinity. For every positive integer $k$, (2) and the expansion of $(1-c_a x)^{-r}$ give
$$
  [x^{k-1}]G_a=k\sum_{r=1}^k \binom{k-1}{r-1}h_{a,r}c_a^{k-r},
       \qquad
                   \mathcal D_d(k)=\frac{Z_d(k)}{k c_0^k}.             \tag{5}
$$
Indeed $c_a^k/m_a^k=c_0^k$. In particular $\mathcal D_d(1)\ne0$ by R413.

At $W=0$, however, we obtain exactly
$$
 \mathcal D_d(0)=-\sum_{[a]}\Phi_a(-1/c_a)
                =-\sum_{[a]}\int_{P_a}^{\sigma P_a}\omega_{f_d}=0.    \tag{6}
$$
To justify the last equality, push the Heegner divisor $\sum_{[a]}(P_a-\infty)$ on $X_0(N_d)$ to $E_d$ by a modular parametrization over $\mathbf Q$. This is the usual class trace, because we have used the whole ideal class group with one fixed cyclic ideal. The derivative of $L(E_d/F,s)=L(E_d,s)L(E_d^{(-q)},s)$ at 1 is zero: the first factor vanishes there by R392 (the original ground coefficient), has sign $+1$ by the same functional equation, and therefore vanishes to order at least two. By B. Gross and D. Zagier, [*Heegner points and derivatives of L-series*](https://math.bu.edu/people/svh/GZ1.pdf), Invent. Math. 84 (1986), Chapter I §§6–7, the trace is torsion. The discriminant is odd, fundamental and prime to $N_d$, and all primes of the level split. The difference between this trace and its conjugate under a lift of $\sigma$ is torsion as well. The normalized modular differential is a nonzero scalar times pullback of the elliptic differential. On each disk the integral is therefore the same scalar times the elliptic logarithm of the difference of the two images. Indeed the parametrization has good integral extension here (or use the Abel–Jacobi map and the Néron mapping property), and both images have the same reduction; the formal logarithm gives the local primitive by differentiation. Additivity and vanishing on torsion prove (6).

## 4. The first two ramified digits

Coefficientwise on the whole disk we have
$$
 \boxed{\quad
 \mathcal D_d(W)\equiv W\sum_{[a]}
       \left(\frac{h_{a,2}}{c_a^2}
          -\frac{h_{a,1}}{c_a}\log \rho(\mathfrak a)\right)
                                      \pmod{\pi^3 O\langle W\rangle}.\quad} \tag{7}
$$
Indeed (4) is at least 3 for every $r\ge3$ at our large primes, by the factorial bound (use $r=3$ directly). For $r=1,2$ expand the exponential, retaining the constant and linear terms for the first and just the constant for the second. The total constant is zero by (6). This proves (7), in particular the asserted divisibility by $\pi^2 W$. The coefficient in (7) is the actual character derivative together with the change of the marked differential, not a derivative formed by keeping only the ideal weights.

Put $a_{d,q}=\operatorname{ord}_0\mathcal D_d$. This is finite and positive. For $k=q^{n-1}u$ with $q\nmid u$, as soon as $n$ is sufficiently large depending only on $q,d$, one has
$$
          v_q\mathcal D_d(k)=(n-1)a_{d,q}
                  + v_q([W^{a_{d,q}}]\mathcal D_d).                   \tag{8}
$$
Indeed all higher coefficients are integral, so the leading term eventually has strictly smallest valuation. If the sum in (7) has valuation exactly 2 in $v_\pi$, then $a_{d,q}=1$ and $v_q\mathcal D_d(k)=n$ already for every $n\ge1$. This is a depth estimate for the normalized roots on the very transfers of R415. An integral comparison with the lengths of R415 has **not** been used or proved; in particular $a_{d,q}$ has not been identified with the original augmentation order of R398.