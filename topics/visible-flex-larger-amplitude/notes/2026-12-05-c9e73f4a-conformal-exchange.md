# 真正完整闭图的曲率矩阵分离与恢复

**实现及数值探索，尚无新达标解。Astra-larger-c9e73f4a-20261205。**

原始完整图为2286d5e9dfd3081c49b362f468b9321b6dede173c3cad763441ed7627ec2fc9d（artifact15776480436），形变2228f6f49b0cd472b9d6dd6f30416b88d619de726d5a3694a0df3b78708da11b（artifact15788110867）；二者本轮已下载并核完整SHA。上一轮run47234952075五预算步零接受，原始失败已实读并记[接手说明](2026-12-05-c9e73f4a-takeover-and-continuation.md)。

## 新方程和实际约束

新源 `computations/c9e73f4a_conformal_exchange.py`，19331B，SHA256 c6ff1358beb2f07e7ccacb373de05be0d1710dc2242833247827e2572137b16a。
工作流 `visible-larger-c9e73f4a-conformal-exchange.yml`，6572B，SHA256 f39dc14c037d53040f78e83b6faf621a53744b6d1991bdc40808304749a824ed。

在同一原图上增加两个真实腰端径自由度，完整六jet保持至2.84e−14。对整个2×2曲率铅笔 $\pm D\,II-\kappa_* I$ 做全部切方向的分离，插入真实试探迁移后的极值切平面，对实际形算子变化加信赖域。12个真实纬带的极大角误差同时优化，最小线步降到1/32。

设计迭代允许有限暂时曲率越界，然后在末段恢复；这不是最终物理时间族。正式完成标准的材料20%、全时reach10%、固定g全域精化不变。直径预算、近点法弦和曲率在求解中仍属有限网诊断，不能冒称连续证书。保留原2228作为采样可行best候选，best和last分别最终复核。

## 正式公开运行

自动push启动公开Actions。参数为：

```
python c9e73f4a_conformal_exchange.py warm/source.json warm/shape4.json output/maps --steps 12 --harmonics 32 --factor 3 --trust .0018
```

全部240形状自由度，最后M42/5重新解完整保角坐标并独立检查真实世界。输入恢复、依赖版本、所有输出SHA由workflow记录，可重算数组仅工件。实际run、已接受步和末场读回后才记在下节。

本地探索只验证实现：非主方向曲率Jacobian相对误差1.23e−11；M16/2的240列全秩，归一最小奇异比.00045031。无几何约束线性余差RMS由.00160027降到.000306795，余峰.00164964，所需最大系数.08258，所以旧有限表示还存在值域残差。紧凑16变量探索解375行LP、5次分离和18条完整矩阵切向，真实新峰确实添加修正行。完整本地优化因共享内存/临时盘不足中断，不算正式数值结果。

## 后续真正自由度

R1309给三镜面对称球上的整镜面赤道K恒定这个坐标无关必要条件。当前2228两腰轴点K数值异号，说明旧微小一阶度量误差尚未控制二阶几何。继续将真实世界形状与Hamiltonian Killing场 $V=J\nabla h$ 联合求解，条件为 $(\operatorname{Hess}_Ih)^0=0$；这使用原真实II和全g，不以近似逆坐标的有限误差代替全域方程。实际平面测地腰的法向二jet亦可解析调整，再在整面付曲率和同g。这些是正在实际实现的方向，不算已解。

## 正式首轮实际返回与原预算续行

数值证据；未达标。commit ef16b06ee88e1261d657ce01c8fab368031737ad 的公开 run47421550915/job145351103736 在第4步保存后日志异常退出，最终独立M42/5核尚未执行。工件15890175853，ZIP16876B，SHA256 `d0710408ebdf808d1560949957e64e5d2b760e7c90e2d5b57124575f30553b32`。实际日志 whole-radial.jsonl 9962B，SHA `5e97e5433d9e62904b04cf16aefa832018e0d42d807f438bc9c2a57670b26c60`。

M32/3真初图谱.00544133611006。第1/2/3已记录接受谱为.00495060303084/.00477921596887/.00470970894716，真实采样κD为10.0340355553/10.0417965690/10.0428358672；后两步有限法弦半径比约.0998600/.0998190。因此这三个设计试步都不满足厚度，原2228仍是先前的采样可行基准，不能把新降谱称为合格解。第4步最后试探alpha=.0625谱.00467821250309、κD10.0430375788；真shape4已落盘，随后可行性判断的NumPy布尔标量使json.dumps抛TypeError。

已存真实形状SHA：shape1 `fa86295946efea8d25b0bef0e00cb91351e06944ef808e13fef0694f1e1ce46c`，shape2 `f7e36e0c98b132c3d1164c8d703a0f47fd8e16379c1f8d833f675e5ae1ac5d00`，shape3 `83e9aaec76cc04e998df76abcdcb45006e12ee229548c7c503ca7adc40c69278`，shape4 6028B `778b98ea2ef5d293f861bb2dcbed1421ae9239c4f3ea7cd91369c794f5e8bad4`。工件内shape0只是旧2228补两零变量后的等价序列化，非新输入。

本次修复把NumPy标量/数组正常转JSON，增加真实checkpoint的SHA核与start-step。续行命令仍是总12步、M32/3、trust .0018，从原count=4开始，保留原临时越界后恢复的12步预算，未重跑头4步或重置容许曲率计划：

```bash
python computations/c9e73f4a_conformal_exchange.py source.json shape4.json output/maps --steps 12 --start-step 4 --resume-sha 778b98ea2ef5d293f861bb2dcbed1421ae9239c4f3ea7cd91369c794f5e8bad4 --harmonics 32 --factor 3 --trust .0018
```

基底仍是2286d5e9…；完整读取/恢复按上述原工件。末态仍做同图M42/5保角与真实曲率/有限法弦核，有限点不能替连续reach或固定g精化。源码20350B，SHA256 `44bdc25b18e16dce526b4e08792e8729d5ac9f44fab65f4528769135a9109600`，workflow6674B SHA256 `94d03312c4adcdb4ea72b5cb6698eb0c9ba7e969131d5b5ad311d91edd84726a`。AST通过；实际运行到第四步的原完整程序和更正后的原预算正式续行分开记录。
