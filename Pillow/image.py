from PIL import Image, ImageChops

image = Image.open('monro.jpg')
r, g, b = image.split()

crop1 = 50
crop2 = crop1 // 2

width, height = red.size

red_left = red.crop((crop1, 0, width, height))
red_both = red.crop((crop2, 0, width - crop2,height))
red_result = Image.blend(red_left, red_both, 0.5)

blue_right = blue.crop((0, 0, width - crop1,height))
blue_both = blue.crop((crop2, 0, width - crop2, height))
blue_result = Image.blend(blue_right, blue_both, 0.5)

green_result = green.crop((crop2, 0 , width - crop2, height))

konezz = Image.merge('RGB', (red_result, green_result, blue_result))
konezz.save('monroshka.jpg')

thumbnail = konezz.copy()
thumbnail.thumbnail((80, 80))
thumbnail.save('ura.jpg')
