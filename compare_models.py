import argparse
from PIL import Image
import torch
from transformers import BlipProcessor, BlipForConditionalGeneration
import os
import time
import tkinter as tk
from tkinter import filedialog

def generate_caption(model, processor, image, device):
    inputs = processor(images=image, return_tensors="pt").to(device)
    
    # Generation parameters without any randomness (do_sample=False)
    gen_kwargs = {
        "max_new_tokens": 60,
        "num_beams": 5,
        "no_repeat_ngram_size": 3,
        "early_stopping": True,
        "length_penalty": 1.0,
        "repetition_penalty": 1.2,
        "do_sample": False
    }
    
    start = time.time()
    outputs = model.generate(**inputs, **gen_kwargs)
    caption = processor.decode(outputs[0], skip_special_tokens=True)
    
    # Post-processing
    caption = caption.strip()
    caption = " ".join(dict.fromkeys(caption.split()))
    caption = caption.capitalize()
    
    gen_time = time.time() - start
    return caption, gen_time

def main():
    print("Compare base BLIP with VisionArk fine-tuned model (No noise reduction)")
    print("-" * 50)
    
    print("Please select an image file in the dialog window...")
    root = tk.Tk()
    root.withdraw()
    root.attributes('-topmost', True) # Bring dialog to front
    image_path = filedialog.askopenfilename(
        title="Select Image to Evaluate",
        filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.webp"), ("All files", "*.*")]
    )
    root.destroy()
        
    if not image_path or not os.path.exists(image_path):
        print("Error: No valid image selected.")
        input("Press Enter to exit...")
        return
        
    print(f"Selected image: {image_path}")

    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Using device: {device}\n")
    
    try:
        image = Image.open(image_path).convert("RGB")
    except Exception as e:
        print(f"Error loading image: {e}")
        return

    print("="*50)
    print("1. EVALUATING BASE BLIP MODEL")
    print("="*50)
    base_model_name = "Salesforce/blip-image-captioning-base"
    print(f"Loading {base_model_name}...")
    base_processor = BlipProcessor.from_pretrained(base_model_name)
    base_model = BlipForConditionalGeneration.from_pretrained(base_model_name).to(device)
    base_model.eval()
    
    base_caption, base_time = generate_caption(base_model, base_processor, image, device)
    print(f"\n[BASE MODEL OUTPUT] ({base_time:.2f}s)")
    print(f"Caption: {base_caption}\n")
    
    # Free memory
    del base_model
    del base_processor
    if torch.cuda.is_available():
        torch.cuda.empty_cache()

    print("="*50)
    print("2. EVALUATING FINE-TUNED MODEL")
    print("="*50)
    ft_model_name = "./model" if os.path.exists("./model") else "dishu390/visionark-model"
    print(f"Loading {ft_model_name}...")
    ft_processor = BlipProcessor.from_pretrained(ft_model_name)
    ft_model = BlipForConditionalGeneration.from_pretrained(ft_model_name).to(device)
    
    # Fix for tied weights (prevents gibberish output)
    try:
        ft_model.text_decoder.cls.predictions.decoder.weight = ft_model.text_decoder.bert.embeddings.word_embeddings.weight
    except Exception as e:
        print(f"Warning: Could not tie weights: {e}")

    ft_model.eval()
    
    ft_caption, ft_time = generate_caption(ft_model, ft_processor, image, device)
    print(f"\n[FINE-TUNED MODEL OUTPUT] ({ft_time:.2f}s)")
    print(f"Caption: {ft_caption}\n")
    
    print("="*50)
    print("COMPARISON SUMMARY")
    print("="*50)
    print(f"Image: {image_path}")
    print(f"Base Model:       {base_caption}")
    print(f"Fine-Tuned Model: {ft_caption}")
    
    print("\n" + "="*50)
    input("Comparison complete! Press Enter to exit...")

if __name__ == "__main__":
    main()
