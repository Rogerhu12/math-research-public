# R1081：以辅助特征精确恢复原整二阶矩

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**本条结论已核清，主目标未完成。** 真inert-q LT坐标给全部原norm-circle Fourier；固定特0a_m在m<q²无坐标修正，GK定相位及q²首补偿均付。Manin短路径界与一个q²对称整数代表恢复原全S₂ modp^b，不把特征q当p。固定a_m非零/实同号都不推出研究p非整除。

Keep $B,E,F,\delta,f$ from the CM−7 native comparison, put $c=\sqrt2F$ and let $q$ be a sufficiently large inert rational prime of good reduction. Let $D_0$ be a fixed positive integer clearing all denominators of $M_E^+(r)$ at rational $r$. The identity on complex characters already proved holds on the entire even group $H=\mathbf F_q^\times/\{\pm1\}$: every nontrivial even character of conductor dividing $q$ is primitive of conductor $q$, and both augmented sides are zero. In particular, with $\mathcal P=\sum_{h\ne0}f(hZ)[Nh]$, $Z=\Omega/q$, one has
$$ \mathcal P=c[NF]^{-1}\mathcal G_q\Theta_q^\#\quad\text{in }\overline{\mathbf Q}[H]. \tag{D1} $$
Use a fixed embedding of the marked values at an auxiliary place above $q$. Since this is the inert CM prime, the reduction of $B$ over $\mathbf F_q$ has trace zero. Its physical square of Frobenius equals $[-q]$. The formal CM group over $\mathcal O_{K,q}$ is therefore a Lubin–Tate formal module for the prime element $-q$. Use its derivative-one strict isomorphism to the formal module for $-qs+s^{q^2}$. This is integral over $\mathcal O_{K,q}$, commutes with the $\mathcal O_{K,q}$ action, and each $(q^2-1)$st root of unity acts as $s\mapsto us$ on the target (this linear map commutes with $-qs+s^{q^2}$ and has the required derivative). The series $f(P(s))=\sum_{m\ge0}c_m s^m$ is integral away from the fixed bad set since all original marked poles have nonzero prime-to-$q$ order and good reduction. Take the image of the same $Z$ in this formal coordinate. Then $s_Z^{q^2-1}=q$ and $s(hZ)=\omega_{q^2}(h)s_Z$ for nonzero $h\bmod q$. This last equality follows because its Teichmüller lift and any CM representative of $h$ differ by a multiple of $q$, killing $Z$.

For even $2\le k\le q-3$ write $n=q-1-k$ and $\chi=\omega_q^k$. The full two-coordinate multiplicative orthogonality gives
$$ \mathcal P(\chi)=(q^2-1)\sum_{r\ge0} c_{(q+1)n+r(q^2-1)}s_Z^{(q+1)n+r(q^2-1)}. \tag{D2} $$
Let $t=\zeta_q-1$ using exactly the additive phase of $\mathcal G_q$. In $\tau(\chi)=\sum_{a=1}^{q-1}\omega_q(a)^k(1+t)^a$ the coefficient of $t^j$ for $j<n$ is a multiple of $q$: its reduction is the sum of a polynomial in $a$ all of whose monomials have positive degrees below $q-1$. At $j=n$ that sum is $-1/n!$ in $\mathbf F_q$. Since $q$ has $t$-valuation $q-1>n$, we have $\tau(\chi)/t^n\equiv-1/n!$. Write $\overline u=\operatorname{red}(s_Z^{q+1}/t)$. It satisfies $\overline u^{q-1}=-1$, by $q/t^{q-1}\equiv-1$. In particular $\overline u/\overline\delta\in\mathbf F_q^\times$ for inert $q$. Equations (D1) and (D2) give the whole nontrivial even Fourier spectrum
$$ \overline{\Theta_q(\omega_q^{-k})}=c^{-1}(NF)^k n!\,\overline u^{\,n}\,\overline{c_{(q+1)n}}. \tag{D3} $$
The reduction of $\Theta_q$ here uses only the fixed rational denominators; no division by a zero in the residue field was performed, even when the leading Hasse coefficient vanishes.

