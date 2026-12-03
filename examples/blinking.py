from tree import RGBXmasTree
import random
import time as t
from datetime import datetime, time, timedelta

def is_time_between(begin_time, end_time, check_time=None):
    check_time = check_time or datetime.now().time()
    if begin_time < end_time:
        return begin_time <= check_time <= end_time
    else:  # crosses midnight
        return check_time >= begin_time or check_time <= end_time

tree = RGBXmasTree()
tree.brightness = 0.1
tree.color = (.25, .05, 0)

def random_color():
    return (random.uniform(0, 0.5), random.uniform(0, 0.3), random.uniform(0, 0.3))

try:
    tree.brightness = .1
    tree.color = (.25, .05, 0)
    while True:
        if is_time_between(time(8, 0), time(23, 20)):
            for i, j, k, l, m in zip(tree[0:5:], tree[5:10:], tree[10:15:], tree[15:20:], tree[20:25:]):
                i.color,j.color,k.color,l.color,m.color = random_color(), random_color(), random_color(), random_color(), random_color()
                t.sleep(1)
                i.color,j.color,k.color,l.color,m.color = (.25, .05, 0), (.25, .05, 0), (.25, .05, 0), (.25, .05, 0), (.25, .05, 0),
                t.sleep(1)
        else:
            print("...zzZ")
            tree.brightness = 0
            now = datetime.now()
            next_active_time = datetime.combine(now.date(), time(8, 0))
            if now.time() > time(8, 0):
                next_active_time += timedelta(days=1)
            sleep_duration = (next_active_time - now).total_seconds()
            t.sleep(sleep_duration)
            tree.brightness = 0.1
            print("Happy Xmas!")
except KeyboardInterrupt:
    print("Stopping...")
finally:
    tree.off()
    tree.close()
