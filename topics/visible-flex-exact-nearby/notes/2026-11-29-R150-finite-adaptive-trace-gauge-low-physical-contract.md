# R150 finite. Local trace gauge and the full low-frequency physical reflected energy

The [reader](../scripts/fourfold_codazzi_finite_gauged_low_positive_energy.py) tests the genuine positive-side degree96 differential compression on all angular pairs $j\ge n$, at the new cutoffs $1,2,3,5,9,17,25,32,33,41,49,57,64$. The [high65 result](../results/R150-finite-actual-positive-high65-inverse-and-129-coordinate-complement.md) already pays all $j\ge65$ and is not reevaluated. The independently evolving mean lies in the complement at all these cutoffs and has its own [true scalar receiver](../results/R150-finite-actual-positive-mean-sources-and-selected-trace-weight.md).

## Fractional radial trace cancellation

In the actual nonmean normalized sine/cosine chart use $Q=w(r)Q_b$, with $Q_b=\left(\begin{smallmatrix}0&I\\I&bI\end{smallmatrix}\right)$. Set $a=r_*$, $t=r-a$. On the original root collar $w=1$. On each of the original 4650 closed body cells choose one scalar $s_i\in\{0,1/2,1\}$, and define the continuous absolutely continuous weight by
$$
 (\log w)'=s_i T,\qquad T=4\beta\langle U_{\rm bg}^2+K V_{\rm bg}^2\rangle .
