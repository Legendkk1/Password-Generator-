from PIL import Image
import sys
if len(sys.argv) < 3:
    print('Usage: convert_to_ico.py input.png output.ico')
    sys.exit(1)
input_path = sys.argv[1]
output_path = sys.argv[2]
img = Image.open(input_path).convert('RGBA')
img.save(output_path, format='ICO', sizes=[(256,256)])
print('Saved', output_path)
