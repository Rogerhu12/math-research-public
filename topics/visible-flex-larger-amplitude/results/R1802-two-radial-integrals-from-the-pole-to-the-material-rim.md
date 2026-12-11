# R1802. From a height residual to all three metric entries by development from the physical pole

For the [R1759](R1759-an-affine-balanced-thick-pair-and-its-exact-moving-equatorial-belt.md) metrics this gives an integral estimate and a direct numerical development from the polar side to the material cut $y=2$. The analysis uses a fixed height and a fixed metric, with **no angular mean subtraction**. The numerical candidates are north-side pieces and have not been glued to a waist.

## A twofold radial integral

Let $y$ increase toward the pole, $q$ be periodic, $g$ be the full target and $z$ an actual height. Suppose the horizontal metric $m=g-dz^2$ is positive definite on the regular annulus. Put
$$
 W=1-|dz|_g^2,\qquad \mathcal R=\det_g(\nabla_g^2 z)-K_g W,\qquad
 a=-\sqrt{m_{yy}},\quad b=m_{yq}/a,\quad h=\sqrt{m_{qq}-b^2}.
$$
The prescribed horizontal coframe in complex notation has rows
$$
 U=a e^{i\gamma},\qquad V=(b+ih)e^{i\gamma}.
$$
Define $\omega_y=(b_y-a_q)/h$, $\omega_q=(h_y+b\omega_y)/a$. These are exactly the real and imaginary closure equations $\partial_yV=\partial_q U$ written as $\gamma_i=\omega_i$. Develop only $\gamma_y=\omega_y$ from the pole with prescribed limiting direction. Develop the horizontal position $H$ by $H_y=U$ from the prescribed pole position. Assume the integrals and the indicated angular differentiation converge and the two defects $\gamma_q-\omega_q,H_q-V$ tend to zero there. For example these hold on a smooth end with a regular limiting horizontal linear map and decaying angle derivatives of the coframe corrections, as below.

The full map $P=(H,z)$ satisfies
$$
 \|g^{-1/2}(dP^\top dP-g)g^{-1/2}\|_{\rm op}\le 2\eta+\eta^2,
$$
$$
 \eta(y,q)=\sqrt{g^{qq}(y,q)}
 \int_y^\infty |a(v,q)|\int_v^\infty
 \frac{|\mathcal R(w,q)|\sqrt{\det g(w,q)}}{W(w,q)^{3/2}}\,dw\,dv.            \tag{1}
$$
For the proof, take the graph of $z$ in the product of the horizontal Riemannian plane $(m)$ with the real line. Its first form is $g$, normal vertical component $\sqrt W$, second form $\nabla_g^2z/\sqrt W$ and ambient sectional curvature on the tangent plane $K_m W$. Thus $K_m=-\mathcal R/W^2$. The two closure coefficients above form the signed connection in the displayed orthonormal coframe. By the curvature equation
$$
 |\partial_q\omega_y-\partial_y\omega_q|=|K_m|\sqrt{\det m}
                 =|\mathcal R|\sqrt{\det g}/W^{3/2}.
$$
Equivalently differentiate the two frame structure equations for $a\,dy+b\,dq$ and $h\,dq$. This controls $\gamma_q-\omega_q$ by the inner integral. Then $\partial_y(H_q-V)=iU(\gamma_q-\omega_q)$ gives the outer integral. The actual differential differs from the pointwise isometric coframe by the rank-one term $(H_q-V)dq$ with zero vertical part. Its operator norm is bounded by $\eta$ in the fixed metric, proving (1). A nonzero terminal defect at a finite truncation must be carried separately.

