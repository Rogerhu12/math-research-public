# R3353. A quintic field on the left chord

On the R3329 chord put $u=v(1-v)$, $X=(1-v)L+vF$, $c(v)=4.38+.76v$. Use the position
$$
 (X+uA)/\sqrt{1-10^{-9}u c(v)}
$$
on the entire sphere, with $A$ zero on the disk. The full R2698 price on this chord is below 1.3359651 ppb. The same upper bound holds globally by R3361, giving a true decrease greater than $.0640395$ ppb from R3333. This preserves the prescribed positions, the two accurate intervals, the amplitudes, continuity into spatial $C^2$ and reach $>.3307$.

[Run 49217944962](https://github.com/Rogerhu12/math-research-public/actions/runs/49217944962). Use artifact 16721482033. On the W13 shoulder of R3269 take the stored rows in open knot order. Retain all dyadics except for two exact sewing adjustments. With $K$ the stored knot array and indexing from zero, the third component of row 1 is row 2 times $K_1/(K_1+K_2)$. The frequency-one first component in rows 0 and 1 is minus the sum of all higher first-component harmonics of row 1. Thus the marked point is fixed before dilation. The other waist conditions hold exactly and the field vanishes near the disk. The fit combines eight smooth profiles on the radial control rows with the eight lowest modes per component. Use supporting inequalities from both extreme eigenvectors to choose the profile coefficients, then switch to the exact fields above. Only the latter enter the certification.

Use $G(Y)=dY^TdY$, $U=g'$. In the two inner controls of $3B$ in R3329, add
$$
 10^9[G(Y+A)-G(Y)-G(A)],\qquad Y=L,F
$$
in this order, packing all Grams independently. Thus $B$ accounts for the exact first variation at $X$ with displacement $uA$. The remaining term in the numerator is $10^9u^2 G(A)$. Check every one of the 1378 shoulder cells with the same signed test. After interpolation allowances and the $2\cdot10^{-5}$ arithmetic reserve the minimum margin exceeds $6.86\cdot10^{-8}$. After collecting the repeated terms, the absolute Gram weights in each control of $B$ still sum to less than $4\cdot10^9$ and are combined before floating export. The largest cover price for $B$ is $1.335965$ ppb.

Summing absolute local power and Fourier coefficients after differentiation gives Euclidean position, first derivative and Hessian changes below $6.25\cdot10^{-11},2.73\cdot10^{-10},7.0\cdot10^{-8}$ on the unscaled chord after multiplication by $u\le1/4$. For the first derivatives sum the two squares and take a square root. For Hessians use the sum of pure norms plus twice the mixed norm. The missing term costs at most $10^9(2.73\cdot10^{-10}/.22476)^2$ ppb by R3305. On the disk use
$$
 .08(1-v)+.01v+5.14u\le.08+(5.14-.07)^2/(4\cdot5.14)
$$
for the numerator by R3301. Divide both bounds by $1-5.14\cdot10^{-9}/4$.

For a first derivative change $d$ as above the unscaled regular stretch remains above $.2177$. R3157 bounds the normal change by $5d$. Thus the R3301 signed margin remains positive since the loss is at most
$$
 3.02378(80+d)d+1500d+7.0\cdot10^{-8},
$$
using the R3301 tangent and Hessian bounds $40,300$. R3301's support slack persists with the displayed position and normal errors. Finally dilation preserves reach, and its cost below $.124$ at R3301's speed scale preserves marked decrease.

**Comparison on the full motion.** On $X+s u A$, $0\le s\le1$, apply the diagonal factors whose squares interpolate from R3333's $f_i$ to $f=(1-10^{-9}u c(v))^{-1}$, writing $f_{i,s}=(1-s)f_i+sf$. Put $e=2.73\cdot10^{-10}/.22476$. In any $U$-unit direction write $a=dX$, $b=u\,dA$ evaluated there. The actual squared length less the affine interpolation of its two endpoint values is exactly
$$
 s(1-s)\sum_i\big[(f_i-f)((2a_i+b_i)b_i)-f_{i,s} b_i^2\big].
$$
Here $|a|<1.000001$, $|b|\le e$, and $|f_i-f|\le 2\cdot 10^{-9}$. Consequently the absolute interpolation loss in ppb is at most
$$
 s(1-s)\left[2(2.000002+e)e+1.000001\cdot10^9 e^2\right].
$$
For the geometric properties, the same unscaled estimates hold at every fraction. The displayed loss at positive fractions is below $7\cdot10^{-9}s$ ppb. The diagonal maps preserve the reach lower bound and marked decrease as in R3333. Using R3361's original witness and its bound on all unchanged portions proves a strict decrease from R3333 of more than $.0640395s$ ppb for every $s>0$.

ZIP, array and report SHA-256

    85f2a28f72c0c1d13b979966df7ee695dd0bc5cc9eff0f24273e265a5e2fd3fd

    52cae43d6cd87e04f75eb3e23ad6bde4998690c2cb0df245de73d5c49127b433
    4e38fe4ab1d89d755a0aaf28bebf80ecf595c2e41e123689edec37a950afa06c