$$
Use the true selected coefficients in this definition; the same table of $s_i$ works uniformly for the whole real family $|\delta|\le10^{-8}$. The integral is never reset at an interface. Its lower and upper prefixes bound the true weight, including cell interiors. In the normalized derivative $w^{-1}(Q'+QA+A^*Q)$ this adds $s_iTQ_b$. The true Toeplitz diagonal in the mixed block was $-T$. A fraction of that diagonal now cancels exactly. There is no new derivative of $s_i$ in the first-order energy identity.

Write $b_+$ for a cell supremum and $b'_-$ for a derivative lower. The profiles start from $C t/(C/8+t)$ and multiply it by $1/(1+\lambda t)$ for $(C,\lambda)=(1/64,0),(1/512,16)$ or by $(1-\lambda t)_+^2$ for $(1/64,16),(1/128,4)$. All are continuously differentiable. On the collar $b\le8t$ and $b'\ge8(1-16 h)^2/(1+4096h)^2-256h$ for the compact choices, $h=9\,10^{-6}$; the rational choices obey the derivative lower in the [earlier signed contract](2026-11-29-R150-finite-true-Hankel-positive-energy-contract.md). Both derivatives exceed $7.436$. The [full collar reflection estimate](../results/R150-finite-actual-all-modes-and-independent-mean-root-energy.md) costs at most $3.3524293122$. The collar consequently guarantees $c_u=.415,\ c_v=4.07$ for every $n\ge1$ (the original principal $v$ slope exceeds $91$).

## The ordered primitive and the reflected coefficients without a gap in the modes

Let $U,V,U_1,V_1$ bound the complete background Wiener norms and their angular derivative norms. They come from the repaired centre and both complete original family errors. Set $B_0=U+K_+ V$, $B_1=U_1+K_+ V_1$. For any integer $2\le k\le n$, split the zero-killing primitive after its right input multiplier at $|m|=k$. On $|m|\ge k$ its norm improves by $1/k$. On $1\le|m|<k$ a convolution from the input $|j|\ge n$ must have lag at least $n-k+1$. The Wiener norm of those right-multiplier frequencies is at most $B_1/[4(n-k+1)]$. Orthogonal projections have norm one and Young's inequality thus gives the ordered primitive bound
$$ P_n\le{|\beta|\over2}(U_1+V_1)
 \left({B_0\over k}+{B_1\over4(n-k+1)}\right). $$
One may take the minimum with the full original primitive bound and, if $n\ge33$, with the earlier repaired-centre bound $P_0/(n-32)+\Delta P$. These only act on their specified compression.

For positive output/input indices $k,j\ge n$ let $h=k+j\ge2n$ and $\nu=k-j$. The odd local multiplier is $\ell=-2\beta U_{\rm bg} V_{\rm bg}$. The reflected odd-multiplier block costs
$$ L_h\le \min\left\{L,\ {2|\beta|(U_1V+UV_1)\over 8n}\right\}. $$
Here $L$ bounds the full multiplication supremum, since reflection gives a cross-sign compression of the ordinary Fourier multiplier; the second bound uses the complete Wiener derivative. For the reflected drift, $|\nu|\le h$ and $4h d_h=\beta S_h$, $S=U_{\rm bg}^2+KV_{\rm bg}^2$. Schur's row and column test gives the bound
$$ D_h\le\min\left\{D_1,{2|\beta|(UU_1+K_+VV_1)\over8n}\right\} . $$
The reflected diagonal-reaction difference is $e-a=2\beta(1+U_{\rm bg}^2-KV_{\rm bg}^2)$ and has block bound
$$ E_h\le\min\left\{A+E,{4|\beta|(UU_1+K_+VV_1)\over8n}\right\}. $$
The constant contributes no reflected positive frequency. For $n\ge33$ these three bounds may also use the exact full-family increment fees of the [earlier reflected computation](2026-11-29-R150-finite-true-Hankel-positive-energy-contract.md). The complete even/odd drift formulas and the two signed local diagonal identities are as in that contract and hold for all $k,j\ge1$ without a lower cutoff hypothesis.

Put $P_2=2(1+b_+)P_n$. The two diagonal remainder losses are bounded by
$$ D_u=P_2+2L_h,\qquad D_v=P_2+2K_+ L_h+b_+(2E+D_1)-\min(0,b_+s_iT_-) . $$
The remaining mixed block $C_0$, after keeping the principal $\eta b M$ separate, has norm at most
$$ O=\min\{(1-s_i)|T|+3D_1+E_h,\ A+E+D_1+s_i|T|\}+b_+L+D_h . $$
Indeed the Toeplitz nonzero lag contributes $-3\beta S_\nu$ and its absolute sum is at most $3D_1$. The reflected diagonal reaction supplies $E_h$. The other alternative uses operator multiplication suprema on the nonreflected and reflected local matrices together and then the full nonreflected drift; the reflected drift is still explicitly paid. All constants are outward on the original cell.

## Joint principal and nonprincipal mixed-block square

Fix $M=\operatorname{diag}(4j)_{j\ge n}$, $M_0=4n$. For any $0<r_0<2$, applying Cauchy to the full mixed block gives a charge $r_0\eta\|\sqrt M\,u\|^2$ on $u$. The charge on $v$ is bounded by
$$ {1\over r_0}\left\{\eta b^2\|\sqrt M\,v\|^2+
 \left(2b_+O+{O^2\over\eta_- M_0}\right)\|v\|^2\right\}. $$
To see this, expand $\eta^{-1}\|M^{-1/2}(\eta b M+C_0)v\|^2$ on the trigonometric core. Its cross term is $2b\,\mathrm{Re}\langle v,C_0v\rangle$ whether or not $M$ and $C_0$ commute. If $c=\eta_-(2K_--b_+^2/r_0)>0$, valid simultaneous lower coefficients are
$$ c_u=(2-r_0)\eta_- -D_u/M_0,\qquad
 d=b'_--D_v-(2b_+O+O^2/(\eta_-M_0))/r_0,\quad
 c_v=\inf_{M_j\ge M_0,\ t\in[t_-,t_+]}\frac{d+cM_j}{1+tM_j}\ \text{bounded below as in the earlier contract}. $$
The program chooses a complete pair before taking minima. It tries $s_i=0,1/2,1$ and five $r_0$'s. It stops increasing $s_i$ once the selected pair reaches $c_u\ge.01,c_v\ge.0001$; otherwise it keeps the best simultaneous minimum. A tested weight chooses its own deterministic mask, with the selected values, complete row bounds and order committed by the printed SHA chain. The count and half-open failed radial index intervals are stored for every candidate. Directed 80-bit dyadic rounding is used throughout (40-bit for display).

A positive global pair bounds the true weighted bulk by $w(r)\operatorname{diag}(c_u M,c_v(1+Mt))$. Both $w$ and $1/w$ are bounded by the reported radial prefix enclosures, and the original physical boundary flux estimate holds multiplied by its corresponding positive endpoint weight. For $n\le32$ every now-included mode below 97 has its own prescribed root-even datum and the same finite supported collar lift; its norm proof used only the old full $j\le96$ block. The outer Robin bound on all nonmean modes and height/mean forcing is unchanged as a chart. The existing Fredholm argument for the full mixed boundary operator also applies at every $n\ge1$ because it adds finitely many angular components to the old high block, and the complementary projections into any fixed finite angular band have bounded radial $H^1$ solutions and compact traces as in the [physical Fredholm proof](../results/R150-finite-actual-physical-high-Fredholm-inverse-and-finite-angular-Schur.md). The independent even mean, all remaining true finite angular feedback, internal jumps and seven physical ports retain their separate equations. No success, numerical lower cutoff or inverse of the complementary operator is asserted before execution.
