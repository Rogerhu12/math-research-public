# Meridian and angular frame transport on the whole pair of signed lids

For the spatial double lid with a literal swept interval, let $X_1,X_2$ be the two chart derivatives and $A=X_{11},B=X_{12}$. Use $e=|X_1|$, $T=X_1/e$, $b=X_2\cdot T$, $v=|X_2-bT|$, $V=(X_2-bT)/v$ and $N=T\times V$. The two added equations use
$$
 c(H)=-H\cdot V/e,\qquad c(A)-J_y/D,\qquad c(B).
$$
They test the angular and meridional connections of the candidate orthogonal metric. Both are additional physical constraints in this fit, with neither taken as a necessary small error under mere uniform metric comparison.

For a physical change of the two columns and of $H$ the variation is
$$
 dc=-V\cdot dH/e+
 \left((T\cdot H)V/e^2+b\,mN/e-cT/e\right)\cdot dX_1
 -mN\cdot dX_2,\qquad m=(N\cdot H)/(ve).
$$
Indeed $dV\cdot T=-dX_1\cdot V/e$ and $dV\cdot N=(dX_2-b\,dX_1/e)\cdot N/v$. The polar target and its radial derivative are differentiated with respect to the same unknowns as in the Gram equations, including the derivative of the cutoff into the open swept sector.

The [script](../scripts/r940_impose_meridian_parallel_transport_and_angular_rotation_of_the_darboux_frame_on_the_lid_with_an_open_swept_sector.py) and [parameters](../computations/20261210-physical-angular-and-radial-transport-on-the-literal-swept-seam-and-two-signed-lids.json) for run 48674862617 start from literal-sweep-2.npz, SHA-256 b3830d912148d894b37563e65b2a02f94e2996b4a0a1bb95d8eff5105f02a860, and move 3,306 physical and metric variables. The following independent checks use both complete lids.

|stage|north relative peak|south relative peak|north focal|south focal|largest sampled diameter|
|---|---:|---:|---:|---:|---:|
|0|0.06457664754189907|0.06305175879114316|0.9879615814872139|1.0080768763841859|2.9283753629670515|
|1|0.08308019893698451|0.0824469952097724|1.1284235885103726|1.0659594421273093|2.926789064636808|
|2|0.057874670493750294|0.05646699421942694|0.9998632922849913|0.997720766687312|2.9300778124045905|

The intermediate fit is worse by both measures. At the last fit each independent lid check has 139,929 sites. The largest block RMS of the angular transport discrepancy changes from .142663 to .132250 north and .139463 to .128350 south. For the mixed discrepancy it changes from .189106 to .178572 and from .161250 to .160771. The signed point extremes for the mixed discrepancy are still about $-.5531,-.6045$. The northern flow diagnostic is negative, about $-.005996$. Passing sampled focal checks does not certify the global tube or even the focal bound between sites. In particular the last metric error alone rules out this numerical object for the requested accuracy.

The files intrinsic-transport-0.npz through intrinsic-transport-2.npz have SHA-256 in order

- b3830d912148d894b37563e65b2a02f94e2996b4a0a1bb95d8eff5105f02a860
- 62611980d8423a952ea862b7dfb5c35e94385d501f31cb136abbfbafbc9274a6
- c71b73f50f49e82c86ad62d63d9df3cec8f16e2c823c153bbc98ea74b5d169d5
