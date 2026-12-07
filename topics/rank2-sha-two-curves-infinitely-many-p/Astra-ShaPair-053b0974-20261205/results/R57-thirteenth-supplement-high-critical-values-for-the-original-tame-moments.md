# High critical values for the actual two-prime mixed moment through every study-prime digit

Use the common Robert-function comparison and its notation $E_j,\omega_j,D_j,F,e_j$ for $d_j=137,219$. At distinct allowed auxiliary inert primes $s,\ell$ choose $m=p^a\mid(s+1,\ell+1)$, $a\ge1$. In each case $p>3$ is good, outside the fixed denominators and prime to $Fs\ell$. We work with each curve on its own original model. Put $H=D_j\log g_{j,F}$, $T_{xy}=\Omega_j(x/s+y/\ell)$. Choose any integral lifts $J_q$ of the additive functions $j_q$ on the original projective angle quotients, constant on each fiber, and define the algebraic function
$$
 V(Z)=\sum_{x\in(\mathbf Z[i]/s)^\times,y\in(\mathbf Z[i]/\ell)^\times}
             J_s(x)J_\ell(y) H(Z+T_{xy}).
$$
On the formal group at $O$ its coefficients are integral in a finite unramified extension of the study field. Indeed all the $T_{xy}$ are nonzero prime-to-$p$ torsion and all old poles have coprime order; their translates cannot meet the origin in good reduction. By the preceding all-$p$ formula and its old Euler normalization,
$V(O)\equiv2Fs\ell\,e_j\,\epsilon_m\mathscr H_{d_j}\pmod {p^a}$.

Define for $k\equiv0\bmod4,\ k\ge4$
$$
 \mathcal A_{j,k}=\frac{k!(Fs\ell)^k}{\Omega_j^{k+1}}
 \sum_{(\mathfrak a,Fs\ell)=1}
   J_s(\overline{\mathfrak a})J_\ell(\overline{\mathfrak a})
       \frac{\psi_j(\mathfrak a)^{k+1}}{(\mathbf N\mathfrak a)^{k+1}} .
 \tag{1}
$$
The angle of an ideal uses any Gaussian generator; Gaussian units have trivial angle. The complex series converges absolutely. The number in (1) is algebraic and its specified study-prime embedding is supplied by the identity
$$
                \mathcal A_{j,k}=\frac{D_j^k V(O)}{2Fs\ell}.
 \tag{2}
$$
In particular reductions below always apply to the entire algebraic normalization. To prove (2) use the preceding exact Eisenstein sum $H(z)+H(-iz)$ with weights $\epsilon_j(\bar t)$ on the old $F$-torsion. After $k$ differentiations its summands are $k!(z+T_t+\lambda)^{-k-1}$ for $k$ as above, absolutely summable. The two $H$-terms give equal contributions since $(-i)^k=1$ and the full angle weights are unchanged by simultaneous multiplication by $-i$. Apply the old CRT with multiplier $Fs\ell/\Omega_j$; the phases of $F$ are trivial on both odd projective quotients, and $\epsilon_j(s\ell)=1$. The summands for $b$ and its four Gaussian associates coincide. Conjugating $b$ produces the indicated $\psi_j^{k+1}$ since $k+1\equiv1\bmod4$. This changes both angle labels by inversion; for centered odd lifts their product is unchanged.

**Ordinary study primes.** Let $k=(p-1)p^{a-1}$, let $\beta_j=\psi_j(\mathfrak p)$ generate the connected split kernel on the chosen actual embedding, and put $\alpha_j=p/\beta_j$, $A_j=a_p(E_j)$. Then
$$
       A_j^{-p^{a-1}}\mathcal A_{j,k}
            \equiv (1-\alpha_j^{-1})\,e_j\,\epsilon_m\mathscr H_{d_j}
                 \pmod{p^a}.                                         \tag{3}
$$
Both factors are units: if $\alpha_j\equiv1\bmod p$, then $A_j\equiv1\bmod p$ and the Hasse bound forces $A_j=1$ for all sufficiently large $p$; the rational two-torsion implies $A_j$ is even.

