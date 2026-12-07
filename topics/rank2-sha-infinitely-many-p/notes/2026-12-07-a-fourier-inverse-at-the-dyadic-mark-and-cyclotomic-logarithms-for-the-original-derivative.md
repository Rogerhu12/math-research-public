# A Fourier inverse at the dyadic mark and cyclotomic logarithms for the original derivative

Use the good split primes $p>35$, $E:y^2=x^3+17$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, the original six-factor degree-34 section $S$, and its bounded integral measure $\nu=\nu_S$. Write $U=\mathbf Z_p^\times$, $t=-x/y$, $F=S/t$, $D=d/dz$, $\pi b=p$, $v_p(\pi)=1$, $\kappa=\pi/b$. Use the ordinary isomorphism $\beta:\widehat{\mathbf G}_m\to\widehat E$ with $\beta^*dz=\Omega\,dT/(1+T)$ and put $P_\zeta=\beta(\zeta-1)$. Write $A(T)$ for the Amice transform of $\nu$. The unit restriction has transform
$$
 A^\circ(T)=A(T)-b^{-1}A((1+T)^\kappa-1).
$$
In particular $A(0)=A^\circ(0)=0$. These are the true core and normalization of R295 and R300. The logarithm throughout satisfies $\log_p p=0$. Put $d=\log_p(1+p)$ and $J_S=d^{-1}\int_U\log_p(x)\,d\nu(x)$. The last two sections give, for every $n\ge1$, a provably nonzero cyclotomic logarithmic form within $p^n\mathcal O$ of $dJ_S$.

## 1. The inverse Fourier symbol, including both zero labels

At level $P=p^n$, give the elliptic function $h=1/t=-y/x=-D\log x/2$ its regular-part value $0$ at $O$. The finite Fourier inverse to multiplication by $t(P_\zeta)$ away from $\zeta=1$ has cylinder weights
$$
 g_n(k)=P^{-1}\sum_{\zeta\in\mu_P\setminus\{1\}}\zeta^{-k}h(P_\zeta).
$$
Both the Fourier symbol at $\zeta=1$ and the weight $g_n(0)$ vanish, the latter by oddness. Convolving this kernel with the cylinder masses of $S$ gives those of $F$. Indeed the nontrivial Fourier values multiply to $F(P_\zeta)$ in the original formal frame. At the identity the mass of $F$ is zero since $S$ has order six and $t$ order one.

Here is also its algebraic geometric form. Use the lattice, pairing $B(\cdot,\cdot)$, Kronecker function $K(w,R)$ and complementary label of the [deep-shell calculation](2026-12-07-the-deep-cancellation-shell-at-one-fixed-two-torsion-mark.md). For $i\ne0\bmod P$ take $\lambda\in3\Lambda$ with $e^{34 B(\lambda,P_\zeta)}=\zeta^{-i}$, and $R=-34\lambda/b^n$, $v=R/3$. Such a lift exists because $3$ is prime to $P$. The orientation gives
$$
 g_n(-i)=b^{-n}\left(Z^*(R)+\frac{\delta}{6}D\log x(R/\bar\delta)\right).
 \tag{1}
$$
Use the chosen lift $R/\bar\delta=\delta v$; equivalently divide by $\bar\delta$ on the étale $p$-kernel. The residues of $h$ at $O,T,-T$, where $T$ generates $E[\delta]$, are respectively $1,-1/2,-1/2$. The meromorphic Fourier sum $P^{-1}\sum_\zeta\zeta^i h(z+P_\zeta)$ equals $b^{-n}\sum_{A\in E[\delta]}r_A K(\pi^n(z-A),R)$. Residues and the translation character agree, and their difference is an entire elliptic function with nontrivial character. At zero its regular part includes $b^{-n}Z^*(R)$ from $K(\pi^n z,R)$. For the other terms the phase for interchanging the two arguments is one by $B(-\pi^n A,R)=34B(A,\lambda)\in2\pi i\mathbf Z$; $-\pi^n$ permutes the two nonzero marks.

