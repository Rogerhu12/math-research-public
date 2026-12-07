# Petersson on the two ramified three-signs of an original rational cube

Let $E/\mathbf Q$ be non-CM with exceptional prime $p>37$, $J=j(E)=t^3$ rational, $K$ the original nonsplit-Cartan sign at $p$, and $L=\mathbf Q(\sqrt{-3(t^2+12t+144)})$ its original sign at $3$. Write $D_K=|\mathrm{disc}\,K|$, $d=|\mathrm{disc}\,L|$, $d^{(p)}=d/p^{\mathbf1_{p\mid d}}$. Independently take either of the following rows:
$$
\begin{array}{c|c|c}
  \text{ramification hypothesis}&\text{twisting sign}&S\\ \hline
 3\mid D_K&\chi_K&D_K\\
 3\mid d&\chi_L&d^{(p)} .
\end{array}
$$
For both rows there is an absolute $c>0$ such that all sufficiently large original $p$ satisfy
$$
 S\le c p^2/\log^4(2p)\quad\Longrightarrow\quad J\in\mathbf Z,\qquad
            S D_K^{3/2}\gg p^2/\log^{20}(2p).                       \tag{1}
$$
In the first row this gives $D_K\gg p^{4/5}/\log^8(2p)$. In the second it keeps the stripped factor $d^{(p)}$ throughout. The two previously established definite-period constructions on these sources also treat the place $p$ via honest unramified or ramified tori. The present proof uses the spectral trace of the *same* source, including the level-three oldforms where appropriate, and extends integrality uniformly to the near-square range. [Directed $p$ source](2026-12-07-the-original-cartan-torus-for-rational-cubes-with-three-ramified.md). [Directed $3$ source](2026-12-07-the-directed-three-division-torus-for-cubes-with-ramified-three-sign.md).

## The cross-cusp kernel and the moving moment

We use the notation and the proof of the moving-index Petersson estimate for the original two-division sign rows. At level $N=Qp$, $Q=3$ or $9$, the nebentype $\beta$ is supported at $p$. For an exact-divisor involution $W_Q$ we may normalize the classical slash by a constant of absolute value one. For a trivial-center newform $h\otimes\bar\nu$ with $\nu^2=\beta$, prime to the conductor at $3$, the normalized involution on $h$ intertwines with $W_Q$ on $h\otimes\bar\nu$. The constant is fixed by the twisting character and chosen representative: adelically the twist multiplies the local normalizer by the value on its determinant; at the other primes the chosen normalizer units act by the fixed nebentype. This holds on degeneracy images too. We only need the absolute value of the cross-cusp coefficient.

