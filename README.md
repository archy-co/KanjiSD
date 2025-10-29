# Stable Diffusion for Kanji generation
> Stable Diffusion (SD) model for Kanji generation from their English meaning. 

## Dataset
The dataset consists of ~11000 paired PNG images of Kanji on a white background and corresponding prompt (starting with “Kanji for …”). The dataset was obtained by converting SVG Kanji into PNG and adding a white background (only kanji strokes in black colour, no stroke order, etc.). Also, images were mapped to their meaning with metadata.jsonl file, which contains objects with fields “file_name” (path to PNG file) and “prompt” (meaning in English).

## Stable Diffusion model and fine-tuning
As Stable Diffusion, runwayml/stable-diffusion-v1-5 available with Hugging Face was chosen.

Instead of training Stable Diffusion from scratch, fine-tuning using LoRA (Low-Rank Adaptation) was performed (LoRA is a technique for efficiently fine-tuning large neural networks by injecting small trainable low-rank matrices into existing layers, allowing targeted learning with significantly fewer parameters). The motivation to choose this approach was that the model doesn’t have to learn the basics of how to represent and generate images based on prompts, but instead only efficiently adjusts to the provided dataset.

Experiments with diferent LoRA matrix sizes were performed. Observations are as follows:
* LoRA rank less than 8 is too slow for learning. For instance, with rank 4, after a couple of thousand steps, the model seemed to learn barely anything.
* At the same time, with rank 8, even after 500 steps, it is already possible to observe more or less “realistic” Kanji being generated.

## Generation results and observations
Image resolution plays a very important role in the output. The resolution of 128x128 is the most prone to generate images with artefacts (e.g. non-white background), although in general Kanji look simple and realistic. Furthermore, common known undesirable behaviour was reproduced: model that is trained and prompted to generate images of high resolution (e.g. 512x512) generates very complex Kanji (or rather multiple Kanjis), which are not realistic. Resolution 256x256's performance is medium, generating arguably somewhat realistic complex Kanji. 

Below are results for the prompt “Kanji for eternity love” with resolution 128x128, 256x256 and 512x512 left to right (4 examples in each case). We can observe that with higher resolution, Kanji become more and more complex with more and more strokes.

![EternalLoveGen](./images/EternalLoveGen.png)

Below are examples of generated images with resolution 128x128 for the prompt “Kanji for mochi rice cake” and “Kanji for fire”, respectively, 4 examples for each, demonstrating the presence of artefacts in some cases, but quite realistic Kanji shapes in others. 
Some artifacts (e.g. non white background) can be eliminated with longer training.

![MochiAndFireGen](./images/128MochiAndFireGen.png)

It is worth noting that baseline SD without pretraining generates nothing but artefacts for smaller resolutions (128x128 and 256x256). For original resolution (512x512), it generates realistic images, but not Kanji.

The final model was fine-tuned Stable Diffusion with LoRA rank 8 for 12000 steps, which corresponds to over 4 epochs, e.g. iterating over the entire dataset more than 4 times, because the train batch size is 2 and the gradient accumulation is every second step as well. 

On NVIDIA GeForce RTX 3080 Ti it took less than 2 hours to complete. 

## Some other examples of interesting generated images

| Generated Kanji | Prompt / Resolution | Comment |
|-----------------|---------------------|---------|
| ![GenImg](./images/UnicornGen.png) | Kanji for unicorn / 128x128 | Actually looks like a unicorn's head, with a horn on top and eyes. |
| ![GenImg](./images/YouTubeGen.png) | Kanji for YouTube / 256x256 | Looks like a monitor on top of a TV table with a speaker on the left. |
| ![GenImg](./images/CatLordGen.png) | Kanji for cat lord / 128x128 | Looks similar to 王, which is meaningful |

## Conclusions and possible improvements
To improve performance, the dataset quality can be improved. Below is an example of the dataset’s metadata.jsonl content (specifies pairing between image and prompt):

```
{"file_name": "098fe.png", "prompt": "Kanji for decorate; ornament; adorn; embellish"}
{"file_name": "09903-Kaisho.png", "prompt": "Kanji for gyoza"}
{"file_name": "09903.png", "prompt": "Kanji for gyoza"}
{"file_name": "09905-Hyougai.png", "prompt": "Kanji for mochi rice cake"}
{"file_name": "09905-HyougaiKaisho.png", "prompt": "Kanji for mochi rice cake"}
{"file_name": "09905-Kaisho.png", "prompt": "Kanji for mochi rice cake"}
{"file_name": "09905.png", "prompt": "Kanji for mochi rice cake"}
```

First of all, some Kanji have multiple writings (as many as 8), which are different just by a couple of strokes or just by strokes' style, while other Kanji have only one writing. This can create a bit of bias. Therefore, it might be interesting to include only one writing for each Kanji and compare results. Furthermore, prompts are conserning. Some Kanji have multiple meanings, so an example of a prompt can be as follows: “Kanji for decorate; ornament; adorn; embellish”. In such a case, it might be interesting to clean up prompts so that there’s only one meaning instead of multiple meanings separated with semicolons.

References:
* SVG files for Kanjis: https://github.com/KanjiVG/kanjivg/tree/master/kanji 
* kanjidict: https://www.edrdg.org/kanjidic/kanjidic2.xml.gz
* https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5 
* https://twitter.com/hardmaru/status/1611237067589095425 

---
> Author: Yaroslav Revera