For $a\in\mathbf F_q^\times$ form the single function
$$ A_q(a)=-\frac{D_0}{c}\sum_{\substack{2\le n\le q-3\\ 2\mid n}} n!\,\overline{c_{(q+1)n}}\left(\frac{\overline\delta}{a\,NF}\right)^n . \tag{D4} $$
All constants in (D4) are reduced at the chosen place. Since the coefficient of $[a]\in H$ is $2M_E^+(a/q)$, Fourier inversion uses $|H|=(q-1)/2$, which is a unit modulo $q$. With zero trivial component $1/(2|H|)=-1$ in $\mathbf F_q$. Substituting (D3) proves
$$A_q(a)\in\mathbf F_q,\qquad A_q(a)\equiv D_0M_E^+(d_q a/q)\pmod q,\qquad d_q=\overline u/\overline\delta\in\mathbf F_q^\times. \tag{D5}$$
Here the cusp numerator is taken modulo $q$, and the fixed marking $Z$ is unchanged throughout (D1)–(D3). Replacing $\overline u$ by $\overline\delta$ in (D4) makes only the common reindexing in (D5).

There is an exact reconstruction, rather than an attempted comparison of the two prime characteristics. The continued fraction of $a/q$ expresses $\{a/q,\infty\}$ as a sum of $O(\log(2q))$ translates of a Manin path. Their periods range through the fixed finite set indexed by $\Gamma_0(N_E)\backslash\mathrm{SL}_2(\mathbf Z)$ (and signs). Thus $|D_0 M_E^+(a/q)|\le C_E\log(2q)<q/2$ for all sufficiently large $q$ and every $a$. Let $\langle\cdot\rangle_q$ be the symmetric integer representative modulo $q$. Then (D5) gives exact equality $\langle A_q(a)\rangle_q=D_0M_E^+(d_q a/q)$ as rational integers. For any large research prime and $p^b\mid q-1$, the zero augmentation and unconditionally zero first moment modulo $p^b$ remove $d_q$ from the quadratic moment. Hence the actual unshifted necessary condition is
$$ \sum_{a\in\mathbf F_q^\times}\binom{\ell_q(a)}2\langle A_q(a)\rangle_q=0\pmod{p^b} \qquad(s_{\rm rat}\ge4). \tag{D6}$$
All the jets of (D4) are those of the single fixed signed physical function at its origin, in the true auxiliary Lubin–Tate coordinate. The symmetric integer lifts in (D6) are essential: reduction modulo $p^b$ of an unspecified lift from characteristic $q$ is not defined. A failure of (D6) for suitable $q,b$ for infinitely many research primes remains to be proved.

## A single characteristic-zero sequence for the entire table

Let $a_m=[z^m]f(\exp_B z)$, where the characteristic-zero parameter is normalized by $\exp_B^*\omega_B=dz$. For the chosen auxiliary coordinate the normalized invariant logarithm $\ell_q(s)$ satisfies $\ell_q(vs)=v\ell_q(s)$ for every $v\in\mu_{q^2-1}$ and has linear coefficient one. Consequently $\ell_q(s)=s+O(s^{q^2})$ over $K_q$, and
$$c_m=[s^m]f(\exp_B(\ell_q(s)))=a_m\quad (0\le m<q^2). \tag{D7}$$
This is an equality in characteristic zero. In particular, all the $a_{(q+1)n}$ of (D2)–(D4) are integral at the chosen auxiliary prime, for every even $2\le n\le q-3$. There is no unknown auxiliary-coordinate correction in these indices.

Take the exact full original divisor convention $T_t=\Omega t/F$, with residue $\epsilon(t)$, as in the marked character identity (8). For even $m\ge2$, expanding each translated Weierstrass kernel gives
$$a_m=-\sum_{t\bmod F}^*\epsilon(t)\sum_{v\in\mathcal O_K}
       (\Omega t/F+\Omega v)^{-m-1}
   =-2(F/\Omega)^{m+1}L_{(F)}(\bar\psi_E^{\,m+1},m+1). \tag{D8}$$