For the [R1798](R1798-a-moving-polar-disk-with-a-nonuniform-time-transition.md) heights, the limiting horizontal map has invertible linear part $A_0$. The radial phase at infinity is $\arg(A_0 e_r)$ and the radial position is the pole position. In Cartesian material coordinates $m=A_0^\top A_0+O(r)$ with scaled derivatives through two of the error $O(r)$, by the polar estimates, including the third-height bound. Hence after removing the common factor $r$ the coframe approaches that of the linear map with its limiting radial rate $r_y/r\to-k$. The purely radial rate cancels from the phase equations of the linear map. The errors in $\omega_y,\omega_q$ from those equations are $O(r)$ including one angular derivative, giving the stated limits. Here $W$ stays away from zero and $\mathcal R=O(\ell^{-4})$ by the height determinant estimate and the bounded Christoffel terms. Since $|a|=O(r)$, $\sqrt{\det g}=O(r^2)$ and $\sqrt{g^{qq}}=O(1/r)$, (1) recovers the $O(r^2/\ell^4)$ first-form scale by an entirely radial development.

## The actual finite annulus

Run [the script](../scripts/r1802-develop-balanced-polar-heights.py) with [the physical Model](../scripts/r1763/balanced_nonplanar_waist.py) and [the original reference](../scripts/r1739/deformed_two_eight_geometry.py). The two physical parameters are $(\epsilon,\psi)=(.001,.785921669176776)$ in cases 0 and 2 and $(.00025,.7855356978366621)$ in 1 and 3. These angles are numerical estimates of balanced roots. In the rotated frame the phases are $2\psi,10\psi$. Use $P_\pm=X\pm Y$ and the fixed $P_+$ metric. At $t=j/8$, start from the height of $X+(1-2t)Y$, replacing the pure order-two vertical term by the original order-two amplitude at phase $2\psi-\arg(\cos(\pi t)+i (y/2)^2\sin(\pi t))$. This carries the leading transition law of R1798. This finite experiment omits its smoothed second-order correction.

Fit an additive height $r^2\sum w_i(y)A_i(q)$ where $A_i$ are the constant and both real harmonics of even orders through $2J$. Quintic splines on $[2,7]$ with knots concentrated at 2 have three terminal zero coefficients and extend by zero. All other controls are free including the actual cut. The two levels $(N,J,n_q,\text{budget})$ are $(18,6,42,45)$ and $(30,9,64,62)$, in cases 0–1 and 2–3. Use damped sparse Gauss–Newton independently at each interior frame starting from zero, with the exact local differential, five sites per cell plus the end and radial multiplier $r/r(2)+.004$ on $\mathcal R$. Additional penalties act below $W=.022$ and above the trace allowance for curvature $3.09$ in the source. The latter is a design penalty, not a certificate. The centered Jacobian check uses seed 1802 and step $10^{-7}$.

At verification use both 6th and 10th degree local polynomial integration with 96 and 144 angles respectively, starting at $y=15$ with the limiting angle and linear horizontal radius, using each spline cell and additional cells of width $.125$. The angular position derivative is taken from the developed horizontal positions via the Fourier differentiation matrix, with the analytic height derivative. The squared-speed error in $yy$ vanishes by construction up to rounding. Column values are the fine initial and coarse and fine final maximum relative Gram entries through $y=7$, the final fine mixed and angular maxima, the training maximum $|\mathcal R|$, the largest sampled developed absolute curvature through 7, and restricted fine maxima over $[3.25,7]$, $[5,7]$, and $(7,15]$. The mixed entry uses the geometric mean scale.

