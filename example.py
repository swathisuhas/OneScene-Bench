from datasets import Dataset


def counting_prompt(object_name):
    return (
        f"These two images show the same scene from different viewpoints.\n"
        f"How many distinct instances of '{object_name}' are visible in the scene?\n"
        f"Do not double-count the same instance if it appears in both views.\n"
        f"Use both images jointly to infer the scene-level count.\n"
        f"Reply with only one integer and no explanation."
    )


def consistency_prompt():
    return (
        "These two images are different views of a scene.\n"
        "Check whether they are visually consistent.\n\n"
        "Answer YES if the images show the same scene contents without any clear contradiction.\n"
        "Answer NO if there is any clear inconsistency, such as a missing object, extra object, "
        "changed object, or contradictory scene content.\n\n"
        "Write exactly:\n"
        "Answer: YES\n"
        "or\n"
        "Answer: NO"
    )


def spatial_prompt(a, b, c):
    return f"""These two images show the same scene from different viewpoints.

        A = {a}
        B = {b}
        C = {c}

        Task:
        Decide whether B is closer to A or C.

        Output exactly:
        Answer: <A or C>

    """


# --------------------------------------------------
# Counting
# --------------------------------------------------

counting = Dataset.from_parquet("data/counting_complete.parquet")
sample = counting[0]

print("=== COUNTING ===")
print("ID:", sample["id"])
print(counting_prompt(sample["object_name"]))
print("Ground truth:", sample["answer"])
print("Image 1:", sample["image1"].size)
print("Image 2:", sample["image2"].size)


# --------------------------------------------------
# Consistency
# --------------------------------------------------

consistency = Dataset.from_parquet("data/consistency.parquet")
sample = consistency[0]

print("\n=== CONSISTENCY ===")
print("ID:", sample["id"])
print(consistency_prompt())
print("Ground truth:", sample["answer"])
print("Image 1:", sample["image1"].size)
print("Image 2:", sample["image2"].size)


# --------------------------------------------------
# Spatial reasoning
# --------------------------------------------------

spatial = Dataset.from_parquet("data/spatial_reasoning.parquet")
sample = spatial[0]

print("\n=== SPATIAL REASONING ===")
print("ID:", sample["id"])
print(
    spatial_prompt(
        sample["object_a"],
        sample["object_b"],
        sample["object_c"],
    )
)
print("Ground truth:", sample["answer"])
print("Image 1:", sample["image1"].size)
print("Image 2:", sample["image2"].size)