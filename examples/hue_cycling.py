from tree import RGBXmasTree
from colorzero import Color, Hue
import time as t

tree = RGBXmasTree()

tree.color = Color("red")
lastcolor = tree.color
tree.brightness = .1
try:
    while True:
        for i in [0,16,15,6,12,24,19,7,1,17,14,5,11,23,20,8,2,18,13,4,10,22,21,9,3]:
            tree[i].color = lastcolor + Hue(deg=5)
            lastcolor = tree[i].color
        t.sleep(5)
except KeyboardInterrupt:
    print("Stopping...")
finally:
    tree.off()
    tree.close()
