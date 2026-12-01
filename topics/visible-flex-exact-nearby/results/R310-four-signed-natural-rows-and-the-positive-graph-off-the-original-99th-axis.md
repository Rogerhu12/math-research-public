# The four near-root rows on the original ordinary space and the complete 32-column graph correction

In the original selected linear waist problem, let $F=\{97,98,99,100\}$ be the four **natural** indices. Use the original positive-$i$ multiplier $\bar G$, the sign-preserving density inverse $C^{-1}$, the ordinary projection $P=P_{\ge97}$ immediately after that inverse, and the root map $T_F$ whose two perturbation projections start at **1024**. Write
$$
 Q=P_F\Lambda_+^{-1}T_F^{-1}PC^{-1}A\bar G P.
$$
The finite projection $P_F$ here selects the four natural rows. On the orthogonal complement of the single **original ordinary** $|k|=99$ sign pair, the full operator from the original $L^2$ right to their $H^{-4/3}$ coordinates satisfies $\|Q\|<.004845411$. The graph correction
$\mathcal N\sum_{l=97}^{128}t_{lj}(H_l-C_l)$, composed with this entire right map, has the following strict bounds. Both signs participate in every row.

| Original ordinary input | $\|Q\|$ | Mixed weak root | Joint physical waist | WPL primitive | Each density mean | Unscaled $Iu(0)$ |
|---|---:|---:|---:|---:|---:|---:|
| All $|k|\ge97$ | .354146 | 2.185695 | 34.639912 | 17.112300 | 17.746565 | 23.274229 |
| Original $|k|=99$ | .354113 | 2.185491 | 34.636670 | 17.110698 | 17.744904 | 23.272050 |
| All $|k|\ge97$ except 99 | .004845411 | .029905 | .473942 | .234130 | .242808 | .318438 |
| $|k|\ge106$ | .000411399 | .002540 | .040240 | .019879 | .020616 | .027037 |
| $|k|\ge170$ | .000329322 | .002033 | .032212 | .015913 | .016503 | .021643 |

Here and below the exclusion of 99 applies to its whole original real sign space. If this coordinate is placed in a finite bordered system, its full incoming and outgoing blocks, its scalar readouts, and all couplings to the old finite and infinite coordinates remain present. The four-dimensional natural row and this original coordinate have different definitions.

## The true inverse lift at the four output indices

Use the [ASQ28 primitive identity](R149-supplement-natural-frequency-reception-before-the-waist-readout.md). For $f=I\bar GPu$, $I=\partial_\phi^{-1}P^{(0)}$, one has $IC^{-1}A\bar GPu=ZBf$, $B=1-I\mathcal T_\alpha$. Write $R_s$ for the same-sign part of the mean-projected scalar pullback by $p=\mathcal H\circ(X_-^{\delta_*})^{-1}$. The genuine inverse satisfies $\|P_F(Z-R_s)\|<.000053$ by ASQ28.2. [R252](R252-complete-high-coordinate-action-and-enlarged-physical-gate.md) gives $\|\alpha\|_{A^0}<.839$. The original $T_F^{-1}$ is exactly the identity on these four rows by the two projections in TFA.2. The reflected natural projection contracts each sign pair and $\|\Lambda_+^{-1}\|<10.611$. In the primitive representation the remaining scalar row weight is $w_j=4j(1+16j^2)^{-2/3}$.

Retain the actual [IL trial](R149-supplement-actual-original-inverse-density-lift.md) $\widehat p=K_{48}\circ A_-$, including the real constant of the second lift $A_-$. Write $\widehat R_s$ for its corresponding pullback. The strip error $e=2.211\,10^{-7}$, $\|\widehat p''\|_\infty<.133$ and [ASQ18](R149-supplement-actual-signed-Theta-trial-and-finite-inverse-by-primitive-residual.md) give $\|(p-\widehat p)'\|_\infty\le256e$ and $m=.9749<p',\widehat p'<1.0251=M$ on the circle. For the degree-one inverse lifts $h=p^{-1},\widehat h=\widehat p^{-1}$, the mean-value theorem gives $\|h-\widehat h\|_\infty\le e/m$ and
$$
 \|h'-\widehat h'\|_\infty
 \le(256e+.133e/m)/m^2 .
$$
On a mean-zero test $v$ supported on the four rows, the uncompressed adjoint is $h'(v\circ h)$. On the entire straight chord between the two inverse maps the positive derivative is at least $1/M$, so pullback costs at most $\sqrt M$ on $L^2$. Also $\|v'\|\le400\|v\|$. Multiplying the composition difference by $\|\widehat h'\|_\infty\le1/m$ gives the full bound
$$
 \|P_F(R_s-\widehat R_s)\|\le
 D=\sqrt M\,[(256e+.133e/m)/m^2+400e/m^2]<.000154542 .
