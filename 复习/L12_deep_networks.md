# 深度网络与视觉识别

> 覆盖深度卷积网络、Transformer、图像识别、目标检测与语义分割。重点是各网络的**任务、结构、核心思想及区别**。实验数据只表示文中给出的结果，不代表当前模型排名。

## 1. 整体框架

| 任务 | 输入 | 输出 | 课件涉及模型 |
|---|---|---|---|
| Image Classification（图像分类） | 图像 | 图像类别 | CNN、ViT |
| Object Detection（目标检测） | 图像 | 多个物体的类别及边界框 | Faster R-CNN、SSD、YOLO、DETR |
| Semantic Segmentation（语义分割） | 图像 | 每个像素的类别 | U-Net、DFN、BiSeNet |

语义分割**不区分同类别的不同实例**，这一点与实例分割（Instance Segmentation）不同。

## 2. CNN 基础组件

### Convolution（卷积）

CNN 通过局部卷积核提取图像特征。实际深度学习框架中的所谓卷积通常按 **cross-correlation（互相关）** 实现，即卷积核不翻转。

单输入、单输出通道的离散计算为：

$$
Y(i,j)=\sum_{u=0}^{K_h-1}\sum_{v=0}^{K_w-1}W(u,v)X(i+u,j+v)+b
$$

其中，$X$ 为输入特征图，$W$ 为卷积核，$b$ 为偏置，$K_h,K_w$ 为卷积核高度和宽度，$(i,j)$ 是输出位置。多通道卷积还需对输入通道求和。

输出空间尺寸（不考虑 dilation）为：

$$
H_{\mathrm{out}}=\left\lfloor\frac{H+2P-K}{S}\right\rfloor+1
$$

其中 $H$ 为输入长度，$P$ 为 padding，$K$ 为卷积核尺寸，$S$ 为 stride；宽度方向同理。

**$1\times1$ 卷积**：在每个空间位置混合各输入通道的信息，可改变通道数，不负责直接整合相邻空间位置。

### Pooling（池化）

- **Max Pooling**：在局部窗口取最大值。
- **Average Pooling**：在局部窗口取平均值。

通常用于缩小空间分辨率、减少计算开销；普通池化不会直接改变通道数。

### Activation Function（激活函数）

$$
\operatorname{Sigmoid}(x)=\frac{1}{1+e^{-x}}
$$

$$
\tanh(x)=\frac{e^x-e^{-x}}{e^x+e^{-x}}
$$

$$
\operatorname{ReLU}(x)=\max(0,x)
$$

$$
\operatorname{LeakyReLU}(x)=\begin{cases}x,&x\geq0\\ \alpha x,&x<0\end{cases}
$$

其中 $\alpha>0$ 是负半轴斜率。激活函数引入非线性，使堆叠的网络能够学习非线性映射。

### Softmax 与 Loss

对于 $C$ 个类别的 logits $z_1,\ldots,z_C$：

$$
P(y=i\mid z)=\frac{e^{z_i}}{\sum_{j=1}^{C}e^{z_j}}
$$

常见损失包括分类用的 Cross-Entropy（交叉熵）与回归用的 MSE（均方误差）：

$$
L_{\mathrm{CE}}=-\sum_{i=1}^{C}y_i\log p_i
$$

$$
L_{\mathrm{MSE}}=\frac1N\sum_{n=1}^{N}(\hat y_n-y_n)^2
$$

其中 $y_i$ 为真实类别的 one-hot 分量，$p_i$ 为预测类别概率；$N$ 为回归样本数。

### Normalization（归一化）

归一化的一般形式：

$$
\hat x=\frac{x-\mu}{\sqrt{\sigma^2+\varepsilon}},\qquad y=\gamma\hat x+\beta
$$

其中 $\mu,\sigma^2$ 为指定统计范围上的均值和方差，$\varepsilon$ 为数值稳定项，$\gamma,\beta$ 为可学习的缩放与平移参数。

