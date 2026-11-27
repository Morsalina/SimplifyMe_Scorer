import torch
import clip
from PIL import Image

generated_caption = """There's a cat in a chair. The cat is brown and gray.
It's sitting on the chair and looking at you.
The chair is black and shiny. The wall is green."""

reference_caption = """ A black cat is sitting on a black chair."""\

image_path = "image/COCO_val2014_000000519764.jpg"

device = "cpu"

model, preprocess = clip.load("ViT-B/32", device=device)
model.eval()

image = preprocess(Image.open(image_path).convert("RGB")).unsqueeze(0)

with torch.no_grad():
    image_features = model.encode_image(image)
    text = clip.tokenize(["A photo depicts " + generated_caption])

    text_features = model.encode_text(text)

    # Normalize image and text features
    image_features = image_features / image_features.norm(dim=-1, keepdim=True)
    text_features = text_features / text_features.norm(dim=-1, keepdim=True)

    # Calculate cosine similarity
    cosine_similarity = (image_features * text_features).sum(dim=-1)

    # CLIPScore uses a scale factor of 2.5
    # CLIPScore = 2.5*max(cosine similarity,0)

    clip_score = 2.5 * torch.clamp(cosine_similarity, min=0)

print("CLIPScore:", clip_score.item())
