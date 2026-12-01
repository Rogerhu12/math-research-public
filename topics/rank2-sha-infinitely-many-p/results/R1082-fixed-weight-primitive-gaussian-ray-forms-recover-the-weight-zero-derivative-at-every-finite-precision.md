# Fixed-weight primitive Gaussian ray forms recover the weight-zero derivative at every finite precision

**已证明。** On the ordinary Gaussian study-prime ray of [the single-factor comparison](R1082-one-marked-gaussian-hida-family-isolates-the-original-katz-branch-up-to-a-unit.md), the first weight coefficient of the original marked family is a limit of finite sums of classical newform values of one fixed weight. At every nontrivial character these are primitive, one-sided Gaussian ray forms with the original dyadic test and all $136$ terms of the $137$ test. There is one constant ordinary Euler unit for the entire disk. At precision $p^b$ the finite sum requires only the characters of order dividing $p^b$.

### A constant Euler unit

Keep $I=\mathbf Q(i)$, $\gamma=\chi_{137}\circ N_I$, the primary Hecke character $\psi$ of $E_1$, and the fixed $k\equiv1\bmod8$ with $B_k\ne0$ in the single-factor comparison. By [the actual three-isogeny and Tunnell calculation](R1082-the-first-fixed-gaussian-weight-from-four-actual-three-isogenies-and-tunnells-411-coefficient.md), one may in particular fix $k=1$ throughout. Work at a good $p>k+1$ in that ray, outside its finite exceptional set. Fix the split embedding with $\psi(\mathfrak p)=\pi$ of valuation one and $\psi(\bar{\mathfrak p})=\bar\pi$ a unit. Put $u=1+p$, $\ell(v)=\log_p\langle v\rangle/\log_p u$ for $v\in\mathbf Z_p^\times$, $W=u^s-1$. Write $\mathcal O$ for the valuation ring of the completed maximal unramified extension used for the ordinary CM frame, enlarged by the fixed tame coefficient field at this good prime. We can exclude its ramified primes. Use that same frame and those same coefficient embeddings in every term.

