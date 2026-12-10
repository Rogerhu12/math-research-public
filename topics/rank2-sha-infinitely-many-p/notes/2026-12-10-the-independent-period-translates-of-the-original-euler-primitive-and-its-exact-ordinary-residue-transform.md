# The independent period translates of the original Euler primitive and its exact ordinary residue transform

For the original target $C_{\rm hol}=s_{225}$ on $E_1:y^2=x^3+1$ in the reduced degree-ninety frame, write
$$
       \mathcal I(z)=\int_0^z C_{\rm hol}(v)\,\frac{dv}{v},\qquad
       G(z)=\sigma(z)^{-90}\mathcal I(z),\qquad
       R(z)=\sigma(z)^{-90}C_{\rm hol}(z)\in\overline{\mathbf Q}(E_1).
$$
The integrand has a removable singularity at zero since $C_{\rm hol}(z)=35z^6+\cdots$. The primitive is entire, and $G$ is meromorphic on the complex plane. Every finite set of its distinct period translates $G(z+\lambda)$, $\lambda\in\Lambda$, is linearly independent over $\mathbf C$. In particular $G$ is not D-finite over $\mathbf C(E_1)$, **independently** of any $p$-adic extension or trace condition. The same failure of differential finiteness holds after any positive number of successive Euler integrations of $C$ in this meromorphic frame.

At a good ordinary split prime, a finite multiplicative Fourier transform of the actual logarithmic residues of this same primitive gives the native measurement of every primitive wild character. We give the exact transform, the normalization for the original reference, the recovery of the whole ordinary tangent and a first-digit trace through the $2p-1$ jet. Individual nonzero residues and the Fourier weighted tangent are distinguished throughout.

## Independent translates

Write $D=d/dz$ and $\mathscr L=D+90\zeta(z)$, where $\zeta'=-x$. For $\lambda\in\Lambda$ put $G_\lambda(z)=G(z+\lambda)$ and $\eta_\lambda=\zeta(z+\lambda)-\zeta(z)$. Then
$$
                   (\mathscr L+90\eta_\lambda)G_\lambda
                                    =\frac{R(z)}{z+\lambda}.          \tag{1}
$$
The two primitives $z,\zeta(z)$ are algebraically independent over $\mathbf C(E_1)$: their increments on a lattice basis are linearly independent by Legendre's relation, and the integer span of the two resulting vectors is Zariski dense in $\mathbf G_a^2$. Evaluate a putative polynomial relation on all translates of any ordinary point to conclude that all its elliptic coefficients are zero. Thus the right side of (1) belongs to the genuine rational function field $B(Z)$ with $B=\mathbf C(E_1)(\zeta)$ and $Z=z$. The derivation restricts to $B$ and has $DZ=1$.

If $\sum_{\lambda\in H}c_\lambda G_\lambda=0$ for distinct elements of a finite set $H$, apply the commuting product of the operators in (1). The summand from $\lambda$ is now
$$
              c_\lambda\prod_{\mu\in H,\ \mu\ne\lambda}
                   (\mathscr L+90\eta_\mu)\frac{R}{Z+\lambda}.
$$
At the prime $Z+\lambda$ of $B[Z]$ its pole has order $|H|$ and leading coefficient $c_\lambda(-1)^{|H|-1}(|H|-1)!R$ when $c_\lambda\ne0$. All other summands are regular there. This is a valuation in $B(Z)$, so poles of the elliptic coefficient at points of the complex period lattice do not alter this argument. Each $c_\lambda$ must vanish. If $G$ satisfied a homogeneous linear equation over the elliptic function field, its translates would solve that same equation and belong to a finite-dimensional complex solution space at an ordinary point. Finally if the meromorphic-frame $j$th Euler primitive were D-finite for some $j>1$, multiplication by $z$ and the operation $\mathscr L$ would take it to a D-finite $(j-1)$st primitive. Here $z$ and $\zeta$ are D-finite over the elliptic function field, and finite differential spans are closed under products and sums. Repetition contradicts the case $j=1$.

