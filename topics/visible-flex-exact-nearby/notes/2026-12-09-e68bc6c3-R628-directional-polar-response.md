# The nonlinear polar rows of the R628 direction in the complete positive wings

The Gauss Taylor remainder of the actual R618 direction at R607 has \(H^1\)-dual norm **below \(1.563137\,10^{-11}\)**. The two genuine polar rows together cost \(8.828331\,10^{-13}\). Their actions on the two complete, unnormalized physical tests of indices 1 and 3 are below \(1.578908\,10^{-23}\) and \(3.318995\,10^{-24}\). The first figure includes the annular volume and its free normal terms. [Original directional Gauss calculation](2026-12-09-e68bc6c3-R628-complete-directional-gauss-remainder.md).

| Complete polar remainder or response | South | North |
|---|---:|---:|
| Unweighted Fourier absolute sum | \(1.328553\,10^{-13}\) | \(6.879503\,10^{-13}\) |
| Absolute sum with weights \(1.01^j\) | \(6.316723\,10^{-13}\) | \(3.407612\,10^{-12}\) |
| Whole zero-turn solution energy norm | \(1.473122\,10^{-11}\) | \(4.797768\,10^{-10}\) |
| Energy from the cut forcing at \(j\ge1\) | \(2.127388\,10^{-13}\) | \(1.101603\,10^{-12}\) |
| Energy from the cut forcing at \(j\ge97\) | \(2.217680\,10^{-14}\) | \(1.148358\,10^{-13}\) |
| Energy from the cut forcing at \(j\ge355\) | \(1.611377\,10^{-15}\) | \(8.692710\,10^{-15}\) |

The last four rows give the whole solution on the real positive wing, with zero turning height and the indicated forcing at the original cut. Every frequency in the solved field, its mean and the actual natural polar interface enter the estimate. Subsequent coupling through the negative region and the scalar borders belongs to the full matching problem.

**Input spectra.** Set \(s=w\rho|d_A|\). Normalize the oscillatory height and the annular slope by \(s\). The [true cut calculation](r508_physical_material_integral/material_terminal_local_cut_energy.py) gives the following different observations. The unweighted norms are sums of absolute coefficients in physical angle. The slope includes its mean.

| Normalized observation | South | North |
|---|---:|---:|
| \(\|h^\circ\|_1/s\) | \(2.234805\,10^{-9}\) | \(1.320773\,10^{-8}\) |
| \(\|\partial_\theta h\|_1/s\) | \(6.777445\,10^{-8}\) | \(3.510294\,10^{-7}\) |
| \(\|\partial_\theta^2h\|_1/s\) | .00001209820 | .00006517239 |
| \(\|\partial_\theta h\|_{1.01}/s\) | \(1.235159\,10^{-7}\) | \(6.576566\,10^{-7}\) |
| Complete \(1.01\)-weighted slope \(p\) | \(8.754305\,10^{-7}\) | \(4.790494\,10^{-6}\) |
| Mean \(m=|\langle h\rangle|/d_A^2\) | \(1.027694\,10^{-13}\) | \(5.640791\,10^{-13}\) |

