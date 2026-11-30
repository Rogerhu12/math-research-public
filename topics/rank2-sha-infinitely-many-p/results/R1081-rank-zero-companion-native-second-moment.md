# R1081：秩零伴槽保原二阶矩的全部p幂精度

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**本条恒等式已核清，主目标未完成。** 保原E与固定B的完整模符号，P_E#P_B=q c_Ec_B[64]Θ_EΘ_B#；混合整数J≡2D_ED_B aug(Θ_B)S₂(E) modp^b，外因全p单位。双Gauss相位消去，q³恢复真有号整数；有限实正表达式的同余不证明J非零modp^b。

Let $K=\mathbf Q(\sqrt{-7})$, $\delta=\sqrt{-7}$ with positive imaginary part, $B=X_0(49)^{(5)}$, and $E=B^{(2)}=78400v1$. On the physical $B$ use its real period $\Omega$, invariant differential $\omega_B$, original normalized finite characters $\epsilon_B,\epsilon_E$, logarithmic derivatives $f_B=D\log V$ and $f_E=D\log U$, and conductors $F_B=5\delta$, $F_E=8F_B$. Retain all marked points for each respective function. The real period for $E$ is $\Omega/\sqrt2$. Put
$$c_E=\sqrt2F_E,\qquad c_B=2F_B,\qquad NF_E/NF_B=64 .$$
For $h=p^b\mid q-1$ in the same ordinary research and inert auxiliary rays, use the same primitive $B[q]$ point $Z=\Omega/q$, generator $g$, finite quotient $G$ and logarithm $\ell_q(g)=1\bmod h$. For $i=E,B$ let $\Theta_i=\sum_{a\ne0} M_i^+(a/q)[a]$, with fixed positive denominator clearers $D_i$ for the respective rational modular symbols, and let $\mathcal P_i=\sum_{u\ne0} f_i(uZ)[Nu]$. Use the actual primitive characters in both rows.

**The complete group-ring identity.** At every nontrivial $\chi$ of $G$ the original marked computation gives
$$\mathcal P_i(\chi)=c_i\chi(NF_i)^{-1}\tau(\chi)\Theta_i(\chi^{-1}).\tag{C1}$$
For $B$ the same CRT proof as for $E$ applies with the physical periods equal to one another, removing $\sqrt2$ and leaving $2F_B$. In both marked computations $\epsilon_i(-q)=1$ since the inert rational $q$ has $(q/7)=-1$ and the other finite signs are evaluated on its square norm. In the nontrivial components these characters all have conductor $q$. At the trivial character $\operatorname{aug}\Theta_B=(a_q(B)-2)L(B,1)/\Omega=-2L(B,1)/\Omega$ is fixed and nonzero. Excluding the fixed finite set of prime divisors of its numerator and denominator makes it a unit at the research prime. There is no assertion of (C1) for the imprimitive trivial component of $B$. For the original $E$, both $\operatorname{aug}\Theta_E$ and $\operatorname{aug}\mathcal P_E$ are zero exactly. Multiplying (C1) with the opposite-character identity for the other curve, using $\tau(\chi)\tau(\chi^{-1})=q$ at all these even characters, gives the full characteristic-zero group-ring equality
$$\mathcal P_E^\#\,\mathcal P_B = q c_E c_B\, [64]\,\Theta_E\,\Theta_B^\# .\tag{C2}$$
Indeed the two sides agree also at the trivial character, where they both vanish. No imprimitive rank-zero augmentation has been divided away. The common choice of $Z$ cancels from the product even if the marking is simultaneously rescaled.

**The exact original row.** Put $\mathscr B=[64]\Theta_E\Theta_B^\#$ and define the signed rational integer
$$J_{q,h}=D_E D_B\sum_{t=0}^{h-1}t(t-h)\mathscr B_{[g^t]}. \tag{C3}$$
The source for $E$ gives $\Theta_E\in I_G^2$ without any assumption on the unknown usual $\Sha[p^\infty]$. In $\mathbf Z_{(p)}[G]/I_G^3$ the two positive-degree coefficients have modulus $h$; this follows by expanding $(1+X)^h-1$, $X=[g]-1$. Thus the quadratic coefficient of $\mathscr B$ is $\operatorname{aug}(\Theta_B) S_2(E)$ modulo $h$, because the two other factors have constant coefficients $\operatorname{aug}(\Theta_B)$ and $1$. Since $t(t-h)\equiv2\binom t2+t\bmod h$ and $\mathscr B$ has zero first moment, we obtain
$$J_{q,h}\equiv 2D_E D_B\,\operatorname{aug}(\Theta_B)\, S_2(E)\pmod h .\tag{C4}$$
All factors outside $S_2(E)$ here are units for all sufficiently large research primes. This test retains the full $p^b$ precision, including nonunits of valuation smaller than $b$. It uses multiplication by a complete group-ring unit, not an identification of a translated point value of $E$ with a rank-zero value.