$$
The output mean projection contributes zero against this $v$. The two sign compressions are contractions with orthogonal domains and ranges. Thus the statement includes arbitrary input frequencies.

Differentiate $(I\mathcal T_\alpha f)\circ p$, integrate once on the four output rows and change angular variable. This costs at most $\sqrt M\, .839/388$ per unit $f$. Consequently
$$
 \|P_FZBf-P_F\widehat R_sf\|\le E_0\|f\|,\qquad
 E_0=D+.000053(1+.839/4)+\sqrt M\, .839/388 <.002408 .
$$

## The actual Fourier kernel and its opposite sign

Use $K_{jk}=\langle \exp(4i[k\widehat p(x)-jx])\rangle$ on one complete angular period, $97\le j\le100$. The four rows on the other sign are its complex conjugates. The checker evaluates all $1\le k\le256$. It retains all 64 complex Fourier pairs of the second original inverse lift and all 48 original sine and cosine terms of $K_{48}$. Explicitly, at $\theta=4x$ its two successive phase angles are
$$
 y=\theta+4a_0+8\operatorname{Re}\sum_{n=1}^{64}a_n e^{in\theta},
 \qquad z=y+4\sum_{n=1}^{48}(s_n\sin ny+c_n\cos ny).
$$
There are 512 distinct equispaced nodes. The physical strip of width $1/10$ gives $|\widehat p'-1|<.05$ by R252. The sum over both trapezoid alias rays is bounded per entry by
$$
 \frac{2e^{-.4[512-j-1.05k]}}{1-e^{-.4\cdot512}}<10^{-24}.
$$
A positive contour shift gives $|K_{jk}|\le e^{-.4(.95k-j)}$ for $k\ge257$. Summing squares of these entries, the complete tail operator costs less than $10^{-23}$. Indeed $e^{57}>5\cdot10^{24}$ by its positive Taylor sum through degree 130, and $e^{.76}>2$ through degree two. Taking the Hilbert--Schmidt norm of all the computed entries with $1\le k<80$ or $120<k\le256$, and adding the whole tail, gives
$$
 L=\|P_F\widehat R_sP_{\{|k|\notin[80,120]\}}\|<5.4\,10^{-11}
$$
on mean-zero inputs. No multiplier has been commuted through a band projector.