## The connected torsion residues and all multiplicative characters

Fix a sufficiently large ordinary split prime $p$ in its original CM marking. In the ordinary Igusa coordinate $T$ let $z(T)=\Omega\log(1+T)$. Denote the actual bounded Amice series of $S=C,V$ by $S(T)$, with $V=a_{5625}/a_{5625}(0)$ and $V(0)=1$. Write $\mu_S$ for its measure on $\mathbf Z_p$, and $\nu_S$ for the restriction of $\mu_S$ to the units. The [original connected Euler formula](2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md) gives
$$
      \nu_S=\mu_S-\kappa_S[b]_*\mu_S,\quad
            b=\pi/a,\quad p=a\pi,\quad v_p(b)=1,\quad
            \kappa_S=\eta_S/a\ \text{a unit}.
$$
In particular $\nu_C(1)=0$, and $\nu_V(1)=1-\kappa_V$. In the formulas where the reference is divided out we use the original ordinary marking with $\nu_V(1)$ a unit, as in the native bounded ratio comparison. The target-only tangent formula below needs no reference division.

For $Q=\xi-1\ne0$ with $\xi$ of $p$-power order, set
$$
          B_S(\xi)=\operatorname{res}_{T=Q}
                       \left(S(T)\frac{dz(T)}{z(T)}\right)=S(Q).
                                                                    \tag{2}
$$
This uses the simple zero of $\log(1+T)$ at $Q$ and the same ordinary frame at every point. For $V$ one may equally use the primitive of $(V-V(0))\,dz/z$ in the primitive-character transform below, since constants have zero primitive transform. For the unmodified target all the nontrivial torsion residues in (2) have exact valuation $6/\varphi(p^N)$ at order $p^N$: the sheet has $C(T)=T^6$ times an integral unit. The coefficient $35\Omega^6$ is a unit here. Each further integration of the original target against $dz/z$ creates a local term $C(Q)(\log z)^j/j!$ in the $j$th primitive. This is a local expression up to terms of smaller logarithmic degree and analytic terms vanishing at $Q$. It follows inductively in the local parameter $z=z(T)$, starting with (2).

Let $N\ge2$, $M=p^N$, $\zeta_M$ primitive, and $\theta$ a primitive character of $(\mathbf Z/M)^\times$ trivial on the tame subgroup. Use
$$
           \tau(\theta^{-1})=\sum_{t\in(\mathbf Z/M)^\times}
                                    \theta(t)^{-1}\zeta_M^t.
$$
Then
$$
 \sum_{t\in(\mathbf Z/M)^\times}\theta(t)^{-1}B_S(\zeta_M^t)
                    =\tau(\theta^{-1})\int_{\mathbf Z_p^\times}
                                                  \theta(x)\,d\nu_S(x).
                                                                    \tag{3}
$$
Indeed $B_S(\zeta_M^t)=\int \zeta_M^{tx}d\mu_S(x)$. For $x$ a unit the inner sum is the indicated Gauss sum times $\theta(x)$ after reindexing; for $p\mid x$ it vanishes by primitivity. This discards the actual inner ball with its correct sign without replacing either section. The Gauss sum is nonzero. In these conventions its valuation is $N/2$: its product with the inverse-character Gauss sum is $\theta(-1)M=M$, and the automorphism inverting $\zeta_M$ conjugates these two Gauss sums since the character has $p$-power order. The choice of reciprocal Artin orientation inverts the characters on both sides.

Take $g=1+p$ and $\ell(x)=\log\langle x\rangle/\log g$ on the units, so $\int\theta\,d\nu_S$ is the native multiplicative Amice series evaluated at $\theta(g)-1$. Thus the quotient of the two left sides of (3) for $C,V$ is the finite-character value of the actual native physical ratio. At $N=1$ its sole tame-trivial value is the augmentation zero. For $j\ge1$ use $0\le a_j(x)<p^j$ with $a_j(x)\equiv\ell(x)\bmod p^j$. Finite Fourier inversion on the multiplicative principal quotient of order $p^j$ reconstructs its coset masses from all characters of that quotient, applying (3) separately at each exact conductor and using the actual mass at the trivial character. Consequently $\int a_j(x)\,d\nu_C(x)$ is determined by these residues and differs from the physical linear moment
$$
                         A=\int \ell(x)\,d\nu_C(x)
