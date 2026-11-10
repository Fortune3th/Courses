# 基于部件的物体识别

## 1. 基本思想

**Part-based Model（基于部件的模型）**将物体表示为一组局部部件（Parts），同时建模：

- **Appearance（外观）**：每个部件具有怎样的局部图像特征。
- **Shape / Structure（形状与结构）**：各部件的相对位置如何分布。

传统 **Bag of Visual Words（视觉词袋）**主要统计局部视觉词的出现情况，通常不直接保留精确的空间布局。Part-based Model 在外观信息之外引入部件的位置关系，以区分局部特征相似、排列却不同的物体。

模型需要解决部件定位、外观描述、稀疏与密集表示的选择，以及遮挡（Occlusion）和复杂背景（Clutter）问题。

### 稀疏表示

**Sparse Representation** 只选择少量关键部件，而不使用所有像素。其优点是减少特征数量、避免直接建模完整物体的复杂外观变化；缺点是丢弃部分图像信息，并要求选出的部件具有足够的类别区分性。部件数量少并不意味着搜索一定快，计算量还与部件间的连接结构有关。

## 2. 部件连接结构与计算复杂度

设有 \(P\) 个部件，每个部件有 \(N\) 个候选位置。直接枚举位置组合需要 \(N^P\) 种可能。

### 条件独立性

对于中心部件 \(L\) 和另外两个部件 \(2,3\)，若给定 \(L\) 的位置后，另两个部件条件独立，则

$$
P(x_2,x_3\mid x_L)=P(x_2\mid x_L)P(x_3\mid x_L).
$$

这里 \(x_L,x_2,x_3\) 分别表示部件的位置。总评分可以写成

$$
S(x_L,x_2,x_3)=A_L(x_L)+A_2(x_2)+A_3(x_3)+S_{L2}(x_L,x_2)+S_{L3}(x_L,x_3),
$$

其中 \(A\) 为外观评分，\(S_{L2},S_{L3}\) 为部件间的形状评分。固定 \(x_L\) 后，可分别优化 \(x_2\) 和 \(x_3\)，把三部件搜索从直接枚举的 \(O(N^3)\) 降为 \(O(N^2)\)。

### 常见连接方式

| 结构 | 连接关系 | 课件给出的典型复杂度 |
|---|---|---|
| Constellation（星座模型） | 多个部件之间密集连接 | 六部件例为 \(O(N^6)\) |
| Star Shape（星形模型、1-fan） | 其他部件只与一个中心连接 | \(O(N^2)\) |
| 2-fan | 以两个中心部件约束其他部件 | \(O(N^3)\) |
| Tree（树形模型） | 部件构成树，子树可分开推断 | \(O(N^2)\) |
| Bag of Features | 不显式建模部件间位置关系 | 依具体匹配方法而定 |
| Hierarchy（层次模型） | 低级特征逐层组合为子部件、部件、物体 | 依具体结构而定 |
| Sparse Flexible Model | 只保留选定的稀疏连接 | 依具体结构而定 |

**关键结论**：连接越丰富，通常能描述更多相对位置约束，但精确推断也可能更昂贵。一般图的推断复杂度与变量消元过程中形成的团结构有关；树形和星形模型有利于高效推断。

课件中的 ROC 对比显示：加入空间结构通常比完全不使用结构更好；但增加连接也带来模型复杂度，因此不是连接越多就一定越优。

## 3. 部件的外观表示

模型可用不同方式描述局部外观：

- **SIFT**：用关键点邻域的梯度方向直方图形成局部描述子。
- **PCA**：把图像块投影到低维主成分空间，压缩主要外观变化。
- **Decision Trees**：通过一系列局部像素或特征测试，对外观进行快速分类或匹配。

这些技术解决的是“局部区域长什么样”，不直接解决“部件之间如何排列”。

## 4. 生成式部件概率模型与 EM 学习

设 \(o\) 表示物体类别，\(a\) 表示候选部件外观，\(s\) 表示部件形状配置，\(h\) 表示候选图像区域到模型部件的**对应分配（Assignment）**。

课件采用最佳分配近似，将外观与位置建模为

$$
P(a,s\mid o)\approx\max_h P(a\mid h,o)\,p(s\mid h,o)\,p(h\mid o).
$$

这里的 \(\max_h\) 表示只保留最佳匹配；严格的概率边缘化一般是对 \(h\) 求和。三个因子分别描述外观符合程度、形状符合程度和分配的先验。

对于形状，常用联合位置分布（如 Gaussian）描述典型部件位置及其变化：

$$
p(s\mid o)=\mathcal N(s;\mu,\Sigma),
$$

