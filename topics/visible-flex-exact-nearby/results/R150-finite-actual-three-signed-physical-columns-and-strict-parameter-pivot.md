# R150 finite. The three actual physical ASQ25 columns have a small joint error and a nonzero signed strict-parameter projection

**Proved.** Keep all six 96-coordinate dyadic centres of [ASQ25 run 46259882161/1, job 141336904866](../notes/2026-11-29-R150-ASQ25-complete-actual-reception-and-full-errors.md), actual 29654 bytes, SHA256 ab9d54edec1aab65e9688c8811ba70ba4f87fbc5862734fdc309d0cfd89ee6b5. Write $C,D:\mathbb R^3\to\mathbb R^{96}$ for its true $\Theta x$ and recovered $T^{-1}\Theta x$, respectively, and $\widehat C,\widehat D$ for those signed centres in the original orthonormal physical coordinates. In the original column order (zero-root negative Newton, zero-root negative parameter defect, original strict parameter), all simultaneous real inputs obey
$$ \|C-\widehat C\|_{2\to2}<.000153534,\qquad
   \|D-\widehat D\|_{2\to2}<.000298970 .                         \tag{1} $$
Both strict columns have a definite projection along their own measured signed centres:
$$ \langle\widehat C_3/\|\widehat C_3\|, C_3\rangle>.00142558,\qquad
   \langle\widehat D_3/\|\widehat D_3\|, D_3\rangle>.00128068. \tag{2} $$
Each remains positive after adding *either sign* of each of the first two actual columns once. Each of the two original independent characteristic mean rows, in the same three-column source units, has Euclidean operator norm $<.000037836$ about zero.

The [actual negative-row source integral](R150-finite-actual-negative-rows-and-two-high-waist-forcings.md), run 46255208926/1, uses the original full repaired source, all high output, actual root $H^{1/3}$ fees, strict raw propagation and independent means. It gives $\|h_f(0)\|_2<4.171202\,10^{-8}$ and actual true first-column norms $<1.902068\,10^{-8}$ (direct), $<1.906239\,10^{-8}$ (recovered), $<2.840589\,10^{-8}$ (each mean). The [ASQ22 proof](R149-supplement-small-true-Theta-reception-of-the-negative-parameter-defect.md) independently bounds $\|h_\nu(0)\|_2<3.65\,10^{-5}$ for the same second column, both coordinate norms $<1.67\,10^{-5}$ and both means $<2.5\,10^{-5}$. Its source is the genuine $F_\nu(Q_b,\nu_*)+A_b Z-Z_r$, with the compact parameter term and both radial windows. These actual-solution bounds at zero centre do not assert that the old wide ASQ23 trial errors had small recorded values. The third column remains the original separately measured strict primitive/density response.

For reproducibility the complete terminal record contains each centre as 768 bytes of little-endian binary64. Their exact squared norms are dyadic: parse each signed entry as $m\,2^p$, accumulate the integer squares at a common minimum doubled exponent, then compare *squares* with the following rational endpoints. The admitted complete centres give
$$
\begin{array}{c|ccc}
 &1&2&3\\\hline
 \|\widehat C_i\|&<1.0835675\,10^{-13}&<2.0371477\,10^{-12}&(.00157821,.0015782142)\\
 \|\widehat D_i\|&<1.0849205\,10^{-13}&<2.0396661\,10^{-12}&(.00157919,.0015791919).
\end{array}
$$
This only reads the exact saved dyadics and leaves both old signed grids, inversions and all source integrals untouched. The triangle inequality now bounds the simultaneous column errors about the *unchanged* centres by
$$
\begin{aligned}
 r_C&=(1.902079\,10^{-8},\, .000016700003,\, .000152623),\\
 r_D&=(1.906250\,10^{-8},\, .000016700003,\, .000298503).
\end{aligned}
$$
The first two entries add the just-bounded physical column and the corresponding saved centre norm. The third entries are the original actual full joint radii. For a real signed input $t$, the two errors cost at most $\sum r_i|t_i|$ and hence at most $\|r\|_2\|t\|_2$. Squaring the displayed decimals proves (1). Earlier signed cross-Gram budgets may still be intersected with these bounds on any given $t$. For the two mean rows use the true zero-centred bounds for columns 1,2 and the actual strict intervals $\pm2.84\,10^{-5}$ for column 3; their squared sum is below $.000037836^2$. Each mean has its own signed row.

Finally pair the third column with its own normalized centre. The error changes this projection by at most the authentic third-column radius. The two lower endpoints above give (2). Including both other columns each with coefficient of magnitude at most one reduces the two strict lowers by less than $1.67\,10^{-5}+1.907\,10^{-8}$. Thus the signed lower remains $>.0014088$ in the direct coordinate and $>.0012639$ in the recovered one. This is a true scalar pivot on these three specified physical source columns. The independent positive homogeneous root correction and the full genuine finite/high waist Schur are additional terms in the overall parameter equation.
