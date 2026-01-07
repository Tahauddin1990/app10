data = [
    "Andromeda - Shrub",
    "Bellflower - Flower",
    "China Pink - Flower",
    "Daffodil - Flower",
    "Evening Primrose - Flower",
    "French Marigold - Flower",
    "Hydrangea - Shrub",
    "Iris - Flower",
    "Japanese Camellia - Shrub",
    "Lavender - Shrub",
    "Lilac - Shrub",
    "Magnolia - Shrub",
    "Peony - Shrub",
    "Queen Anne's Lace - Flower",
    "Red Hot Poker - Flower",
    "Snapdragon - Flower",
    "Sunflower - Flower",
    "Tiger Lily - Flower",
    "Witch Hazel - Shrub",
]

flowers = []
shrubs = []
#
# # write your code here
# for item in data:
#     items = item.split("-")
#     print(f"item: {items}")
#     if " Flower" in items:
#         flowers.append(items[0])
#         # print(f"Flower is :: {items}")
#     elif " Shrub" in items:
#         shrubs.append(items[0])
#         # print(f"Shrub is :: {items}")


[ flowers.append(i.split("-")[0].strip()) if " Flower" in i.split("-") else shrubs.append(i.split("-")[0].strip()) for i in data ]

print("flowers", flowers)
print("shrubs", shrubs)