对 CNN 的 $N\times C\times H\times W$ 特征张量：

| 方法 | 典型统计范围 | 核心区别 |
|---|---|---|
| Batch Normalization（BN） | 每个通道的 $N,H,W$ | 依赖批内统计 |
| Layer Normalization（LN） | 每个样本的指定特征维度；CNN 常跨 $C,H,W$ | 不依赖其他样本 |
| Instance Normalization（IN） | 每个样本、每个通道的 $H,W$ | 各实例通道独立 |
| Group Normalization（GN） | 每个样本、每组通道及其 $H,W$ | 通道分组统计 |

## 3. 经典 CNN 结构与注意力模块

### Inception V1（GoogLeNet）

在同一层设置多个并行分支，使用不同尺寸的卷积核（以及池化）提取不同尺度特征，再沿通道维拼接。

- $1\times1$ 卷积可以作为通道降维手段，降低较大卷积核的计算量。
- **核心思想：并行提取并融合多尺度特征。**

### ResNet（残差网络）

通过 Shortcut（捷径连接）学习残差映射：

$$
H(x)=F(x)+x
$$

这里 $x$ 是输入，$F(x)$ 是残差分支学习的变换；实际残差块可在相加后再使用激活函数。

反向传播时，加法连接提供了一条更直接的梯度传播路径，有助于优化较深网络、缓解深层网络的退化问题。当尺寸不匹配时，可以使用投影连接（如 $1\times1$ 卷积）调整维度。

**ResNet 的 Skip Connection 通常是逐元素相加；U-Net 的同名连接通常是通道拼接。**

### SENet（Squeeze-and-Excitation Network）

通过 Channel Attention（通道注意力）重新加权特征：

1. **Squeeze**：Global Average Pooling 汇总每个通道的空间信息。
2. **Excitation**：学习通道权重（典型结构为两层全连接映射及 Sigmoid）。
3. **Scale**：按通道乘以对应权重。

$$
\widetilde X_c=\alpha_cX_c
$$

其中 $X_c$ 为第 $c$ 通道的特征，$\alpha_c$ 为通道权重。

### CBAM（Convolutional Block Attention Module）

在 Channel Attention 之外进一步加入 Spatial Attention（空间注意力），实现**先关注重要通道，再关注重要空间区域**（经典 CBAM 的顺序）。与 Transformer 的 Self-Attention 不同，它主要对已有特征进行加权，并非显式计算所有 Token 之间的两两注意力。

## 4. Transformer 与 ViT

### Transformer

Transformer 使用 Attention 建模序列中不同位置的信息关系。Scaled Dot-Product Attention 定义为：

$$
\operatorname{Attention}(Q,K,V)=\operatorname{Softmax}\!\left(\frac{QK^{\mathsf T}}{\sqrt{d_k}}\right)V
$$

其中 $Q,K,V$ 为 Query、Key、Value，$d_k$ 为 Key 的特征维度。Multi-Head Attention 使用多个注意力头提取不同关系；位置编码补充位置信息。

### ViT（Vision Transformer）

原始 ViT 的分类流程：

```text
图像 → Patch 划分 → Patch Embedding + Positional Embedding
     → 加入 CLS Token → Transformer Encoder → 分类头 → 图像类别
```

- **Patch Embedding**：将图像块映射为 Token 向量。
- **Positional Embedding**：补充空间位置信息。
- **CLS Token**：用于汇总分类所需的图像信息。
- **Transformer Encoder**：通过 Self-Attention 建模不同图像块之间的关系。

课件同时比较了传统 HOG+SVM 的“手工特征提取 + 分类器”流程与 CNN 的端到端特征学习流程。

## 5. Object Detection（目标检测）

目标检测输出每个物体的类别及 Bounding Box（边界框）。基本指标 IoU 为：

$$
\operatorname{IoU}(A,B)=\frac{|A\cap B|}{|A\cup B|}
$$

$A$ 和 $B$ 为两个边界框，分子、分母分别是其交集与并集的面积。

