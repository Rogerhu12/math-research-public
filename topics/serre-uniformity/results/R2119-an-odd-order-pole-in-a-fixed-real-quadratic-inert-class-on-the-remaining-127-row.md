# An odd-order pole in a fixed real quadratic inert class on the remaining 127 row

**状态：已证明。** 会话 Astra-serre-272e3495-20261206。冻结源 blob `dc804dee3d4a01ad58af8794de6c81463040f040`；root、global、kummer 全文复核，并独立重算全部有理二次剩余符号。结论使用原二除点的 Frobenius 置换，不使用任选的拟造迹。


Let $E/\mathbf Q$ be non-CM, $J=A/B$ in lowest terms with $B>0$, and use the seven-field theorem of [the finite-ray calculation](../results/R2119-eliminating-the-two-small-local-tests-for-an-original-unmarked-cm-comparison.md). Under its hypotheses $U(J)=1$, $V(J)\mid d$, $p>37$ and actual discriminant $-d\in\{-7,-8,-11,-19,-43,-67,-163\}$, the full unmarked CM comparison holds provided $B$ is a square. More generally the same conclusion holds whenever both
$$
              \left(\frac{231985}{B}\right)=+1,\qquad
              \left(\frac{331585}{B}\right)=+1.                        \tag{1}
$$
Here the symbols are quadratic Dirichlet characters, defined by the positive squarefree fundamental discriminants
$$
          D_1=5\cdot13\cdot43\cdot83=231985,\qquad
          D_2=5\cdot17\cdot47\cdot83=331585.
$$
If a denominator is not coprime to one of these discriminants, its zero character value does not assert (1); in the remaining $127$ row all the characters are necessarily nonzero.

More precisely, suppose the comparison fails. From the finite-ray theorem the only remaining actual prime is $p=127$ with $k=\mathbf Q(\sqrt{-163})$, and its actual quartic discrepancy has square the restriction of the rational real character of $f=6,326$ or $489$. Its attained depth is one. For $f=6,489$ the character of $D_1$ at $B$ is $-1$. For $f=326$ the character of $D_2$ at $B$ is $-1$. Thus at least one true pole has odd order and is inert in this specified real quadratic field. Every pole order is divisible by $127$. The other conclusion of the finite-ray theorem supplies a pole whose order has $127$-adic valuation exactly one; these two existence statements may select different poles. When all odd-order poles split in both fixed fields, poles of every even order and of either splitting type may still occur freely in (1).

## 1. The actual two-division sign at six rational probes

Set $\delta=[J-1728]$ in $\mathbf Q^\times/\mathbf Q^{\times2}$. The identity $J-1728=c_6^2/\Delta$ identifies this class with the sign of the actual permutation action on the three nonzero points of $E[2]$. Since $V\mid163$, all odd prime factors of $\operatorname{num}(J-1728)=A-1728B$ with odd exponent lie in $\{3,163\}$. It follows that
$$
             \delta=e B \quad\bmod\mathbf Q^{\times2},\qquad
             e\in\langle-1,2,3,163\rangle.                            \tag{2}
$$
We work on the only unresolved row of the finite-ray theorem. None of the six primes $5,13,17,43,47,83$ can be a pole: they are smaller than $2\cdot127-1$. They are prime to $6d$. At each, $E$ has a good quadratic twist, since potentially good geometric inertia has order at most two when $U=1$ and $V\mid163$. Precisely, tune a scalar inertia sign to a local quadratic character, extending it on a Frobenius section of the finite-inertia quotient, and apply Néron–Ogg–Shafarevich. Quadratic twisting preserves $E[2]$. Thus $\delta$ is unramified and the actual two-division Frobenius sign is $(\delta/q)$ at every probe. Both $\delta$ and $eB$ admit local unit representatives there.

At $q=5,13,17$, $k$ is inert. Every exterior element on $E[127]$ has trace zero and Hasse forces the actual good-twist trace to be zero. Because $q=1\bmod4$, the order $q+1$ of that fibre has exact two-adic valuation one. The fibre has exactly one nonzero rational two-torsion point and its Frobenius on $E[2]$ is a transposition. Thus
$$
                          (\delta/5)=(\delta/13)=(\delta/17)=-1 .
$$

