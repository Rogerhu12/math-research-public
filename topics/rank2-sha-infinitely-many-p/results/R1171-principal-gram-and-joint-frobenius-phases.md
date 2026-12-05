# R1171 — The full ordinary angular Gram and the joint Frobenius phases of the original rational theta coefficients

**Status.** The exact Gram, every finite joint phase law, and the full tame injectivity below are proved. The fixed-curve infinitude remains open.

Let $\Lambda$ be the physical period lattice of $E:y^2=x^3+17$ for $dx/(2y)$, put $A=\operatorname{area}(\mathbf C/\Lambda)$ and $\gamma=34\pi/(2A)$. On the full theta space $\mathcal H=H^0(E,\mathcal O(34[O]))$ in the sigma frame put
$$
 (F,G)_\Lambda=A^{-1}\int_{\mathbf C/\Lambda}F(z)\overline{G(z)}
                       e^{-2\gamma |z|^2}\,dA(z).
$$
The first variable is linear. Write $h_m(F)=F^{(m)}(0)$, $S$ for the [R295](R295-jzero-original-ordinary-central-square-and-full-selmer-bridge.md) rank-two source, and $\mathcal H_j$ for the sixth-root angular subspace with $F(\xi z)=\xi^jF(z)$. In particular $S\in\mathcal H_0$, of dimension six. The raw $h_m(S)$ are the original rational coefficients, including their factorials.

## 1. The exact positive angular Gram

For an ordinary $p>7$ use the **actual** local generator $\pi=\psi(\mathfrak p)$ of R295 and its complex conjugate $\bar\pi$. Thus $\pi\bar\pi=p$, $v_{\mathfrak p}(\pi)=1$. Define $a=\pi/\bar\pi$, and $U_p=\bar\pi\mathscr M_\pi/p$ using the complete trace of [R300, (9), (12)](R300-jzero-full-theta-prime-core-and-single-euler-measure.md). Put
$$
 F^\times(z)=F(z)-\bar\pi^{-1}(U_pF)(az).
 \tag{1}
$$
With R295's actual unit ordinary period $\Omega_p$, the $m$-th power moment of the restriction of $\nu_F$ to $\mathbf Z_p^\times$ is exactly $\Omega_p^m h_m(F^\times)$. This follows directly from the restriction, division and pushforward in R300 (5), (11), (12) for arbitrary $F$. On $S$, R300 (27) gives $U_pS=S$.

If a positive integer $D$ is divisible by six and $r\equiv j\bmod6$, then for $F,G\in\mathcal H_j$,
$$
 \lim_{M\to\infty}\frac1M\!
 \sum_{\substack{0\le m<M\\m\equiv r\ (D)}}
 \frac{h_m(F^\times)\overline{h_m(G^\times)}}
 {(2\gamma)^m m!}
 =\frac6D(1-p^{-1})(F,G)_\Lambda.                     \tag{2}
$$
For the actual $D=p-1$ the factor is $6/p$. Omitting the depletion replaces $1-p^{-1}$ by $1$. Formula (2) holds in particular on each finer central congruence set $D=(p-1)p^n$, including $r=0$ in the original six-dimensional space.

We give the orthogonality and averaging details. In the gauge $f(z)=e^{-\gamma |z|^2}F(z)$ all theta functions being used are bounded. Magnetic translation by $v$ means apply
$$
 F(z)\longmapsto e^{-2\gamma\bar v z-\gamma|v|^2}F(z+v)
$$
before passing to this gauge; afterwards it is ordinary translation times a pointwise unit complex scalar. The commutator of translations by $v,w$ is $e^{\pm4i\gamma\operatorname{Im}(\bar v w)}$, with the sign immaterial for its being one. A section for a lattice $L$ is an eigenfunction of every such translation by $L$, with unit eigenvalues. The subgroup pairing trivially with all of $L$ is $(1/d_L)L$ when $d_L=2\gamma\operatorname{area}(L)/\pi$ is integral. This follows by evaluating on an oriented basis of $L$.