|case|frame|seed|coarse|fine|mixed|angular|residual|curvature|3.25|5|tail|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|0|1.1439612715036657e-12|8.028243157336552e-09|1.1439612715036657e-12|3.7533740116432784e-14|1.1439612715036657e-12|4.440892098500626e-16|1.2827960600349284|1.1439612715036657e-12|1.1031759106688404e-12|1.3552058372188334e-12|
|0|8|1.1430809627145132e-12|8.028252851175412e-09|1.1430809627145132e-12|4.563851204652868e-14|1.1430809627145132e-12|4.440892098500626e-16|1.2807744666865077|1.1430809627145132e-12|1.1029503353880575e-12|1.3552058372188334e-12|
|0|4|0.0012561367197872124|2.2945484947599084e-05|2.2945477988516702e-05|7.575050130263089e-08|2.2945477988516702e-05|0.000599595076962973|1.2926914969368604|5.337617603218829e-06|1.9323498914660405e-08|1.3552058372188334e-12|
|0|2|0.005681431204457828|1.2044109143627933e-05|1.204148331071233e-05|9.109798083992854e-08|1.204148331071233e-05|0.0004655737374443774|1.267833791866326|4.413125228660149e-06|4.235004511256272e-09|1.3552058372188334e-12|
|0|6|0.005678728411975699|1.5931917132487407e-05|1.593207012535284e-05|1.1793779067056831e-07|1.593207012535284e-05|0.000477444181366142|1.3203601104258822|4.5977004218981435e-06|4.957560753939684e-09|1.3552058372188334e-12|
|0|1|0.00436431075456746|1.7608213848599072e-06|1.7642558091114974e-06|1.2217354568104784e-08|1.7642558091114974e-06|5.73340776040222e-05|1.2395785961099992|6.176443463869612e-07|1.1584317505330315e-09|1.3552058372188334e-12|
|0|3|0.004247103899801113|2.146557043195802e-05|2.163656430726176e-05|1.330268415418487e-07|2.163656430726176e-05|0.0006174116529022915|1.2730074373942393|7.2095417026768285e-06|1.2160974381782072e-08|1.3552058372188334e-12|
|0|5|0.004243436164138992|2.449637565249184e-05|2.447850593563011e-05|1.474777277529994e-07|2.447850593563011e-05|0.00061576597848089|1.2783221338618573|7.196474713420484e-06|1.2873655236334323e-08|1.3552058372188334e-12|
|0|7|0.004362417429760903|5.629780847164898e-06|5.629880555520359e-06|3.810399818408072e-08|5.629880555520359e-06|0.00017413055373050393|1.3133593531621035|1.4501909676840668e-06|8.86360912556366e-10|1.3552058372188334e-12|
|1|0|1.133281285652773e-12|8.028255937387974e-09|1.133281285652773e-12|3.919949247784919e-14|1.133281285652773e-12|3.3306690738754696e-16|1.2819565568567144|1.133281285652773e-12|1.0818764100014783e-12|1.351958852213035e-12|
|1|8|1.1222194660087444e-12|8.028250345476686e-09|1.1222194660087444e-12|4.3010039195634195e-14|1.1222194660087444e-12|4.440892098500626e-16|1.281450609608903|1.1222194660087444e-12|1.0745420371760616e-12|1.351958852213035e-12|
|1|4|0.001252005558306339|1.4462935025099588e-05|1.4462928903262896e-05|4.872003723440332e-08|1.4462928903262896e-05|0.0004890420261499127|1.3185522480321266|4.219495947222607e-06|1.6612594960291163e-08|1.351958852213035e-12|
|1|2|0.005685376226520662|1.120753597892877e-05|1.1207473642853784e-05|8.987823101075037e-08|1.1207473642853784e-05|0.000513738246083836|1.271335170132024|4.867013577045424e-06|8.557818745577536e-09|1.351958852213035e-12|
|1|6|0.005684701708448322|1.111728867488792e-05|1.111728769645642e-05|8.638283036342776e-08|1.111728769645642e-05|0.0005135305486587906|1.296494294998256|4.862689231166482e-06|8.541006580418523e-09|1.351958852213035e-12|
|1|1|0.004368811469094288|3.986153108690178e-06|3.990963644724872e-06|3.0530610684783626e-08|3.990963644724872e-06|0.00016397057479013936|1.28778461850734|1.43938802107322e-06|1.2756630576333698e-09|1.351958852213035e-12|
|1|3|0.004247465844081236|1.662500663612066e-05|1.667020078847207e-05|1.1020095028239581e-07|1.667020078847207e-05|0.0005266315625906747|1.3050383973748132|6.2421618439441375e-06|1.0620285113113078e-08|1.351958852213035e-12|
|1|5|0.004246553775581621|1.7339420318526872e-05|1.7341581988659765e-05|1.138806475871579e-07|1.7341581988659765e-05|0.0005266542068765316|1.3076085231065235|6.2411499972120575e-06|1.0680445001070211e-08|1.351958852213035e-12|
|1|7|0.004368335089732938|3.950935681600491e-06|3.9590240705946705e-06|3.0525626187466144e-08|3.9590240705946705e-06|0.00017387187911633022|1.290529291955544|1.530711509595177e-06|1.3966902273304212e-09|1.351958852213035e-12|
|2|0|1.581976405182749e-12|2.3107381599404625e-10|1.581976405182749e-12|4.030596431683579e-14|1.581976405182749e-12|4.440892098500626e-16|1.282796060034928|1.581976405182749e-12|1.581976405182749e-12|1.3552058372188334e-12|
|2|8|1.585823368918133e-12|2.3107568611297464e-10|1.585823368918133e-12|3.7536309342713065e-14|1.585823368918133e-12|5.551115123125783e-16|1.280774466686508|1.585823368918133e-12|1.585823368918133e-12|1.3552058372188334e-12|
|2|4|0.001256136719897142|2.3387531115904666e-05|2.338753081537366e-05|7.196598705626799e-08|2.338753081537366e-05|0.0005429909382887603|1.2629096650712246|5.959084954979765e-06|1.8296508208457833e-08|1.3552058372188334e-12|
|2|2|0.005681431204386473|1.1523729261322358e-05|1.1518265353007148e-05|8.30577387183175e-08|1.1518265353007148e-05|0.000402098490354808|1.2534646281471198|4.036270446886108e-06|2.93236399980847e-09|1.3552058372188334e-12|
|2|6|0.005678728411847376|1.6882834665421914e-05|1.6918110298512453e-05|1.065896217571464e-07|1.6918110298512453e-05|0.0004575770381282343|1.313051476362213|4.960857594181541e-06|1.5081987930217685e-09|1.3552058372188334e-12|
|2|1|0.004364310754476015|1.8309255991690383e-06|1.8290270019450893e-06|1.2700712466506016e-08|1.8290270019450893e-06|5.6597001478106077e-05|1.2373642796954374|6.602616240676538e-07|9.651576174309862e-10|1.3552058372188334e-12|
|2|3|0.004247103899710347|2.119163199062741e-05|2.1191628609567527e-05|1.2258660075324098e-07|2.1191628609567527e-05|0.0005658321537246666|1.2469426490556026|6.936143042029724e-06|1.1371303987278446e-08|1.3552058372188334e-12|
|2|5|0.004243436164046942|2.4365451013604455e-05|2.4422760976804622e-05|1.2361354822607467e-07|2.4422760976804622e-05|0.000585891860584446|1.2682632657838355|7.284916718506277e-06|1.2914591188607541e-08|1.3552058372188334e-12|
|2|7|0.0043624174296843675|6.682590026660319e-06|6.693929353651861e-06|4.352816776019345e-08|6.693929353651861e-06|0.0001786806937343578|1.3387681324016945|1.7168841119436594e-06|1.3315004122645508e-09|1.3552058372188334e-12|
|3|0|1.6009278143707276e-12|2.3109210272863392e-10|1.6009278143707276e-12|3.880473146728972e-14|1.6009278143707276e-12|4.440892098500626e-16|1.2819565568567137|1.6009278143707276e-12|1.6009278143707276e-12|1.351958852213035e-12|
|3|8|1.5968996621192752e-12|2.3107965645658162e-10|1.5968996621192752e-12|3.770868937747013e-14|1.5968996621192752e-12|6.106226635438361e-16|1.281450609608902|1.5968996621192752e-12|1.5968996621192752e-12|1.351958852213035e-12|
|3|4|0.001252005558407747|1.3097122132578177e-05|1.3097121677804238e-05|5.1145021551867484e-08|1.3097121677804238e-05|0.0004219921581070175|1.255763965463479|4.2105911571434204e-06|1.439140813916026e-08|1.351958852213035e-12|
|3|2|0.005685376226431399|1.0349346189202332e-05|1.0379124472724842e-05|8.194380599616436e-08|1.0379124472724842e-05|0.00047356978459718395|1.2643628699443097|4.314029992355936e-06|6.224123802334519e-09|1.351958852213035e-12|
|3|6|0.005684701708345228|1.0681556694971864e-05|1.070395682194053e-05|7.721463897380328e-08|1.070395682194053e-05|0.00047367595826642087|1.27631833493239|4.236961805889173e-06|5.7849416135300425e-09|1.351958852213035e-12|
|3|1|0.004368811468998876|3.877730543463228e-06|3.8897362526201755e-06|2.887079363634502e-08|3.8897362526201755e-06|0.00014044594242937814|1.2729637508081177|1.384959720198097e-06|1.1046476958558872e-09|1.351958852213035e-12|
|3|3|0.004247465843976815|1.601790663866044e-05|1.6017905845805534e-05|9.809155513548771e-08|1.6017905845805534e-05|0.00045925847266167015|1.2580565649031543|5.684508178628903e-06|8.678522790278758e-09|1.351958852213035e-12|
|3|5|0.004246553775524053|1.667364934510343e-05|1.667364782362021e-05|1.013304926073151e-07|1.667364782362021e-05|0.00045910238594428616|1.256652680674282|5.682123103455328e-06|8.724072186169073e-09|1.351958852213035e-12|
|3|7|0.004368335089611506|3.6076810788172343e-06|3.6076783377318694e-06|2.706622959230291e-08|3.6076783377318694e-06|0.00013571072614389397|1.2945443851727712|1.344252045026514e-06|1.0624825594658126e-09|1.351958852213035e-12|

