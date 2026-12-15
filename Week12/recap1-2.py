prices = {
    "resistor": 0.5,
    "capacitor": 1.2,
    "transistor": 2.0,
    "LED": 0.8
}
prices["LED"]=1.0
prices["diode"] = 0.3
del prices["transistor"]

print(prices)
print(prices.get("inductor",0.0))
print("resistor" in prices)

cheap = {key: value for key, value in prices.items() if value<1.0}
print(cheap)
print(sum(prices.values()))
print(sum(cheap.values()))