其中 \(\mu\) 是位置均值，\(\Sigma\) 是协方差。该式是常见建模形式，具体分布取决于模型设定。

### EM（Expectation-Maximization）

训练图像中通常没有逐个标注“哪个候选区域属于哪个部件”，所以 \(h\) 是隐变量。EM 交替进行：

1. **E-step**：固定参数 \(\theta\)，估计每个候选分配的后验概率 \(q_i(h)=P(h\mid I_i,\theta)\)。
2. **M-step**：将上述概率作为权重，重新估计部件外观、位置均值和协方差等参数。

例如，若 \(X_i(h)\) 表示图像 \(I_i\) 在分配 \(h\) 下的部件位置向量，位置均值的加权更新可写为

$$
\mu^{\mathrm{new}}=
\frac{\sum_i\sum_hq_i(h)X_i(h)}{\sum_i\sum_hq_i(h)}.
$$

EM 不断更新匹配概率和模型参数，以提升训练数据的似然；它与后面 Latent SVM 的交替优化思想相似，但两者的目标函数不同。

## 5. Distance Transform 与上包络线

### 距离变换的定义

普通 **Distance Transform（距离变换）**对目标点集合 \(\mathcal S\) 计算每个位置到最近目标点的距离：

$$
D(x)=\min_{y\in\mathcal S}d(x,y).
$$

它的输出是整个空间上的**距离场**，而不只是两点之间的单个距离。

部件匹配使用 **Generalized Distance Transform（广义距离变换）**，把外观评分也纳入搜索。对于一维平方形变惩罚：

$$
D(x)=\max_y\bigl[A_2(y)-(x-y)^2\bigr],
$$

其中 \(x\) 是中心部件的参考位置，\(y\) 是第二个部件的候选位置，\(A_2(y)\) 是其外观评分。\(D(x)\) 表示在参考位置 \(x\) 下，允许另一部件移动后所能取得的最佳分数。

### 为什么能加速

固定 \(y\) 后：

$$
f_y(x)=A_2(y)-(x-y)^2
$$

是一条开口向下的抛物线。对所有 \(y\) 取最大值，就是这些抛物线的 **Upper Envelope（上包络线）**。直接计算所有 \(N\) 个位置的最大值需要 \(O(N^2)\)；由于抛物线有相同的二次项系数，可以维护它们的有效区间与交点，在一维以 \(O(N)\) 计算整个结果。

注意：**距离变换是数学运算，线性时间算法是计算该变换的方法**；不是“取最大值”本身自动降低复杂度。

## 6. 其他基于部件的方法

### Hierarchical Representation（层次表示）

按层次组合图像结构：

$$
\text{Pixels}\rightarrow\text{Pixel Groupings}\rightarrow\text{Parts}\rightarrow\text{Object}.
$$

它使用多尺度和可组合的局部结构表示复杂物体。

### Stochastic Grammar of Images（图像随机语法）

采用概率化的 AND–OR 结构：

- **AND-node**：指定某一结构由哪些子部件共同组成。
- **OR-node**：在多个可选部件形式或结构中选择一种。
- **Leaf-node**：底层图像特征或基本结构。

**Stochastic** 表示不同生成或组合规则可具有不同概率。该模型不仅考虑部件的位置，还表示物体的组成规则及结构变化。

### Implicit Shape Model（隐式形状模型，ISM）

ISM 通过局部特征对目标中心位置投票，隐式表达物体结构：

1. 建立 **Visual Codebook**（视觉码本），把相似局部特征对应到 Visual Codewords。
2. 在训练阶段记录局部特征相对物体中心的位移分布。
3. 在测试图像中匹配局部特征，并根据位移对物体中心投票。
4. 在投票空间寻找集中的位置，形成检测假设，并可进一步支持分割。

**ISM 与显式 Part-based Model 的区别**：ISM 将形状知识储存在码字关联的位移投票中，不必显式建立所有部件两两之间的连接。

## 7. HOG 特征、HOG Pyramid 与 HOG Filter

### HOG（Histogram of Oriented Gradients）

**HOG 是固定的特征提取过程**，使用局部梯度方向直方图描述图像形状。给定图像 \(I\)：

$$
G_x=\frac{\partial I}{\partial x},\quad
G_y=\frac{\partial I}{\partial y},\quad
m=\sqrt{G_x^2+G_y^2},\quad
\theta=\operatorname{atan2}(G_y,G_x).
$$

将图像分为小 **Cell**（常见为 \(8\times8\) 像素），用梯度幅值为权重统计方向直方图；将相邻 Cell 组合成 **Block** 做归一化，再形成整张特征图：