In the variable $v$,
$$
 K(3v,T)+K(3v,-T)=\delta Z^*(\delta v)-Z^*(3v).
$$
Both sides are odd elliptic functions, with residues $2/3$ on $E[\delta]$ and $-1/3$ at the other points of $E[3]$, and with no further poles. For the first side this is the sum of a cubic character on $E[3]$ and its inverse, divided by $3$; its kernel is $E[\delta]$ by the perfect Weil pairing. On the second side the quasi-period corrections cancel since $\delta\bar\delta=3$. Finally $r_{\bar\delta}$, the sigma division function, is proportional to $x$ by its divisor, whence $\bar\delta Z^*(R)-3Z^*(\delta v)=D\log x(\delta v)$. Together these identities give (1).

In the true formal coordinate,
$$
 h(\beta(T))=\Omega^{-1}(T^{-1}+1/2)+H(T),\qquad H\in T\mathcal O[[T]].
 \tag{2}
$$
In fact $t(\beta(T))=\Omega(T-T^2/2)+O(T^3)$ is integral with unit linear coefficient; the displayed singular part has exactly the same odd symmetry under $T\mapsto(1+T)^{-1}-1$ as $h$. Denote the bounded odd measure of $H$ by $\eta$. At $1\le k<P$ the weights are
$$
 g_n(k)=\Omega^{-1}(k/P-1/2)+\eta(k+P\mathbf Z_p).
 \tag{3}
$$
For this computation $u(k)=P^{-1}\sum_{\zeta\ne1}\zeta^{-k}/(\zeta-1)$ satisfies $u(k-1)-u(k)=\mathbf 1_{k=0}-1/P$ and $u(0)=-(P-1)/(2P)$ by pairing inverse roots. The $1/2$ term in (2), evaluated only on nontrivial roots, gives (3) and zero at $k=0$. Oddness also gives $\eta(P\mathbf Z_p)=0$.

## 2. The resulting Morita test on the original section

The quotient $A(T)/T$ defines a bounded measure $\mu$ and $(\delta_1-\delta_0)*\mu=\nu$ for additive convolution. Multiplying (2) by $A$ gives
$$
 \nu_F=\Omega^{-1}\mu+(2\Omega)^{-1}\nu+\eta*\nu .
$$
Write $N_{-1}(G)=\int_U x^{-1}\,d\nu_G$ and $\psi_M=(\log\Gamma_p)'$ for Morita's digamma. Its difference equation on all $\mathbf Z_p$ is $\psi_M(x+1)-\psi_M(x)=\mathbf1_U(x)/x$, with value zero on $p\mathbf Z_p$. The measure $\nu$ is even, so $N_{-1}(S)=0$. Therefore the exact reflected value is
$$
 \Omega N_{-1}(F)=\int_{\mathbf Z_p}\left(\psi_M(x)+
          \Omega\int_{x+y\in U}\frac{d\eta(y)}{x+y}\right)d\nu(x).
 \tag{4}
$$
The reflected degree-34 inverse-moment theorem gives $N_{-1}(F)\ne0$. The bounded regular term in (4) belongs to the identity.

More explicitly $\psi_M(x)=C+\int_{\mathbf Z_p}^{\rm Vol}\mathbf1_U(x+y)\log_p(x+y)\,dy$. For the locally analytic function in $y$ the Volkenborn integral of its forward difference is its derivative at zero, exactly the difference above. Continuous functions invariant under $x\mapsto x+1$ are constant. The constant drops after integration against $\nu$. Also $\psi_M(1-x)=\psi_M(x)$ by Morita reflection, and for any positive $m$ prime to $p$,
$$
 \sum_{j=0}^{m-1}\psi_M((x+j)/m)-m\psi_M(x)=C_m.
