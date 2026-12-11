# R1814. Whole centrally inverted position fits on the balanced Jacobi sphere

## A genuine closed material sphere and free pole displacement

Keep the frozen case 0 or case 2 R1806 meridian, metric, affine map and numerical balancing root. The cases differ only in the basis resolution. On the northern half use the actual material coordinate $y\ge0$ and $q$ modulo $2\pi$, and extend every position to the other half by
$$
                  F(-y,q+\pi)=-F(y,q).
$$
This gives a spatially $C^2$ immersion across the equator exactly when $F(0,q)$ and $F_{yy}(0,q)$ are antiperiodic on a half turn and $F_y(0,q)$ is periodic there. These conditions suffice because differentiating the first two identities along $q$ supplies the remaining tangential and mixed second jets. The same parity holds for the fixed target metric under this central material involution. Every northern relative metric and principal-curvature test is consequently also a test on the southern half. This statement supplies no global injectivity by itself.

The R1810 correction is now defined from $y=0$ to $8.5$. Add uniform cells from 0 to 2 to the old knots and keep the old knots beyond 2. All raw positive Fourier orders and both real components are free. For each world component write its coefficient as a quintic spline. In an **odd** angular order impose the coefficient derivative zero at zero. In each **even** order, including the constant, impose coefficient value and second derivative zero there. The powers $r^3,r^3,r^2$ multiplying the three components have even meridian dependence, so the resulting field has exactly the required parity. At a uniform left clamped knot of step $h$, the coefficient relations are
$$
    c_1=c_0\quad\text{(odd angular order)},\qquad
    c_0=0,\quad c_2=3c_1\quad\text{(even angular order)}.
$$
Indeed the endpoint derivatives are $5(c_1-c_0)/h$ and $10(c_2-3c_1+2c_0)/h^2$.

Allow the northern pole to move by any vector $v$ using an additional scalar profile
$$
 J(y)=\frac{15s-10s^3+3s^5}{8},\qquad
 s=\min(y/a,1),\qquad a=\text{the fourth new knot}.
$$
It is odd and has second derivative zero at zero and is constant with its first two derivatives zero beyond $a$. Thus $Jv$ is a genuine strongly spatially $C^2$ central displacement of both poles. It allows their full relative vector to vary. This uses three otherwise unused constant-mode coefficients. Both true endpoint positions use zero for every correction and for $v$.

## Seeds and material coordinate constraint

Two whole seeds are tested at each resolution. The first is $X+(1-2t)Y$ near the waist. The second replaces its $Y$ by the exact original field with phase $\psi_*-\pi t/2$ while leaving $X$ fixed. Both have the original two endpoints since the second and eighth harmonics change sign at $t=1$. On $.73\le y\le2$ blend its six differential jets with the R1806 rotating polar base using $10s^3-15s^4+6s^5$. Product-rule terms are added to the first and second radial and mixed derivatives.

The returned R1810 cap coefficients are continued inward by their quadratic Taylor polynomial at 2, multiplied by the same smooth step across $1.68\le y\le2$, fitted to the larger knot vector and then projected to the equatorial parity subspace. The original polar solves are not repeated.

At the equatorial material pair $q=-\psi_*$ and $q+\pi-\psi_*$, let $L_\pm$ be the two original distances of either point to the origin. The objective includes
$$
             12\bigl(|F_t(0,-\psi_*)|-((1-t)L_++tL_-)\bigr).
$$
The half chord length is a Euclidean-invariant material quantity. Its purpose here is to keep a discrete fit from choosing either known endpoint at all the intermediate labels. This additional choice of intermediate chord schedule is a tested candidate constraint. It is not implied by isometry or by the completion criteria.


## Original complete physical budgets

