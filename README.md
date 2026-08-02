
# TCM³Net: Temporal Convolutional Multi-task Multimodal Network

> A Multi-task Deep Learning Framework for Human Activity Recognition (HAR) and Indoor Localization using BLE RSSI and Smartphone Sensors.

---

## Overview

TCM³Net is a deep learning framework designed to jointly solve two related tasks:

- Human Activity Recognition (HAR)
- Indoor Localization

The model integrates multiple sensor modalities, including BLE RSSI signals and smartphone inertial sensors, using Temporal Convolutional Networks (TCNs) with an intermediate multimodal fusion strategy.

By learning both tasks simultaneously, TCM³Net aims to improve robustness, localization accuracy, and activity recognition performance in indoor environments.

---

## Features

- Multi-task Learning
- Temporal Convolutional Networks (TCN)
- Multimodal Fusion
- BLE RSSI Processing
- Inertial Sensor Processing
- Shared Temporal Encoder
- Task-specific Prediction Heads
- Easy-to-extend architecture

---

## Project Structure

```
TCM3Net/
│
├── dataset/
│   ├── raw/
│   ├── processed/
│   └── split/
│
├── preprocessing/
│   ├── preprocess.py
│   ├── feature_engineering.py
│   └── augmentation.py
│
├── models/
│   ├── tcn.py
│   ├── fusion.py
│   ├── multitask.py
│   └── losses.py
│
├── training/
│   ├── train.py
│   ├── trainer.py
│   └── config.py
│
├── evaluation/
│   ├── evaluate.py
│   ├── metrics.py
│   └── visualization.py
│
├── experiments/
│
├── figures/
│
├── results/
│
├── paper/
│
├── slides/
│
├── requirements.txt
│
└── README.md
```

---

## Model Architecture

Input

```
BLE RSSI
        \
         \
          -> Temporal Encoder (TCN)
         /
Accelerometer
```

↓

Intermediate Fusion

↓

Shared Representation

↓

```
          ┌──────────────┐
          │ Shared TCN   │
          └──────┬───────┘
                 │
        ┌────────┴────────┐
        │                 │
 Activity Head      Localization Head
```

---

## Dataset

The framework supports datasets containing

- BLE RSSI
- Accelerometer
- Gyroscope (optional)
- Activity Labels
- Location Labels

Example format

| Timestamp | RSSI | AccX | AccY | AccZ | Activity | Location |
|-----------|------|------|------|------|----------|----------|

---

## Installation

Clone repository

```bash
git clone https://github.com/yourusername/TCM3Net.git
cd TCM3Net
```

Create environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Linux

```bash
source venv/bin/activate
```

Install packages

```bash
pip install -r requirements.txt
```

---

## Training

```bash
python training/train.py
```

---

## Evaluation

```bash
python evaluation/evaluate.py
```

---

## Metrics

### HAR

- Accuracy
- Precision
- Recall
- Macro F1-score

### Indoor Localization

- Accuracy
- Mean Localization Error
- Room-level Accuracy

---

## Research Objective

This project investigates whether joint learning of HAR and Indoor Localization can outperform independent models through shared temporal representations and multimodal feature fusion.

---

## Future Work

- Attention-based Fusion
- Transformer-based Temporal Encoder
- Semi-supervised Learning
- Domain Adaptation
- Real-time Deployment
- Edge AI Optimization

---

## Team

- Sơn
- Huy
- Thảo

---

## Citation

```bibtex
@misc{TCM3Net2026,
  title={TCM³Net: Temporal Convolutional Multi-task Multimodal Network},
  year={2026},
  author={Your Team}
}
```

---

## License

This project is intended for academic and research purposes.
# TCM3Net