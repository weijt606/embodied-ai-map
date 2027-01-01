# OpenArm: which models run on it?

[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](openarm.md)
[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/robots/openarm.md)
[![HOME](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

**Listed here with a ready checkpoint:** GR00T N1.7 (OpenArm), ACT (Enactic).

"Checkpoint available" means weights trained on real or simulated data from this robot (or its series) are public and official docs or scripts name them and show how to run them. It does not mean they will work on your task.

Based on official code and documentation; we have not tested it. "Nothing found" means the linked source does not cover it, not that it cannot work. This list is not exhaustive.

## Models

| Name | Support | Details | Source |
| --- | --- | --- | --- |
| GR00T N1.7 (OpenArm) | 🟢 Checkpoint available | Enactic, the developer of OpenArm, publishes fine-tuned two-arm weights with the command to run them. They were trained on five pillow and pillowcase tasks only; other tasks need more fine-tuning. NVIDIA's model licence also applies, and one base model needs an access request. | [Link](https://huggingface.co/enactic/GR00T-N1.7-openarm-2-cell-pillow/blob/ece62e5c6eb9c8104ea2e64cbe3371b19791ce2a/README.md) |
| ACT (Enactic) | 🟢 Checkpoint available | Enactic publishes weights for a two-arm cube pick-up, and its tutorial runs them in MuJoCo. They were trained on simulation data only; we found no result on a real robot. | [Link](https://github.com/enactic/openarm/blob/aa9333cdfff2461647667f604b09fd82a6f2d198/website/docs/tutorial/inference.mdx) |
| π0.5 (LeRobot) | 🔵 Needs training or fine-tuning | The docs show how to run models such as π0.5 on a two-arm OpenArm with weights you trained. The LeRobot team also publishes T-shirt folding weights, but for arms with a longer upper arm and different grippers. | [Link](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/docs/source/hil_data_collection.mdx) |
| SmolVLA | 🔵 Needs training or fine-tuning | The same page names SmolVLA as a model you can use; you train it on your own data first. | [Link](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/docs/source/hil_data_collection.mdx) |
| openpi | ⚪ Nothing found | We found no mention of OpenArm in the official repository. | [Link](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/README.md) |
| StarVLA | ⚪ Nothing found | We found no mention of OpenArm in the official repository. | [Link](https://github.com/starVLA/starVLA/blob/14a6ef9b3042b50285867fab07300a51643b9ece/README.md) |
| OpenVLA | ⚪ Nothing found | We found no mention of OpenArm in the official repository. | [Link](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/README.md) |

## Simulation platforms

| Name | Support | Details | Source |
| --- | --- | --- | --- |
| Isaac Lab | 🟣 Simulation | Ships one-arm and two-arm OpenArm configurations. | [Link](https://github.com/isaac-sim/IsaacLab/blob/1861999b2eb4625636eb1dc6a79cc680f6683f30/source/isaaclab_assets/isaaclab_assets/robots/openarm.py) |
| MuJoCo | 🟣 Simulation | Enactic provides OpenArm 2.0 models and a browser demo. Its inference tutorial runs the ACT model above here. | [Link](https://github.com/enactic/openarm/blob/aa9333cdfff2461647667f604b09fd82a6f2d198/website/docs/simulation/mujoco.mdx) |
| ManiSkill 3 | 🟣 Simulation | Enactic provides push, pull and pick-cube tasks that you copy into ManiSkill by hand. The repository states no licence. | [Link](https://github.com/enactic/openarm_maniskill_simulation/blob/3d3615aadabff11ce61ddc2e1608c1447cb3a59d/README.md) |

Robots can injure people and damage property. Simulate first, keep an emergency stop ready and follow the maker's safety instructions. See the [disclaimer](../DISCLAIMER.md).

Checked: 2027-01-01