$$
The forward difference telescopes, including $p\mid x$. These operations give averages of additive translates in (4). To access the unshifted unit logarithm one can instead pass through rational arguments with $p$-power denominator.

## 3. Exact cyclotomic approximation to the original principal derivative

For every $n\ge1$ form
$$
 V_n=\sum_{\zeta\in\mu_{p^n}\setminus\{1\}}
     A^\circ(\zeta^{-1}-1)\log_p(1-\zeta).
$$
Then
$$
 V_n-dJ_S\in p^n\mathcal O,\qquad dJ_S=\lim_{n\to\infty}V_n.                  \tag{5}
$$
Here and in (5) the absolute valuation has $v_p(p)=1$. There is no $1/p^n$ in the sum. To prove it take $1\le a<P$ prime to $p$. Diamond's generalized Euler constant satisfies
$$
 -P\gamma_p(a,P)=\int_{\mathbf Z_p}^{\rm Vol}\log_p(a+Py)\,dy
 =-\gamma_p+\sum_{\zeta\in\mu_P\setminus\{1\}}\zeta^{-a}\log_p(1-\zeta).
$$
The second equality is Diamond's cyclotomic Gauss formula. See [Diamond, Trans. AMS 233 (1977), p.334](https://doi.org/10.1090/S0002-9947-1977-0498503-9). Expanding the first integral gives $\log_p a+\sum_{j\ge1}(-1)^{j-1}B_j(P/a)^j/j$ with $B_1=-1/2$. The error lies in $p^n\mathcal O$ uniformly in $a$: for $j\ge2$ use $v_p(B_j)\ge-1$ and $n(j-1)\ge1+v_p(j)$, and for $j=1$ use $p>2$. Every unit $x\equiv a\bmod P$ also has $\log_p x-\log_p a\in p^n\mathbf Z_p$. Multiply by the original cylinder masses and sum. Integrality preserves the bound, the constant $\gamma_p$ integrates to zero by $A^\circ(0)=0$, and the finite Fourier transform of the unit masses is exactly $A^\circ(\zeta^{-1}-1)$.

## 4. Every finite form is nonzero

Write $M(P_\xi)=A(\xi-1)$, with $M(O)=0$. All these weights are algebraic. Indeed the integral sigma division formula at a nonzero connected point of order $\pi^j$ gives $\Sigma(P)^{p^j}=\pi^j/(Dr_{\pi^j})(P)$. The cubic rotation selects the unique root compatible with integer multiplication, as in the [whole-orbit proof, §2](2026-12-07-the-original-whole-derivative-as-one-etale-orbit-of-logarithms-and-higher-moments.md). Evaluating the six physical sigma factors gives $M$. The parity of the six factors is even.

The identity $\prod_{\xi^p=\zeta}(1-\xi)=1-\zeta$ for $\zeta\ne1$ lifts all lower-order logarithms in $V_n$ to primitive level $P$. For a primitive $\xi$ its coefficient is
$$
 C_n(\xi)=\sum_{j=0}^{n-1}\left(M(P_{\xi^{-p^j}})
                         -b^{-1}M(P_{\xi^{-\kappa p^j}})\right).
$$
This function is even and nonconstant on primitive roots. To see the second assertion put $e=\varphi(P)$. The original Amice series begins with a unit times $T^6$ by the six-factor product: each of its six linear multipliers, $\Omega$, and $84$ are units. Thus $v_p(M(P_\xi))=6/e$, while every other term of $C_n(\xi)$ has larger valuation or is zero because $\kappa$ has valuation one. For an integer $a$ prime to $p$ this proves
$$
 C_n(\xi^a)\equiv a^6 C_n(\xi)\pmod{\{w:v_p(w)>6/e\}}.
$$
There exists $a$ with $a^6\ne1\bmod p$.