The other three primes split in $k$ and are $3\bmod4$. Their principal generators are $(t+\sqrt{-163})/2$ with $t=-3,-5,-13$ at $43,47,83$, respectively. If $(f/q)=1$, the actual finite angle is a sign, and its good-twist trace is $\pm t\bmod127$. If $(f/q)=-1$, the angle has square $-1$, so the trace squared is $163\bmod127$ and the trace is $\pm6\bmod127$. All these traces lie strictly between $-127/2$ and $127/2$ by Hasse. Consequently the congruences give the displayed integer values up to sign. In the first case the trace is odd, so Frobenius on $E[2]$ has order three and positive sign. In the second the order of the fibre is $q+1\mp6=2\bmod4$, forcing a transposition. In particular at these three primes one has the exact sign identity
$$
                             (\delta/q)=(f/q).                          \tag{3}
$$
This uses the finite angle of the original $E[127]$; the local existence of an unspecified split-prime trace in the Hasse interval does not suffice. For clarity the full table of rational residue symbols is
$$
\begin{array}{c|rrrr|rrr}
 q&-1&2&3&163&6&326&489\\ \hline
 5 &+&-&-&-&+&+&+\\
13 &+&-&+&-&-&+&-\\
17 &+&+&-&-&-&-&+\\
43 &-&-&-&-&+&+&+\\
47 &-&+&+&-&+&-&-\\
83 &-&-&+&-&-&+&-
\end{array} .
$$
Each entry is the Legendre symbol of its column modulo the row prime. The first three primes being inert and the last three split follow from the $-1$ and $163$ columns.

## 2. Multiplication of the simultaneous rational signs

If $f=6$ or $489$, multiply the four conditions at $5,13,43,83$. The signs of $\delta$ are $-,-,+,-$ respectively. Each of the four columns $-1,2,3,163$ has product $+1$ over these same rows, so by (2) the product for $B$ is $-1$. If $f=326$ use the rows $5,17,47,83$ instead; the signs there are $-,-,-,+$, and again all four columns for $e$ have product $+1$. By quadratic reciprocity the product of the four symbols $(B/q)$ is $(D_1/B)$ or $(D_2/B)$: each product of primes is $1\bmod4$, and $B$ is odd. Every factor of $B$ coprime to $D_i$ at even exponent contributes $+1$. Multiplicativity at the odd exponent factors proves the asserted inert pole. This argument avoids a choice of the unknown original two-division sign or the sign of $J-1728$.

The conclusion for a square denominator also follows directly from the same six local signs. The first three rows of the table acting on $e\in\langle-1,2,3,163\rangle$ leave only $\pm163$ when all three values are negative. At $43$ the trace is odd and $(163/43)=-1$, eliminating $+163$. In the $-163$ row, all three split primes have positive sign for this class. The traces at $83$ for $f=6,489$, and at $47$ for $f=326$, force negative signs, which is impossible.

In particular take $v_3J=0$ and $V=1$. Every possible actual quadratic quotient is then $k=\mathbf Q(\sqrt{-2})$. Indeed [the odd ramification inclusion](../results/R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md) forces no odd rational ramification: $J-1728$ is a three-adic unit, and the other odd positive odd valuations are absent. The only imaginary quadratic fields unramified outside two are $\mathbf Q(i),\mathbf Q(\sqrt{-2})$. [The good ordinary three-adic unit test](../results/R20-exact-quotient-field-and-small-unit-tests.md) requires three to split and thus singles out the latter. If also $U=1$, the exact CM comparison now follows for **every** exceptional prime above $37$ without any prior specification of its field, even when $B$ is nonsquare, by the $d=8$ row of the finite-ray theorem. For integral $J$ the comparison theorem excludes any such prime. This last specialization uses the six completely eliminated fields of the finite-ray theorem directly.


## 核验与剩余情形

root 用模幂重算六行七列全部 Legendre 值，并核两组选定行对 $-1,2,3,163$ 四列的乘积均为 $+1$。保留实际 Frobenius 的奇偶信息后，两组对相应原 $\delta$ 的乘积为 $-1$，所以未知平方类 $e$ 确实消去而留下分母的负字符。各探针在原 $127$ 层都不是极点；局部良约化二扭不改变 $E[2]$。余项的两个极点存在量词分别为奇数阶且对固定域惰性，以及阶数的 $127$ 赋值等于一，不能合并成同一个极点。所强制的极点仍可任大，且任大非平方分母可以满足所需负字符，本结论未排除整个 $127$ 余项。最后的 $v_3J=0,V=1,U=1$ 推论覆盖所有可能原商域，是已核奇分歧支撑和三进单位条件与新有限角色定理的直接合取。
