from PIL import Image




pic= Image.open("tungtungtungsahur.png")
pic2=Image.open("tungtungtungsahur.png").convert("RGB")
pic3=Image.open("tungtungtungsahur.png").convert("RGB")
pic4=Image.open("tungtungtungsahur.png").convert("RGB")
pixels=pic.load()
pixels2=pic2.load()
pixels3=pic3.load()
pixels4=pic4.load()
for y in range(pic.size[1]):
   for x in range(pic.size[0]):
        r, g, b = pixels2[x, y]
        pixels2[x, y] = (r, 0, 0)
        r, g, b = pixels3[x, y]
        pixels3[x, y] = (0, g, 0)
        r, g, b = pixels4[x, y]
        pixels4[x, y] = (0, 0, b)
pic.show()
pic2.show()
pic3.show()
pic4.show()