Two sections for lattices $L_1,L_2$ with this same Gaussian and noncommensurate lattices are orthogonal in normalized disk mean. To prove this when the lattices have the same area, choose $t\in L_1$ outside the rational span of $L_2$; it exists by noncommensurability. The vectors obtained from the second section by translations through $nt$, $n\ge0$, are pairwise orthogonal in every limiting disk Gram: for $n\ne m$, some $w\in L_2$ has different magnetic eigenvalues on these two vectors. Translation preserves limiting inner products since a fixed translated disk differs in area by $O(R)$ from the disk of radius $R$, and the integrands are bounded. From any sequence of radii tending to infinity extract a subsequence on which every entry of the countable Gram for these functions and the first section converges. This gives a positive semidefinite inner product, quotienting its nullspace if needed. The first section is a magnetic eigenvector under $t$, so the absolute values of its inner products with all the translated vectors are equal. They must vanish by Bessel's inequality, since the translated vectors are pairwise orthogonal with the same positive norm unless the original function vanishes. This proves the limit is zero. For sections on the same lattice, their product in the Gaussian gauge with the same multiplier is periodic, so its disk mean is precisely the torus mean.

Write $P_{D,r}F(z)=D^{-1}\sum_{\lambda^D=1}\lambda^{-r}F(\lambda z)$. Its Taylor series keeps exactly $m\equiv r\bmod D$. For an Eisenstein lattice, a complex rotation gives a commensurate lattice exactly when it belongs to $K=\mathbf Q(\sqrt{-3})$: the rational span of the lattice is a complex line over $K$. The roots of unity in $K$ are exactly $\mu_6$. The $D$ terms therefore give $D/6$ mutually orthogonal classes, each occurring six times with the same coefficient times function when $r\equiv j\bmod6$. Consequently its normalized plane squared mean is $(6/D)(F,F)_\Lambda$. Polarization gives the corresponding Gram.

For (1) the common lattice is $\bar\pi\Lambda$ in the physical variable $z$. In the coordinate $w=z/\bar\pi$, the two summands are pullbacks by $\bar\pi$ and $\pi$ in degree $34p$. Pullback by $c$ is $I_cF(w)=F(cw)$ here, with target Gaussian $|c|^2\gamma$ in the $w$ coordinate. It is an isometry for normalized torus area. Its adjoint is the mean over the $\mathrm Nc$ fibers, with the original theta multipliers; this follows by change of variables on the finite covering. In particular $I_\pi^*I_{\bar\pi}=\mathscr M_\pi/p$ in R300's exact sigma frame. R300 (15), (16) and irreducibility imply $U_p^*U_p$ is scalar: $U_p$ conjugates the unitary magnetic translations to unitary magnetic translations up to unit phases. As $U_p S=S\ne0$, that scalar is one. Therefore
$$
 F^\times(\bar\pi w)=(1-I_\pi I_\pi^*)I_{\bar\pi}F(w),
 \qquad
 (F^\times,G^\times)_{\bar\pi\Lambda}=(1-p^{-1})(F,G)_\Lambda.
 \tag{3}
$$
The possible difference in the two subspace multipliers has already been paid by the exact pullbacks on the common even-degree bundle: both are literal compositions by odd-norm CM endomorphisms. All preserve angular type. Applying the angular projection to (3) gives the disk mean required for (2).

For completeness, if $Y=P_{D,r}F^\times$ or its undepleted version, put $b_m=|h_m(Y)|^2/((2\gamma)^m m!)$. Cauchy's bound with $R^2=m/(2\gamma)$ and the bounded Gaussian gauge gives $b_m=O(\sqrt{m+1})$ by Stirling. Taylor orthogonality on circles and radial integration show the disk mean with $X=2\gamma R^2$ is
$$
 \frac1X\sum_{m\ge0} b_m\,\Pr\{\operatorname{Pois}(X)>m\}.
