import textstat
from pycocoevalcap.spice.spice import Spice

generated_caption = """There's a cat in a chair. The cat is brown and gray.
It's sitting on the chair and looking at you.
The chair is black and shiny. The wall is green."""

reference_caption = """ A black cat is sitting on a black chair."""

## FRE Score
score = textstat.flesch_reading_ease(generated_caption)

print("FRE score:", score) ## 107.75
# FRE score can range between 0 to 100. But it can go above 100 and below 0.



# SPICE expects dictionaries with image IDs and caption lists
gts = {
    1: [reference_caption]
}

res = {
    1: [generated_caption]
}

# Initialize SPICE
scorer = Spice()

# Calculate score
score, detailed_scores = scorer.compute_score(gts, res)

print("\n--- SPICE Results ---")
print("Overall SPICE score:", score)

print("\nDetailed scores:")
print(detailed_scores)