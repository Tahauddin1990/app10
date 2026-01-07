
computer_parts = ["Computer", "Keyboard", "Mouse", "Monitor", "CPU", "RAM", "HDMI"]

for parts in computer_parts:
    print("{0} : {1}".format(computer_parts.index(parts) +1 , parts))

print("*" * 50)

for index, name in enumerate(computer_parts):
    print("{0} : {1}".format(index +1 , name))