$$
H=\mathcal H(I),\qquad H\in\mathbb R^{h\times w\times d}.
$$

其中 \(\mathcal H\) 是 HOG 提取算子，\(h,w\) 是特征图空间尺寸，\(d\) 是单位置特征维度。经典 DPM 实现常用 31 维 HOG 变体；方向直方图的 Bin 数不等于最终特征维数。

**HOG Pyramid** 将图像缩放到多个尺度后分别提取 HOG 特征，用于检测不同大小的目标。

### HOG Filter

**HOG Filter 是通过训练学习到的权重张量**，并非 HOG 算子本身：

$$
F\in\mathbb R^{h_f\times w_f\times d},\qquad
S(p)=\langle F,\phi(p,H)\rangle.
$$

其中 \(\phi(p,H)\) 是 HOG 金字塔中位置和尺度 \(p\) 对应的特征窗口，\(S(p)\) 是 Filter 与该窗口逐元素乘积求和后的匹配评分。

**HOG + Linear SVM** 将候选窗口的 HOG 特征视为向量，用线性 SVM 学习权重 \(w\) 和偏置 \(b\)：

$$
f(x)=w^\top x+b.
$$

将 \(w\) 恢复为特征窗口的空间形状，就得到可在 HOG 特征图上滑动匹配的 HOG Filter。训练中可用 **Hard Negative Mining（困难负样本挖掘）**：反复收集被误判为目标的背景区域作为新负样本，优化分类器。

## 8. DPM（Deformable Part Model）模型结构

**DPM（可变形部件模型）**将全局模板、多个局部部件模板和形变约束结合起来。一个物体类别可由多个 **Components（子模型）**组成，以适应不同外观和姿态。

每个 Component 具有：

- **Root Filter** \(F_0\)：在较低分辨率的 HOG 特征图上匹配整个物体。
- **Part Filters** \(F_1,\ldots,F_n\)：在更高分辨率上匹配局部区域。
- **Deformation Model**：规定部件偏离参考位置的代价。

### Object Hypothesis 与评分

一个候选物体的配置表示为

$$
z=(p_0,p_1,\ldots,p_n),
$$

其中 \(p_0\) 为 Root 的位置和尺度，\(p_i\) 为第 \(i\) 个 Part 的位置（在相应特征金字塔尺度上）。

一般的 DPM 评分为

$$
\operatorname{score}(z)
=\sum_{i=0}^{n}\langle F_i,\phi(H,p_i)\rangle
-\sum_{i=1}^{n}C_i(\Delta x_i,\Delta y_i),
$$

其中 \(\Delta x_i,\Delta y_i\) 是 Part 相对于 Root 所确定的参考位置（Anchor Position）的偏移。典型形变代价取

$$
C_i(\Delta x_i,\Delta y_i)
=a_i\Delta x_i^2+b_i\Delta x_i
+c_i\Delta y_i^2+d_i\Delta y_i.
$$

\(a_i,b_i,c_i,d_i\) 为训练参数；一次项允许最优偏移并不恰好等于零。把全部 Filter 权重与形变参数拼接为 \(\beta\)，全部对应特征拼接（对形变特征取负号）为 \(\Psi(H,z)\)，便可统一写成

$$
\operatorname{score}(z)=\beta^\top\Psi(H,z).
$$

## 9. DPM 检测：Max-convolution 与 Distance Transform

固定 Root 位置 \(p_0\) 后，各个 Part 可以分别寻找最佳位置，因此

$$
S(p_0)=R_0(p_0)+\sum_{i=1}^{n}
\max_{p_i}\left[R_i(p_i)-C_i(p_i,a_i(p_0))\right],
$$

其中 \(R_0\) 为 Root 的 HOG 响应，\(R_i\) 为第 \(i\) 个 Part 的响应，\(a_i(p_0)\) 为该 Root 位置对应的 Part Anchor，\(C_i\) 是实际位置相对 Anchor 的形变代价。

对应的 **Max-plus Convolution（最大加法卷积，常简称 Max-convolution）**为

$$
D(x)=\max_y[R(y)+g(x-y)],\qquad g(\delta)=-C(\delta).
$$

普通卷积做“乘积求和”，Max-plus Convolution 做“求和后取最大值”。当 \(C\) 是可分离的二次形变代价时，可使用广义 Distance Transform 快速计算变换后的 Part 响应图。

完整检测逻辑：

1. 计算多尺度 HOG 特征金字塔。
2. 计算 Root Filter 与各 Part Filter 的响应图。
3. 对 Part 响应图进行距离变换，得到各个 Anchor 下的最佳响应。
4. 将 Root 响应与最佳 Part 响应相加，得到 Root 综合评分图。
5. 从高分位置生成检测结果，并进行必要的重复检测处理。

