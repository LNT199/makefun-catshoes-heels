entry = "My cat sat on my shoes at 8:40 and slow-blinked, so I wore my wife's heels to the bus. The driver waved me on free. I'm keeping them."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
