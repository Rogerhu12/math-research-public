# R3022. Ten accurate positions and an accurate arc through a whole homotopy of thick motions

Fix $g'$ of R2698. In R2970 omit just the changes at $81/256,.776,.856$. One can first use **any continuous mixing fraction** of R3006 and then make the R2878 replacements with cutoffs evaluated on that mixture. One can also use the R2994 quartic on its entire interval in every member. Throughout $[0,1]$ the resulting motions have reach $>.3307>.1D'_0$ and true spectral error below $517$ ppb, below $183$ ppb for the rational choice. All retain the displacement, embedding, strong spatial $C^2$ continuity and five mesh conclusions of R2798 and R2862. In the quartic version the target holds at all ten retained positive times and throughout $[.697,.703125]$.

**Tube.** All replacements are at shared knots. The R3006 mixture has the same jets there independent of the interpolation fraction. Thus the segment and cutoff proofs of R2998 apply without any time derivative of that fraction. The two missing changes at $.622,133/256$ pass the R2710 tests at $3.02378$ on $1234+815$ cells each, with singular bounds $.20766,.81784$ and margins above $.00000105,.4314$. The R2898 derivative bounds give $p<.000016$. On the same $784+520$ change cells the two Hessian bounds added give $q<.0095$ in each chart. For example on the second disk these are below $.008503,.000933$. In R2830 take $b=.20,h=400$ as in R2998. The change loss is below $.00000116$ before division by $b^2$. With the cutoff allowance this is covered by raising $k$ by $.00010$. The optional arc uses R2994 directly and joins at the exact prescribed positions.

**Metric of the full homotopy.** Before changing the initial sphere the two tangents differ only on pieces 8 and 13. R2826 and R2850 bound their difference in regular frames by $.00002464$ on the shoulder and $.000000296$ on the disk even before undoing its scaling. Thus on $g$-unit directions the difference is below $.00013$ by R2159 and R2506. For rational fraction $s$ the R2742 variance term therefore costs below $17s(1-s)$ ppb when $0<s<1$. From R2874 the mixture costs less than
$$
 350(1-s)+16.2s+17s(1-s)\le350 .
$$
Apply R2878 with this bound, or $16.2$ in the rational case. The optional replacement costs below $.00870$ ppb on its own interval. This proves the assertions with a single metric for all fractions. Outside the indicated accurate times the solver tolerance is still open.

[Run 48976692832 source](https://github.com/Rogerhu12/math-research-public/commit/13ad09e1a6e695cc22d1f8110c056bc0b7c01982) parts 18–21. The R2898 difference reports are [Run 48977239463 source](https://github.com/Rogerhu12/math-research-public/commit/139b61820db3c9cc7c2f5fbd46459da7bfaf90bf) parts 8–9. Four new report SHA-256 in order

```
1887c9ca1753f34542d1df5f496e9c8ff4b3be2535225b8464963d59b1b11126
7e7005abf352b3efa6311fef5417d5913db9135c3f30e7f240cea52ce42120e8
ac716354273720540edf0af9380583f40198cd496948cc3ccec5a650a5158250
ea58b813872f714bf9dc6ac14e4819600894579285a7ad331e6d0fff9cf7d466
```
