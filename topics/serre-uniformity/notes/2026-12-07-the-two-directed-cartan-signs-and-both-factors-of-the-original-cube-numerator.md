# Two directed Cartans and both factors of the original cube numerator

Let $E/\mathbf Q$ be non-CM, let $p>37$ be an exceptional prime, and suppose that $J=j(E)=t^3$ is a rational cube. Let $K$ denote the actual Cartan sign field at $p$, with $\varepsilon=\chi_K$, and put
$$
 T=t-12,\qquad B=t^2+12t+144,\qquad L=\mathbf Q(\sqrt{-3B}).
$$
The actual projective three-division image is dihedral and its Cartan sign is $\chi_L$. In particular $L$ is imaginary. As usual $K$ is imaginary. For an integer $m\ne0$, $\operatorname{sf}(|m|)$ denotes the positive squarefree kernel. For a quadratic conductor $D$, write $D^{(p)}=D/p^{\mathbf1_{p\mid D}}$. All thresholds below are absolute. [Original level-three action](../results/R2004-original-Cartan-discriminant-bound-for-all-rational-cubes.md).

**Two simultaneous orientation switches.** Set
$$
 \omega=\chi_{-3}\chi_L\varepsilon=\chi_B\varepsilon,\qquad
 S=\operatorname{cond}(\omega)^{(p)},\qquad D_K=|\operatorname{disc}K|.
$$
If $3\nmid S$, for all sufficiently large $p$ one has
$$
 S\le c\,p^2/\log^4(2p)\quad\Longrightarrow\quad J\in\mathbf Z,
 \qquad S D_K^{3/2}\gg p^2/\log^{20}(2p).                         \tag{1}
$$
Here $c>0$ is absolute. There is no assumption on the denominator, the intersection of $K,L$, or $p\bmod4$ in (1).

**The reduced numerator when $p\equiv1\bmod4$.** Write $t=a/b$ in lowest terms, $b>0$, and set
$$
 U=a-12b,\qquad V=a^2+12ab+144b^2,\qquad
 u=\operatorname{sf}|U|,\quad v=\operatorname{sf}V.
$$
Whenever $3\nmid u$, (1) gives
$$
 u\le c' p^2/\log^4(2p)\quad\Longrightarrow\quad b=1,             \tag{2}
$$
with no bound on the original denominator or any of its prime factors. If $b>1$ and $v_3(J)=0$, then
$$
 u\gg p^2/\log^4(2p),\qquad v\gg p^2/\log^4(2p),\qquad
 \boxed{\ D_K\gg p^4/\log^8(2p)\ }.                               \tag{3}
$$
The odd primes at least five in $v$ are all $1\bmod3$. Thus (3) constrains two disjoint sets of primes of the reduced numerator of $J-1728$.

**An excluded family with arbitrary denominators.** Still with $p\equiv1\bmod4$, let $3\nmid u$ and $u\le c'p^2/\log^4(2p)$. If $U>0$, an actual point requires $u\equiv2$ or $3\bmod8$. If $U<0$, it requires $u\equiv3\bmod8$. In particular the family of all reduced $a/b$ satisfying $|a-12b|=23n^2$ admits no such exceptional prime once $p$ is sufficiently large. Both the rational denominator $b$ and the Cartan field can vary, as can the square class of the rational number $t-12$. The same exclusion holds for either sign with every fixed squarefree $u\equiv1,5,6,7\bmod8$ coprime to three, and for growing $u$ in this range below (2). No condition about $p\bmod3$ is needed once $J=t^3$ has been specified.

## Simultaneous descent and the Mellin moment

On the normalization of $X_{\rm ns}(3)\times_j X_{\rm ns}(p)$ take the original point with both orientations. It is defined over $LK$. The two involutions $w_3,w_p$ are rational; their exponents at each Galois element are given by its actual two signs. Apply $(1-w_3)(1-w_p)$ to a rational-cuspidal multiple of the point in the Jacobian. The resulting element belongs to the $\chi_L\varepsilon$-part, including if the two fields coincide. The physical three-vector in the finite type $\mathrm{St}_3\otimes(\eta_3\circ\det)$ is $\eta_3(Nz)$, with $\eta_3=(\cdot/3)$. It is Cartan-invariant, normalizer-anti-invariant, and its two nontrivial unipotent frequencies are twice units. At $p$ use the genuine Cartan vector in $V_\mu=\mathrm{Ind}(\mu,\mu^{-1})$ for **odd** $\mu$, $\mu^2\ne1$. Hence the signs of both physical vectors agree with the two projectors. This is different from taking the $p$-normalizer-invariant vector on the singly directed three-division source.