For original $|k|\ge170$, a same-sign $\mathcal T_\alpha$ landing in $80\le|\ell|\le120$ uses only coefficient shifts of magnitude at least 50. For $50\le n\le2048$ use the original DWT estimate $|\alpha_n|\le |v_n|/|\sin(\pi n\rho)|$, both signs, and $\|v'''\|_2<12044$ from R252. Beyond 2048 the complete derivative tail has $L^2$ norm less than .023. Hence
$$
 a_{50}=\|P_{\ge50}\alpha\|_{A^0}
 \le12044\sqrt{2\sum_{n=50}^{2048}\frac{1}{(4n)^6|\sin(\pi n\rho)|^2}}
       +\frac{.023}{4}\sqrt{2/2048}<.045481539.
$$
On the intermediate band the primitive costs $1/320$, and $\|\widehat R_s\|\le1/\sqrt m<1.013$. On its complement the primitive costs $1/4$ and the output costs $L$. Apply $D$ to the full $Bf$ before this split. Thus one may replace $E_0$ by
$$
 E_3=(D+.000053)(1+.839/4)+L\, .839/4+1.013a_{50}/320<.000395052
$$
on the stated high original inputs. This estimate preserves the true small-denominator coefficient and both remote angle tails.

## Signed rows on the full original right

Set $g_k=|\bar G_k|/(4k)$ in the original normalization. On $97\le k<2^{20}$, $g_k<.573$. For the finite frequencies use the sharper whole selected [positive-$i$ divisor](R149-supplement-positive-i-model-primitive-fees-on-all-original-indices.md)
$$
 g_k\le u_k=
 \frac{1}{4k|\sin(\pi k\rho+\arctan(\beta_*/(2k))-\pi/4)|},\quad
 \rho=\frac{5831714953207175+\sqrt5}{21212218271020390}.
$$
The directed evaluation retains $18.478324305027005<\beta_*<18.478338742519616$, using $\sin(h+\arctan b)=(\sin h+b\cos h)/\sqrt{1+b^2}$. This is the original model divisor. No short-terminal Airy shear or later $\Gamma$-dependent model enters this right map.

On each finite original band form the **complex** matrix $M_{jk}=10.611\, (4j)^{-1/3} K_{jk}u_k^+$ where $u_k^+$ is a fixed outward scalar upper. The row factors and the column factors can be widened individually because the true operator then factors through diagonal contractions on its two outside spaces. All unknown model phases stay in the input contractions. Multiplication of the signed kernel by row and column is performed separately. For $H=MM^*$, the positive Hermitian matrix identity and the induced row-sum bound give
$$
 \|M\|\le\min_{r=1,2,4,8,16}\left[\max_i\sum_j |(H^r)_{ij}|\right]^{1/(2r)} .
$$
The calculation takes complex sums before their moduli, keeps all four cross-products and uses the conjugate matrix on the other sign. The implementation rescales $M$ by 100 before this homogeneous operation. On $170\le |k|<2^{20}$ the omitted $k>256$ nominal tail additionally costs at most $10.611\,388^{-1/3}(.573)10^{-23}$. In each row below add $10.611\,388^{-1/3}E\sup g_k$ for the whole true correction. At $|k|\ge2^{20}$ use the [R267](R267-complete-positive-coupled-return-on-the-original-ordinary-input-tail.md) upper $1.278\,10^{-11}$ for the same four rows.

| Original sign-pair domain | Signed nominal upper | Full true $Q$ upper |
|---|---:|---:|
| $99$ | .353192 | .354113 |
| $97{:}105$ except $99$ | .004799140 | .004827914 |
| $106{:}169$ | .000012721 | .000246568 |
| $170\le |k|<2^{20}$ | $10^{-12}$ | .000329322 |

The domains are pairwise orthogonal, so Cauchy--Schwarz combines their **operator norms** in quadrature without any assumption about the output vectors. In [R308](R308-all-32-physical-positive-graph-errors-and-four-natural-right-directions.md), before its final $1.019$ factor, each positive graph operator bound on the four orthonormal natural coordinates is bounded by its printed strict gate divided by $1.019$. This follows from its displayed 32-column estimate and its positive numerical receipt. Compose that already proved operator with $Q$ to obtain the first table. Its signed finite root $c_j^{32}=\sum_{l=97}^{128}t_{lj}C_l-P_{\le192}h_j^G(a)$ is exactly the one in R288. The negative propagation of this entire root, the one original returned-height contribution, and the remaining natural rows retain their separate places. Both genuine positive terminal rows, each characteristic density mean, full WPL read and incoming port keep the definitions used in R288/R308. The later root normalizer with cutoff 97 and a new $\Gamma$-dependent multiplier require their own right-map proof.

## Exact numerical receipt

The [integer checker](../notes/astra-fa7bea82-positive-original-four-signed-rows.js) has separate matrix and price stages. It reads the original 143466-byte terminal-169 gzip, SHA-256 `d2e9f2479dc677694c8e84945ac1787f6a5366446d4fd30eac5b3c3008ecc1ae`, and the 20486-byte post48 gzip, SHA-256 `a44d6a6b2d0bad07d60e323142fd266b8dd91a645afa9d306fe22c8794a84f60`. Their pinned historical commit is `46f127c7153f5393dcd2a00f42d4c1d3662c294d`, with paths in the IL input manifest. The full new complex matrix receipt has 94275 bytes, SHA-256 `bae55d2972a9ff1e49a0da5ae9a28ef7fb114fad0e4a046cb4d1d67f7a0acecf`. The complete 1458-byte gate receipt has SHA-256 `4906081fe55b23bfae877cd41cd6e822b2999f9283d31fb397253d5f4f49e164`.

The exact interval unit is $2^{-176}$. Integer square and higher roots enclose by integer comparisons. Machin's formula with the alternating next-term remainder encloses $\pi$. After nearest-quadrant reduction, each trigonometric argument has absolute value at most $4/5$. The 32 retained sine and cosine recurrence steps each round by less than one unit. Each propagated term error is less than two units since the first successive absolute multiplier is at most $(4/5)^2/2<1/3$ and decreases. The omitted next Taylor term in each series is below one unit. The complex disk radius of 200 units includes both coordinate error sums, and the phase ball and quadrant-reduction error are added in full by the unit-speed exponential. For unit complex factors with disk radii $r,s$, the exact product roundoff is enclosed by $r+s+rs+2$ in the corresponding scaled units (the product term is rescaled). General complex products propagate both center moduli by outward one-norm bounds. No binary floating-point evaluation of trigonometric functions, Gram entries or effective gates enters the checker.
