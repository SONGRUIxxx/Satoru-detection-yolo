# Satoru 手办识别 YOLO 项目

## 项目简介
本项目基于 YOLO 模型，旨在实现对 Satoru 手办的自动识别。模型已通过自制的数据集进行训练，支持高效、准确地检测 Satoru 手办。

## 目录结构
- `Satoru/`：主项目文件夹
  - `mypredict.py`：推理脚本
  - `mytrain.py`：训练脚本
  - `yolo11n.pt` 等：训练好的模型权重
  - `datasets/`：数据集目录
    - `Satoru/`：自制 Satoru 手办数据集
      - `images/`：图片
      - `labels/`：标签
    - `coco8/`、`coco128/`：其他数据集
- `examples/`：示例与教程
- `docs/`：文档

## 数据集说明
- 数据集位于 `datasets/Satoru/`，包含手办图片及对应标签。
- 标签格式符合 YOLO 标准。

## 模型训练
1. 准备数据集：将图片和标签放入 `datasets/Satoru/images` 和 `datasets/Satoru/labels`。
2. 运行训练脚本：
   ```bash
   python mytrain.py --data datasets/Satoru --weights yolo11n.pt
   ```
3. 训练完成后，模型权重会保存在 `Satoru/` 目录下。

## 模型推理
1. 运行推理脚本：
   ```bash
   python mypredict.py --weights yolo11n.pt --source <图片路径>
   ```
2. 推理结果会在控制台输出或保存到指定目录。

## 依赖环境
- Python 3.8+
- 推荐使用 PyTorch、Ultralytics YOLO 等深度学习库

## 致谢
感谢 Ultralytics YOLO 框架及相关开源资源。

---
如有问题或建议，欢迎提交 issue 或联系作者。