The coarse and fine words add 20 and 28 equal new cells on $[0,2]$ to the R1806 case 0 and case 2 knots. The four words in order are coarse linear, coarse rotating, fine linear and fine rotating. The training grid has three substeps per meridian cell and the inherited 54 or 70 angles. Use 58 iterations and at most 15 trials per iteration, starting diagonal multiplier .001, diagonal floor $10^{-13}$ and coefficient step limit 1.5. The actual curvature penalty is $.00035\max(0,\|S\|-3.025)$, alongside the metric and chord rows. The true independent grid uses seven substeps per cell, 56 additional levels from 8.54 to 14.98 and 144 angles.

All four joint objective directional derivative checks at step $10^{-7}$ and seed 1814 had absolute discrepancies below $6.15\cdot10^{-9}$. Before any physical fitting, the first implementation stopped at a mismatched NumPy selection-axis order at the polar height assignment. Its correction passed this derivative check, and the normal-equation band allocation then detected the additional long-range coupling from the pole variables. The final source sizes that band from the actual matrix. Those preflight failures contain no completed physical optimization to repeat.

The following rows come from actual position derivatives. The target remains the original one full frozen metric in each word. The area ratio is the square root of the actual over target metric determinant. The support column is $N\cdot M(P-.32N)$ with $M=\operatorname{diag}(1,1,1/2)$. The radius is the maximum actual distance to the chosen central origin. The chord column is the signed residual of the intermediate half-chord schedule. As in R1810, the meridian, mixed and angular columns use normalization by $E,\sqrt{EG},G$ of the target metric.

