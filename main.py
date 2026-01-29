# 1 mashq
s = "hello world"
print(s.title())

# 2 mashq
import re
def qovs(matn):
    return re.findall(r'\((.*?)\)', matn)


matn = "Bu (bir) va (ikki) qavs"
print(qovs(matn))


# 4 mashq
matn = input("Matn kiriting: ")

natija = ""
for harf in matn:
    if harf not in natija:
        natija += harf

print(natija)


# 5 mashq
matn = input("So'z yoki matn kiriting: ")

tozalangan = matn.lower().replace(" ", "")

if tozalangan == tozalangan[::-1]:
    print("Palindrom")
else:
    print(" emas")


# 6 mashq
s = "1234567890"

result = "-".join(s[i:i+3] for i in range(0, len(s), 3))
print(result)