Write $\eta_p=(\cdot/p)$, $e=\mathbf1_{p\mid\mathrm{cond}(\omega)}$, $\nu=\mu\eta_p^e$, $\omega_0=\omega\eta_p^e$. The real-valued character $\omega$ is odd, and $\omega_0$ has conductor $S$ coprime to $3p$. For $\beta=\mu^2=\nu^2$, the mothers $h$ have level $3p$ and nebentype $\beta$. The physical weight-two form and the actual rank test are
$$
 g=(h\otimes\bar\mu)\otimes\chi_{-3},\qquad
 L(g\chi_L\varepsilon,1)=L((h\otimes\bar\nu)\omega_0,1).
$$
In the full mother space project to the normalized $W_3=s$ on the trivial-central-character side, where $s=-\nu(-1)\omega_0(-3)$. The level-$p$ old system, after the two twists, has sign $-\nu(-1)\omega_0(-1)=-\mu(-1)\omega(-1)=-1$. Both its degeneracy images have vanishing central Mellin value because the twist is unramified at three. The surviving contributions have true Steinberg type at three. For $\mathrm{St}\otimes\lambda$ with $\lambda$ unramified there, the local sign is $-\lambda(3)=s$ after twisting by $\bar\nu$. The coprime twist makes the global sign $-s\nu(-1)\omega_0(-3)=+1$. The Euler factor at three is retained. Twisting by $\chi_{-3}$ gives the stated physical finite type.

For $m=1,rs,r^2$, $(m,6pS)=1$, $m\le p^2$, the normalized spectral moment thus has main term $4\pi\,\bar\nu(m)\omega_0(m)e^{-2\pi m/x}/\sqrt m$, $x=\sqrt3\,pS$, and error $O(\sqrt{mS}\log^2(2p)/p)$. Indeed the identical kernel $(K_1+s\lambda_0 K_{W_3})/2$, $|\lambda_0|=1$, and the identical twists with arbitrary coprime primitive $\omega_0$ occur in the previously proved single-directed row. Its completion, zero-frequency bound, and diagonal use only $\nu^2$, coprimality, the two just-verified signs, and $x$. None use that $\mu$ is even individually. Kato and conjugacy transfer the nonzero central values to rank zero on the actual $\chi_L\varepsilon$-part. At a pole $q>p+1$ the oriented three- and $p$-level point is on the original Tate disk. The full level-$3p$ parameter has positive integral valuation since $3p\mid-v_q(J)$; the full marking is defined after adjoining the appropriate roots of unity and Tate parameter, and the two directed fields have ramification index at most two at this odd prime (even depth $1/2$ suffices). The three-factor is a $q$-unit and the $p$-factor is the genuine bare Mellin coefficient on the same cusp. The single-parity support lemma supplies $\gg p^{1/3}$ nonzero odd coefficients there. For $S$ below the first threshold the moment at $m=1$ supplies a supporting packet for every admissible odd $\mu$, contradicting a pole. For the second bound use exact order $p-1$, $R=\sqrt{D_K}\log^5(2p)$ and the same prime Hecke matrix as in the single-directed row. Under the reverse of (1) it gives $\gg R/\log R$ supporting systems in that type, the same short correspondence bound $1+h(J)\ll p^2\log^2(2p)/R$, and the contradiction with R2065. The two commuting deck operators have bounded denominator. A torsion-killing choice of two Linnik primes $1\bmod3p$ works over $KL$ since its exponent divides two. [Full cross-cusp moment and height argument](2026-12-07-petersson-on-the-two-ramified-three-signs-of-an-original-rational-cube.md). [Single-parity support](2026-12-07-the-two-cartan-orientations-at-a-pole-for-every-original-quadratic-field.md).

## Cancellation of the denominator and the two uniform prime supports

For $p\equiv1\bmod4$, R1927 gives the square class of $K$ as $-|a^3-1728b^3|=-|U|V$, even if $b$ is very large or has many distinct prime divisors. Indeed $J=a^3/b^3$ is in lowest terms, $b=C^p$ by the denominator law and $(3,p)=1$. Since $[B]=[V]$, multiplication gives
$$
 [\omega]=[-|U|]=[-u].                                             \tag{4}
$$
Also $v_p(J-1728)=0$, since the original curve has potentially supersingular reduction and $1728$ is ordinary at $p\equiv1\bmod4$; $p$ is not a pole. Thus $p\nmid UV$. The conductor of $\omega$ is between $u$ and $4u$, with $3\nmid\mathrm{cond}(\omega)$ precisely if $3\nmid u$. This proves (2). [Original denominator and sign](../results/R1927-original-denominator-squareclass-law-and-integral-entanglement.md).

