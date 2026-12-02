# 从35d实际已接受场比较自己的肩与全角谱

父运行 `46886233454`（源 `d121a811e93f7c4ddafd7bf4d6002b15553375f4`）对35d新目标真实求解原环，接受0、1/2、3/4、7/8、29/32。末次试探 .928125 在18轮后仍为5.755499173×10⁻⁷，未到原根门；实际末非根向量未归档，不能据日志冒恢复状态。原工件 `15607371966` 保存了五个已接受场及完整原记录。

实际选择器逐字核全ZIP/TAR、报告、每个小回执，严格匹配原fraction、每个45控制的二进制字、原目标线性插值和实际g；全部原节点/中点/边界方程重新评价。新的入口只取已付原环，随后求其同H真实肩；不会制造 `final.json` 或把fraction改名为1。

| case | 实际fraction | 原field SHA256 | 固定g SHA256 |
| --- | ---: | --- | --- |
| half | 1/2 | eb3fb1c1e6b6a414ae57f84525efa76c192ac7c2872b39299be21af885c5f9d9 | 42f6cd6db8f829fe780e5d5335627f271231d330ceb01ad855aea43dad635dad |
| three-quarters | 3/4 | af70915f49141e5fc1483572ad84707a8ce0b4cee9dae4cd4f8456732dd0dcd4 | 3619b0d36be77026785b502c07025c154ef9022a96566613bb6c4ce322e31d9a |
| 29-of-32 | 29/32 | 833d56c77dd40f55f1a9b7edefe4313f07c56f69b732e2f6f5b54f336ce855fd | 7c8da86c4853f184670e6748a64ca4b12d345a015c6dea4f5cf4ae02ede846c6 |

三个真实场各自同H肩随后都要测固定g、G、真实R14独立Darboux项及完整角圈坡/混合/二阶。后者由准确二进制数的有理Bernstein细分包围，输出浮点区间还以准确有理幂反验其两端。3905径点×1024材料角的实际谱单独重测；设计谱不能代付返回谱。

[签名选择器](../scripts/resume_980f70e5/parameters/keep-35d-earned-cases.json)、[原环本地独立核验](../scripts/resume_980f70e5/parameters/keep-35d-earned-local-checks.json)、[原入口](../scripts/resume_980f70e5/earned_shoulder.py)。父目标仍为 `35d1147190d3887f914d01c8073b62fec1969feff6888705b2f93585becaf0a4`；每个新g的全深、原F/J、quad及45列是后继独立义务。

根逐式审了归档身份、原全行评价、调用原肩和回执路径，以及两行显式可选参数；旧完整目标入口的默认行为不变。本题必要Actions在根授权段范围内，工作流仅并发三份已付环的实际肩；未再求这三个原环，也未把待返回值计作已通过。
