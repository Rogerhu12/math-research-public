# R1081：原四阶Green配对与完整Gauss相位消去

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**本条恒等式已核清，主目标未完成。** 原ΘΘ#的整四阶权给K≡−24D₀²S₂² modp^b；完整正Fourier核和q³的真LT补偿保实际整数。平方会损失精度，实正性不证明研究p非整除。

Keep the physical $E=78400v1$, its original mark $U$ on $B$, the constants $D_0,c=\sqrt2F$, the rational sequence $a_n/c$, and all source and ray hypotheses of (D1)–(D12). Fix $h=p^b$ with $p\ge7$, $h\mid q-1$ and $q$ inert in $\mathbf Q(\sqrt{-7})$. Let $g$ be a primitive residue modulo $q$, with $\ell_q(g)=1\bmod h$, and put $G=\mathbf F_q^\times/(\mathbf F_q^\times)^h$. The coefficient ring for the following integral group-ring statements is $\mathbf Z_{(p)}$. The original first two vanishing rows give $\Theta:=\Theta_q\in I_G^2$. Indeed its augmentation is zero and its first coefficient is zero modulo $h$; the first associated quotient $I_G/I_G^2$ is $\mathbf Z_{(p)}/h$. Define
$$
\mathscr A=\Theta\,\Theta^\#,\qquad
K_{q,h}=-D_0^2\sum_{t=0}^{h-1} t(h-t)\big(t(h-t)+2\big)\ \mathscr A_{[g^t]} .\tag{G1}
$$
All $D_0^2\mathscr A_{[g^t]}$ are rational integers. The expression retains the original two factors on the whole norm quotient. In particular it changes neither the tame mark nor the rational elliptic curve.

**Exact native quadratic coefficient.** In the truncated group ring with $X=[g]-1$ and $X^5=0$, the relation $(1+X)^h-1$ imposes $hX=hX^2=hX^3=hX^4=0$, because $p\ge7$ and $\binom hk\in h\mathbf Z_{(p)}$ for $1\le k\le4$. This follows also by successive multiplication starting with $hX^4=0$. The coefficients up to degree four are the corresponding binomial moments. Writing $\Theta=X^2 B$, the degree-two coefficient is $S_2=\operatorname{aug}(B)\bmod h$, where $S_2=\sum_{a\ne0}\binom{\ell_q(a)}2M_E^+(a/q)\bmod h$. Since $[g]^{-1}-1=-[g]^{-1}X$, the degree-four coefficient of $\mathscr A$ is $S_2^2\bmod h$ and all lower coefficients vanish. Reducing the weight of (G1) gives $-t^4+2t^2\bmod h$. Its binomial leading coefficient is $-24$, and every lower binomial moment vanishes. Thus
$$K_{q,h}\equiv-24D_0^2 S_2^2\pmod h .\tag{G2}$$
This tests a square. With $h=p^b$, a nonzero (G2) suffices for the original nonvanishing at this prime, whereas a nonzero $S_2\bmod h$ with $2v_p(S_2)\ge b$ is invisible in (G2).

**Exact positive kernel.** Set $A(t)=t(h-t)$ on $\mathbf Z/h$, $W_2(t)=-A(t)/2$, and $W_4(t)=-A(t)(A(t)+2)/24$. Use the circular difference $L w(t)=2w(t)-w(t-1)-w(t+1)$. Away from $t=0$, $LA=2$ and $LA^2=12A-2(h^2+1)$. At $t=0$ their boundary corrections are $-2h$ and $4h$ respectively. They cancel in $L W_4$, giving at every residue
$$LW_4=W_2+(h^2-1)/12.$$
At a nontrivial $h$th root $z$, the normalized finite Fourier transform of $W_2$ is $(2-z-z^{-1})^{-1}$ by (D12); that of $W_4$ is $(2-z-z^{-1})^{-2}$. Since $\operatorname{aug}(\Theta)=0$, inversion and real rationality of all the modular symbols in $\Theta$ now give
$$K_{q,h}=24D_0^2\sum_{j=1}^{h-1}
 \frac{\Theta(\chi_j)\Theta(\chi_j^{-1})}{(2-z_j-z_j^{-1})^2}
 =24D_0^2\sum_{j=1}^{h-1}
 \frac{|\Theta(\chi_j)|^2}{(2-z_j-z_j^{-1})^2}\ge0 ,\tag{G3}$$
where $z_j=\chi_j(g)$ and the second equality is at the complex embedding. The scalar is strictly positive precisely when at least one actual nontrivial $h$-character value is nonzero. Strict real positivity alone permits divisibility by $h$.