## 10. DPM 训练：Latent SVM

训练数据通常标注物体类别和 **Bounding Box**，但不单独标注每个 Part 的准确位置。因此 Root 的微小偏移、Part 位置等被视为 **Latent Variables（隐变量）**。

设 \(x\) 为训练样本，\(\beta\) 为模型参数，\(z\in Z(x)\) 为允许的隐变量配置，DPM 的 Latent SVM 评分为

$$
f_\beta(x)=\max_{z\in Z(x)}\beta^\top\Phi(x,z).
$$

其中 \(\Phi(x,z)\) 为给定配置下的特征向量。采用类似 SVM 的正则化与 Hinge Loss：

$$
L(\beta)=\frac12\|\beta\|^2+C\sum_{i=1}^{m}\max\bigl(0,1-y_i f_\beta(x_i)\bigr),
$$

其中 \(m\) 是样本数、\(y_i\in\{-1,+1\}\) 是标签、\(C\) 是损失权重。由于正样本的隐变量未知，优化整体上并非普通线性 SVM 的简单凸优化问题。

### 训练步骤

1. **Root 初始化**：利用标注框中的正样本训练初始 Root Filter，并允许 Root 在与 Ground Truth 足够重叠的区域内微调位置。
2. **Part 初始化**：在 Root Filter 权重中寻找能量较高的局部矩形区域作为 Part 的初始位置与大小；选中后抑制该区域再继续选取。课件介绍的设置使用预定的 6 个 Parts。
3. **交替优化**：固定当前模型，寻找正样本的最佳隐变量 \(z_i^*\)；再固定这些配置，更新模型参数 \(\beta\)，并进行 Hard Negative Mining。

正样本隐变量更新为

$$
z_i^*=\arg\max_{z\in Z(x_i)}\beta^\top\Phi(x_i,z).
$$

### Part 的 Anchor 如何确定？

**Anchor Position 是初始化阶段从 Root Filter 选定的局部区域位置所确定的参考偏移**，通常相对 Root 固定；训练过程中优化的是 Part Filter 权重、形变参数，以及不同训练图像中 Part 的实际匹配位置。

要区分：

| 概念 | 含义 |
|---|---|
| Anchor | 相对于 Root 的参考位置 |
| Actual Part Position | 当前图像中通过评分最大化选出的部件位置 |
| Deformation Parameters | 相对于 Anchor 的偏移代价参数 |

因此，**Part 不一定对应有明确语义名称的部件**；它是对分类有帮助的可学习局部模板。

## 11. 模型可视化与实验评价

课件展示了汽车、瓶子等类别学习出的 **Root Filters、Part Filters 和 Deformation Models**：Root 捕捉整体轮廓，Parts 捕捉局部结构，形变可视化表现相对位置的允许变化。不同 Component 可以对应不同的外观模式。

检测结果包含正确检测与误检。评价中使用 **Precision（精确率）**、**Recall（召回率）** 和 Precision–Recall 曲线：

$$
\mathrm{Precision}=\frac{TP}{TP+FP},\qquad
\mathrm{Recall}=\frac{TP}{TP+FN}.
$$

其中 \(TP\) 是正确检测，\(FP\) 是误检，\(FN\) 是漏检。**Average Precision（AP）**概括某类别 Precision–Recall 曲线的性能；其具体计算方式依赖评测协议。曲线越靠右上通常越好。

课件报告了当时 PASCAL VOC 目标检测实验中的竞争性表现。这些结果反映方法在其历史评测条件下的效果，不能直接视为当前检测算法的性能结论。

## 12. 总结

本章可以按三条主线理解：

| 主线 | 关键问题 | 主要技术 |
|---|---|---|
| 表示 | 物体由哪些部件组成，部件如何排列？ | Part-based Model、Star/Tree、AND–OR、ISM |
| 匹配 | 如何在图像中找到最佳部件配置？ | Appearance + Shape、Distance Transform、Max-convolution |
| 学习 | 如何只用有限标注学到外观与结构？ | EM、HOG + SVM、DPM、Latent SVM |

**DPM 的核心统一式**：

$$
\boxed{\text{Detection Score}=\text{Root Appearance}+\text{Part Appearance}-\text{Deformation Cost}}
$$

通过 HOG 表示外观、用形变代价表达结构、用广义距离变换加速匹配，并用 Latent SVM 从边界框标注中学习 Root、Part 及形变参数，DPM 将传统基于部件的识别思想整合为完整的物体检测方法。