These are the \(\mathrm{wholeCandidate.observations}\), \(\mathrm{slope}\) and \(\mathrm{mean}\) in run 48201643895, jobs 147955193853 and 147955193419. The weighted shape \(U=\sum_{j\ge1}1.01^j n(n-u)|h_j|/s,\ n=3j\), is below .000026409930 and .000145159660. In the unweighted Wiener algebra use \(U\le\|h_{\theta\theta}\|_1/s\). R484 permits every positive exponent in the exponential weight, and its proof and the R597 derivative bounds are uniform in that exponent. Taking the exponent down to zero on the same unique cap gives the unweighted calculation. [Two cut observations and normalizations](2026-12-09-e68bc6c3-R618-refined-physical-cut-adjoints.md) · [Original measurements](https://github.com/Rogerhu12/math-research-public/actions/runs/48201643895).

**Shape, mean and northern scale.** Write \(g=|\gamma|\), \(E_1=3g,\ E_2=3g^2,\ E=1+E_1\). The southern value is zero and the northern bound is \(2.289\,10^{-12}\). These majorants enclose \(|e^{\pm2\gamma}-1|\), \(|e^{\pm2\gamma}-1\mp2\gamma|\) and \(|e^{\pm2\gamma}|\), respectively. In either algebra take \(T=.00125,\ M=.500802,\ L(u,v)=.529u+1.002v\). The exact identity \(P_{we^\gamma}(V+h)=e^{2\gamma}P_w(e^{-2\gamma}(V+h))\) gives transformed input bounds \(U_*=EU+E_1T,\ m_*=Em+E_1M\). By the two implicit inversions of R597 (13) and its moving center bound (14), the fixed-scale quadratic price is
\[
 Q_f={1.002\over .998^4}(5.304U_*^2+1.109U_*m_*+1.516m_*^2).
\]
The normalized full slope remainder is therefore at most
\[
 Q_p=1.757E_2+E_1L(U+2gT,m+2gM)+
        E\{L(E_2T+E_1U,E_2M+E_1m)+Q_f\}.
\]
This includes the mean displacement and every mixed shape–scale term. [Complete polar second derivative](../results/R597-complete-nonlinear-polar-rows-at-the-cauchy-matched-root.md).

Let \(h_0,h_1,h_2\) be the normalized sums of the height and its first two angular derivatives in the chosen algebra, with mean removed. In the weighted calculation \(h_0\le U/6,\ h_2\le1.5U\). By the R484 angular derivative and mean rows the complete slope displacement of the cap is bounded by
\[
 p_c=h_1+(.0431/3+.0141/.9997)U+
                (.00027/3+1.001/.9997)m+4.53g+Q_p.
\]
For every slope in the actual polar primitive set \(b=\max(p,p_c)\), \(d=2.12,\ \sigma=\rho d,\ b_p=.085,\ b_a=.000065\). The following three expressions majorize \(\Delta C,\Delta W,\Delta{\cal D}\) for \({\cal D}=-CW^{-3/2}\) on the full slope segment:
\[
 \begin{split}
 c&=3.127E_1+E(\rho/w)d(h_2+b),\\
 k&=2(d^2m+s h_0)+E_1(b_p^2+b_a^2)+
       E[2b_p\sigma b+(\sigma b)^2+2b_a\sigma h_1+(\sigma h_1)^2],\\
 D'&=.110[c(1+2x)+2.127(2x)],\qquad x=k/4.368<.01.
 \end{split}
\]
Here \((1-x)^{-3/2}\le1+2x\). Splitting the center coefficient off the exact integral yields \(\|{\rm Rem}\,{\cal B}\|\le s\{.233Q_p+D'(p_c+p)\}\). Both moving limits of the primitive and its mean are retained. This proves the first two rows of the table. For the free normal terms in the bulk, the ordinary observations at each cut satisfy \(p^2+h_1^2\le U_{\rm old}^2/800\), where \(U_{\rm old}\) is the corresponding numerical input in the original Gauss calculation. The previous sum of squared upper bounds was at least \(U_{\rm old}^2/2\). Multiply its two-cut cost by .05, combine it with the two previous bulk \(L^2\) slots and add the new two-cap trace price. This proves the stated complete Gauss bound.

**Response on the whole positive wing.** Write \(B_0,B_1\) for the ordinary and \(1.01\)-weighted bounds. The \(H^{-1/2}\) norm of the forcing above order \(J-1\) is at most \(\min(B_0,1.01^{-J}B_1)/(1+9J^2)^{1/4}\). For the zero-turn problem \(\|z\|_0^2={\cal E}(z,z)\). The original-cut trace into \(L^2\) costs at most \(\sqrt{12294.741}\) south and \(\sqrt{486367.293}\) north. The mean-free trace into \(H^{1/2}\) costs at most \(\sqrt{8.108405}\) at either end. Testing the actual positive equation with its solution gives the last four table rows. The contribution of both full polar loads to the standard terminal jump at \(J=131072\) is below \(9.116\,10^{-36}\) south and \(2.091\,10^{-36}\) north, using the full two-end norm and the complete positive–negative–positive propagation. [Whole cut trace inequalities](2026-12-08-e68bc6c3-R607-positive-form-weights.md) · [Forced shooting columns](2026-12-08-e68bc6c3-R607-complete-forced-shooting-ports.md).

The two unnormalized physical tests have southern/northern \(H^{1/2}\) trace pairs bounded by \((1.478312,2.009601)10^{-11}\) and \((.3451635,.4157894)10^{-11}\). Pair these with the two corresponding unweighted polar rows to obtain the stated individual actions. The original test archive is 16168443757 from run 48061783684. [Material tests and their original normalization](2026-12-08-e68bc6c3-R607-two-complete-material-wave-sources.md) · [Exact rational calculation](2026-12-09-e68bc6c3-R628-directional-polar-response.mjs).

## The complete remainder on the two original physical tests

Pair each of the 4,119 original cell coefficients with the measured local norms of \(q_\tau,q_\theta,q\) for the same physical test. In the scalar term stack the gradient and value coordinates. If \(f_i\ge0,\ 0\le x_i\le c_i\) and \(\sum x_i^2\le E^2\), every \(s_i\ge0\) gives \(\sum f_ix_i\le E\|s\|_2+\sum(f_i-s_i)_+c_i\). Here \(E=1.080154\,10^{-8}\), the \(c_i\) come from the true R628 point bounds times the square root of the cell length, and the two metric slots use their own clock envelopes. For the Cartan calculation pair all three second coefficients with their corresponding physical test norms. Include the two normal terms of each representation before taking the smaller bound, then add the two polar rows.

| Full unnormalized test | Scalar and gradient in the divergence calculation | Metric | Both free normals | Complete Gauss remainder |
|---|---:|---:|---:|---:|
| \(q_1\) | \(1.859385\,10^{-11}\) | \(7.976361\,10^{-16}\) | \(6.664155\,10^{-24}\) | \(1.859465\,10^{-11}\) |
| \(q_3\) | \(1.802685\,10^{-11}\) | \(8.505643\,10^{-16}\) | \(1.540182\,10^{-24}\) | \(1.802771\,10^{-11}\) |

The respective material \(H^1\) norms exceed 8.03818554 and 7.82275949. The complete unit-test actions are therefore below \(2.313290\,10^{-12}\) and \(2.304520\,10^{-12}\). This measurement concerns the two stated tests. The dominant fee comes from the scalar volume variation. The pre-existing source on these unit tests had size bounds \(2.596036\,10^{-18},2.607755\,10^{-18}\), so these second-order enclosures leave a substantial gap to a verified Newton step.

Run 48250759159, job 148120270641, verified the original material energy member with SHA256 `68ea1b5d3d0b2afe0563ef2177f71d1d58f509f12a0ddc684b0fde71d3b6d868` and the complete directional coefficient archive. It produced artifact 16257669457, ZIP SHA256 `53fe70b5b4c5a5728a55054705056ed46f44236e503cad8f53728dbf968f1db3`. Its actual pull at 2026-12-09 07:17:40.215241362 UTC read both unchanged instruction files at commit `3094be62e894f1ebc59b0fc9f7bbcdd406fe469b`. [Complete physical pairing](r508_physical_material_integral/r628_two_complete_taylor_actions.py) · [Run](https://github.com/Rogerhu12/math-research-public/actions/runs/48250759159).
