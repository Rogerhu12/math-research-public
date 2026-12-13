# R3300. An adaptive spatial correction at the terminal knot with a fixed incident interval

The R3288 motion uses a common factor on six new vectors. At the last knot alone a finer spatial trial can use a different fraction without changing the preceding five intervals. An acceptable trial has to fit the existing all-clock prices on the last interval including its interior controls. The fact that the transfer to the two displacement witnesses is available at every permissible fraction follows from R3288.

## Locating and training the added degrees of freedom

Work with the raw terminal graph and the raw label field including both derivative squares and the full normal derivative. On the original level-two meridian spans take the largest direct generalized eigenvalue in absolute value over each span. Form this ranking from both R3264 grids together with a shifted R3204 grid of parameters $(519,247,.691)$. The ranking assigns a point on a meridian breakpoint to the span on its right. Insert the midpoint of the largest 36 spans and also the quarter points of the largest twelve. Each insertion coordinate is stored in binary. Retain every old breakpoint, the full angular space, the seam and all the polar columns. Thus the R3276 coefficient insertion and certified geometry checks apply with a new partition.

For training use the R3276 grid in this new partition and add up to fourteen distinct leading contacts from the meridian ranking. Lift the R3288 vector by insertion and check it on the new partition. Reserve its admissible rescaling for a later segment search. Start from zero. To avoid exhausting the local R3288 curvature allowance in the first steps, suppress all tensor height columns whose clamped cubic supports begin before meridian coordinate $.08$ for the first two Jacobians. In detail, if the first breakpoint at or beyond this coordinate has zero-based index $i$, omit the first $i+2$ compressed meridian rows of height. The first retained row is the full control at $i+3$ and its support begins at that breakpoint. This keeps every Cartesian label coordinate free. Release all height variables in the last two steps. At each of four iterations differentiate the entire quadratic response of R3260 and solve its linear model by the common spectral threshold of R3284. All space points and both eigenvalues contribute to the same threshold. Use a fresh Jacobian at each outer step. Use the R3260 regularization factors $.05,.01,.002,.0005$ in that order in place of its original sequence. For each Jacobian use four groups of 21 internal iterations. The spectral mass per input matrix is the current maximum times $.004,.001,.00025,.0000625$ respectively. The relaxation is $1.46$ and the dual restart factor is $.40$.

Keep the best training vector observed under the R3260 nonlinear step tests. Consider its increment scaled by $1,1/2,1/4,1/8,1/16$ until the unattenuated trial at that radius passes the R3264 and R3228 geometry tests. For each attempted radius include the R3260 search in sixteenths along the segment between the starting vector and the radially permitted candidate. Test the chosen binary data directly. Finally search in sixteenths from the resulting vector to the reserved lifted one and check the selected binary vector afresh. For this step the terminal time hat is restricted to its one incident interval.

## Taking or rejecting the proposed terminal knot

Use all eighths on the segment between the **original** selected R3288 terminal vector and the new one. The original vector uses its own geometry certificate, independently of how closely it is approximated upon insertion. The convex geometry argument of R3276 applies on all layers touched by the last interval. At knot 391 the field stays exactly the same.

For each of the two R3264 grids and a third grid with two interior samples per refined span at phase $.739$, record the direct graph error at the terminal knot, the maximum over all twenty signed matrix controls and the maximum over the five R3204 physical samples. The third grid is separate from the one used in locating knots. On all three grids require no increase of the direct terminal error. On both original grids additionally require that neither price on this last interval exceed the corresponding R3288 whole-clock comparison. Among passing options minimize the largest terminal error and then the sum of the three, breaking ties with the smaller step. This permits an increase on the last interval within the existing budget. Every earlier interval retains its original positions, labels and prices. The small numerical prices here are measured on finite grids.

## Terminal result

The [source](https://github.com/Rogerhu12/math-research-public/commit/78d5f4373ec8917e954ec007df3e8e595967f55b) in [job 151124293452](https://github.com/Rogerhu12/math-research-public/actions/runs/49128026828/job/151124293452) selects **seven eighths** of the new proposal relative to the R3288 vector. At this common fraction, upper roundings in ppb are

Test | Shifted | Partition | New partition, shift $.739$
---|---:|---:|---:
R3288 terminal | .639767 | .696877 | .700381
Updated terminal | .521968 | .531529 | .528274
Updated last interval, controls | .636713 | .693171 | .698936
Updated last interval, direct | .636713 | .693171 | .698936
Full proposal, terminal | .527226 | .535168 | .531838

The separate $(519,247,.691)$ grid used for support selection found a larger R3288 terminal value above $.70581$ on the disk. Its maximum is near $s=7.12413$. On the first two grids the terminal contacts of the seven-eighths proposal are near $s=7.11386$ and $3.40658$ respectively. At full strength the first grid instead has its largest sample at $s=.014378905152811506$.

The first two Jacobians suppress 1,095 height degrees of freedom in fifteen compressed meridian rows. The first accepted update reduces the training maximum from above $.74511$ to below $.507543$ ppb after geometry testing. The limiting geometry root moves from R3288's native row 5, sector 5 to row 165, sector 1. The last two unlocked proposals attain training values below $.368906$ and $.364938$ before geometry testing but no improvement after it. Thus the seven-eighths result relies on the first accepted update. It still does not bound the relative Gram error at untested spatial points.

The new terminal map combines with either the R3284 inserted midpoints or the independent earlier choices of R3296. All six original R3288 intervals except the last retain their former fields, and the final interval is below $.694$ ppb on both original grids. Neither of those earlier whole-clock maxima increases.

Artifact 16682735577 contains `adaptive-393-392.npz` with SHA-256 `7f3c74497b6ac729680b79c62d1e72986034a0e4afe2efa1a9680b29401a35c6` and `adaptive-393-392.json` with SHA-256 `deaa02d64246e6bc23d01e639ae1afa539514ad1d919a8c64bf37083baa6f011`.