$$
by an element of $p^j\mathcal O$. This recovers every $p$-adic digit with no limit of individual primitive roots toward zero. The original second-difference reading uses $(p-1)A$ for the convention with $\log(t^{p-1})/\log g$. Division by $\nu_V(1)$ gives the original mass-zero ratio's tangent.

## An additive trace for the first digit

For $M=p^2$ and $p\nmid t$, put
$$
          B_C^0(t)=\frac1{p-1}\sum_{\epsilon\in\mu_{p-1}}
                                     B_C(\zeta_M^{\epsilon t}).
$$
The Teichmüller exponent is reduced modulo $p^2$. The first digit is
$$
 A\equiv-\frac{p-1}{p}\sum_{t\in(\mathbf Z/p^2)^\times}
                 B_C^0(t)\frac{\zeta_{p^2}^{-t}}{1-\zeta_p^{-t}}
                                                       \pmod{p\mathcal O},
 \qquad \zeta_p=\zeta_{p^2}^{\,p}.                                \tag{4}
$$
In fact its right side is exactly $\int a_1(x)\,d\nu_C(x)$ before taking the congruence. To verify the normalization, first use the additive Fourier inversion for masses modulo $p^2$ with normalization $p^{-2}$, using the Amice transform of $\nu_C$. Write a unit uniquely as $\epsilon(1+p)^j\bmod p^2$ with $0\le j<p$. The discrete logarithm $a_1$ is $j$. For primitive additive frequency $t$ the inner sum uses
$$
          \sum_{j=0}^{p-1}j\,(\zeta_p^{-t\epsilon})^j
                         =-p/(1-\zeta_p^{-t\epsilon}).
$$
Reindexing by $t\epsilon$ gives the tame average and factor in (4). At additive frequency zero the measure mass is zero. For nonzero additive frequencies divisible by $p$, the inner additive sum has a constant weight independent of the frequency, because $\sum_\epsilon \zeta_p^{-t'\epsilon}=-1$ for $t'\ne0\bmod p$. Their total transform also vanishes, since $\nu_C$ has unit support and zero mass.

For primitive additive frequency, the tame average of the inner-ball correction $\kappa_C C(\zeta_{p^2}^{\,bt}-1)$ is zero. In fact $b$ has valuation one, and the points in that average run over all nonidentity connected $p$-torsion points. Their sum of the **values of $C$** is zero by the connected trace formula at the identity and $C(0)=0$. This justifies the bare residues (2) in (4).

Only the original $T$ coefficients of $C$ of degrees at most $2p-1$ are needed in (4) modulo $p$. Indeed over the fixed completed unramified base, the cyclotomic extension at level $p^2$ has ramification index $e=p(p-1)$ and different exponent $d=p(2p-3)$. This follows by differentiating $\Phi_{p^2}$ at $\zeta_{p^2}$. Write $v_{\rm top}(\zeta_{p^2}-1)=1$, so $v_{\rm top}(1-\zeta_p)=p$. An omitted $T^{2p}$ tail, also after every tame substitution with integral coefficients, has valuation at least $2p$; after division by $1-\zeta_p$ it has valuation at least $p=2e-d$. Its full Galois trace is therefore divisible by $p^2$, by the inverse different. After the division by $p$ in (4) the ambiguity is zero modulo $p$. The roots in this trace are conjugated over the unramified base of the original Igusa series, so all the indicated coefficients stay fixed.

The independence of the complex period translates concerns the actual entire Euler primitive. The $p$-adic conclusion is the finite weighted transform (3) and its tangent recovery (4). No nonvanishing of the native weighted sum in (4) follows from the nonzero individual residues.
