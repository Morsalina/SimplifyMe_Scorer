
import sys
sys.path.insert(0, r"C:\meteor_test")

from meteor import Meteor

meteor = Meteor()

reference = "A black cat is sitting on a black chair."
generated = (
    "There's a cat in a chair. The cat is brown and gray. "
    "It’s sitting on the chair and looking at you. "
    "The chair is black and shiny. The wall is green."
)

meteor_score, _ = meteor.compute_score(
    {0: [reference]},
    {0: [generated]}
)

print("\n--- METEOR Results ---")
print("METEOR:", meteor_score)

meteor.close()

from pycocoevalcap.meteor.meteor import Meteor

meteor = Meteor()

reference = "A black cat is sitting on a black chair."
generated = (
    "There's a cat in a chair. The cat is brown and gray. "
    "It’s sitting on the chair and looking at you. "
    "The chair is black and shiny. The wall is green."
)

meteor_score, _ = meteor.compute_score(
    {0: [reference]},
    {0: [generated]}
)

print("\n--- METEOR Results ---")
print("METEOR:", meteor_score)

meteor.close()
