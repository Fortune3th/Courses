# 物体识别：统计建模与三维模型匹配

## 1. 物体识别的基本问题

物体识别（Object Recognition）可分为两类：

- **物体类别识别（Object Categorization）**：判断图像属于什么类别，要求适应同类物体之间的差异。
- **特定物体识别（Specific Object Recognition）**：判断图像中是否出现了**之前建立过模型的同一个物体**，重点克服视角、光照和遮挡变化，不以类内差异为主要目标。

课件将方法分成三个环节：

1. **Representation（表示）**：用什么信息描述物体。
2. **Learning（学习）**：如何根据训练图像建立模型。
3. **Recognition（识别）**：如何用模型识别新图像。

## 2. 统计视角：生成式与判别式

利用 Bayes 公式，二分类的后验概率比可以写成：

$$
\frac{p(C\mid I)}{p(\neg C\mid I)}
=
\frac{p(I\mid C)}{p(I\mid\neg C)}
\frac{p(C)}{p(\neg C)}
$$

其中：

- $I$：输入图像；$C$：目标类别；$\neg C$：不属于该类别。
- $p(C\mid I)$：**Posterior（后验）**，看过图像后属于该类别的概率。
- $p(I\mid C)$：**Likelihood（似然）**，假设属于该类别，观察到这张图像的可能性。
- $p(C)$：**Prior（先验）**，尚未观察当前图像时对类别的概率判断。

### 判别式（Discriminative）

直接学习 $p(C\mid I)$ 或决策边界，重点是**区分类别**，通常需要正、负样本。

### 生成式（Generative）

学习 $p(I\mid C)$ 和类别先验 $p(C)$，即建模**该类别的图像通常如何产生或分布**，再通过 Bayes 规则推断类别。

这里的“生成式”指概率建模，不等同于一定要生成可见图片。

## 3. Representation：如何表示物体

### 3.1 外观与几何位置

- **Appearance only**：仅考虑局部外观特征，忽略各部件之间的排列关系。
- **Location + Appearance**：既考虑局部外观，也考虑相对位置与空间结构。

局部外观相似并不足以说明物体相同；几何结构能够提供额外约束。

### 3.2 不变性（Invariance）

识别系统希望对以下变化具有一定鲁棒性：

- 视角（Viewpoint）
- 光照（Illumination）
- 遮挡（Occlusion）
- 尺度（Scale）
- 形变（Deformation）
- 杂乱背景（Clutter）

### 3.3 全局与局部表示

- **Global / Sub-window**：对整个图像或滑动窗口内的内容建模。
- **Part-based**：将物体分解成部件，分别描述外观和相对位置。
- **Sparse / Dense**：只利用稀疏特征点，或利用密集区域、像素特征。

## 4. Learning：模型如何学习

### 4.1 学习目标

课件强调：难以手工规定复杂物体类别的所有差异，因此让模型从数据中学习有区分力的特征。

- 生成式方法侧重概率模型的似然。
- 判别式方法侧重分类性能或相应训练目标。

### 4.2 监督级别（Level of Supervision）

不同标注提供不同强度的监督：

| 标注 | 提供的信息 |
|---|---|
| 图像级标签（Image Label） | 图中是否包含某类别 |
| 边界框（Bounding Box） | 物体的大致位置 |
| 分割标注（Segmentation） | 哪些像素属于物体 |
| 部件标签（Part Label） | 物体各部件的位置或类别 |

### 4.3 批处理与增量学习

- **Batch Learning**：使用已有数据集中训练。
- **Incremental Learning**：数据或任务逐步到来，模型持续更新。

增量学习可以进一步区分：

- **Class-Incremental**：增加新类别，通常需要在同一分类空间区分新旧类别。
- **Domain-Incremental**：类别/任务大体相同，但输入数据分布改变。
- **Task-Incremental**：增加新的任务；任务身份在训练或测试时是否已知，取决于具体设定。

**任务增量与类别增量的核心区别**：前者关注新任务的持续学习，后者关注类别集合的扩展。

### 4.4 训练数据问题

- **Overfitting（过拟合）**：模型记住训练样本细节，不能很好泛化。
- **Negative Samples（负样本）**：不属于目标类别的图像，帮助判别式模型学习决策边界。
- **Priors（先验）**：训练前已有的结构性假设或概率偏好，可用于约束学习；与 Bayes 公式中的类别先验相关，但并非所有“先验”都专指类别出现概率。

## 5. 特定三维物体识别的整体流程

课件讨论的经典方法以 **Rothganger 等人的多视角局部特征模型** 为主。

### 离线：Model Learning

