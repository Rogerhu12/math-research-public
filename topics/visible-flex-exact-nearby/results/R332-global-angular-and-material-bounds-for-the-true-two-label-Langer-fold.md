# R332. Global angular and material bounds for the true two-label Langer fold

On all 3073 negative selected overlay cells, including the actual moving root, put $\rho=r_*-r,\ b=\eta\sqrt{-K},\ \dot f=(\partial_\rho+d\partial_\phi)f=-Df$. Use the original WUA.4 root labels and their real lifts $X=(\Phi_++\Phi_-)/2,\ \omega=(\Phi_--\Phi_+)/2,\ T=-(3\omega/2)^{2/3}$. The complete one-sided ratio bounds below apply on $\rho>0$ with the actual analytic root limits where appropriate.

| Whole real selected quantity | Strict upper |
|---|---:|
| Each $p_\sigma=\partial_\phi\Phi_\sigma$ and $p_\sigma^{-1}$ | 1.044600 |
| $\|\partial_\phi^j p_\sigma\|_\infty,\ j=1,2,3,4$ | .260672, 1.804097, 14.887616, 146.564184 |
| $\|\partial_\phi^j\omega/\omega\|_\infty,\ j=1,2,3$ | .284442, 2.132152, 20.011828 |
| $-T/\rho,\ \rho/(-T)$ | 5.471466, .627815 |
| $\|\partial_\phi^j T/T\|_\infty,\ j=1,2,3$ | .189628, 1.439414, 13.752352 |
| $|DT|,\ |D(T_\phi)|,\ |D\log G|,\ |G|$ | 5.768600, .629369, 45.585563, 2.402021 |
| $\|\partial_\phi^j a_0\|_\infty,\ j=0,1,2$ | 2.629409, 1.557985, 12.593455 |
| $\|\partial_\phi^j b_0^{\mathrm{amp}}/(-T)\|_\infty,\ j=0,1,2$ | .951608, 7.505988, 75.318241 |
| $|Da_0|,\ |Db_0^{\mathrm{amp}}|$ | 102.392814, 50.302260 |

These are the true leading coefficients in the old physical angle, including the complete repaired geometry and its independent mean. In particular both angular corrections are kept in the material identities
$$
 x=X_\phi,\qquad \dot\omega=b x,\qquad \dot X=b\omega_\phi,\qquad
 \dot x=b\omega_{\phi\phi}-d_\phi x .
 \tag{1}
$$
For the true wave characteristic, the differentiated label equation gives positive comparison majors $P_j\ge\|\partial_\phi^j p_\sigma\|_\infty$ with growth $(j+1)d_1P_j+\sum_{\ell=2}^{j+1}{j+1\choose\ell}d_\ell P_{j+1-\ell}$, where $d_l$ is a cell upper for $\|\partial_\phi^l d\|_\infty$. Use $P_0=e^{\int d_1}$ also for the reciprocal slope; all $P_j,\ j>0$ start at zero. Each cell's exponential times the former upper plus the full length times its nonnegative inhomogeneity is taken before using that majorant at the next angular order.

Let $J(\rho)=\int_0^\rho b(s)\,ds$. Along each common $d$-characteristic, $J/P_0\le\omega\le JP_0$. After $m$ angular derivatives of (1), the source is $b\partial_\phi^m x-\sum_{\ell=1}^{m}{m\choose\ell}(\partial_\phi^\ell d)\partial_\phi^{m-\ell+1}\omega$.
As $J,P_j$ are nondecreasing and the true initial angular derivatives of $\omega$ vanish, $|\partial_\phi^m\omega|\le J W_m$, where
$$
 W_m=e^{m\int d_1}\left(P_m+\sum_{\ell=2}^m {m\choose\ell}
                      (\int d_\ell)W_{m-\ell+1}\right).
$$
Hence $L_m=P_0W_m$ bounds the complete derivative ratio for $\omega$. For $T$ use respectively $2L_1/3,\ 2L_2/3+2L_1^2/9,\ 2L_3/3+2L_1L_2/3+8L_1^3/27$.

## Cancellation of the root singularity