$$
If it tends to $C$, so does $M^{-1}\sum_{m<M}b_m$. Indeed compare the disk expressions with $X=(1-\varepsilon)M$ and $(1+\varepsilon)M$, using positivity. Beyond the cutoff in the first comparison the Poisson upper tail is exponentially small, including its sum with the polynomial bound on $b_m$ (use the exponential moment bound with a fixed small positive tilt). Below the cutoff in the second comparison the lower-tail error is exponentially small. The lower and upper limits are bounded by $(1-\varepsilon)C$ from below and by $(1+\varepsilon)C$ from above. Let $\varepsilon$ tend to zero. Polarization applies to all finite sums of the sections under discussion. This proves (2).

## 2. Joint Frobenius phases for the specified rational coefficients

Fix finitely many distinct ordinary rational primes $p_1,\ldots,p_s>7$, one actual $\pi_i$ above each, and put $a_i=\pi_i/\bar\pi_i$. Fix any $6\mid D$, $6\mid r$. On the samples $0\le m<M$, $m\equiv r\bmod D$, give $m$ mass proportional to the actual nonnegative number
$$
 b_m(S)=\frac{|h_m(S)|^2}{(2\gamma)^m m!}.
$$
The weight sum divided by $M$ tends to $(6/D)(S,S)_\Lambda>0$. The law of $(a_1^m,\ldots,a_s^m)$ under these weights tends weakly to the product of the circle measures
$$
 \boxed{\quad
 \prod_{i=1}^s
 \frac{1-1/p_i}{|z_i-1/\pi_i|^2}\frac{|dz_i|}{2\pi},
 \qquad |z_i|=1 .
 \quad}                                                     \tag{4}
$$
In particular the comparison is unconditional and applies to arbitrarily fine fixed ordinary central congruence conditions on $m$. It gives a positive limiting proportion of the indicated energy in every nonempty open product of arcs.

For the proof fix $k=(k_1,\ldots,k_s)\in\mathbf Z^s$. Let
$$
 c=\prod_{k_i\ge0}\pi_i^{k_i}
       \prod_{k_i<0}\bar\pi_i^{-k_i},\qquad
 v=c/\bar c=\prod_i a_i^{k_i}.
$$
The ideals $(c),(\bar c)$ are coprime. One has $\mathscr M_c S=c S$. Complex conjugation gives the single conjugate-prime case from R300 since $S$ and the sigma frame have real Taylor coefficients. For composition, $\mathscr M_b\mathscr M_e=\mathscr M_{be}$ whenever $(\bar b,e)=1$. In the two successive fibers $bP=z$, $eQ=\bar bP$, there is a unique $t$ with $et=P$ and $\bar bt=Q$ by Bézout, giving $bet=z$. The sigma multipliers in the intermediate fiber cancel in R300 (9). This includes repeated same-side primes in $c$. The individual eigenvalues are precisely the actual CM generators in the definition of $c$. For example, at $p=13$, R300 (28) gives $\varepsilon(\Gamma)=-1$ for $\Gamma=4+\omega$. In that embedding $\pi=-\Gamma$, and R297 gives $\mathscr M_\pi S=\mathscr M_\Gamma S=-\Gamma S=\pi S$ because $S$ is even; the conjugate embedding gives the conjugate identity. Arbitrary primary generators cannot replace these $\pi_i$.

Changing coordinates $z=\bar c w$ gives
$$
 (S(vz),S(z))_{\bar c\Lambda}
 =(I_c S,I_{\bar c}S)_\Lambda
 =(S,\mathscr M_c S/\mathrm Nc)_\Lambda
 =(S,S)_\Lambda/c.                                       \tag{5}
