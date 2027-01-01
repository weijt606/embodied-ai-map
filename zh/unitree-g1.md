# Unitree G1 能运行哪些模型？

[返回首页](../README.zh-CN.md)

**有现成权重的：**SONIC walk (sonic_walk)。其余要先用自己的数据训练或微调。

以下依据官方代码和文档，我们没有实测。“未找到资料”只表示在所列来源里没看到，不等于不能用。

## 模型

| 名称 | 支持程度 | 说明 | 依据 |
| --- | --- | --- | --- |
| SONIC walk (sonic_walk) | 🟢 有现成权重 | LeRobot 文档给出仿真和实机步骤，用的是个人账号发布的权重。只支持 29 自由度版。 | [原文](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/docs/source/unitree_g1.mdx) |
| GR00T N1.7 + SONIC | 🔵 要先训练或微调 | NVIDIA 有采集、微调、部署的完整流程，需要先微调。 | [原文](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/README.md) |
| UnifoLM-VLA-0 | 🔵 要先训练或微调 | 宇树官方给出 G1 数据集、微调和实机推理步骤。权重仅限非商用。 | [原文](https://github.com/unitreerobotics/unifolm-vla/blob/ff6c39aeb0454cfb95418c66aef40ca777f935c1/README.md) |
| UnifoLM-WMA-0 | 🔵 要先训练或微调 | 训练数据含 G1，文档有实机部署步骤。代码仅限非商用。 | [原文](https://github.com/unitreerobotics/unifolm-world-model-action/blob/3e198de68de55f93f24b3ad623dd499390aaee45/README.md) |
| π0.5 (LeRobot) | 🔵 要先训练或微调 | LeRobot 的 G1 文档以 π0.5 为训练示例，要用自己的数据训练。 | [原文](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/docs/source/unitree_g1.mdx) |
| openpi | ⚪ 未找到资料 | 官方仓库的 README 和示例目录里没有 G1。 | [原文](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/README.md) |
| SmolVLA | ⚪ 未找到资料 | LeRobot 的 SmolVLA 文档里没有提到 G1。 | [原文](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/docs/source/smolvla.mdx) |
| OpenVLA | ⚪ 未找到资料 | 官方 README 里没有提到。 | [原文](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/README.md) |

## 仿真器

| 名称 | 支持程度 | 说明 | 依据 |
| --- | --- | --- | --- |
| Isaac Lab | 🟣 仿真 | 自带多种 G1 配置；强化学习可配合 Unitree RL Lab。 | [原文](https://github.com/isaac-sim/IsaacLab/blob/1861999b2eb4625636eb1dc6a79cc680f6683f30/source/isaaclab_assets/isaaclab_assets/robots/unitree.py) |
| MuJoCo | 🟣 仿真 | MuJoCo Menagerie 有 G1 模型；LeRobot 的 MuJoCo 仿真只支持 29 自由度版。 | [原文](https://github.com/google-deepmind/mujoco_menagerie/tree/75baad4273c9baa79bbafd158a96098831a96b3a/unitree_g1) |
| ManiSkill 3 | 🟣 仿真 | 自带 G1。 | [原文](https://github.com/mani-skill/ManiSkill/tree/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/mani_skill/agents/robots/unitree_g1) |

核实日期：2027-01-01