Take the ordinary CM family of the single-factor comparison before deleting its remaining Euler factor. On ideals prime to $2\mathfrak p$ it has coefficient $\psi(\mathfrak a)^{-k}(1+W)^{\ell(\psi(\mathfrak a))}$. Apply $\theta^k$ on the ordinary Igusa tower and the prescribed finite translations, and evaluate at the Gaussian CM point. Denote the resulting series by $H(W)\in\mathcal O[[W]]$. The CM family is integral. The $k$ applications of $\theta$ multiply $q^n$ by $n^k$ in its expansion and are integral on the ordinary tower. Each tame isogeny transports the Igusa basis. With a rational representative of positive determinant $d$ prime to $p$, use the weight-dependent determinant character $(1+W)^{\ell(d)/2}$ in the normalized slash, as in the single-factor comparison. Fixed tame denominators are units. [Francesc Castella, Generalised Kato classes on CM elliptic curves of rank 2 (2022), §3.1, equations (3.1)–(3.2)](https://arxiv.org/pdf/2204.09608).

Let $J(W)$ be the original value after deleting both primes above $p$. Then in $\mathcal O[[W]]$ one has
$$
 J(W)=c_p H(W),\qquad c_p=1-\gamma(p)\pi^k/\bar\pi^{k+1}\in\mathcal O^\times .
$$
Indeed, on the dense set of positive arithmetic $s>k$ divisible by $8(p-1)$ the ordinary stabilization has already removed the $\pi^{s-k}$ root of the classical form $\theta(\psi^{s-k})$. Deleting the other root before raising and then performing the *same* evaluated toric test multiplies by $1-\bar\pi^{s-k} b_s$, where $b_s=\gamma(p)p^k/\bar\pi^{s+k+1}$, the true horizontal multiplier including $\theta^k V_p=p^k V_p\theta^k$. This gives exactly $c_p$. Both evaluations are integral analytic in $W$, so equality there proves the series identity. In particular $H(0)=0$ and $J'(0)=c_p H'(0)$ for derivatives in the native variable $W$.

### Classical values at finite characters

For $\zeta$ of exact order $p^a$, $a\ge1$, let $\rho_\zeta(v)=\zeta^{\ell(v)}$. On specialization to $W=\zeta-1$ the expansion *after* raising is
$$
 f_\zeta(q)=\sum_{(\mathfrak a,2\mathfrak p)=1}
    \psi^c(\mathfrak a)^k\,\rho_\zeta(\psi(\mathfrak a))\,q^{N\mathfrak a}.
$$
This follows from $N\mathfrak a=\psi(\mathfrak a)\psi^c(\mathfrak a)$ and applies also to ideals divisible by $\bar{\mathfrak p}$. The finite ray character is trivial on $\mu_4$ at $\mathfrak p$ and has exact conductor $\mathfrak p^{a+1}$, since $\ell$ identifies the principal units with $\mathbf Z_p$ and takes $1+p^{a+1}\mathbf Z_p$ onto $p^a\mathbf Z_p$. Principal primary generators realize these local units by Chinese remaindering with $(1+i)^3$. At 2 the finite character of $\psi^c$ has conductor $(1+i)^3$, which its odd power $k$ preserves. The finite $p$-power character does not add a dyadic conductor, since a change of Gaussian generator by a fourth root of unity leaves it invariant. Thus the primitive theta-series theorem, conjugating ideals if necessary to use its $(k,0)$ convention, gives the normalized newform of weight $k+1$ and exact level $32p^{a+1}$. Its unramified Euler root at $p$ is $\pi^k\rho_\zeta(\bar\pi)$, of slope $k$. At $\zeta=1$ the series instead gives the critical stabilization of the original tame theta series, omitting the ideals divisible by $\mathfrak p$. [Pascal Molin and Aurel Page, Computing groups of Hecke characters (2022), Theorem 37, for the primitive newform and conductor](https://people.maths.bris.ac.uk/~jb12407/ANTS-XV/papers/ANTS-XV_molin-page.pdf#page=22).

Let $V_\zeta$ be the value of $f_\zeta$ on the specified ordinary CM frame with the finite operations above. Equivalently, for each rational tame test representative its varying determinant part is the actual root $\rho_\zeta(d)^{1/2}$ in the $p$-group. All dyadic representatives, both relevant components when present, and the full $137$ sign sum are retained. The ordinary $q$-expansion principle identifies the specialization of $\theta^k$ of the ordinary family with this classical form, before applying the same translations on both sides. Hence $V_\zeta=H(\zeta-1)$. This identification fixes its linear phase. A square root of an interpolated central value would not specify that phase. In particular $V_1=0$.

### The precision of the recovery formula

For every $m=p^b$ with $b\ge1$, in $\mathcal O$ one has
$$
 H'(0)\equiv D_b:=\sum_{\substack{\zeta^m=1\\\zeta\ne1}}
          \frac{V_\zeta}{\zeta^{-1}-1}\pmod{p^b\mathcal O}.
$$
Write $\sum_{j=0}^{m-1}a_j Z^j$ for the image of the Iwasawa element $H$ in $\mathcal O[C_m]$, with $1+W\mapsto Z$. Each $a_j$ is the mass on $j+m\mathbf Z_p$ of the associated bounded measure. Its first moment is $H'(0)$, so $H'(0)\equiv\sum j a_j\bmod m$. Inverting the Fourier transform on $C_m$, the contribution from $\zeta=1$ is $(m-1)V_1/2=0$. For the other roots the exact identity $\sum_{j=0}^{m-1}j\zeta^{-j}=m/(\zeta^{-1}-1)$ proves $\sum j a_j=D_b$. Thus $D_b$ is integral, $D_{b+1}\equiv D_b\bmod p^b$, and $H'(0)=\lim_b D_b$. There is no inverse group order in the recovery. Every individual ratio is integral as well because $W$ divides $H$.

It follows that a nonzero residue $D_b\bmod p^b$ at any finite depth proves finiteness of $\Sha(E_{137}/\mathbf Q)[p^\infty]$ by the single-factor comparison. Conversely the derivatives in $s$ and in $W$ differ by $\log_p(1+p)\ne0$, so some such residue is nonzero whenever that weight derivative is nonzero. The stronger unit condition has the single-orbit test
$$
 H'(0)\in\mathcal O^\times\quad\Longleftrightarrow\quad
 \frac{V_\zeta}{\zeta-1}\in\mathcal O[\zeta]^\times
$$
for any one nontrivial $p$-power root. This follows by reducing $H(W)/W$ at $W=\zeta-1$ modulo the maximal ideal. It uses no assertion of simplicity of the zero.

There is also a pointwise nonvanishing statement at large finite conductors. Whenever the established rank-one specialization gives $H(w_*)\ne0$ at $w_*=(1+p)^{-1}-1$, at most $v_p(H(w_*))-1$ distinct positive depths can have $V_\zeta=0$ at a primitive root of that depth. Indeed $H$ is over an unramified integer ring and each $\Phi_{p^a}(1+W)$ is Eisenstein there. Vanishing at one primitive root implies division by that distinguished polynomial in $\mathcal O[[W]]$. Distinct levels give simultaneous divisibility by the product, together with the factor $W$. At $w_*$ each cyclotomic factor has valuation one, by the quotient of $(1+w_*)^{p^a}-1$ by $(1+w_*)^{p^{a-1}}-1$. The extra $W$ has valuation one as well. This proves the bound and the nonvanishing of the fully marked classical values at every other depth. It leaves open the nonzero first moment on infinitely many study primes.
