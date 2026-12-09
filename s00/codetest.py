dangerous = ["a", "b", "c"]

for d in dangerous:
    print(d)

command= ["d", "c"]
if any(z in command for z in dangerous):
    print("wokao")
