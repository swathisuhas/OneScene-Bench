# OneScene-Bench

OneScene-Bench is a benchmark for evaluating whether vision-language models (VLMs) can integrate multiple views of the same physical scene into a coherent scene-level representation.
([Paper](https://arxiv.org/abs/2610.38926))

The benchmark contains five main tasks:

1.  Multi-view counting --- Complete overlap
2.  Multi-view counting --- Subset overlap
3.  Multi-view counting --- Complementary views
4.  Cross-view consistency
5.  Multi-view spatial reasoning

The main benchmark contains 1,300 examples in total. The supplementary
package also includes a multi-image counting set used for the
number-of-views ablation.

## Dataset Files

The supplementary package is organized as follows:

``` text
OneScene-Bench/
├── README.md
├── example.py
└── data/
    ├── counting_complete.parquet       # 200 examples
    ├── counting_subset.parquet         # 300 examples
    ├── counting_complementary.parquet  # 200 examples
    ├── consistency.parquet             # 300 examples
    ├── spatial_reasoning.parquet       # 300 examples
    └── counting_multi_image.parquet    # multi-image counting ablation
```

Each main benchmark example contains two views of the same physical scene. The multi-image counting file contains six ordered views per example.

## Installation

Python 3.10 or later is recommended.

Install the dependencies required to load the dataset:

``` bash
pip install datasets pyarrow pillow
```

## Quick Start

Run the provided example script:

``` bash
python example.py
```

The script demonstrates how to load the provided Parquet datasets, access the input images and annotations, and construct the corresponding task prompts.

## Dataset Schema

### Counting

The three main counting files use the same schema:

``` text
id
image1
image2
object_name
answer
```

-   `id`: unique identifier for the example
-   `image1`, `image2`: two views of the same physical scene
-   `object_name`: object category to count
-   `answer`: ground-truth number of unique physical instances across
    the views

The three counting configurations differ in the relationship between the visible object instances across the two views:

-   **Complete overlap:** the same target instances are visible across the views.
-   **Subset overlap:** the target instances visible in one view form a subset of those visible in the other.
-   **Complementary views:** the views contain partially distinct target instances, requiring cross-view correspondence and deduplication.

### Cross-View Consistency

Schema:

``` text
id
image1
image2
answer
```

-   `id`: unique identifier for the example
-   `image1`, `image2`: two views of the same physical scene
-   `answer`: ground-truth consistency label (`yes` or `no`)

### Spatial Reasoning

Schema:

``` text
id
image1
image2
object_a
object_b
object_c
answer
```

-   `id`: unique identifier for the example
-   `image1`, `image2`: two views of the same physical scene
-   `object_a`, `object_b`, `object_c`: the three referenced objects
-   `answer`: ground-truth answer (`A` or `C`), indicating whether B is closer to A or C

### Multi-Image Counting Ablation

The multi-image counting set is provided in:

``` text
data/counting_multi_image.parquet
```

Its schema is:

``` text
id
image1
image2
image3
image4
image5
image6
object_name
answer
```

-   `id`: unique identifier for the example
-   `image1`--`image6`: six ordered views of the same physical scene
-   `object_name`: object category to count
-   `answer`: ground-truth scene-level count

The image order is preserved from the dataset used in the experiments.
This file supports the number-of-views ablation reported in the paper by allowing evaluation with different numbers of views from the same example.


### Multi-View Spatial Reasoning

``` text
These two images show the same scene from different viewpoints.

A = {a}
B = {b}
C = {c}

Task:
Decide whether B is closer to A or C.

Output exactly:
Answer: <A or C>
```

Here, `{a}`, `{b}`, and `{c}` are populated using the `object_a`, `object_b`, and `object_c` fields of each spatial-reasoning example, respectively.

## Using the Benchmark

The `example.py` script provides a minimal example of how to process OneScene-Bench. It loads examples directly from the provided Parquet files and constructs the corresponding evaluation prompts using the
sample-specific metadata.

Model predictions can be compared against the `answer` field of each example. Accuracy is reported separately for each of the five main benchmark tasks.

All models evaluated in the paper receive the same task instructions and input images. The exact task prompts are provided above.

## Dataset Construction

OneScene-Bench is constructed from real-world multi-view scenes from DL3DV-10K.

For counting, candidate image pairs and object categories are mined and then manually verified. The benchmark contains complete-overlap, subset-overlap, and complementary-view counting configurations.

For cross-view consistency, localized edits are introduced into selected scene regions to construct consistent and inconsistent image pairs. The resulting examples and labels are manually verified.

For spatial reasoning, candidate object triplets are identified and the final object references and relative-proximity labels are manually verified.

The complete construction and verification procedures are described in the paper and supplementary material.

## Source Data and Licenses

OneScene-Bench is constructed from DL3DV-10K, which is used in accordance with the DL3DV-10K Terms of Use.

Existing models used for benchmark construction and evaluation are credited in the paper and are used under their respective licenses or applicable terms of service. Proprietary models are accessed through
their official APIs.

Users should also consult the original DL3DV-10K terms when using or redistributing source-derived data.
