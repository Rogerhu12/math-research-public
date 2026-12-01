# R237. The complete high output of the signed finite waist lift after eliminating 97–128

**Proved for the R200 trial, at its actual selected physical waist.** Use its whole degree-192 state on the 96 original root-even and 32 original stable columns, with the actual shared root and zero prescribed incoming for all $j>128$. Let $W=\left(\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\right)$ be its signed 128-row raw primitive centre and $S=A-BD^{-1}C$. For an original low input $x$ take the complete signed root lift $(x,-D^{-1}Cx)$. Its raw odd primitive modes $97{:}128$ vanish exactly and its raw low waist equals $Sx$. The following are strict operator upper bounds. The second column of bounds uses the prescribed low raw primitive $f=Sx$, so $x=S^{-1}f$.

| Actual trial output after that same lift | per unit $\|x\|_2$ | per unit $\|f\|_2$ |
|---|---:|---:|
| Unscaled raw waist primitive, all $j\ge129$ | $4.69\,10^{-18}$ | $4.34\,10^{-15}$ |
| Raw odd state, all $j\ge129$ | $2.871\,10^{-15}$ | $2.625\,10^{-12}$ |
| Raw even state, all $j\ge129$ | $3.802\,10^{-15}$ | $3.179\,10^{-12}$ |
| Independent raw even mean | $2.36\,10^{-14}$ | $6.90\,10^{-11}$ |
| Each physical characteristic density mean, absolute value | $1.608\,10^{-14}$ | $4.699\,10^{-11}$ |

The high signed rows of the trial extend through 192. Higher raw modes of this trial are identically zero. Each physical characteristic density mean is the integral of $n_g(u\pm qv)/\sqrt{2q}$. Since $u$ is odd, $q=\sqrt{-K(0)}$ and $n_g=a(0)^2/m(0)^2$ are radial, these are exactly the two opposite signed multiples $\pm n_g\sqrt{q/2}\,\Pi v$. ASQ22's same-member estimate $n_g\sqrt{q/2}<.681$ gives the stated bounds from the independent raw mean. No equation requiring those means to vanish is imposed here.

This reads the signed composition of the actual two response legs. The individual products $\|O_{97:128}\|\|D^{-1}C\|$, with $O$ the raw high primitive observation, allow about $.0044$. They do not measure this composite. No frequency preservation of a physical PDE solution is assumed.

## Rational certification of the two compositions

All inputs are the complete R200 signed 385-by-128 waist state with SHA256 95ee3fd1759f9334cd97a2e1e3145c91eb4626085f7a1334cca5be58f4ced4ac. Interpret every binary64 value as an exact dyadic. Form each raw primitive row with the true signed $-1/(4j)$; the raw state and independent mean use their original rows. Choose an approximate $X_0$ to $K=D^{-1}C$, then add one dyadic correction for the complete **exact rational** defect $C-DX_0$. Let $X$ denote the resulting exact rational approximation. With $d=.000018044897$ and $s=.00013580074699$ from R200,
$$
 \|X-K\|\le r=\|C-DX\|_F/d<10^{-27}.
$$
An upward dyadic root is used for every Frobenius norm. All numerical solves choose trials only.

For each of the first four rows of the table write $U=[L,H]$ for its complete real observation. Its exact lifted response is $Q=L-HK$ and on the solved low output the map is $QS^{-1}$. Set $Q_0=L-HX$ and $S_0=A-BX$. Then $\|Q-Q_0\|\le\|H\|_F r$. For a dyadic candidate $T$ of $Q_0S_0^{-1}$ one has the identity
$$
 Q-TS=Q_0-TS_0+(TB-H)(K-X).
$$
Thus
$$
 \|QS^{-1}-T\|\le
  \bigl(\|Q_0-TS_0\|_F+\|TB-H\|_F r\bigr)/s .
$$
The checker proves each displayed bound $c$ by positive definiteness of $(c-e)^2I-V^*V$, where $V$ is the relevant $Q_0$ or $T$ and $e$ is its entire preceding certified upper. It checks $c-e>0$. Its exact dyadic congruence is positive by strict symmetric positive diagonal dominance, as in the original R200 arithmetic. This retains $H X$ and $T B$ in their true order through all 32 auxiliary inputs. Multiplying the finite stable-input coordinates by their actual positive diagonal to return to the original $s_j$ gives the same lifted physical states when that diagonal's inverse is used for the solved input.

## Consumption in the complete original waist normalization

Set $b_{\rm waist}=n_g/\sqrt{2q}$ and let $E_0$ inject 96 ordinary raw cosine modes. On a unit raw low target $f$, the complete unscaled trial primitive is $E_0 f+e$ with $e$ supported in original raw $129{:}192$ and $\|e\|<4.34\,10^{-15}$. Keep the actual nonbanded physical transform $V=b_{\rm waist}\mathcal B^{-1}U_{\mathcal H}^{-1}$ in the original order. The transformed trial is $VE_0 f+Ve$. From RAW96, [R154](R154-five-actual-negative-root-columns-and-elimination.md), and ASQ22, $\|\mathcal B^{-1}\|<1.334$, $\mathcal H'>.983$, and $b_{\rm waist}<.73524954$. Changing variables in the density push gives $\|U_{\mathcal H}^{-1}\|\le1/\sqrt{.983}$. Thus $\|V\|<.990$, and the norm of the **complete** transformed difference is below $4.297\,10^{-15}$ per unit $f$ (or $4.644\,10^{-18}$ per unit $x$ relative to $VE_0 Sx$). The same estimate applies after the actual high projection $P_H$. The principal term $P_H VE_0 f$ remains in the high matching row and can be nonzero even though $E_0 f$ is raw low. This certifies the cost of this trial's raw high leakage through the entire normalization. Any strong output norm, and the true differential response and its remaining radial and infinite feedback, require their proper estimates.

The [exact checker](../notes/astra-fa7bea82-waist-signed-lift.py), SHA256 b910491f707e1052ba0d2591fa778d9eecb54abbf07e13e88cee4b159d0ae070, consumes the original signed terminal selected by the [input checker](../notes/astra-fa7bea82-waist-restore-inputs.py) from R200 run 46383399073/1, job 141727666083. The host ran Python 3.12.14, NumPy 2.3.5, with \texttt{OPENBLAS_NUM_THREADS=1} and arguments \texttt{--repo REPO --work WORK}. The 2957-byte canonical exact audit has SHA256 68313e600eda2bfa2c11a435e74e1a72965c3a27b23cbb2bac65454314527c5b. The scientific R200 trial was not regenerated.

Sources: [R200 signed centre](../results/R200-complete-192-mode-mixed-trial-and-physical-Schur-centre.md), [RAW96 complete normalized waist identity](../results/R150-finite-actual-raw-odd-waist-coordinates-on-the-original-high-graph.md), [ASQ22 full density change and physical means](../results/R149-supplement-small-true-Theta-reception-of-the-negative-parameter-defect.md).