### Faster R-CNN：Two-stage Detector

```text
图像 → CNN Backbone → Feature Map
                      ↓
                 RPN 产生候选框
                      ↓
              RoI Pooling / RoI 特征
                      ↓
               分类 + 边界框回归
```

- **Backbone**：共享卷积特征提取。
- **RPN（Region Proposal Network）**：判断候选区域是否包含物体，并回归候选框。
- **RoI Pooling**：将不同大小的候选区域映射为固定尺寸特征。
- **Detection Head**：判断类别并进一步修正边界框。

**两阶段的关键：先生成 Region Proposals，再对候选区域分类与定位。**

### SSD：Single Shot MultiBox Detector

SSD 属于 One-stage Detector（单阶段目标检测器）：

- 使用**多尺度特征图**检测不同大小的物体。
- 在特征图不同位置预设 **Default Boxes**，预测类别及框的修正量。
- 通过 NMS（Non-Maximum Suppression）减少重复框。

**SSD = 多尺度特征图 + Default Boxes + 直接分类与回归。**

### YOLO：You Only Look Once

**YOLOv1** 将图像划分为 $S\times S$ 个网格，每个网格预测 $B$ 个边界框及一组类别条件概率：

$$
\text{Output shape}=S\times S\times(5B+C)
$$

其中 $C$ 为类别数，每个边界框包含 $(x,y,w,h,\text{confidence})$。原始 YOLOv1 使用 $S=7$、$B=2$、$C=20$，输出为 $7\times7\times30$。

训练中，物体中心所属网格负责该目标；其候选框中由与 Ground Truth 的 IoU 最大者负责定位训练。YOLOv1 定义框置信度为：

$$
\operatorname{Confidence}=P(\mathrm{Object})\cdot\operatorname{IoU}(\mathrm{Pred},\mathrm{GT})
$$

训练损失包括定位、置信度及分类损失。推理时通常通过阈值筛选及 NMS 去除冗余框。

**YOLOv8** 的宏观结构：

```text
图像 → Backbone（特征提取）→ Neck（多尺度特征融合）
     → Detection Head（类别与边界框预测）→ NMS
```

YOLOv8 使用 **Anchor-free** 设计与 **Decoupled Head**（分类、回归分支分离）。需要区分：YOLOv1 本身也没有采用后续部分 YOLO 版本使用的 Anchor Boxes。

### DETR：DEtection Transformer

DETR 将目标检测表述为 Set Prediction（集合预测）：

```text
图像 → CNN Backbone → 特征序列 + 位置编码 → Transformer Encoder
                                           ↓
Object Queries ─────────────────────→ Transformer Decoder
                                           ↓
                                  类别 + Bounding Boxes
```

- **Object Queries**：可学习的目标查询向量，每个 Query 对应一个预测槽位，并不保证一定对应真实物体。
- **Cross-Attention**：Decoder 利用查询向量从编码后的图像特征中获取目标信息。
- **No Object**：没有对应真实物体的预测槽位被训练为无目标。
- **Hungarian Matching**：训练时将真实目标和预测槽位做一对一匹配。

因此，原始 DETR 可直接进行集合预测，无需传统 NMS。

### 检测模型比较

| 模型 | 核心结构 | 主要机制 |
|---|---|---|
| Faster R-CNN | Two-stage | RPN → RoI → 分类和回归 |
| SSD | One-stage | 多尺度特征 + Default Boxes |
| YOLOv1 | One-stage | 固定网格直接预测 |
| YOLOv8 | One-stage | Backbone / Neck / Head；Anchor-free |
| DETR | Transformer-based Set Prediction | Object Queries + 一对一匹配 |

**ViT 与 DETR 的差别**：ViT 原始结构主要用 Transformer Encoder 和 CLS Token 做图像分类；原始 DETR 用 CNN Backbone、Transformer Encoder–Decoder、Object Queries 完成多目标检测。

## 6. Semantic Segmentation（语义分割）