For completeness, on $G=(\mathbf Z/P)^\times/\{\pm1\}$ the only algebraic linear relation among $\ell_a=\log_p(1-\xi^a)$ is their full sum zero, up to scalar. Indeed the full product over all primitive roots is $p$ and $\ell_{-a}=\ell_a$. For a rational relation first clear denominators and subtract the mean coefficient. This leaves a rational relation of coefficient sum zero. After clearing denominators again its multiplicative product is a unit at $p$ with zero logarithm, hence a root of unity. At every complex embedding its absolute logarithm vanishes. The convolution matrix with function $\log|1-\xi^a|$ has nonzero eigenvalue on every nontrivial character of $G$. For a character of conductor $p^r$ reduce to that conductor by the preceding product formula. The eigenvalue at its primitive conductor is a nonzero multiple of its Gauss sum times $L(1,\bar\chi)$, by the power series for the complex logarithm and radial limit. This proves the rational assertion. For an algebraic relation apply the $p$-adic linear independence theorem to the independent logarithms of the ratios $(1-\xi^a)/(1-\xi)$ for $a\ne1$ in $G$. Positive integer powers put these units in any required convergence disk. The same theorem with the constant $1$ yields transcendence of each nonzero algebraic linear form in these logarithms. See [Brumer, Mathematika 14 (1967), 121–124](https://doi.org/10.1112/S0025579300003703).

Since $C_n$ is algebraic, even and nonconstant, $V_n$ is transcendental for every $n\ge1$ and every good split $p>35$. Formula (5) requires a bound $v_p(V_n)<n$ for some $n$ at infinitely many $p$ to deduce the desired horizontal nonvanishing by this route. The finite nonvanishing argument supplies no such valuation bound.

## 5. Removing all nonprincipal Teichmüller characters

The strict finite-level result survives projection to the unique tame character that actually contributes to $J_S$. Put $[a](T)=(1+T)^a-1$, $\Delta=\mu_{p-1}\subset\mathbf Z_p^\times$ and
$$
 A_0^\circ(T)=\frac1{p-1}\sum_{\epsilon\in\Delta}A^\circ([\epsilon](T)).
$$
Its unit logarithmic integral is still $dJ_S$. Form $V_{n,0}$ from $A_0^\circ$ by §3. For each $p$ the number of integers $n\ge1$ with $V_{n,0}=0$ is at most
$$
 1+v_p(m)+v_p(h_m/m!),\qquad h_m=S^{(m)}(0),
 \tag{6}
$$
where $m$ is the least positive multiple of $p-1$ with $h_m\ne0$. Every other $V_{n,0}$ is transcendental and still satisfies (5). At $n=1$ the projected coefficient is constant on primitive roots, so this level really is zero.

Such an $m$ always exists, with $m\le\operatorname{lcm}(p-1,13872)$. In fact $h_k\ne0$ at each positive multiple of $13872$ by the [fixed-prime unit verification and its propagation](2026-12-07-simultaneous-nonvanishing-at-positive-principal-weights-for-almost-every-split-prime.md). In the additive variable $\log(1+T)$ the projection keeps exactly the multiples of $p-1$. The first nonzero Taylor coefficient of $A_0^\circ$ is thus at $T^m$, with value $a_m=(1-b^{-1}\kappa^m)\Omega^m h_m/m!$.

The single integral series $C(T)=\sum_{j\ge0} A_0^\circ([p^j](T))$ has, on each primitive level, the coefficients of §4, after inverting the root. The sum converges coefficientwise, since for each fixed $k$ the first $k$ coefficients of $[p^j](T)$ tend to zero; it converges on every closed disk of radius less than one for the same reason, or by iterating $[p]$. Each torsion specialization uses only finitely many terms. Put $H=C([1+p](T))-C(T)$. It has order $m$ and leading coefficient $a_m((1+p)^m-1)/(1-p^m)$. If $V_{n,0}=0$, §4 applies because each projected weight is a finite average of algebraic values on connected torsion. The coefficient function is even and hence constant on all primitive roots of level $p^n$. Thus $H$ vanishes at all $\xi-1$ for primitive roots $\xi$ at that level. The distinguished polynomial $\Phi_{p^n}(1+T)$ divides $H$ in $\mathcal O[[T]]$ by Weierstrass division. For any finite set of distinct such levels their product divides $H$, by successively evaluating the quotient at the remaining distinct roots. Each divisor has constant term $p$, so the number of levels is at most the valuation of the leading coefficient of $H$. The elementary identity $v_p((1+p)^m-1)=1+v_p(m)$ gives (6). The archimedean bound for $84h_m$ in the linked calculation also makes (6) $O_E(p)$, since $m\le13872(p-1)$.

## 6. An integral norm-coherent Coleman unit with the prescribed restriction

Let $\phi$ be the arithmetic Frobenius on $\mathcal O=\widehat{\mathbf Z_p^{\rm nr}}$ and use $\partial=(1+T)d/dT$. Define
$$
 B(T)=\int_U x^{-1}(1+T)^x\,d\nu(x),\qquad
 L(T)=\sum_{j\ge0}p^{-j}(\phi^j B)([p^j](T)).
$$
Here $B(0)=0$ by evenness, $\partial B=A^\circ$, and $B$ has order seven because $A^\circ$ has order six. The true period gives $\phi A^\circ=A^\circ\circ[b^{-1}]$ and $\phi B=b B\circ[b^{-1}]$, so one can equivalently write $L=\sum_{j\ge0}\pi^{-j} B\circ[\pi^j]$. On every closed disk $|T|\le r<1$, the image under $[p^j]$ has norm $O_r(p^{-j})$ for large $j$ by the convergent exponential of $p^j\log(1+T)$. The order of $B$ proves convergence even with the denominators $p^j$.

Then $f=\exp L$ as a formal series belongs to $1+T^7\mathcal O[[T]]$. Indeed
$$
 f^p/((\phi f)\circ[p])=\exp(p B)\in1+pT\mathcal O[[T]].
$$
Here integrality of $f$ needs its zero linear coefficient. Induct on degree $k\ge2$ and let $g$ be its integral truncation through $k-1$. Since $[p](T)\equiv T^p\bmod p$ and $\phi$ lifts the $p$th power, $g^p/((\phi g)\circ[p])\in1+pT\mathcal O[[T]]$. Write $f/g=1+aT^k+\cdots$. Comparing the two quotients gives $a-p^{k-1}\phi(a)\in\mathcal O$. A negative valuation of $a$ would give the same negative valuation to this difference. This proves the induction. Consequently $\log f=L$ throughout the open unit disk by the formal identity and convergence of the logarithm there.

The Coleman norm fixes $f$ up to arithmetic Frobenius in the exact sense
$$
 \prod_{\zeta^p=1} f(\zeta(1+T)-1)=(\phi f)([p](T)).
$$
Summing $L$ over the $p$ arguments kills $B$ since its measure is unit-supported; the remaining sum is $(\phi L)([p](T))$. The analytic quotient therefore has derivative zero. At $T=0$ its value is a unit congruent to $1$ with zero logarithm. The product is invariant under cyclotomic inertia and lies in the unramified coefficient field, which contains no nontrivial $p$-power roots of unity. Its value is $1$.

Finally $\partial\log f=\sum_{j\ge0}(\phi^j A^\circ)\circ[p^j]$. Terms with $j\ge1$ are supported on $p\mathbf Z_p$. Thus its unit measure restricts to exactly the original $\nu|_U$. For a compatible system of primitive roots $(\xi_n)$ the units $(\phi^{-n} f)(\xi_n-1)$ are norm coherent in the cyclotomic tower over the completed unramified field. The series $C$ in §5, by comparison, has no $\phi^j$ in its summands; these endomorphisms cannot be discarded when evaluating the Coleman unit at finite level. The norm coherence obtained here is local. The proof gives neither global algebraicity of the resulting unit values nor a valuation bound below the error in (5).
