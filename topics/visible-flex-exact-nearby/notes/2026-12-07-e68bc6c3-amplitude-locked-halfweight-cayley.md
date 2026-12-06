# A finite weighted bound in the actual two-legged Wronskian normalization

Take the R518 matching row before its first exponential change and use $u=3x$, $D_j=j$. Fix one real Hardy half $j\ge J\ge200$. Write $S_f=D^{-1/2}P M_f P D^{-1/2}$ and $R h(u)=h(u+\omega)$. The price of an error $E$ is $|E|_X=\|D^{1/2}ED^{1/2}\|_{2\to2}$. In particular $|S_f|_X\le\|f\|_\infty$ and $|E_1 E_2|_X\le |E_1|_X |E_2|_X/J$. These are exactly the two weights used on the complete caps. All modes inside the original first and higher wave variations are retained by R518. The separate off-diagonal blocks from $j<J$ remain part of a full Schur calculation.

Let $q=-U_-/2$, $p(u)=q(-u-\omega)$, $a=(q+p)/3$ and $B=\bar q/3=\pi b$. R518 gives the signed compressed matching row
$$I-iS_q/3+(I+i S_p/3)R+E.$$
Here $E$ contains all raw errors before this change of row, including the two physical cap errors in the same normalization. The calculations below do not require any derivatives of $q$ or $p$.

### Elimination of the constant and the unshifted part

Write $A=S_{q-\bar q}/3$, $B_1=S_{p-\bar q}/3$. Both have price at most $s=\|q-\bar q\|_\infty/3$. Let
$$L=(I-iB D^{-1})^{-1},\qquad C=(I+iB D^{-1})L,\qquad G=(I-iLA)^{-1}.$$
If $s<J$, the action of $GL$ on an $X$-priced error costs at most $1/(1-s/J)$. This follows by the ordinary Neumann series on each sandwiched term and $\|L\|\le1$. Left multiply the full row by $GL$. The unshifted part becomes the identity. With $A+B_1=S_{a-2B}$, the remaining factor before $R$ is exactly
$$C+iGL(B_1+AC).$$
Consequently its difference from $C+iS_{a-2B}$ has price
$$e_0\le[(s+|B|)\|a-2B\|_\infty+2s |B|]/(J-s).$$
Indeed $GL-I=G(L-I+iLA)$ acts on an $X$-term at cost at most $(s+|B|)/(J-s)$ and $\|C-I\|\le 2|B|/J$. The diagonal part already has unit modulus. Since $C_j=e^{2i\arctan(B/j)}$, integration of $|1-(1+t^2)^{-1}|\le t^2$ gives
$$|C-e^{2iBD^{-1}}|_X\le 2|B|^3/(3J^2).$$
This cancellation removes the order $J^{-1}$ constant-phase Taylor error in a one-sided expansion.

### Three-mode gauge on both halfweights

Take the [same exactly specified gauge](2026-12-07-e68bc6c3-amplitude-locked-subprincipal-gauge.md) $g_3$ and put $d_3=g_3-g_3\circ R$, $a_3=2B+d_3$. Conjugate by $U=e^{iS_{g_3}}$ with its inverse at the left. Put $t=2\|g_3\|_\infty/J$ and $V=e^t$. Conjugating an $X$-term costs at most $V$. More explicitly, $U^{-1}RU R^{-1}$ has first variation $-iS_{d_3}$; its remaining price is at most $(V-1)\|d_3\|_\infty$. Differentiate $e^{-i z S_{g_3}}e^{i z S_{g_3\circ R}}$ in $z$ and subtract that variation under the integral. The same integration, or the two series, gives
$$|U^{-1}((C-I)+iS_{a-2B})RUR^{-1}-(C-I)-iS_{a-2B}|_X
\le(V-1)(2|B|+\|a-2B\|_\infty).$$
The final row is $I+e^{2iBD^{-1}}R$ up to an error of price at most
$$\|a-a_3\|_\infty+Ve_0+2|B|^3/(3J^2)
 +(V-1)(\|d_3\|_\infty+2|B|+\|a-2B\|_\infty)
 + V\,|E|_X/(1-s/J).$$
Every factor used for the high-block row and trace changes is invertible on each of the two half-order spaces by the same estimates; extend it by the identity on the chosen complementary modes when recording the transformed off-diagonal blocks. The actual mean is carried exactly through both changes. In this ordering the unused nonconstant first phase costs only its supremum.

The [rational calculator](2026-12-07-e68bc6c3-amplitude-locked-halfweight-cayley.py) uses the [middle comparison polynomial](2026-12-07-e68bc6c3-amplitude-locked-midpoint-phase.md) and the actual R515 interval for $b$. It prices $q_3$ with rational Taylor bounds at $j\pi\alpha$ and the real $g_3$ already fixed. The supplied budgets $\|q-q_3\|_\infty\le.2$, $\|a-a_3\|_\infty\le.1$ are inputs. They require the true middle density. The independent wave, polar and Schur estimates also remain necessary.

At $J=200$ the [executed short price](2026-12-07-e68bc6c3-amplitude-locked-halfweight-cayley-receipt.json) gives the chosen slow fluctuation $<.7458509386$, $s<.3152836462$, and the known additive gauge cost $<.0193994634$. The original raw two-halfweight error is multiplied by $<1.0036891804$. Thus the two stated supremum budgets leave the strict allowance $|E|_X<.4911824759$ against R515's $.6123940$ high signed gap. This is a condition on the complete raw error at this particular cutoff.