$$
\text{多视角图像}
\longrightarrow \text{局部特征匹配}
\longrightarrow \text{三维结构恢复}
\longrightarrow \text{几何优化}
\longrightarrow \text{三维特征模型}
$$

### 在线：Recognition

$$
\text{测试图像}
\longrightarrow \text{特征匹配}
\longrightarrow \text{姿态假设}
\longrightarrow \text{投影验证}
\longrightarrow \text{识别结果}
$$

这里的三维模型**不一定是完整的三角网格**，可以是附带局部外观描述子的稀疏三维特征点集合。

## 6. 局部特征：检测、适应与描述

### 6.1 Interest Point Detection

从图像中寻找可重复检测的关键点或局部区域。课件列出：

- Difference of Gaussian（DoG）
- Harris–Laplacian
- Kadir–Brady
- Laplacian

检测器主要回答“**特征在哪里**”，描述子回答“**这个位置附近长什么样**”。

### 6.2 图像梯度

设 $I(x,y)$ 为像素 $(x,y)$ 的灰度值，中心差分近似为：

$$
I_x(x,y)\approx\frac{I(x+1,y)-I(x-1,y)}{2}
$$

$$
I_y(x,y)\approx\frac{I(x,y+1)-I(x,y-1)}{2}
$$

梯度幅值和方向：

$$
m(x,y)=\sqrt{I_x^2+I_y^2}
$$

$$
\theta(x,y)=\operatorname{atan2}(I_y,I_x)
$$

中心差分跨越左右（或上下）两个像素间距，因此分母为 $2$；它利用两侧信息近似当前位置的导数。

### 6.3 尺度与方向适应

SIFT 在关键点的选定尺度上统计周围像素的梯度方向直方图，利用平滑后直方图的峰值确定主方向。

- **尺度适应**：尽量使不同拍摄距离下的局部区域可比较。
- **方向适应**：将局部区域对齐到统一的主方向，减弱图像旋转的影响。

### 6.4 SIFT 描述子

1. 取关键点周围的局部区域，并进行尺度、方向归一化。
2. 在局部区域内计算像素梯度。
3. 划分为 $4\times4$ 个子区域。
4. 每个子区域统计 **8 个方向区间**的梯度直方图，通常按梯度幅值加权。
5. 拼接得到 $4\times4\times8=128$ 维描述子。

**每个像素贡献梯度信息；一个格子将多个像素的梯度汇总成 8 维统计量。**

### 6.5 Affine Adaptation（仿射适应）

不同视角可能使同一局部区域发生倾斜、拉伸。局部仿射近似为：

$$
\mathbf{x}'=A\mathbf{x}+\mathbf{t}
$$

其中 $A$ 是二维线性变换，$\mathbf{t}$ 是平移。

课件给出的步骤：

1. 使用 **Second Moment Matrix（二阶矩矩阵）** 定义椭圆形局部区域。
2. 选取规范主方向，消除方向歧义。
3. 将椭圆区域归一化到标准区域（课件称 *unit square*）。

二阶矩矩阵可写为：

$$
G=\sum_{(x,y)\in\Omega}w(x,y)
\begin{bmatrix}
I_x^2&I_xI_y\\
I_xI_y&I_y^2
\end{bmatrix}
$$

其中 $\Omega$ 是局部窗口，$w$ 是加权函数。$G$ 的特征向量反映主要梯度变化方向，特征值反映对应方向上的变化强度；利用这些信息可估计局部区域的形状。**这是对课件步骤的数学补充，不是课件原文推导。**

归一化的目的：使不同视角观察到的同一局部表面更容易匹配。

## 7. 三维模型学习：SfM 与 Affine Factorization

### 7.1 多视角匹配

从 $N$ 个不同视角采集图像，匹配相邻视角的局部特征，建立跨视角对应关系。

### 7.2 Affine Structure from Motion

在仿射相机模型下，二维观测可表示为：

$$
\mathbf{x}_{ij}=A_i\mathbf{X}_j+\mathbf{t}_i
$$

其中：

- $\mathbf{X}_j$：第 $j$ 个三维点。
- $\mathbf{x}_{ij}$：该点在第 $i$ 张图像中的二维位置。
- $A_i$：第 $i$ 个相机的 $2\times3$ 仿射投影部分。
- $\mathbf{t}_i$：第 $i$ 张图像中的平移。

### 7.3 Tomasi–Kanade Affine Factorization（1992）

将多张图像中对应点的二维坐标按行堆叠，得到观测矩阵 $W$。若有 $F$ 个视角、$P$ 个完整跟踪点，则：

$$
W\in\mathbb{R}^{2F\times P}
$$