Write $k=-K/\rho,\ A=\eta\sqrt{k},\ a=A x,\ B=3\omega/(2\rho^{3/2})$. Along the common material characteristic there are exact identities
$$
 B(\rho)=\tfrac32\int_0^1 t^{1/2}a(t\rho)\,dt,\qquad -T=\rho B^{2/3}.
$$
The preceding-path minimum of $A$ divided by $P_0$, and its maximum multiplied by $P_0$, bound $B$ from below and above. On each original open piece
$|\dot a|\le |A'|P_0+A(d_1P_0+bJW_2)$. Since $a$ is continuous through each genuine seam, its one-sided bound controls the actual difference $a(\rho)-a(t\rho)$. The normalized $t^{1/2}$-average of $1-t$ is $2/5$, whence
$$
 |1-a/B|/\rho\le (2/5)\sup_{[0,\rho]}|\dot a|/\inf B<145.986056 .
$$
Now $(\log(-T))^{\displaystyle\cdot}=a/(\rho B)$ whereas $(\log q^2)^{\displaystyle\cdot}=1/\rho+\dot k/k$. Their signed difference in the genuine WUA.9 $G=(K'_*/\eta_*)^{1/6}(-T/q^2)^{1/4}E_G$ has exactly the preceding finite bound plus $|\dot k|/k$, before division by four. The logarithmic rate of $E_G$ is bounded by $2|\beta|\,|\Pi(u^2+Kv^2)|$; its value uses the exponential of the corresponding integrated positive upper. Also $\dot T=-aB^{-1/3},\ \dot T_\phi=\partial_\phi\dot T-d_\phi T_\phi$, with $|B_\phi|/B\le L_1$.

Finally WUA.9–11 gives $a_0=G(x^2+\omega_\phi^2)$, $b_0^{\rm amp}=-2i\epsilon G xT_\phi$, since $\omega_\phi=-\sqrt{-T}\,T_\phi$. Use $|G_\phi|/G\le L_1/6,\ |G_{\phi\phi}|/G\le L_2/6+5L_1^2/36$, the finite Leibniz rule, (1), and $\dot\omega_\phi=b x_\phi-d_\phi\omega_\phi$. These bound the displayed spatial and material derivatives for both actual physical signs.

## Directed physical inputs

On all 3073 cells use R316's original cubic, repair and intrinsic inputs. The fixed compact perturbation keeps all metric terms in SJ.13–24. On the full path to the true root, $k=\int_0^1K'(r_*-t\rho)\,dt$ gives the preceding maximum of $|K'|$ as upper and, on its R230 window, $k>59.1035$. On cells away from the bracket also use the direct enclosed $-K$ divided by the enclosing positive distances. Use $|k_r|\le\sup|K''|/2$ and, where the minimum distance is positive, $(k_{\max}+|K'|)/\rho_{\min}$. The full corrected $m=\Pi v$, its true one-sided derivative and all $u,v$ angular moments through order four enter the $A,d_l$ estimates. For $d_5$ use four derivatives of $u^2+Kv^2$; the constant of $d_1$ is removed before taking its actual finite Fourier majorant. The entire uncertain first-cell length is admitted. For the scalar normalization use R316's $K'_*\le60.897,\ \eta_*\ge1.253528$.

The directed source **astra-fa7bea82-physical-uniform-fold.py** has 4825 bytes, SHA256 **3b293bb7d9bb863c465a208dfe434e01b0287ef07796be34166602d70086b8c7**. Under the original-owner launcher in R316 and its 320-bit Haswell environment, its arguments are the R323 source **2a5fa7d0d560587287d3ac52575f4fc419eb5ddfe58184b18adc0b4a55ade20d**, the public repository and the admitted waist-input directory. It verifies the original 7721-row and 7728-partition input identities, and the stated complete negative coverage. The complete 1211-byte stdout has SHA256 **e36b36bb6b0022ac0c0cd46befaa442712dcc930a9fb9d966f09122efa6525eb**. The calculation uses the new global real fold inequalities. The second material ordinary source, the full physical read and the coupled endpoints require further estimates.