The linear corrections defining the completed Eisenstein kernel have zero coefficient in these degrees. The expansion and regrouping are absolutely convergent. Setting $\gamma=t+Fv$ leaves the actual finite character $\epsilon(\gamma)$, and since $\epsilon$ is real and $m+1$ is odd, $\epsilon(\gamma)/\gamma^{m+1}=\bar\psi_E((\gamma))^{m+1}/N(\gamma)^{m+1}$. The two choices of generator of each ideal give the indicated factor of two. The Euler product with the factors above $F$ omitted converges absolutely to a nonzero value, since its absolute-weight exponent is $(m+1)/2>1$. All the characteristic-zero entries abbreviated by $c_{(q+1)n}$ in (D4) thus come from the same fixed everywhere-nonzero even sequence, with its original finite character. (D8) does not assert that the individual reductions modulo $q$ are nonzero or that their symmetric lifts violate (D6).

## Restriction to the actual horizontal characters

Fix $h=p^b\mid q-1$, put $e=q-1$, $Q=q^2$, $M=Q-1$, take a generator $g$ of $\mathbf F_q^\times$ and let $\ell_q(g)=1\bmod h$. For $1\le j<h$ put $n_j=je/h$, $m_j=jM/h$ and $\chi_j=\omega_q^{n_j}$, so $\chi_j(g)$ has the actual orientation of this generator. Every $n_j$ is even. The inverse Fourier transform on this actual $h$-element quotient, without any other characters, gives the reduction of its integral coefficient at $[d_q a]$:
$$\frac{D_0}{hc}\sum_{j=1}^{h-1}n_j!\ \overline{a_{m_j}}
      \left(\frac{\overline\delta}{a\,NF}\right)^{n_j}
\equiv D_0\sum_{[u]=[d_q a]}M_E^+(u/q)\pmod q .\tag{D9}$$
Here $c=\sqrt2F$, and $d_q$ is exactly the common scalar in (D5). This time the denominator is $h$, since every coefficient of the pushed-forward group ring already sums over its whole coset. The right side has absolute value at most $C_E(q-1)\log(2q)/h$. Hence symmetric lifts yield the entire actual native group ring whenever $h>2C_E\log(2q)$. By Linnik's theorem a prime $q=1\bmod h$ in a selected inert residue class modulo seven can be taken with $q\ll (7h)^L$, so this condition is available for all sufficiently large $h$.

An exact two-digit formula reads the single second moment even for arbitrarily large auxiliary primes. Choose $\eta^{q-1}=-q$ with $\eta\equiv\zeta_q-1\bmod(\zeta_q-1)^2$, and write $\widehat{\delta}=\omega_{q^2}(\bar\delta)$. The quantity $v=s_Z^{q+1}/\eta$ satisfies $v^e=-1$ exactly. Consequently $v/\widehat\delta\in\mu_{q-1}$, with no principal-unit correction at any precision. The Gross–Koblitz formula at a prime field gives $\tau(\chi_j^{-1})=-\eta^{n_j}\Gamma_q(j/h)$ (Gross and Koblitz, *Gauss sums and the $p$-adic $\Gamma$-function*, Ann. Math. 109 (1979), (1.2), (1.5), Theorem 1.7). Then (D1)–(D2) give the exact equality
$$\Theta_q(\chi_j)=\frac{1-Q}{c}
 \left(\frac{v}{\omega_q(NF)}\right)^{n_j}
 \frac{\sum_{r\ge0}q^r c_{m_j+rM}}{\Gamma_q(j/h)} .\tag{D10}$$
All $c_i$ in this series are integral in the auxiliary field. Its exact reduction modulo $q^2$ uses only its first two terms. Write $\ell_Q=(-q-(-q)^Q)^{-1}$. From the formal equation $\ell(-qs+s^Q)=-q\ell(s)$ and Teichmüller linearity one obtains $\ell(s)=s+\ell_Q s^Q+O(s^{2Q-1})$. Thus
$$\sum_{r\ge0}q^r c_{m_j+rM}
\equiv a_{m_j}+q\left(a_{m_j+M}+m_j\ell_Q a_{m_j}\right)\pmod{q^2}.\tag{D11}$$
The parentheses give an integral quantity before the reduction. Neither of its two summands needs to be integral individually. In (D10) replacing $v$ by $\widehat\delta$ translates all group-ring coefficients by a single fixed element of $G$.

