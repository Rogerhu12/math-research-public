# R3533. Two shoulders and the remaining high cells of six others

In the R3485 motion the R3362 exterior on shoulders 8 and 21 costs below $.565$ and $.532$ ppb respectively. The cells directly recomputed by R3461 on the six indicated shoulders cost below $.548$ ppb. This tightens the estimates for the very same fields.

**Error allowances.** Use the [R3349 reports](https://github.com/Rogerhu12/math-research-public/actions/runs/49210687996) on 8 and 21 and the [R3461 reports](https://github.com/Rogerhu12/math-research-public/actions/runs/49252923600). In order the bounds for native, correcting and clock masses are $(1.79,.00070,30)$, $(1.897,.00080,8)$ and $(1.897,.00080,8)$. Each has at most 45 correcting columns and spectral and preconditioner bounds $.008,4.67$. For 8 there are 44 columns with absolute clock sum below $29.583$. For 21 there are 27 with sum below $7.44$.

Write $L,C,T$ for the three respective bounds. By R3465 an entry of the raw tangent has error less than
$$
 [162 L+6704(.008)+T(3(45+6+132)C+7(.251)10)]2^{-53}+3\cdot10^{-15}.
$$
On 8 this is below $1.012\cdot10^{-13}$ and on the others below $5.93\cdot10^{-14}$. For raw Frobenius norms use $\sqrt6(L+.008+TC)<4.46,4.69$ respectively. Hence R3429 gives transformed errors below $1.263\cdot10^{-12},8\cdot10^{-13}$. Indeed for entry error $e$ and norm bound $R$ use
$$
 4.67\sqrt6e+R(2\cdot10^{-14})+6(2^{-53})R(4.67).
$$
Both transformed operators have norm below $1.01$ by the measured reference defects below $.01342$ and differences below $10^{-8}$. The R3429 truncation term stays below $1.5\cdot10^{-13}$ even with $R=4.69$ by its displayed mixed and quadratic tail formula. Thus multiplying each transformed error by $4(1.01)$ and adding $2.5\cdot10^{-13}$ for truncation and short arithmetic gives grid allowances $.0054,.0038$ ppb respectively. Restore $.00015$ after spatial interpolation.

**Piece 8.** Work per cell with the R3349 temporal factor $1.155$ including R3179's rational correction and the same denominator $D=1-1.32(k+2\cdot10^{-7})>.9822$. For $m<.375$ ppb use the reported columns 11 through 13 starting from zero, bounded by $.45575,.44656,.45575$. Substituting these and $.375$ into the four R3227 combinations gives $A'<.449$. Thus R3529 gives the price in ppb below
$$
 1.155\left(\frac{(.449+1.563(.0054))/.954+.00015}{.9822}+.000201\right)+.000201<.565.
$$
For $m\ge.375$ the first R3349 estimate would exceed $.606244$ because $1.155(1.32)(.375+.025)>.606244$. Thus the second governed. Put $r=.948/.954$. Its old numerator $(A'+1.563(.025))/.948+.002$ becomes $r$ times that numerator minus
$$
 c=1.563(.025-.0054)/.954+.002r-.00015 .
$$
Since $0<D\le1$ the new full price is below
$$
 r(.606244)+(1-r)(2.155)(.000201)-1.155c<.565 .
$$

**Other shoulders.** On 21 all four measured maxima are below $.42435$. Thus use the first display of the piece 8 calculation with $.449,.0054$ replaced by $.42435,.0038$ to get below $.532$. On the directly recomputed cells of R3461 one may use the first estimate to obtain
$$
 1.036\left(\frac{1.32(.389+.0038)+.00015}{.9822}+.000201\right)+.000201<.548.
$$
These conclusions allow $10^{-7}$ ppb for final arithmetic and do not improve the skipped cells by themselves.

On every R3203 disk the R3305 mixed correction is zero since the B replacement is identically zero. Thus the price is below $1.00004(.49)+.073<.564$ by R3317. On R3227 disks except 9, 21 and the terminal replacement the bound is $1.00004(.437)+.073+.032<.543$. The central replacement has its own tests.