|case|eighths|meridian|mixed|angular|any direction|curvature|peak latitude|chord|support|radius|area ratio|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|0.0|0.0|0.0|0.0|0.0|3.0183671092120443|0.0|0.0|0.1566358496090705|1.5934706323174097|1.0|
|0|8.0|7.645513061377966e-16|3.849182845291409e-16|6.609062483083003e-16|7.645580972211353e-16|3.0179888817099068|4.385412969711517|0.0|0.157151811904704|1.5944599888276787|0.9999999999999994|
|0|4.0|0.23693028805623403|0.06652775619255337|0.11473457478347007|0.23693047099602588|3.841289760326264|1.2714285714285716|-2.6659680631979654e-06|0.5043838949456959|1.5652730652254587|0.8732062657563476|
|0|2.0|0.09014561930883484|0.030318223472632567|0.050646003979886375|0.09032710835915668|3.610623001881078|1.2714285714285716|0.00013074169965943128|0.338572570431058|1.5778562792221937|0.9511684048106483|
|0|6.0|0.12746800420878565|0.041041981584171695|0.07180571375787517|0.12777723098977578|3.463499736386986|1.2714285714285716|-9.099612443641547e-05|0.36687282861706455|1.5762115626420536|0.9306303746808694|
|0|1.0|0.08186112172334555|0.026207563017396945|0.04963862467984676|0.08212956627022766|4.392298109686927|1.3|0.00024610557247384257|0.24932347350758313|1.5850671757297101|0.9562652561466255|
|0|3.0|0.21355058803338287|0.07452029342376995|0.1100135082989259|0.21532133652696644|3.4106651059904176|1.3|-7.446358159635125e-06|0.465276577866759|1.567934389269147|0.8821747754198161|
|0|5.0|0.23202282631057944|0.0812648098149995|0.11968589693698559|0.23394539338278544|3.527417034703803|1.3|4.730964887733613e-06|0.4840081706141616|1.5689814343821968|0.8713754765480256|
|0|7.0|0.008901613784645624|0.004137259872341254|0.008422083165492512|0.008901613938832596|7.78410094507862|0.05714285714285715|-0.0010481258192759357|0.16255870192795013|1.5913553328380612|0.9930830935688959|
|1|0.0|0.0|0.0|0.0|0.0|3.0183671092120443|0.0|0.0|0.1566358496090705|1.5934706323174097|1.0|
|1|8.0|7.645513061377966e-16|3.849182845291409e-16|6.609062483083003e-16|7.645580972211353e-16|3.0179888817099068|4.385412969711517|0.0|0.157151811904704|1.5944599888276787|0.9999999999999994|
|1|4.0|0.38916589531798096|0.12214738295031465|0.21153372324526207|0.3891666073620702|6.043594017289161|1.0285714285714287|0.012592062452779995|0.19783869401015214|1.5714576562363378|0.909452413946447|
|1|2.0|0.29941645900536107|0.09210780209134596|0.13687740754997416|0.30043603074753356|4.133067803603163|1.042857142857143|0.0624552824624236|0.23551393610585858|1.5785563986119149|0.9277240027880191|
|1|6.0|0.3152860707241038|0.09660825729524478|0.14474647139991567|0.31639322825389904|4.619637779507087|1.042857142857143|-0.05254416799782524|0.19614258199543266|1.5797770947391674|0.923504977344141|
|1|1.0|0.09560256609908607|0.03111694424817038|0.042908923187237054|0.09625195959361155|4.068145605262577|1.0571428571428572|0.02992074799595068|0.21186116320417497|1.5875194805743182|0.9709670099805466|
|1|3.0|0.4066984110650612|0.12442995699539361|0.19889485818603214|0.407296181036335|5.055714493198092|1.042857142857143|0.04992196684728567|0.1874281742998709|1.5741788547422955|0.8982790035861024|
|1|5.0|0.41350128582741874|0.12595767055151127|0.20370558574229042|0.4141681891319657|4.382439834123303|1.042857142857143|-0.028439850949279144|0.18898425554355763|1.5740139474062718|0.8959639089907647|
|1|7.0|0.11086861466416038|0.03635735731616587|0.05114369700269772|0.11163621439842365|5.093485855765608|1.0571428571428572|-0.03185496850094993|0.19685362236109238|1.5887598606396782|0.9661608162720617|
|2|0.0|0.0|0.0|0.0|0.0|3.0181424919151296|0.0|0.0|0.15662445385627216|1.5934667536787057|1.0|
|2|8.0|8.38998428517461e-16|4.068271760103659e-16|6.565946715091912e-16|8.500924284718559e-16|3.0178841997581776|0.9897959183673469|0.0|0.1571399313654845|1.5944527705509473|0.9999999999999994|
|2|4.0|0.06502707602808855|0.01854996965012336|0.0312815962054757|0.06502727203527983|5.280919516226238|1.2653061224489794|-0.00014363352218760284|0.4924470360619544|1.5580769400463776|0.9667848746804175|
|2|2.0|0.011182187300448674|0.008937044526824322|0.013822123038944815|0.014429063668402934|14.464186439602964|0.02040816326530612|0.00017805924889868763|0.29013147731519007|1.580372989282806|0.9898723618380689|
|2|6.0|0.034350400000653133|0.011451526386026934|0.018735871028762938|0.03440573377890031|7.124402393760711|1.2755102040816326|-2.5517863721513656e-05|0.38002987650439424|1.574250940526509|0.9813012799200673|
|2|1.0|0.033660076509995626|0.011411331633671206|0.02035482200178525|0.03377392513161688|8.98384756316053|1.2755102040816326|0.0008300805565848446|0.23230804708818867|1.5873556191734748|0.9820422829417332|
|2|3.0|0.08950424335626017|0.029964167659630437|0.045294138794870986|0.09036941063120277|5.546574529381875|1.2857142857142856|-0.00017346534722784135|0.4486630049776906|1.5663821731144174|0.9518067710201331|
|2|5.0|0.07004191883956007|0.023270405127551328|0.03573348453990915|0.07073424639400251|6.09868637542216|1.2857142857142856|0.00022330202392550902|0.4920976432038991|1.5621924960571274|0.9625616584493843|
|2|7.0|0.022806784174381096|0.007802851633929345|0.013448270381812087|0.022908220649444394|9.26376688127673|1.2755102040816326|-0.0012691017386234904|0.19213400546335013|1.5904548199783304|0.9879312218188295|
|3|0.0|0.0|0.0|0.0|0.0|3.0181424919150035|0.0|0.0|0.15662445385627122|1.5934667536787175|1.0|
|3|8.0|8.807440045964599e-16|3.792111278912953e-16|6.683858105646318e-16|8.935953509588768e-16|3.0178841997580528|0.9183673469387754|0.0|0.1571399313654832|1.5944527705509615|0.9999999999999994|
|3|4.0|0.3618943277944441|0.11404674643232164|0.19934809661636027|0.3618947639757864|10.070162851149513|1.0204081632653061|0.012408320144038809|0.18953603678723135|1.5743109583244825|0.9161259111307917|
|3|2.0|0.23982337448487778|0.0741539067308445|0.11060674548967851|0.2406556980055971|4.652085479281045|1.0510204081632653|0.050114584543232255|0.29513309463644355|1.579153249735383|0.9434332111714587|
|3|6.0|0.2412680998360143|0.07445041035854473|0.11237266006022086|0.2421609863187496|11.009491997035001|1.0510204081632653|-0.04001277955429705|0.2873146647849137|1.5809613561542861|0.9427288815896677|
|3|1.0|0.01153627149088642|0.006235579414264578|0.010214579890090015|0.011741175373699154|8.80908746416019|0.08163265306122448|0.004455816469922658|0.22397077911357038|1.5888878153699808|0.9924964620282358|
|3|3.0|0.3587656593648013|0.10979542555612541|0.1757685596812322|0.3593024903307511|11.033405389458785|1.0408163265306123|0.0456373192487769|0.24017869707814554|1.5745215100391137|0.9077211175025172|
|3|5.0|0.3717391886298488|0.11305079101329059|0.1822073269719256|0.3723534193302672|10.014982798001759|1.0408163265306123|-0.024797513564166485|0.2516012381528959|1.5743153399546328|0.9048352339037274|
|3|7.0|0.02320201785990401|0.008067077525980414|0.01695376239162556|0.023284798366435072|7.324955612564709|1.0612244897959184|-0.0076982548093230685|0.17736786953694597|1.591565120623206|0.9938884997108439|

