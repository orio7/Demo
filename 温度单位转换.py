while True:
    f = int(input("请输入华氏度："))
    if f <= 250:
        c = (f - 32) / 1.8
        print("对应摄氏度为{:7.2f}".format(c))
    else:
        print("不符合华氏度标准，请重新输入")
