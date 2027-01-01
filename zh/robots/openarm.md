# OpenArm 能运行哪些模型？

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](openarm.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../robots/openarm.md)
[![主页](https://img.shields.io/badge/%E4%B8%BB%E9%A1%B5-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

**本表中有现成权重的：**GR00T N1.7 (OpenArm)、ACT (Enactic)。

“有现成权重”指已公开用这款机器人（或同系列）的真实或仿真数据训练的权重，官方文档或脚本也点名了这份权重并写明怎么运行；不保证在你的任务上有效。

以下依据官方代码和文档，我们没有实测。“未找到资料”只表示在所列来源里没看到，不等于不能用。本表没有列出所有模型。

## 模型

| 名称 | 支持程度 | 说明 | 依据 |
| --- | --- | --- | --- |
| GR00T N1.7 (OpenArm) | 🟢 有现成权重 | OpenArm 的开发方 Enactic 发布了双臂微调权重，并给出运行命令。只训练过五个枕头和枕套任务，其他任务要再微调。权重还受 NVIDIA 的模型许可约束，依赖的一个底座模型需要申请访问。 | [原文](https://huggingface.co/enactic/GR00T-N1.7-openarm-2-cell-pillow/blob/ece62e5c6eb9c8104ea2e64cbe3371b19791ce2a/README.md) |
| ACT (Enactic) | 🟢 有现成权重 | Enactic 发布了双臂抓方块的权重，教程在 MuJoCo 仿真里运行它。训练数据全部来自仿真，没有找到实机结果。 | [原文](https://github.com/enactic/openarm/blob/aa9333cdfff2461647667f604b09fd82a6f2d198/website/docs/tutorial/inference.mdx) |
| π0.5 (LeRobot) | 🔵 要先训练或微调 | 文档给出在双臂 OpenArm 上运行 π0.5 等模型的命令，用的是自己训练的权重。LeRobot 团队另外公开了叠 T 恤的权重，但那套机械臂加长了上臂并换了夹爪。 | [原文](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/docs/source/hil_data_collection.mdx) |
| SmolVLA | 🔵 要先训练或微调 | 同一份文档把 SmolVLA 列为可用的模型，同样要先用自己的数据训练。 | [原文](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/docs/source/hil_data_collection.mdx) |
| openpi | ⚪ 未找到资料 | 官方仓库里没有找到 OpenArm。 | [原文](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/README.md) |
| StarVLA | ⚪ 未找到资料 | 官方仓库里没有找到 OpenArm。 | [原文](https://github.com/starVLA/starVLA/blob/14a6ef9b3042b50285867fab07300a51643b9ece/README.md) |
| OpenVLA | ⚪ 未找到资料 | 官方仓库里没有找到 OpenArm。 | [原文](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/README.md) |

## 仿真平台

| 名称 | 支持程度 | 说明 | 依据 |
| --- | --- | --- | --- |
| Isaac Lab | 🟣 仿真 | 自带单臂和双臂 OpenArm 配置。 | [原文](https://github.com/isaac-sim/IsaacLab/blob/1861999b2eb4625636eb1dc6a79cc680f6683f30/source/isaaclab_assets/isaaclab_assets/robots/openarm.py) |
| MuJoCo | 🟣 仿真 | Enactic 提供 OpenArm 2.0 模型和浏览器演示。官方推理教程在这里运行上面的 ACT 模型。 | [原文](https://github.com/enactic/openarm/blob/aa9333cdfff2461647667f604b09fd82a6f2d198/website/docs/simulation/mujoco.mdx) |
| ManiSkill 3 | 🟣 仿真 | Enactic 提供推、拉和抓方块任务，要手动把文件复制到 ManiSkill。仓库没有写明许可证。 | [原文](https://github.com/enactic/openarm_maniskill_simulation/blob/3d3615aadabff11ce61ddc2e1608c1447cb3a59d/README.md) |

机器人可能伤人或损坏物品。实机运行前先仿真，准备好急停，并遵守厂商的安全要求。见[免责声明](../DISCLAIMER.md)。

核实日期：2027-01-01
