# Finite derivative check for the signed odd-support gauge

The 48-variable plain-support seed uses state scale 0.012 and signed odd-support sum 0.03896961394493633. On the supplied 48 physical coefficients, an independent evaluation compared the three analytic derivatives at fixed material angle with central differences of the full plain support curve. The physical normal angle was inverted anew for each perturbation. The sampled maximum arc inversion error was 3.1086244689504383e-15.

For each of the 48 coordinate directions and 41 material angles, the calculation compared both Cartesian components of the position, tangent and second derivative. For each direction and each jet, it chose the best of four step sizes after taking the maximum over all 41 angles. Errors were divided by the larger of one and the Euclidean norm of the analytical derivative. The maximum errors over all 48 directions were 1.0808855471360151e-7 for position, 3.3985937180288905e-8 for tangent and 6.6400306850473796e-9 for the second derivative.

The material-angle samples span the interior of one threefold sector. The seed comes from the projected original accepted material field at homotopy 0.256. These numbers check the finite support coordinate transformation, including its first column and each odd higher control, on that projected curve. The original Python provider, full radial field, original native endpoint conditions, adaptive mesh and metric audit require separate evaluation.


执行范围：上述数学计算体在本会话的 V8 环境中实际执行。终端自 13:26 UTC 不可用，Node 文件读取包装及新 Python 全 BVP 入口尚未在宿主执行；不能把源码准备写成真实原生验收。连续全角升级见 [R117](../results/R117-uniform-material-jets-and-inlet-of-plain-gap-anchor.md)。
