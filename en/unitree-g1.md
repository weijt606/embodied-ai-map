# Unitree G1: which models run on it?

[Home](../README.md)

**With a ready checkpoint:** SONIC walk (sonic_walk). The others need training or fine-tuning on your own data first.

Based on official code and documentation; we have not tested it. "Nothing found" means the linked source does not cover it, not that it cannot work.

## Models

| Name | Support | Details | Source |
| --- | --- | --- | --- |
| SONIC walk (sonic_walk) | 🟢 Checkpoint available | LeRobot documents simulation and on-robot steps, using weights published from a personal account. 29-DoF version only. | [Link](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/docs/source/unitree_g1.mdx) |
| GR00T N1.7 + SONIC | 🔵 Needs training or fine-tuning | NVIDIA documents the full collect, fine-tune and deploy workflow. Fine-tuning is required. | [Link](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/README.md) |
| UnifoLM-VLA-0 | 🔵 Needs training or fine-tuning | Unitree provides G1 datasets plus fine-tuning and on-robot inference steps. Weights are non-commercial. | [Link](https://github.com/unitreerobotics/unifolm-vla/blob/ff6c39aeb0454cfb95418c66aef40ca777f935c1/README.md) |
| UnifoLM-WMA-0 | 🔵 Needs training or fine-tuning | Training data includes G1, and the docs cover on-robot deployment. Code is non-commercial. | [Link](https://github.com/unitreerobotics/unifolm-world-model-action/blob/3e198de68de55f93f24b3ad623dd499390aaee45/README.md) |
| π0.5 (LeRobot) | 🔵 Needs training or fine-tuning | LeRobot's G1 guide uses π0.5 as its training example; you supply the data. | [Link](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/docs/source/unitree_g1.mdx) |
| openpi | ⚪ Nothing found | G1 is absent from the official README and examples folder. | [Link](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/README.md) |
| SmolVLA | ⚪ Nothing found | LeRobot's SmolVLA page does not mention G1. | [Link](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/docs/source/smolvla.mdx) |
| OpenVLA | ⚪ Nothing found | Not mentioned in the official README. | [Link](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/README.md) |

## Simulators

| Name | Support | Details | Source |
| --- | --- | --- | --- |
| Isaac Lab | 🟣 Simulation | Ships several G1 configurations; pairs with Unitree RL Lab for reinforcement learning. | [Link](https://github.com/isaac-sim/IsaacLab/blob/1861999b2eb4625636eb1dc6a79cc680f6683f30/source/isaaclab_assets/isaaclab_assets/robots/unitree.py) |
| MuJoCo | 🟣 Simulation | MuJoCo Menagerie has a G1 model. LeRobot's MuJoCo simulation supports only the 29-DoF version. | [Link](https://github.com/google-deepmind/mujoco_menagerie/tree/75baad4273c9baa79bbafd158a96098831a96b3a/unitree_g1) |
| ManiSkill 3 | 🟣 Simulation | Ships G1. | [Link](https://github.com/mani-skill/ManiSkill/tree/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/mani_skill/agents/robots/unitree_g1) |

Checked: 2027-01-01