$$
On the right-hand common cover the Gaussian has been rescaled as in (3). For any $D$th root $\lambda\notin\mu_6$, the two sections $S(\lambda vz)$ and $S(z)$ have noncommensurate lattices, since $v\in K^\times$ and $\lambda\notin K$. Their plane cross mean is zero by Section 1. Thus the actual normalized coefficient mean of $\prod_i(a_i^m)^{k_i}$ on the indicated window tends to $1/c$. For the cross plane mean to coefficient mean step, the four nonnegative coefficient sequences on the window with weights $(1\pm\operatorname{Re}v^m)b_m(S)$ and $(1\pm\operatorname{Im}v^m)b_m(S)$ are each half the squared coefficient weights of a sum or difference of the two rotated projected sections (using $i$ in the imaginary case). Their Gaussian gauges are bounded, so apply the positive Tauberian comparison of Section 1 separately to each. Subtraction recovers the real and imaginary moments with no monotonicity assertion for complex sums. These are exactly the Fourier coefficients of the product in (4): the harmonic measure with parameter $b$ has moment $b^k$ for $k\ge0$ and $\bar b^{-k}$ for $k<0$. Trigonometric polynomial approximation proves (4).

For instance, for any such finite set the original simultaneously depleted moment has the exact second moment
$$
 \lim_{M\to\infty}\frac1M\!\sum_{\substack{m<M\\m\equiv r\ (D)}}
 \frac{|h_m(S)|^2}{(2\gamma)^m m!}
 \prod_i|1-\bar\pi_i^{-1}a_i^m|^2
 =\frac6D (S,S)_\Lambda\prod_i(1-p_i^{-1}).
 \tag{6}
$$
This uses the actual R300 Euler factors simultaneously.

## 3. The principal analytic functions and the central precision

For every ordinary $p>7$ and every allowed tame $r$, the fixed angular space $\mathcal H_j$ injects into the actual tame Mellin functions by $F\mapsto G_{F,p,r}$. Indeed, vanishing would force all positive unit moments with $m\equiv r\bmod(p-1)$ to vanish, contradicting (2) for a nonzero complex algebraic source. More precisely, no common kernel in the complex physical space implies some finite minor of the moment rows is nonzero. Before the nonzero ordinary period is restored those rows have entries in a fixed number field for this $p$, by R300's algebraic division trace. That minor remains nonzero in any corresponding $p$-adic embedding, and reinstating $\Omega_p^m$ multiplies its rows by units. This proves linear independence over the completed local coefficient field as well. The same reasoning applies after any finite-depth narrowing of the congruence class. In particular, the whole six-dimensional principal source is recovered from its moments on every such window. This is a faithful statement about the entire functions. A zero of finite order at the center does not contradict it.

In the coherent quadrature of R1167, the four projective evaluation coordinates consist of $O$, the nonzero two-torsion orbit, and the two conjugate nontorsion orbits. Their evaluation functionals on the invariant space are linearly independent (evaluation of polynomials of degree at most five at three distinct finite arguments together with the degree-five coefficient). The Hermitian Riesz isomorphism carries this to four independent source vectors. They are algebraic after a common normalization: in an algebraic theta-group basis the finite torsion lifts are algebraic, and averaging any positive rational Hermitian matrix over the finite lifted Heisenberg group gives an invariant algebraic Gram matrix. On the full irreducible module it is proportional to the invariant torus metric. Thus (2) shows their genuine principal Mellin functions remain independent at every ordinary $p$, also on arbitrarily deep central windows. In particular neither the two nontorsion coordinates nor their trace and trace-zero combinations collapse to identical functions there.

There is no lower bound here for an individual $p$-adic valuation. The ordinary sufficient criterion remains $v_p(h_{(p-1)p^n}(S))<2n+2$ for at least one $n$. Equations (2), (4) and (6) do not yet prove this for infinitely many $p$.


## 4. The actual three-source separation

The [companion proof](R1171-supplement-actual-source-separation-and-dyadic-extremes.md) applies this same Gram and its uniform finite correlation estimate to the three original sources. It proves mutually singular limiting coefficient energies, vanishing fractional means below exponent one, and growing same-index Archimedean separation on every sufficiently large dyadic interval. Those conclusions retain the original common physical scale and do not assert the required central p-adic valuation.