In Le Fourn's expansion of this kernel the moduli are $p\mid c$, $(c,Q)=1$. The Bessel denominator is $c\sqrt Q$, and the Kloosterman sum is $S_{\beta_0}(m,n\bar Q;c)$ times one fixed unit. Indeed write a representative of $\Gamma_0(N)W_Q$ as $Q^{-1/2}\left(\begin{smallmatrix}QA&B\\NC&QD\end{smallmatrix}\right)$ and the fixed representative with entries $A_0,B_0,C_0,D_0$. Here $c=(N/Q)C$ and $QAD\equiv1\bmod c$. On multiplying by the inverse of the fixed representative the lower-right entry of the resulting element of $\Gamma_0(N)$ reduces modulo $p$ to $QDA_0$. Therefore the extra nebentype is a fixed unit times $\beta(D)$ or its conjugate, giving exactly the single unit-character in Le Fourn's untwisted enumeration. The same factors can be read from the general two-cusp Petersson formula. There is no delta term for $W_Q$, since $\infty$ and its $Q$-Atkin–Lehner cusp are inequivalent when $Q>1$. [Le Fourn, Proposition 12 and its double-coset proof](https://arxiv.org/pdf/1506.08723). [Kowalski–Michel–VanderKam (3.5)](https://people.math.ethz.ch/~kowalski/rankin-selberg.pdf).

For a raw mother-level moment with $m=1,rs,r^2$ coprime to $6pS$, the identity kernel or this cross-cusp kernel has error
$$
               O(\sqrt{mS}\log^2(2p)/p),\qquad S\le p^2 .             \tag{2}
$$
Here and below $r,s$ are primes, not ramification indices. To see this, the primitive quadratic conductor after stripping $p$ and possibly absorbing $\chi_{-3}$ divides $3S$, coprime to $p$; an exclusion $3\nmid n$ is effected by subtracting the multiples of three. A restriction $n\equiv m\bmod3$, for units $m,n$, is in addition the half-sum of the trivial and quadratic residue characters. There are only a bounded number of completed sums, with $k=1$ or $3$, and at the cross cusp the second Kloosterman index is multiplied by the unit $\bar Q\bmod c$. Write $c=p^v b$. The prime-to-$p$ complete sum is bounded by $b\sqrt{3S}$ by the elementary Gauss congruence; at $p$ two Gauss sums for $v\ge2$ or the fixed-conductor Kummer–additive estimate for $v=1$ give $O(p^v)$, since $p\nmid m$. A zero frequency requires $v=1$ and $b/(b,k)$ equal to the actual primitive quadratic conductor of this term. As the other Kloosterman parameter is a unit times $k$, the normalized exceptional mean is $O(1)$ by the two primitive Gauss sums, with at most three lifts attached to the possible fixed factor $3$. The Bessel variation is $O(\sqrt m/c)$ and $\tau(m)\le4$ pays the moving-gcd Weil tail. This is the proof of (2) from the cited lemma, unchanged by the bounded $Q$. The true AFE scales are comparable to $pS$ in each row, so its exceptional mean contributes $O(\sqrt m/(pS))$ up to absolute constants. [Moving-index estimate and exceptional zero frequency](2026-12-07-a-hecke-moment-matrix-for-every-positive-original-sign-row.md).

## First row: the finite cuspidal standard representation

Use the source with normalizer at three and directed Cartan at $p$. Its original point is defined over $K$, conjugate to its $p$-orientation switch. Use every odd $\mu:\mathbf F_p^\times\longrightarrow\mathbf C^\times$ with $\mu^2\ne1$ and $\beta=\mu^2$. At three take the finite two-dimensional standard type through $S_4\to S_3$, hence depth-zero supercuspidal. Its twist by $\chi_{-3}$ is the same local type, as the sign twist of the standard representation of $S_3$ is isomorphic to itself. Globally write the physical system $g=\tilde g\otimes\chi_{-3}$ with $\tilde g=h\otimes\bar\mu$. Then
$$
               L(g\otimes\chi_K,1)=L((h\otimes\bar\mu)\omega,1),
                \qquad \omega=\chi_{-3}\chi_K .
$$
The character $\omega$ is real and unramified at $3p$: at three both ramified quadratic characters have the same restriction to the units, and $p$ is unramified in $K$. Its conductor is $D_K/3$. The mother forms $h$ have level $9p$, nebentype $\beta$. For $\tilde g$, $W_9=+$ as below and $W_{p^2}=\mu(-1)=-$. Its base root number is $+$, preserved by the real coprime twist of the square level. All local $3,p$ Euler factors of the twisted system are one. The positive AFE therefore sums $2\omega(n)\bar\mu(n)a_n(h)e^{-2\pi n/x}/n$ with $x=3p\,\mathrm{cond}(\omega)$. If a coefficient is not prime to $3p$, it contributes zero.

Here the precise kernel on the mother space matters. Change variables $z=3\tau$; modulo scalars at $3$ the group for $\Gamma_0(9p)$ is the principal level-three subgroup in $\Gamma_0(p)$. The nebentype extends by $\beta(d)$ to the latter group; normalize the slash by this character to obtain the unitary geometric $A_4$ action. Let $T$ be translation by $1/3$ in the $\tau$ variable. The Klein group $V_4$ fixes the two nontrivial $A_4/V_4$ characters coming from the stated finite standard type. Conversely those are precisely the nontrivial one-dimensional types of $A_4$; the ordinary and its determinant-twisted Steinberg types restrict to the irreducible three-dimensional $A_4$ type, and spherical oldvectors restrict as $1\oplus\mathrm{St}$. Thus on Fourier functionals of indices prime to $3$, which annihilate the trivial $A_4$ part by their $T$-eigenvalue, $P_{V_4}$ is precisely the desired cuspidal-type projection. Equivalently the newforms of that type span these coefficient kernels: levels $p$ and $3p$ or their quadratic twists at three give only the trivial and three-dimensional geometric types. Other conductor-two supercuspidals with unramified central character would have to be depth zero as well; modulo scalar and unramified twist there is just the faithful quartic orbit of $\mathbf F_9^\times/\mathbf F_3^\times$.

In this coordinate $W_9$ modulo $3$ is a double transposition: its representative is $\left(\begin{smallmatrix}3A&B\\pC&3D\end{smallmatrix}\right)$ of determinant one. Its three $T$-conjugates are all the nonidentity elements of $V_4$. For trivial central character they act as $+1$ on the indicated type, proving the Fricke sign above. Since the projection commutes with $T$, its $(m,n)$ coefficient is zero for $n\not\equiv m\bmod 3$. When $n\equiv m\bmod3$ the two Fourier phases from $T$ cancel, so this coefficient is precisely
$$
                  (K_1+3u K_{W_9})/4,\qquad |u|=1
$$
for the raw slash normalization. In particular the delta term is one quarter of the ordinary delta. The argument uses the actual projectors and includes the normalization of the two nontrivial frequencies; it does not assert that an individual newform has zero coefficients on the other unit class. The completed moment is consequently
$$
 \sum_h\frac{\overline{\lambda_h(m)}L(g\chi_K,1)}{\|h\|^2}
   =2\pi\,\bar\mu(m)\omega(m)e^{-2\pi m/x}/\sqrt m
     +O(\sqrt{mS}\log^2(2p)/p).                                    \tag{3}
$$
Twisting by the fixed $\chi_{-3}$ permutes true Hecke systems in the finite standard type and leaves the principal type at $p$. It is an identity of global systems followed by a coefficient test on the original directed point.

## Second row: cancellation to the true Steinberg type at three

Now use the directed Cartan at three and the normalizer at $p$, with original point $x\in Y(L)$ and conjugate $w_3x$. For the physical $g$ take the finite type $\mathrm{St}\otimes(\eta_3\circ\det)$ at three and even principal type $\mu$ with $\mu^2\ne1$ at $p$. The physical $3$-vector $\eta_3(Nz)$ is anti-invariant and the $p$-vector is normalizer-invariant. The local calculation in the directed-source proof gives $L_3=\mathbf Q_3(\sqrt{-3})$. Put $\omega'=\chi_L\chi_{-3}$, a real quadratic character unramified at three. Write $b=\mathbf1_{p\mid d}$, $\omega_0=\omega'\eta_p^b$, $\nu=\mu\eta_p^b$, so $\nu^2=\beta=\mu^2$, $\nu$ is nontrivial and $\mathrm{cond}(\omega_0)=d^{(p)}/3$. The newforms to be supplied have
$$
       g=(h\otimes\bar\mu)\otimes\chi_{-3},\qquad
       L(g\chi_L,1)=L((h\otimes\bar\nu)\omega_0,1).
$$
Here $h$ has level $3p$ and true Steinberg type at three. The twist by $\chi_{-3}$ returns **exactly** the physical finite type at three. The unramified global value of that twisting character at $p$ does not change the physical principal type.

Start with the full space of level $3p$ and character $\beta$ and transfer the normalized $W_3$ to the trivial-center space after twisting by $\bar\nu$. At $p$ every form has true level $p$ since $\beta$ is primitive there; after twisting, the distinct ramified pair has $W_{p^2}=\nu(-1)$. Choose the $W_3=s$ eigenspace on the trivial-center side with $s=-\nu(-1)\omega_0(-3)$ and pull it back. On that full space after the coprime quadratic twist the global Fricke equation has sign $+$, giving the positive AFE with scale $x=\sqrt3 p\,\mathrm{cond}(\omega_0)$. It includes every $3$-power coefficient: this is the true Steinberg local Euler factor. This AFE is the Mellin identity on the chosen eigenspace, including its two degeneracy images from level $p$.

Those old images have central value exactly zero. Indeed the underlying trivial-center form of level $p^2$ has global sign $-\nu(-1)$. After twisting by $\omega_0$ the sign is $-\nu(-1)\omega_0(-1)=-\mu(-1)\omega'(-1)=-1$. Each old degeneracy $f(z)$ or $f(3z)$ therefore has vanishing central value, also after multiplication by its fixed twisting factor at three. Their full linear span contributes zero to the spectral moment, even though some vectors there belong to the chosen $W_3$ eigenspace on level $3p^2$. Exact Steinberg newforms that survive can be normalized in the usual way. Using the half-projector $(K_1+s u K_{W_3})/2$, $|u|=1$, yields
$$
 \sum_{h\ {\rm new,\ chosen}}\frac{\overline{\lambda_h(m)}L(g\chi_L,1)}{\|h\|^2}
 =4\pi\,\bar\nu(m)\omega_0(m)e^{-2\pi m/x}/\sqrt m
       +O(\sqrt{mS}\log^2(2p)/p).                                  \tag{4}
$$
The sum on the left retains the true new systems of the chosen sign, as the old spectra vanished before interpreting the moment. The constant is nonzero and the estimate is uniform even when $p$ divides $d$.

## Consumption on the two original sources

For every allowed $\mu^2\ne1$, equations (3) and (4) at $m=1$ supply a true supporting $g$ when $S\le c p^2/\log^4(2p)$, with small absolute $c$. The original anti-invariant Mordell–Weil image is torsion by Kato, using $g\chi_K$ or $g\chi_L$ as indicated. At a pole $q$ of $J$ one has $q>p+1$ and $3p\mid v_q(\mathrm{den}\,J)$. The physical three-mark has a unit coefficient in both primitive additive frequencies and the normalized $p$-coefficient is the bare Mellin sum at this same cusp. The single-parity support lemma supplies $\gg p^{1/3}$ coefficients nonzero modulo $q$, in particular at least one even or odd $\mu$ beyond the two omitted small orders. The unramified formal comparison in the corresponding directed-source proof gives a contradiction. This proves integrality. [Single-parity lemma](2026-12-07-the-two-cartan-orientations-at-a-pole-for-every-original-quadratic-field.md).

For the second assertion assume its reverse with a small constant. Thus $S\le c p^2/\log^4(2p)$, already giving integral $J$. Use the exact order $p-1$ for the first row and $(p-1)/2$ for the second. Set $R=\sqrt{D_K}\log^5(2p)$. On the primes $r\in(R/2,R)$ away from $6pS$, $k\asymp R/\log R$. The Hermitian matrix with entries $\sum L_h\lambda_h(r)\overline{\lambda_h(s)}/\|h\|^2$ has $M_1$ on its diagonal in addition to the $rs$ and $r^2$ terms of (3) or (4). Its squared Hilbert–Schmidt error from $M_1 I$ is $O(k^2/R^2+k^2R^2S\log^4(2p)/p^2)=o(k)$. At least $k/2$ distinct systems therefore have genuinely nonzero central value. The two original directed-source proofs apply the same rational, saturated Hecke projection and cusp estimate to these systems at a conjugate of the true first archimedean coefficient. The resulting $1+h(J)\ll p^2\log^2(2p)/R$ contradicts R2065's original $1+h(J)\gg p^2/(\sqrt{D_K}\log^2(2D_K))$. This proves (1). No choice of the sign field at one level has been substituted for the other.
