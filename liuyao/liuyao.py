import secrets

YAO_TYPES = {
    0: "老阴",
    1: "少阳",
    2: "少阴",
    3: "老阳",
}


def toss_coin():
    return secrets.randbits(1)


def generate_yao():
    coins = [toss_coin() for _ in range(3)]

    return {
        "coins": coins,
        "name": YAO_TYPES[sum(coins)],
    }


positions = ["初爻", "二爻", "三爻", "四爻", "五爻", "上爻"]
yaos = []

print("起卦结果：\n")

for position in positions:
    yao = generate_yao()
    yaos.append(yao)

    print(f"{position} {yao['name']} {yao['coins']}")
