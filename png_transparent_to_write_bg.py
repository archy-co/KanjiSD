from PIL import Image
import os

def replace_transparency_with_white(directory):
    cnt = 0
    for filename in os.listdir(directory):
        if cnt % 100 == 0:
            print(f"cnt = {cnt}")
        cnt += 1
        if filename.lower().endswith('.png'):
            filepath = os.path.join(directory, filename)
            with Image.open(filepath) as im:
                if im.mode in ('RGBA', 'LA') or (im.mode == 'P' and 'transparency' in im.info):
                    im = im.convert('RGBA')
                    white_bg = Image.new('RGBA', im.size, (255, 255, 255, 255))
                    white_image = Image.alpha_composite(white_bg, im)
                    white_image = white_image.convert('RGB')
                    white_image.save(filepath)
                    # print(f"Processed: {filename}")
                # else:
                    # print(f"Skipped (no transparency): {filename}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print(f"Usage: python {sys.argv[0]} /path/to/directory")
    else:
        replace_transparency_with_white(sys.argv[1])
