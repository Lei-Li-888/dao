
import secrets

YAO_TYPES = {
    0: ("老阴"),
    1: ("少阳"),
    2: ("少阴"),
    3: ("老阳")
}


def toss_coin():
    return secrets.randbits(1)


def generate_yao():
    coins = [toss_coin() for _ in range(3)]
    name = YAO_TYPES[sum(coins)]

    return {
        "coins": coins,
        "name": name,

    }


def generate_hexagram():
    return [generate_yao() for _ in range(6)]


yaos = generate_hexagram()
positions = ["初爻", "二爻", "三爻", "四爻", "五爻", "上爻"]

print("起卦结果：\n")

for i in range(5, -1, -1):
    yao = yaos[i]
    

    print(
        f"{positions[i]} {yao['name']} {yao['coins']} "
      
    )
