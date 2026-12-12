# R2486. Finer radial and angular tests on the same full normal reference

Use R2246 section 3, R2354 section 0 and R2438 section 1 including its 1260-column initial shape. These **same three layers** with all cubic predictor nodes and the same initial Gram are held throughout. Each added position is zero initially. Compare three whole-sphere physical discretizations (shoulder cells, disk cells, angular order, radial grading)

- A $(188,136,63,.681)$
- B $(272,211,68,.764)$
- C $(253,181,86,.805)$

B and C are alternatives. B has higher radial resolution, C has higher angular order. Use the same ten R2366 steps and audit as R2482 with five and seven radial probes at .5 and .367 respectively and $3L+5$ and $4L+9$ angular probes plus axes. The two numbers in each entry give independent relative spectral peak / RMS Frobenius error in ppb.

Time|A|B|C
---:|---:|---:|---:
0.622|0.202774/0.040549|0.058801/0.029616|0.080874/0.031361
0.735|0.206990/0.036534|0.060731/0.031424|0.077185/0.032263
0.776|0.221403/0.038568|0.066796/0.033148|0.080795/0.033958
0.916|0.271601/0.061150|0.105892/0.058108|0.109617/0.058397
1|0.302914/0.032747|0.088936/0.028597|0.109506/0.023183
0.015225383132953851|0.039620/0.016016|0.033376/0.013871|0.024818/0.011274
0.51953125|0.144071/0.026068|0.041486/0.021327|0.057067/0.022008
0.693|0.192516/0.036395|0.057163/0.026870|0.080090/0.028650
0.856|0.251281/0.066929|0.106562/0.063405|0.112727/0.063764
0.8809|0.259107/0.044544|0.076867/0.040696|0.095628/0.040981
0.972|0.294109/0.084170|0.153208/0.080695|0.150039/0.080140

Nine of the A maxima land on a single disk row at normalized radius .99575507. At the final time B reduces the peak from .302914 to .088936. C reaches the smaller final RMS .023183 but still peaks above .1095. The largest test in both B and C is at .972, outside the positive clocks of R2438. Both peaks are back on the shoulder, at $(1.15287,1.54490)$ and $(1.60935,1.54573)$ respectively. The RMS exceeds .080 in both cases. A correction confined to the immediate polar rim would leave those errors. The measured absolute principal curvatures are below 3.01445 including the initial positions. The controls do not establish a uniform estimate over time.

Use the [program and inputs](https://github.com/Rogerhu12/math-research-public/blob/277ffb6d26da237d6fcebedfaf7819138028515b/.github/workflows/larger-6b811939-free-coupled-shoulder.yml) and [run 48938207708](https://github.com/Rogerhu12/math-research-public/actions/runs/48938207708) after reproducing the indicated R2438 layers. Even sections use the first five times and odd sections the final six. Section, coupled-state.npz SHA-256, artifact ID and ZIP SHA-256

~~~text
0 f7cc134b720470ab86f8c916255b7200219b8e5c80c4abc48b95e02cf0dd3287 16602043483 41e1ab9649402657cc8912ae304079488f31fe884d07014bbf3f4c48f452e89e
1 4eef77e9cc3988928938a0b8ed7b4af33e4178c0c0d205348912b76bc8dbe41c 16601992840 003fe3387e0763347aa2ba473f93f1a8b89383aa62e64f45c1b81d498d004770
2 ee723466904aa7dee48b785824dfd712f508be0cc55a4f8343b4c989c287b031 16603060416 b16f52578ca548cb35a95c324677669be40ac359d650d75464d21910a4f290cb
3 7a8bced36bb860b51a5194be0c2e2c55d317c05c9758b29ff751a4623e5eaa0d 16601864909 485eb187fb5b016314785bcb9c7e7b689796b0ba80cc03f22ceadd4677459b8b
4 70210d948d91217cf61298f43cd36ae36e412e0b137a65879c6ae6d924013c19 16602144069 1097e2f25facbdfbd2d162511895bc56aed9b90faee7d9e2c1690b5018a6f86d
5 19fb4bddf3e7f398459da582b8055f1d57a06cbe4c8039500d9478ebfc3a4a31 16602304268 079c04723e1d3d4033592bbd15e5e94b6a565c10f7756bddcbb613b97af745ba
~~~