Choose an integral ordinary formal trivialization $\theta:\widehat{\mathbf G}_m\to\widehat E_j$ over the completed maximal unramified extension, and write $\theta^*\omega_j=c\,dT/(1+T)$. The integral series $V\circ\theta$ is the Amice transform of a bounded measure. Its $k$-moment is $c^kD_j^kV(O)$. On $\mathbf Z_p$, $x^k$ is the indicator of the units modulo $p^a$. The mass on $p\mathbf Z_p$ is exactly $p^{-1}\sum_{W\in E_j[\mathfrak p]}V(W)$, by finite character orthogonality. For each physical input of $H$ its complete kernel trace is $\beta_jH([\beta_j]Z)$: the old positive packet is preserved by $\beta_j$ as $\epsilon_j(\beta_j)=1$, so the functions compared in the norm formula have identical divisors, and a logarithmic derivative removes the constant. Hence division by $p$ is performed in characteristic zero with factor exactly $\alpha_j^{-1}$. Reindexing $x,y$ by $\beta_j$ adds constants to their angle exponents modulo $m$; every lower-weight sum thereby introduced vanishes modulo $p^a$ by the two full axes of the original numerator distribution. We obtain
$c^kD_j^kV(O)\equiv(1-\alpha_j^{-1})V(O)\bmod p^a$.
The invariant derivation $D_j$ reduces to a derivation satisfying $D_j^p=A_jD_j$ modulo $p$ (the Hasse invariant in the Néron frame, congruent to the Frobenius trace since that frame is over $\mathbf F_p$). The multiplicative invariant derivation satisfies $D_m^p=D_m$, whence $c^{p-1}A_j\equiv1\bmod p$. Taking the $p^{a-1}$-th power in the unramified integral ring proves (3).

**Supersingular study primes.** Put
$$
 Q=p^2,\qquad k=(Q-1)p^{a-1},\qquad
 B_p=-\frac{Q!}{p^{p+1}(Q-1)}\in\mathbf Z_p^\times .
$$
Then $p^{1-p^a}\mathcal A_{j,k}$ is integral at the chosen study place, and
$$
  (1+p^{k-1}) B_p^{-p^{a-1}}p^{\,1-p^a}\mathcal A_{j,k}
        \equiv (1+p)e_j\,\epsilon_m\mathscr H_{d_j}\pmod {p^a}.        \tag{4}
$$
In particular the two sides have identical truncated valuations; if the source mixed coefficient is a unit, the valuation of $\mathcal A_{j,k}$ is exactly $p^a-1$. The multiplier in (4) is the same for both original Néron models.

Here $K_p=\mathbf Q_{p^2}$. The square of Frobenius on $E_j/\mathbf F_p$ is $[-p]$ since the CM trace at the inert prime is zero. With the integral parameter $t=-x/y$ at $O$ one has $[-p](t)\equiv t^Q\bmod p$ and the coefficient of $dt$ in $\omega_j$ at zero is 1. Thus this is a Lubin–Tate formal group for $-p$, strictly isomorphic over $\mathcal O_{K_p}$ to the one specified by $[-p](T)=-pT+T^Q$. The strict isomorphism identifies their invariant differentials. We use Schneider–Teitelbaum's locally analytic Fourier distribution attached to the resulting integral power series $V$ in that coordinate. Write $\varpi$ for its primitive Lubin–Tate period, so the character at $T$ is $\exp(\varpi x\log_{\rm LT}(T))$ and the total $k$-moment is $\varpi^{-k}D_j^k V(O)$.

Here the projector onto $p\mathcal O_{K_p}$ uses all $Q=p^2$ formal torsion characters. Its Fourier transform is $Q^{-1}\sum_{W\in E_j[p]}V(Z+W)$. The actual old norm gives
$$
 \frac1Q\sum_{W\in E_j[p]}V(Z+W)=-\frac1p V([-p]Z).
$$
Indeed $\psi_j((p))=-p$ preserves the positive packet, and multiplication by the rational integer $-p$ permutes both auxiliary grids without changing any of their integral angle weights. No averaging by the study prime is being performed after reduction. Therefore, for the restriction to units,
$$
 I(k)=(1-(-p)^{k-1})\varpi^{-k}D_j^k V(O),\qquad
 I(0)=(1+1/p)V(O).
