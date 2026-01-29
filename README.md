# Creative Blends of Visual Concepts
[![License: CC BY-NC-ND 4.0](https://img.shields.io/badge/License-CC%20BY--NC--ND%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-nd/4.0/)
[![arXiv](https://img.shields.io/badge/arXiv-2502.16062-b31b1b.svg)](https://arxiv.org/abs/2502.16062)

<!-- [![website](https://img.shields.io/badge/Website-Gitpage-4CCD99)](https://layerpeeler.github.io/) -->



![title](./teaser.png)

## Overview


Visual blends combine elements from two distinct visual concepts into a single, integrated image, with the goal of conveying ideas through imaginative and often thought-provoking visuals. Communicating abstract concepts through visual blends poses a series of conceptual and technical challenges. To address these challenges, we introduce Creative Blends, an AI-assisted design system that leverages metaphors to visually symbolize abstract concepts by blending disparate objects. Our method harnesses commonsense knowledge bases and large language models to align designers’ conceptual intent with expressive concrete objects. Additionally, we employ generative text-to-image techniques to blend visual elements through their overlapping attributes. A user study (N=24) demonstrated that our approach reduces participants’ cognitive load, fosters creativity, and enhances the metaphorical richness of visual blend ideation. We explore the potential of our method to expand visual blends to include multiple object blending and discuss the insights gained from designing with generative AI.
## Updates
- [x] **[2026.01.29]**: project released 


## Setup

### 1. Environment Setup And Run

The project adopts a front-end/back-end separation architecture: the front end is developed using VsCode, and the back end is developed using PyCharm.


Back end: PyCharm
To start a back-end demo locally, simply run
```bash
cd DjangoDemo
conda create -n Creative python=3.9 -y
conda activate Creative
pip install -r requirements.txt
pyhton manage.py runserver
```

Front end
To start a front-end demo locally, simply run
```bash
cd Front_end
npm install
npm run dev
```


### 2. Configuration
Obtain your GPT API key from the OpenAI official website, then replace it in
```bash
api_key = "your_GPT_API".
```

### 3. More Results

![title](./result.png)

### 4. Citation

```bash
Bibtex
@inproceedings{CreativeBlends25,
title = {Creative Blends of Visual Concepts},
author = {Zhida Sun and Zhenyao Zhang and Yue Zhang and Min Lu and Dani Lischinski and Daniel Cohen-Or and Hui Huang},
booktitle = {ACM CHI},
pages = {542:1--542:17},  
year = {2025},
} 
```


