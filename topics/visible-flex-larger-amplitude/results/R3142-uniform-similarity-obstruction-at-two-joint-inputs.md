# R3142. Two material directions require a correction throughout both joint motions

**Two fixed inputs.** Use the original rational B movie $Y$ of R3006. Let $G$ be the induced initial metric of either R2958 or R3002. At every time separately, in the same material labels, even after an arbitrary similarity, the maximum relative spectral error of $Y(t)$ against $G$ is above $316.05$ ppb. Thus R3062 and R3118 already save more than $135.85,119.65$ ppb respectively against any such use of B at any time. Moreover, if $cQY(t)+v+Z$ costs at most $.01$ ppb with $c>0$, $Q$ orthogonal and $v$ constant, then
$$
 \sup_{G(u,u)=1}|dZ(u)|>1.58\cdot10^{-7}.
$$
There is no bound on higher derivatives in this assertion. For a relabeling $Z$ must include the change of the actual map due to that relabeling.

**Witnesses.** Use the following two shoulder labels, with binary64 literals as in R3071. At the first use tangent $(-1,b)$ and at the second $(1,b)$. The prices are signed values of $10^9(g_B/G-1)$ on those tangents to within $.000002$ ppb.

Label $(x,q)$ | Input | $b$ | Price
---|---|---:|---:
$(1.292097777777778,.09343314151267203)$ | R2958 | $-.024788119840839114$ | 337.058449
same | R3002 | $-.024769505853601867$ | 337.032526
$(1.2962247619047618,.539172099181094)$ | R2958 | $-.07323523614517542$ | −327.509544
same | R3002 | $-.07326010334813964$ | −327.476485

Use [Run 49064990902 source](https://github.com/Rogerhu12/math-research-public/commit/bba2df77702a8d178f8f27a43d989e0313e85fd3), part 0, states 16621457459 and 16626363682. Add their two initial fields w and W to the exact R2530 position. At each stated label take the finite Fourier sums and derivatives as in R3071 with radial scale $2^{-44}$ and 640-bit balls. Only the proposed binary direction is used from the eigenvalue search. The final directional ratio passes the absolute $10^{-9}$ ppb conversion check. Report SHA-256 `8d0e301abe87bea1a9e241c640a51f71cd25f948dd92d9f634694362c3576d90`.

For every $t$, R2874 puts the two squared speeds for $G$-normalized directions above $B=1+320.832\cdot10^{-9}$ and below $A=1-311.276\cdot10^{-9}$, respectively. The optimal two-value relative price is therefore greater than $(B-A)/(B+A)>316.05\cdot10^{-9}$ as in R3078. With an additional differential of norm $z$ and $\epsilon=10^{-11}$ the triangle inequalities instead require
$$
 c\sqrt B<\sqrt{1+\epsilon}+z,\qquad
 c\sqrt A>\sqrt{1-\epsilon}-z.
$$
Eliminating $c$ gives the strict derivative bound. These tests concern just the two labels. They do not constrain arbitrary changes of the positions away from them.