**Fixed auxiliary-characteristic evaluation.** Set $e=q-1$, $Q=q^2$, $M=Q-1$, $n_j=je/h$, $m_j=jM/h$, $\chi_j=\omega_q^{n_j}$, $z_j=\chi_j(g)$ for $1\le j<h$. In the common auxiliary Lubin–Tate parameter write $f_i(P(s))=\sum c_{i,m}s^m$ and $G_{i,j}=\sum_{r\ge0} q^r c_{i,m_j+rM}$. The expansions on $B[q]$ give
$$\mathcal P_E(\chi_j^{-1})=(Q-1)s_Z^{m_j}G_{E,j},\qquad
  \mathcal P_B(\chi_j)=(Q-1)s_Z^{M-m_j}G_{B,h-j}.$$
The exponents total $M$ and $s_Z^M=q$. Applying (C2) proves
$$\mathscr B(\chi_j)=(1-Q)^2(G_{E,j}/c_E)(G_{B,h-j}/c_B) .\tag{C5}$$
In particular (C5) does not require a sign choice for a square root, a choice of Gross–Koblitz uniformizer or a relative cyclotomic phase. The two factors $G_{i,j}$ are auxiliary $q$-adic series. No separate complex sign is assigned to those series.

For $i=E,B$ put $a_{i,m}=[z^m]f_i(\exp_B z)$. At positive even $m$ the same primitive expansion and convergent Euler product as (D8) give
$$a_{i,m}=-2(F_i/\Omega)^{m+1}
     L_{(F_i)}(\bar\psi_i^{\,m+1},m+1). \tag{C6}$$
Here the $B$ character at the other tame labels is $\epsilon_B$ alone. The function $f_B/c_B$ is even and rational over $\mathbf Q$: for $G_K$ the action by $\epsilon_B(a)a$ on the marked set preserves its weights, while complex conjugation sends $T_t$ to $T_{-\bar t}$ and negates its logarithmic derivative; dividing by $F_B$ cancels that sign. The analogous rationality of $f_E/c_E$ uses the additional $\sqrt2$ character. In particular $a_{i,m}/c_i$ is rational. For positive $m$ divisible by eight both these ratios are strictly negative in the specified real embedding, since all split conjugate Euler factors pair positively, the real inert factors are positive and the bad factors have been omitted.

Let $A=(-q-(-q)^Q)^{-1}$, $B_1=AQ(-q)^{Q-1}/(-q-(-q)^{2Q-1})$, and for $m=m_j$ put
$$T_{i,j}=\frac1{c_i}\left(a_{i,m}
 +q\big(a_{i,m+M}+mA a_{i,m}\big)
 +q^2\big(a_{i,m+2M}+(m+M)A a_{i,m+M}
          +(mB_1+\tbinom m2 A^2)a_{i,m}\big)\right). \tag{C7}$$
The first three terms of the normalized formal logarithm give $G_{i,j}/c_i\equiv T_{i,j}\bmod q^3$, with every parenthesized coefficient integral after division by the $q$-unit $c_i$. Both $A$ and $B_1$ are positive rational numbers and the three physical indices are positive multiples of eight. Hence $T_{i,j}<0$ as rational numbers. The exact Fourier transform of $W_2(t)=t(t-h)/2$ at a nontrivial $h$th root $z$, normalized by $1/h$, is $(2-z-z^{-1})^{-1}$. Using the zero augmentation of $\mathscr B$ yields
$$J_{q,h}\equiv 2D_ED_B(1-Q)^2
 \sum_{j=1}^{h-1}\frac{T_{E,j}T_{B,h-j}}{2-z_j-z_j^{-1}}
 \pmod {q^3} . \tag{C8}$$
The right side before reduction is a fixed finite expression once the auxiliary prime and the root indexing are chosen. It is positive under every complex embedding of $\mathbf Q(\mu_h)$. At the chosen prime above $q$ it has an integral reduction and is congruent to the rational integer $J_{q,h}$. These two assertions involve different embeddings.

From (C3) and the fixed continued-fraction modular-symbol bounds, $|J_{q,h}|\le C_{E,B} h^2 q^2\log^2(2q)$. For fixed $h$ one may take $q>2 C_{E,B}h^2\log^2(2q)$ in the prescribed inert progression by Dirichlet. The symmetric rational integer representative of the one residue (C8) modulo $q^3$ then equals $J_{q,h}$, with its actual sign. The integer in (C3) need not have the sign of the finite algebraic expression in (C8); its complex spectral formula is a mixed product, unlike the absolute squares in (G3). The original remaining condition is $J_{q,h}\not\equiv0\bmod h$ for a suitable choice at infinitely many research primes. Equations (C2)–(C8) impose no such conclusion from a sign or from the rank-zero augmentation alone.


## Dependencies

Use [the original auxiliary-characteristic proof](R1081-opposite-characteristic-native-second-moment.md) for the common actual Lubin–Tate coordinate, the fixed Taylor normalization and (D8), and [the full sixteen-center computation](R1081-cm7-sixteen-centers.md) for the unchanged rank-zero curve B and its nonzero augmentation. The self-product Green formula cited as (G3) is in [the original fourth Green pairing](R1081-original-fourth-green-pairing.md). This mixed test keeps the full precision of [the integral horizontal theorem](R1081-cm7-integral-horizontal.md); it does not supply a violating value.