All four half-time radial fits reach the actual cut. The fine half-time maximum ranges from $1.3097\cdot10^{-5}$ to $2.3388\cdot10^{-5}$, concentrated at the cut. The finer order did not remove this discrepancy. All endpoint Gram checks on the fine grids are below $1.7\cdot10^{-12}$. One separate position diagnostic in this source subtracts an incorrectly indexed constant from each endpoint component: it selects the last derivative row rather than the terminal radius of the position row. That diagnostic does not test position recovery and is excluded here. It does not enter any field, fit, derivative or Gram measurement. The sampling leaves the continuum, intervening times, actual angular seam with the equatorial solver, and refinement open.

[All four original jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48709467464) used Python 3.12, NumPy 2.2.6, SciPy 1.15.3 and single-threaded BLAS. Each untracked balanced-polar-heights.npz holds the selector, sites, knots, all states, both grid readings, fine rims and iteration history.

|case|job|relative derivative discrepancy|bytes|SHA-256|
|---:|---:|---:|---:|---|
|0|149728816169|3.4659534166461036e-12|75633|6697f815964ff53a89f488da61afb302eb2c76842a2c8a7c7e4f6263836c710f|
|1|149728816061|4.440963375820264e-12|75255|d9bccdcf620074bc5cc03f96923bdd98ac0d1f1152a8b8ec53cfb70e68fe6a53|
|2|149728815682|5.288882870586894e-12|97565|1a67185ef3c86b3318cf7051f1032a2810b2718e67b68d4b7df0b9082225375b|
|3|149728816161|4.394658866275625e-12|96788|9aa8272841312843ddef9ab14db67ead196374341e678bc3dd6af5508794053c|