$$
Use Bannai–Kobayashi, *Integral structures on $p$-adic Fourier theory*, §5, Proposition 5.3(ii). For an integral Fourier series at this supersingular formal group it gives
$v_p(I(k)-I(0))\ge a-1-p/(Q-1)$.
Its proof permits the exponent zero and extends to our unramified torsion coefficients by finite integral scalar extension. In particular $pI(k)$ is integral, and $v_p(pI(k)-(p+1)V(O))>a-1$. For the period comparison we record the precision needed from their Lemma 5.7 directly. The standard Lubin–Tate logarithm has coefficient $d=[T^Q]\log_{\rm LT}(T)=1/(p^Q-p)$ and no terms of degree $2,\ldots,Q-1$, since $\log_{\rm LT}(-pT+T^Q)=-p\log_{\rm LT}(T)$. The coefficient $\varpi^Q/Q!+\varpi d$ of the primitive integral character $\exp(\varpi\log_{\rm LT}(T))$ is integral, and $v_p(\varpi)=p/(Q-1)$. Dividing by $\varpi d$ shows that $\varpi^{Q-1}/(-Q!d)$ differs from 1 by an element of valuation at least $1-p/(Q-1)$. The ratio $(-Q!d)/(p^p B_p)=(Q-1)/(p^{Q-1}-1)$ is 1 modulo $p$. These give $v_p(\varpi^{Q-1}/(p^pB_p)-1)\ge 1-p/(Q-1)>1/(p-1)$. Taking the $p^{a-1}$-th power therefore gives valuation at least $a-p/(Q-1)$ for its difference from 1. Since $pI(k)$ is integral, substituting $p^{-p^a}B_p^{-p^{a-1}}$ for $\varpi^{-k}$ changes it by an element of valuation $>a-1$. After substitution both quantities are in a finite unramified field, whose valuation is integral. Their difference, already of valuation $>a-1$, belongs to $p^a$. Now divide by the unit $2Fs\ell$ to obtain (4).

These computations also act directly on the common R160 function $g_+$ on $E_{137}$. Define $V_+$ by the same two original angle weights, without taking either quadratic projection. Use the single deck action $\sigma$ fixing the two physical torsion grids. At a split prime let $e=0$ or 1 according as the old quadratic character of $\mathfrak p$ is $+1$ or $-1$. The connected norm now has logarithmic derivative $\beta_1H_+^{\sigma^e}([\beta_1]Z)$: multiplication by $\beta_1$ preserves the first positive packet and permutes its two parts by precisely that quadratic character. Both lower-weight sums vanish on each part by adding and subtracting the original two projected axis identities, with the comparison $r$ retained. The result is
$$
 A_1^{-p^{a-1}}D_1^k V_+(O)
       \equiv (1-\alpha_1^{-1}\sigma^e)V_+(O)\pmod {p^a}.
$$
The operator on the right is invertible on the semilocal coefficients. Both $1\pm\alpha_1^{-1}$ are units because $A_1\not\equiv\pm1\bmod p$ for sufficiently large split primes. At an inert prime the old character takes value $+1$ on $(p)$, so the very same $Q$-kernel identity and the full multiplier in (4) apply directly to $V_+$, replacing $\mathcal A_{j,k}$ by $D_1^k V_+(O)$ and $e_j\epsilon_m\mathscr H_{d_j}$ by $V_+(O)$. This accounts for the two original tests at once on their successful common packet.

For a shorter supersingular calculation at $a=1$ one may instead take $k=p-1$ with the positive ideal weights in (1) and the same $k+1$ exponent; use the old Eisenstein residues $\epsilon_j(\bar t)^p$. At $p\equiv3\bmod4$ the differential function is $H(z)-H(-iz)$, with zero additive constant by the same full-kernel distribution as for the plus combination. The signs from the second term and from the $k$-fold derivative cancel. In residue characteristic $p$, $V$ is itself a logarithmic derivative of the product with integral exponents $J_sJ_\ell$. The logarithmic-derivative identity $D_j^{p-1}V=A_j V-V^p$ follows from $D_j^p=A_jD_j$ and the $p$-th power formula for the conjugated derivation. Therefore
$$
  \mathcal A_{j,p-1}\equiv
       (A_j-F^{p-1})e_j\,\epsilon_p\mathscr H_{d_j}\pmod p .
$$
Here $A_j=0$ and $F^{p-1}=\bar F/F$ at the inert place. This separate first-digit identity uses the opposite old residue combination only before the higher derivative. The same argument at a split prime uses the original plus combination and recovers (3) modulo $p$.

The congruences compare the actual mixed ideal and its truncated valuation. They do not assert that a nonzero complex series in (1) is a unit at its specified study place. Even when a quotient by a high-weight reference series is integral at the chosen place, a denominator supported away from the study prime can obstruct any inference from archimedean size to a study-prime unit.

Primary references: Schneider–Teitelbaum, [$p$-adic Fourier theory, Documenta Math. 6 (2001), §§2–4](https://ems.press/journals/dm/articles/8965041), and Bannai–Kobayashi, [Ann. Inst. Fourier 66 (2016), §§2, 5, Proposition 5.3 and Lemma 5.7](https://www.numdam.org/article/AIF_2016__66_2_521_0.pdf).

The fixed-function input is [the twelfth supplement](R57-twelfth-supplement-both-original-tame-moments-on-the-same-robert-function.md). The [linear critical-weight window](R57-thirteenth-supplement-a-linear-critical-weight-window.md) gives a finite alternative with at most a critical weights at precision p^a; both compare the same original mixed moment.