Let $W_h(t)=t(t-h)/2$ for $0\le t<h$, extended periodically. This takes integer values since $h$ is odd. It differs from $\binom t2$ by $-(h-1)t/2$, whose weighted sum vanishes modulo $h$ by the true linear row. A common translate of the group-ring coefficients also preserves this quadratic sum modulo $h$, since its zeroth and first rows vanish modulo $h$. Differentiating the finite geometric series twice, for any nontrivial $h$th root $z$ one has $h^{-1}\sum_{t=0}^{h-1}W_h(t)z^t=-z/(1-z)^2$. Therefore set
$$\mathcal B_{q,h}=D_0\sum_{j=1}^{h-1}
 \frac{-\chi_j(g)^{-1}}{(1-\chi_j(g)^{-1})^2}\,
 \Theta_q(\chi_j)\left(\frac{\widehat\delta}{v}\right)^{n_j}.\tag{D12}$$
Equations (D10) and (D11) determine this actual scalar modulo $q^2$ with precisely the $h-1$ original horizontal characters. Each denominator from the finite Fourier kernel is a $q$-unit. In characteristic zero (D12) equals the integer $D_0\sum_{a\ne0}W_h(\ell_q(a))M_E^+(d_q a/q)$ with $d_q$ the reduction of $v/\widehat\delta$. It has absolute value at most $C_Eh^2 q\log(2q)$. For fixed $h$ take $q>2C_E h^2\log(2q)$ in its specified progression by Dirichlet. The symmetric representative of the one residue (D12) modulo $q^2$ then equals that integer. Its reduction modulo $h$ is exactly $D_0$ times (H3). The procedure has changed no conductor, no curve and no weight in the resulting $h$-adic second row. It leaves open whether that last reduction is nonzero for suitable $q,h$ at infinitely many research primes.

For completeness the fixed coefficients in (D11) have a rational normalization and a determinate real sign. In the fixed complex marking $T_t=\Omega t/F$, an arithmetic ideal $(a)$ coprime to the conductor acts on the physical $B[F]$ as $\psi_B((a))=\epsilon_B(a)a$. Hence $\epsilon(\psi_B((a)))=\epsilon_B(a)\epsilon(a)=\chi_8(Na)$, using $\epsilon(-1)=-1$. This is the Galois character of $\sqrt2$ over $K$. Reindexing the original divisor shows that $f/\sqrt2$ is $K$-rational: the sign on its differential determines the sign on its logarithmic derivative since the normalized multiplicative function changes by inversion, up to a constant. Complex conjugation sends $T_t$ to $T_{-\bar t}$ and gives $\epsilon(-\bar t)=-\epsilon(t)$. Thus $f/c$ is $\mathbf Q$-rational. It is even and consequently belongs to $\mathbf Q(x_B)$. All $a_m/c$ are rational.

In (D8) the conjugate ideals at a split prime pair into a positive absolute square of reciprocal Euler factors. At an inert prime the local Hecke value is real and its normalized absolute value is strictly below one. The ramified prime is omitted. Hence the Hecke value in (D8) is positive. The two integers $m_j,m_j+M$ are both divisible by eight because $q$ and $h$ are odd and $8\mid q^2-1$. With $\Omega>0$ and $F=40\sqrt{-7}$ chosen in the upper half-plane, both $a_{m_j}/c$ and $a_{m_j+M}/c$ are strictly negative. Also $\ell_Q=1/(q^Q-q)>0$ in the real embedding, so the two summands of $c_{m_j+M}/c$ have the same real sign. This is a characteristic-zero sign assertion about the explicit physical coefficients prior to the auxiliary reduction and the Gauss phases.


## Sources and prior proved inputs

Original normalization: [R1081](R1081-cm7-inert-rational-modular-symbol-interface.md); the full p-power necessary condition is [R1081 integral horizontal precision](R1081-cm7-integral-horizontal.md). Gross–Koblitz, [Ann. Math. 109 (1979), 569–581](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/gross_koblitz.pdf), formulas (1.2),(1.5) and Theorem 1.7, with their prime denoted here by q and their a=j/h. In particular their Gauss sum has a leading minus sign. The single-moment reconstruction (D12) uses Dirichlet and does not require the least-prime bound mentioned for the optional coefficientwise reconstruction (D9).