语义分割为每个像素预测类别，输出可视为 $H\times W\times C$ 的类别得分张量，其中 $H,W$ 是图像空间尺寸，$C$ 是类别数量。

像素级预测为：

$$
\hat y_{i,j}=\arg\max_{1\leq c\leq C}P(c\mid I,i,j)
$$

其中 $I$ 为输入图像，$(i,j)$ 为像素坐标，$c$ 为类别索引。

课件列出的语义分割数据集包括 **PASCAL VOC、Cityscapes、ADE20K 和 Mapillary**。

### U-Net

U-Net 是 U 形 Encoder–Decoder 分割网络：

- **Encoder**：卷积与下采样，逐步提取高层语义特征。
- **Decoder**：上采样，逐步恢复空间分辨率。
- **Skip Connection**：将 Encoder 的对应层特征传入 Decoder，通常按通道拼接，以补充空间细节。

**核心思想：用深层语义判断是什么，用浅层细节判断边界在哪里。** 原始 U-Net 使用不带 Padding 的卷积，输出空间尺寸可能小于输入；现代实现常采用保持尺寸的设计。

## 7. DFN（Discriminative Feature Network）

### 设计动机

传统语义分割强调逐像素分类；课件提出从整类区域的角度学习更有判别性的特征，针对两个困难：

1. **Intra-class Inconsistency（类内不一致）**：同一类别外观差异较大。
2. **Inter-class Indistinction（类间不易区分）**：不同类别外观相似，边界容易混淆。

### Smooth Network

**目标：改善类内不一致，使同类区域特征和预测更一致。**

- **Multi-scale / Global Context**：使用不同感受野与全局上下文，兼顾局部和整体信息。
- **CAB（Channel Attention Block）**：选择并重新加权有判别力的通道特征。
- **RRB（Refinement Residual Block）**：通过残差结构细化特征。

通道加权的抽象形式为：

$$
\widetilde F_c=\alpha_cF_c
$$

其中 $F_c$ 为第 $c$ 通道的特征，$\alpha_c$ 为学习得到的权重。

### Border Network

**目标：改善类间不易区分，利用 Semantic Boundary（语义边界）指导特征学习。**

- 浅层特征提供细致的边缘位置。
- 深层特征提供更明确的语义边界信息。
- 结构包括 Bottom-up Network、Stage-wise Refinement（逐阶段细化）、Deep Supervision（深监督）和 RRB。
- 课件使用 **Focal Loss** 应对边界监督中正负样本不均衡的问题。

### DFN 结论

| 分支 | 主要问题 | 核心办法 |
|---|---|---|
| Smooth Network | 类内不一致 | 多尺度上下文 + 通道选择 + 特征细化 |
| Border Network | 类间不易区分 | 语义边界引导 + 逐阶段细化 |

课件在 PASCAL VOC、Cityscapes 上给出消融实验和精度比较。例如，PASCAL VOC 表中 DFN 对应的 mIoU 为 **82.7%（w/o COCO）**、**86.2%（w/ COCO）**；这两组结果的训练设置不同，不应直接比较为同一条件下的变化。

## 8. BiSeNet（Bilateral Segmentation Network）

### 设计动机

实时语义分割需要兼顾计算速度和空间定位精度。过度下采样虽然有利于扩大感受野和减少计算，却可能丢失空间细节。

**核心方案：将空间信息保留与上下文提取分成两条并行路径。**

```text
                 输入图像
                  /    \
                 /      \
       Spatial Path   Context Path
       （空间细节）    （语义上下文）
                 \      /
                  \    /
                    FFM
                     ↓
                 上采样/预测
                     ↓
                 语义分割图
```

### Spatial Path（空间路径）

使用较浅的卷积路径保留图像细节。课件结构图中由三次步长为 2 的卷积组成，形成约 $1/8$ 分辨率的空间特征。

### Context Path（上下文路径）

通过较深网络获取较大感受野和高层语义信息。课件结构中涉及约 $1/16$、$1/32$ 分辨率的特征，并使用全局上下文。