**Cancellation within each original pair.** Let $e=q-1$, $Q=q^2$, $M=Q-1$, $n_j=je/h$, $m_j=jM/h$, and $G_j=\sum_{r\ge0}q^r c_{m_j+rM}$ in the auxiliary local field. Equation (D10) gives the value at $\chi_j$. In its product with the value at $\chi_{h-j}$ the total exponent of $v/\omega_q(NF)$ is $e$, hence the resulting factor is $-1$ exactly. The two Morita factors have product $-1$: the least positive residue of $j/h$ modulo $q$ is $q-n_j$, which is odd since $n_j$ is even. One can equally use the finite Gauss identity $\tau(\chi)\tau(\chi^{-1})=q$ for these even characters; Gross–Koblitz then gives the same sign. Therefore in the actual auxiliary field
$$\Theta(\chi_j)\Theta(\chi_j^{-1})
  =(1-Q)^2\,(G_j/c)(G_{h-j}/c).\tag{G4}$$
In particular (G4) eliminates both Gauss factors, their phases, the actual choice of $Z$, and the factor from $NF$. If $\Theta$ is translated when changing the primitive $Z$, its self-product is unchanged. Equations (G1)–(G4) do not use a square root of an individual critical value.

**One $q^3$ residue.** To get the complete integer (G1) using only the fixed physical sequence, write $A=(-q-(-q)^Q)^{-1}$ and $B=A\,Q(-q)^{Q-1}/(-q-(-q)^{2Q-1})$. Successive comparison of degrees $Q,2Q-1$ in $\ell(-qs+s^Q)=-q\ell(s)$ gives $\ell(s)=s+A s^Q+B s^{2Q-1}+O(s^{3Q-2})$. The Teichmüller weights exclude every intervening term. For $m=m_j$ define the rational number
$$
T_j=\frac{1}{c}\left(a_m+
 q\big(a_{m+M}+mA a_m\big)+
 q^2\big(a_{m+2M}+(m+M)A a_{m+M}+
       (mB+\tbinom m2 A^2)a_m\big)\right).\tag{G5}
$$
The three bracketed Taylor coefficients are each $q$-integral after division by the fixed $q$-unit $c$; individual summands in a bracket need not be. Then $G_j/c\equiv T_j\pmod {q^3}$. Both $A,B>0$ in the real embedding since $q,Q$ are odd and $Q-1$ is even. The three indices are positive multiples of eight, so every $a_{m+iM}/c$ in (G5) is strictly negative by (D8). This proves $T_j<0$ before reduction. Combining (G3)–(G5) yields
$$K_{q,h}\equiv 24D_0^2(1-Q)^2\sum_{j=1}^{h-1}
       \frac{T_j T_{h-j}}{(2-z_j-z_j^{-1})^2}
       \pmod {q^3}.\tag{G6}$$
Every $z_j\ne1$ has order prime to $q$, so all displayed kernel denominators are $q$-units. The right side belongs to the completion of $\mathbf Q(\mu_h)$ at the chosen split prime above $q$; its residue equals that of a rational integer. By using an arbitrarily large inert $q=1\bmod h$ we can arrange $q>2C_E h^4\log^2(2q)$. In fact (G1) gives $|K_{q,h}|\le C_E h^4 q^2\log^2(2q)$ from the fixed short-symbol bound and convolution. The symmetric integer representative of the single residue (G6) modulo $q^3$ then equals $K_{q,h}$ exactly. The finite expression on the right before reduction is strictly positive at every complex embedding, since every $T_jT_{h-j}>0$ and every kernel weight there is positive. The remaining question is divisibility of the recovered rational integer by the *different* prime power $h$. Neither the positivity nor the absence of a Gauss phase establishes the required nondivisibility.

The phase cancellation in (G4) can also be proved without Gross–Koblitz. In (D1) evaluated at $\chi_j,\chi_j^{-1}$ multiply the two Gauss-sum identities. Their product is $q$, the two norm characters cancel, and in the formal expansion (D2) the total torsion exponent is $M$ with $s_Z^M=q$. The factor $q$ cancels integrally in the exact field equality, leaving $(1-Q)^2 G_jG_{h-j}/c^2$. Thus the square test can be used independently once (D1), the full original torsion orthogonality and the fixed Taylor normalization are known.


## Dependencies

The labels (D1)–(D12) refer to [the original auxiliary-characteristic proof](R1081-opposite-characteristic-native-second-moment.md), including the fixed normalization, original symbol identity and full torsion expansion. The last paragraph proves phase cancellation by the finite Gauss identity alone. The necessary condition for an infinite usual Sha component is [the integral horizontal theorem](R1081-cm7-integral-horizontal.md).
