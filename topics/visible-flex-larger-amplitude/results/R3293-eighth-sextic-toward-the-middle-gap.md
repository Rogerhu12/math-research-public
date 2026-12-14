# R3293. An eighth sextic toward the middle gap

Write $b=.6599787790940888$ as in R3269 and
$$
 f=.6597413423315386,\qquad h=f+3\cdot2^{-27}=.6597413646832804
$$
with binary64 input. Keep R3289 outside $[f,b]$. The accurate interval now starts at $h$ and the waist half-distance decreases strictly from above $.92652729944$ at $h$ to below $.85011949$ at $.776$. This change preserves the R2698 metric, the two amplitude bounds, all prescribed maps and their accurate neighborhoods, the $2.217$ ppb full estimate, continuity into spatial $C^2$ and reach $>.3307>.1D'_0$. At $.776$ the map is still the common $X_a$ of R3289. Thus on $[h,t_2]$ of the combined motion the sphere price stays below $.01$ ppb and the marked half-distance decreases strictly by more than $.92652729944-.83785091>.08867$. There are still gaps to full time accuracy.

Let $F_b$ be R3269's left position after both corrections. They leave this endpoint fixed. On $[h,b]$ use
$$
 F_b+\sum_{j=1}^6 x^j\Phi(W_{0,j-1},Z_{0,j-1}),\qquad x=(b-t)/(b-h)
$$
in R3269's three-position basis. The new terms use row 0 of arrays W,Z, taken exactly, in artifact 16687638152 of [run 49136499756](https://github.com/Rogerhu12/math-research-public/actions/runs/49136499756). To form the tangent, prescribe the previous secant mark and clip the two limiting residual eigenvalues. Reuse the weighted linearized solve for the higher powers, subtracting all lower-order products at each step. Keep one eighth of the trial step. The two held prices on 3385607 labels are below $.009873,.009804$ ppb. ZIP, report and array SHA-256

    f6597afe6dc8ffb9898e744cc14c3c0fcb536bbbaaad3e54d788f8f5663d9070
    56b388691103be548ceaef95f3685770b9dd4453b8ea96c711f3b22da6925f38
    de7e05fae735e584ff712f70680db14ecdc8a90906e89eb6017d8c7631eaa4ab

[Full sextic check](https://github.com/Rogerhu12/math-research-public/actions/runs/49173309231). The Bernstein coefficient $k$ of $x^j$ is $\binom{k}{j}/\binom{6}{j}$. Apply R3269's Gram and curvature tests including both reserves on 1278 shoulder and 834 disk cells. For Gram margin, regular stretch and signed curvature margin the lower bounds are $.000001579,.21747,.00003883$ on the shoulder and $.00002010,.70740,.37725$ on the disk. The six Bernstein coefficients of the half-distance derivative with respect to $x$ lie in $(.00015862613120,.00015862613122)$.

For support split in halves. With $g=.491455078125+(.49462127685546875-.491455078125)x$ evaluated at each half's midpoint, compare to R2151 at the binary64 rounding of $.697+(.622-.697)g$, using stored endpoints. The differences in position and regular differential are below $.000260,.001436$ on the shoulder and $.000113,.002661$ on the disk by the absolute sums on the restricted Bernstein controls. R3157 gives normal distances below $.0064$, leaving R2694 support slack above $.11476-.000260-.0064(1.987947+2\cdot.3308)>.097$.

[Attachment](https://github.com/Rogerhu12/math-research-public/actions/runs/49173309131). Use R3257's tests with the actual piece 13 exterior $L(f)$ against $F(h)$. On 1378 shoulder and 909 disk cells the variance bounds are $5.7,.01$ ppb, and the plus and minus Gram tests for $L(f)$ use thresholds $.500,.520$ on the shoulder and $.080,.080$ on the disk. All margins exceed $9.65\cdot10^{-7}$ after the reserve. Both signed curvature tests on the unscaled chord give stretches and margins above $.21759,.00016855$ and $.81765,.37845$. Changes between chord endpoints in position and regular differential are below $.00000948,.000230$. By R3257's comparison to $P(f)$ the unscaled chord has positive support slack. Dilation preserves reach.

On $[f,h]$ use that scaled chord with $c=2.85$ and constant progression. R3257's price is below
$$
 \frac{.520+(2.85-.520+.01)^2/(4\cdot2.85)}{1-2.85\cdot10^{-9}/4}<1.001\ {\rm ppb}.
$$
The unscaled speed of decrease exceeds $.28677$ and the dilation costs less than $.064$ by R3257's derivative estimate. The marked decrease holds even over the new connection.

Report SHA-256 for the sextic and attachment, shoulder before disk

    06920a0db2e0cefadf6d767f9eb7e7a8a5c7f018f674dde25665c685241b28fb
    dec541ec502f697c6aa15c48e0b261f6742d848568516af763e927b061e0f721
    b3b6ca37c9f2774b6878c49e6d48c73fbaa7c2421844229dfef23113e01d93de
    1a28a9155cadc37edae38780ee3d4f255ef9bb53dec64ea20f145abb88550c60