If $v_3(J)=0$, then $a,b$ are $3$-units; $U,V$ are also $3$-units. Consequently $3$ ramifies in $L=\mathbf Q(\sqrt{-3V})$. Its singly directed conductor bound, evaluated on this same nonintegral $J$, gives $v\gg p^2/\log^4(2p)$, since $|\mathrm{disc}L|\le12v$, with $p\nmid V$. Equation (2) gives the independent bound on $u$. A common prime divisor of $U$ and $V$ divides $432b^2$, and $(U,b)=1$, so $\gcd(u,v)\mid6$. Passing from $uv$ to the fundamental discriminant of $K=\mathbf Q(\sqrt{-uv})$ costs at most this fixed square factor; this proves (3). Further, $V=N_{\mathbf Q(\sqrt{-3})/\mathbf Q}(a-12b\zeta_3)$, so an inert prime has even valuation. The bounds concern the specified single $p$, not the product of all exceptional primes. R1837 bounds that product through all pole primes and the odd contact primes; for rational cubes its $q\ge5$ support is exactly $\operatorname{rad}(b)_{(6)}u_{(6)}v_{(6)}$ (subscript $(6)$ deletes 2,3). R2004 gives a quadratic bound in $D_K$ if the two Cartan fields differ. Equations (2)–(3) remove the pole radical and separate the two coprime factors. R2042 requires a noncube. [R1837](../results/R1837-original-Rankin-separation-and-all-Cartan-depth-product.md). [R2004](../results/R2004-original-Cartan-discriminant-bound-for-all-rational-cubes.md). [R2042](../results/R2042-cubic-resolvent-and-all-depths-for-every-non-eisenstein-original-quotient.md).

There is also an all-congruence consequence which does not use (4). Let $v_3(J)=0$, $J\notin\mathbf Z$ and $r=\operatorname{sf}(b)$. The sign on the original two-division and directed-three source is $[T]=[Ur]$ and is unramified at three. Its stripped conductor is at most $4r u^{(p)}$, with $p\nmid b$. The directed-three sign still has stripped conductor $\le12v^{(p)}$. Hence
$$
       r u^{(p)}\gg p^2/\log^4(2p),\quad
       v^{(p)}\gg p^2/\log^4(2p),\quad
       r(uv)^{(p)}\gg p^4/\log^8(2p).                              \tag{5}
$$
Here for positive squarefree $u,v$ a superscript $(p)$ deletes their respective $p$-part; the last expression means $r u^{(p)}v^{(p)}$. This remains valid if $p\equiv3\bmod4$ and the quadratic field identification (4) is unavailable. [Two-division sign on the directed-three source](2026-12-07-the-two-division-sign-on-the-directed-three-division-curve-of-an-original-rational-cube.md).

## Exclusion after integrality

In the range (2) one has $b=1$, hence $T=U=\pm u n^2$ with $n\in\mathbf Z_{\ne0}$. We record the dyadic computation explicitly for all $p\equiv1\bmod4$ with a specified global cube. For odd integer $t$, the true local good quadratic twist at $2$ has trace $-1$, so $K$ splits there. By R1927 its defining square class $-|t^3-1728|$ reduces to $-\operatorname{sgn}(T)t\bmod8$, giving $t\equiv-\operatorname{sgn}(T)\bmod8$. For even integer $t$, R1940 §§2–3, which require $p\equiv1\bmod4$ and $3\mid v_2J$, give $t\equiv0$ or $20\bmod32$. In the latter case its Theorem A(2) and (6) give $\operatorname{sgn}(T)=+$ since $b=1$ and $v_2J=6$. In the former case the odd squarefree representative of $|J-1728|$ is $5\operatorname{sgn}(T)\bmod8$; R15(2) forces it to be $3\bmod4$, so $\operatorname{sgn}(T)=-$. These arguments use the stipulated cube; inferring a cube from integrality would require the additional congruence at $3$. [R1940 §§2–5](../results/R1940-original-dyadic-Frobenius-and-empty-ramified-negative-branch.md). [R15(2)](../results/R15-ramification-splitting-and-cube-numerator.md).

For odd $t$, write $t=12+\eta u n^2$, with $\eta=\operatorname{sgn}T$. Then $u,n$ are odd and the congruence just proved gives $u\equiv3\bmod8$ for either sign. For positive $T$ and even $t$, $t\equiv20\bmod32$ forces $v_2(un^2)=3$ and $u/2\equiv1\bmod4$, hence $u\equiv2\bmod8$. For negative $T$ and even $t$, $t\equiv0\bmod32$ forces $un^2\equiv12\bmod32$, hence $u$ odd, $v_2(n)=1$, and $u\equiv3\bmod8$. This proves the family exclusion, with the original rational denominator free throughout. For the example $u=23$, the rational-squareclass family $t-12=\pm23s^2$ is only a subfamily: in lowest terms $[t-12]=[\pm23b]$, and no upper bound on $\operatorname{sf}(b)$ occurs in (2). For a local distinction, a negative numerator $U=-92m^2$ with $m$ odd and $b\equiv5\bmod8$ gives $t\equiv0\bmod32$ before any integrality argument. Thus the rational $2$-adic residue constraint by itself does not perform that last exclusion. The bounds leave open the other $3$-adic cases, unrestricted large $u,v$, and the uniform bound for all original non-CM curves.