减去各视角的平移（中心化）后，理想仿射模型满足：

$$
\widetilde W=RS
$$

其中：

- $R\in\mathbb{R}^{2F\times3}$：相机运动相关因子。
- $S\in\mathbb{R}^{3\times P}$：三维结构相关因子。

因此：

$$
\operatorname{rank}(\widetilde W)\leq3
$$

使用 SVD 并保留前三个奇异值，可求得秩 3 的近似分解：

$$
\widetilde W\approx U_3\Sigma_3V_3^\top
$$

$$
\widehat R=U_3\Sigma_3^{1/2},\qquad
\widehat S=\Sigma_3^{1/2}V_3^\top
$$

**重要限制**：分解存在可逆仿射变换歧义；直接得到的并不是唯一的真实欧氏三维结构，需要额外几何约束。

这属于经典的 **SfM（三维重建）** 方法。现代通用三维重建更常使用透视相机模型下的 SfM 与 BA；Affine Factorization 仍有教学、理论分析和特定近似场景的价值。

### 7.4 RANSAC 与几何优化

课件还提到：

- **RANSAC**：排除错误匹配。
- **Connected Components（连通分量）**：整理彼此连通的匹配或重建部分。
- **Bundle Adjustment（BA）**：联合优化相机和三维结构，减小重投影误差。
- **Euclidean Upgrade（欧氏升级）**：在零 skew、方形像素等相机假设下，进一步恢复欧氏几何约束。

典型重投影误差形式：

$$
E=\sum_{(i,j)\in\mathcal O}
\left\|\mathbf{x}_{ij}-\pi(P_i,\mathbf X_j)\right\|^2
$$

其中 $\mathcal O$ 为实际可见的相机—点对应集合，$P_i$ 为第 $i$ 个相机参数，$\pi$ 为投影函数。

## 8. Recognition：如何用三维模型识别新图像

### 8.1 特征匹配

从测试图像提取关键点和描述子，与模型中保存的描述子匹配，获得候选的 **2D–3D 对应关系**：

$$
\mathbf X_j\leftrightarrow\mathbf x_j
$$

其中 $\mathbf X_j$ 是模型中的三维特征点，$\mathbf x_j$ 是测试图像中的二维观测。

### 8.2 Generate Hypothesis（生成假设）

利用少量对应关系，估计物体与相机之间的候选几何变换 $M$。

**Hypothesis 指候选姿态/投影关系**：假设模型以某个位置和朝向出现在测试图像中。由于匹配可能错误，因此会产生多个候选假设。

课件特别指出：在其**仿射相机 + 仿射局部区域**的设定下，可以用两个局部区域匹配生成假设；这不适用于任意相机模型或普通点匹配。

### 8.3 Verify Hypothesis（验证假设）

固定候选变换 $M$，将模型中其他三维特征点投影到测试图像：

$$
\widehat{\mathbf x}_j=\pi(M\mathbf X_j)
$$

比较预测投影位置与实际匹配位置：

$$
E(M)=\sum_{j=1}^{N}
\left\|\mathbf x_j-\pi(M\mathbf X_j)\right\|^2
$$

这里 $N$ 是参与验证的对应点数，$\pi$ 是三维到二维的投影操作。

**为什么还要投影？** 因为外观描述子只能提出“这两个点可能对应”，不能证明这些对应点满足同一个三维几何关系。投影后才能在统一的二维坐标空间中计算误差。

### 8.4 Select and Recognize

- 比较候选假设的几何一致性、重投影误差及有效匹配支持。
- 选择最可信的假设。
- 若满足识别阈值，输出物体身份及估计姿态。

**生成假设**使用少量匹配点求 $M$；**验证假设**使用其他匹配点检查这个 $M$ 是否合理。

## 9. 核心结论

1. **类别识别**主要学习类别之间的统计差异；**特定物体识别**可以利用预先建立的三维特征模型。
2. **Keypoint** 定位局部特征；**Descriptor** 汇总邻域外观；**Affine Region** 进一步提供局部几何形状。
3. **Affine Factorization** 从多视角二维对应点恢复仿射意义下的三维结构，是经典 SfM 方法。
4. **BA** 用重投影误差优化三维模型与相机参数。
5. **Recognition** 的关键不是只看描述子相似度，而是检验匹配是否满足统一的三维投影几何。

最终流程：

$$
\underbrace{\text{多视角特征}\rightarrow\text{SfM}\rightarrow\text{BA}}_{\text{建立模型}}
\quad\Longrightarrow\quad
\underbrace{\text{测试图像匹配}\rightarrow\text{姿态假设}\rightarrow\text{重投影验证}}_{\text{识别物体}}
$$
