# R3257. All twenty-six positions at the R3362 exterior bound

In R3249 the full relative Gram price against $g'$ can be reduced from $2.315$ to **below $2.217$ ppb**. Keep the same exterior $L$ of R3362, the twenty-six prescribed positive positions with their accurate neighborhoods, all accurate intervals, both endpoint maps and both R3082 amplitude bounds. The motion is continuous into spatial $C^2$. Its reach is above $.3307>.1D'_0$ under the exterior tests in R3249. The metric conclusion needs no exterior thickness hypothesis. Two optional left attachments are included below, assuming their accurate segments reach the indicated endpoints.

## Direct variance

At $f=s_2\pm2^{-21}$ of R3237 take $F=X_2$. For the two optional ends $k=6,7$ take $F=Q_{18}+\Phi(W_k,Z_k)$ in the notation of R3225, with arrays W and Z from [run 49107574012](https://github.com/Rogerhu12/math-research-public/actions/runs/49107574012), artifact 16678218947. Take $f=.6618785408273957,.659978756742347$ respectively as stored, with end time $f+3\cdot2^{-27}$. ZIP, report and array SHA-256

    04a16a902b49f94cedc699a738f8f07e0ac22b31f15ce6bb35f543c67f90edc2
    9f53f11e469970485e539384845afc717482dca239f014128a07f41470bb17dd
    3507dd6f9a2834f563e6f5f9fcc94ae217b0404f0746d8bde26ad636965b643c

Form $F-L(f)$ by subtracting all coefficients before differentiation. Use piece 13 and evaluate $W$, the degree-eight field of paired differences and the degree-64 field of R3362 at the stored $f$. Form the not-a-knot interpolation matrix for 33 rows by ball elimination, evaluate at 65 cosine nodes and apply the discrete cosine transform. Use the exact Chebyshev argument $1-2(f-a)/(b-a)$ with the stored piece endpoints. The displacement archives are 16666379906 and 16653247474.

Test $g'-m\,d(F-L)^T d(F-L)>0$ as in R3245. The upper bounds in the table use $Q$ of R3245 against $g'$. The last column is the drop per unit time in marked half-distance on the **unscaled** chord traversed forward, from the exact horizontal cosine sums at both ends.

End | Shoulder $m$ | Shoulder $Q$ | Disk $Q$ | Drop rate above
---|---:|---:|---:|---:
$X_2$ left | 347826087 | $2.875$ | $.010$ | $.64968$
$X_2$ right | 333333334 | $3$ | $.010$ | $.69591$
$k=6$ | 250000000 | $4$ | $.5$ | $.30084$
$k=7$ | 181818182 | $5.5$ | $.5$ | $.28829$

For the disk take $m=10^{11}$ in the first two rows and $2\cdot10^9$ in the last two. These tests cover all 1378 shoulder and 909 disk cells. The two signed curvature tests on the complete unscaled chords at $3.02378$ have margins above $.000066,.3754$ respectively by the same two-jet calculation as R3237. For the two pressure ends the differences to $L(f)$ in position, differential and Hessian are below $.000009142,.000222,.008302$. These and R3249's bounds for $X_2$ leave positive support slack by R3245's comparison to $P(f)$ and convexity. For instance the two regular differential bounds $.00800,.00835$ increase by at most $.000222$, so with the R2694 comparison stretches $.22777,.86250$ the normal distance is below $.037$, and $.11476-.000408-(1.987947+2\cdot .3308).037>0$.

[Source](https://github.com/Rogerhu12/math-research-public/commit/78ee6af54176b92d2ee7ca8dcfeccd6994391b4d), [run 49131714206](https://github.com/Rogerhu12/math-research-public/actions/runs/49131714206) part 0 for $X_2$ and [run 49131714229](https://github.com/Rogerhu12/math-research-public/actions/runs/49131714229) for the pressure ends. Report SHA-256 for the first pair then the second pair of rows, shoulder then disk

    da4d09825c9e7556657858c2e1da35f5e0673ffaa9dced369bb5c6b207c98e06
    aae1e05af080ef83549d7eaa571fe0a7312e5dc95236d5c853e796c7ba639b63
    18b5fa3e562d0e62114138baec04ed3f28e246c11f7d7806e1836205a361ab34
    53ef1a1e99e8d3ef08c2f0cde326294800bcb1da79a188b16031a3417d8f677f

## Centers

Use R3245's scaled chord at $X_2$ with $c=1.5$. At $X_1$ use $c=1.30$ since R3245 and R3362 give $Q<(\sqrt{.625}+.820)^2<2.60$. In both cases $E=2.217$ gives $E-.01>c(1+10^{-9}E)$, so the price stays below $E$. The R3245 allowance for each accurate neighborhood decreases. These were the only connections in R3249 priced above $E$.

For $k=6,7$ use $c=2,2.75$ respectively. Against $g'$ the price of $L(f)$ is below $E=.600,.510$ respectively. Indeed for $k=6$ its negative and positive prices are bounded by $.490,.600$ on the shoulder and $.070,.080$ on the disk. For $k=7$ they are bounded by $.490,.510$ and $.080,.080$. Apply R3245's tests separately to $g'\pm \lceil10^{12}/r\rceil(g_L-g')$ with threshold $r$ in thousandths of a ppb. After the $2\cdot10^{-5}$ reserve the minima exceed $.00000181$ on 1125 shoulder and $.000990$ on 749 disk cells.

[Verifier](https://github.com/Rogerhu12/math-research-public/commit/e3b7124e5ab829dc33a5f907b0e5567659ea9379), [run 49132460348](https://github.com/Rogerhu12/math-research-public/actions/runs/49132460348). Cumulative report SHA-256 on both ends in order $7,6$, shoulder then disk

    58894caa7f55889cbc2f3171c39a82117328dea1427327307a45fecdf9e853ef
    9600b5a57beeb290ed348c700f3378c61313e2552b7bfc42dba2f59dd25ae637

If the price at $F$ is below $.01$ ppb, the R3245 scaled chord costs below
$$
 \frac{E+(c-E+.01)^2/(4c)}{1-10^{-9}c/4},
$$
giving below $.849,.971$ ppb respectively.

On every chord in the table the unscaled half-distance is below one. With $v$ the fraction toward $F$, scaling by $(1-c\cdot10^{-9}v(1-v))^{-1/2}$ costs speed below
$$
 \frac{2.75\cdot10^{-9}}{2(3\cdot2^{-27})}(1-2.75\cdot10^{-9}/4)^{-3/2}<.062.
$$
The marked decrease thus remains strict there. The scaling preserves reach and leaves all prescribed maps exactly fixed. Achieving $.01$ ppb throughout $[0,1]$ remains open.