### ARM（Attention Refinement Module）

利用 Global Average Pooling、$1\times1$ 卷积和注意力权重，对上下文特征进行通道级细化，增强重要语义通道。

### FFM（Feature Fusion Module）

将 Spatial Path 和 Context Path 的特征拼接并融合，再通过注意力重标定特征，兼顾空间细节与高层语义。

### 课件消融实验

Cityscapes 上的 mIoU：

| 结构 | mIoU |
|---|---:|
| Context Path（CP） | 66.01% |
| CP + Spatial Path（SP，直接相加） | 66.82% |
| CP + SP + FFM | 67.42% |
| CP + SP + FFM + Global Pooling | 68.42% |
| CP + SP + FFM + ARM | 68.72% |
| CP + SP + FFM + ARM + Global Pooling | **71.40%** |

这些结果是在课件对应实验设置下报告的，体现了多个模块组合的效果；不同组合之间不宜简单视为单一模块的独立贡献。

### U-Net 与 BiSeNet 比较

| | U-Net | BiSeNet |
|---|---|---|
| 结构 | Encoder–Decoder | Spatial / Context 双路径 |
| 空间信息 | Skip Connection | Spatial Path |
| 语义信息 | 深层 Encoder | Context Path |
| 融合方式 | 多级跳跃拼接 | FFM |
| 设计侧重 | 细粒度分割 | 实时性与精度平衡 |

## 9. 评价指标与实验阅读

### mIoU（Mean Intersection over Union）

先逐类别计算 IoU，再对类别求平均：

$$
\operatorname{mIoU}=\frac1C\sum_{c=1}^{C}\frac{\mathrm{TP}_c}{\mathrm{TP}_c+\mathrm{FP}_c+\mathrm{FN}_c}
$$

其中 $\mathrm{TP}_c$、$\mathrm{FP}_c$、$\mathrm{FN}_c$ 分别为类别 $c$ 的真正例、假正例和假负例像素数；$C$ 为参与平均的类别数。

### 速度与复杂度

- **FPS（Frames Per Second）**：每秒处理帧数，越大通常表示推理速度越快。
- **FLOPs / GFLOPs**：运算量指标，注意不同论文可能采用不同统计口径。
- **Parameters**：可学习参数数量。
- **Ablation Study（消融实验）**：移除或增加模块，比较指标变化，判断组件的作用。

BiSeNet 实验主要对比 **Cityscapes 上的速度/精度**，以及 **COCO Stuff 上的 mIoU 和 Pixel Accuracy**。这些数据用于理解当时的性能权衡，不应当作现代模型的实时排名。

## 10. 关键结论与复习重点

| 知识点 | 需要记住的核心内容 | 建议优先级 |
|---|---|---|
| CNN | 卷积、池化、激活、归一化、损失 | 高 |
| Inception | 并行多尺度特征提取 | 中 |
| ResNet | 残差学习与 Shortcut | 高 |
| SENet / CBAM | 通道与空间特征重加权 | 中 |
| Transformer / ViT | Self-Attention、Patch、CLS Token | 高 |
| Faster R-CNN | RPN 候选区域 + RoI 分类回归 | 高 |
| SSD | 多尺度特征 + Default Boxes | 中 |
| YOLO | 单阶段直接检测；YOLOv8 三段架构 | 高 |
| DETR | Object Queries + Hungarian Matching | 高 |
| U-Net | Encoder–Decoder + Skip Connection | 高 |
| DFN | Smooth Network + Border Network | 中 |
| BiSeNet | Spatial Path + Context Path + FFM | 高 |

**贯穿整份课件的主线**：从 CNN 的局部特征提取出发，发展出残差连接、多尺度融合、注意力和 Transformer；再针对**图像分类、目标检测、语义分割**三类不同输出任务，设计相应的网络结构。目标检测强调目标类别与位置，语义分割强调逐像素类别及空间边界。