The original endpoint calibration has all sampled Gram entries below $8.81\cdot10^{-16}$, principal curvature below $3.019$, positive sampled support and radius below $1.595$. All new intermediate fits have errors many orders above the target. The finer linear seed reaches about .0651 at half time and the finer rotating seed about .362, with substantial curvature excursions. The weak curvature penalty does not guarantee the tube, even where the sampled support stays positive. Northern fitting alone did not solve the whole metric, despite exact central $C^2$ gluing and free poles. The sampled central two-jet mismatch stays near floating point roundoff. These outcomes concern the exact candidate chord schedule and budgets just given.

## Replay and original output

The [standalone source](../scripts/r1814-whole-sphere.py) imports [R1810](../scripts/r1810-world-polar.py) and the R1806 companions. Put the corresponding original R1806 source.py and NPZ in ../seed and the R1810 world-tilted-disk.npz in ../outer. HIGHER_POWER from 0 through 3 selects the four words described above. Use the same Python and SciPy versions and single-thread BLAS as R1810. The reused source definitions are loaded before their first iteration entry points, so no old fit is rerun.

[All four final jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48712451800) produced centrally-inverted-globe.npz with fields case, frames, knots, states, readings, seams and history. The frame numbers remain $0,8,4,2,6,1,3,5,7$. The equatorial seams use the same six-jet ordering as R1810. Full original INITIAL and WHOLE rows remain in the corresponding job logs.

|word|job|bytes|SHA-256|
|---:|---:|---:|---|
|0|149738846543|342864|43c45cd8971196823ea496bfc058a19c61c8b7a2fb6d078d89510b7e7d7d64a7|
|1|149738846868|343149|7748e3e9111b0c5878c7e03d735fa051698e7ff6b47bd87dbc2f954d52b4d77c|
|2|149738846933|492113|51c8aa2898e6232af3501b37bc9d3cbb1c28892bad35ae36d2929cbd48a46c7b|
|3|149738846922|493093|6d802ce3b60141d33dd6fd9caf0a9e14426ea326b2e8ff3b467bef39aa7471c3|
